#!/usr/bin/env python3
"""100% Offline Liddell-Scott-Jones (LSJ) Greek-English Lexicon CLI (SQLite FTS5).

Downloads open-license (CC-BY-SA) PerseusDL/lexica LSJ XML chunks and builds a
fast local SQLite database in texts/lexicon/lsj.sqlite3 (gitignored).

Usage:
  ./lexicon --setup                Download & index full LSJ (all 27 XML chunks)
  ./lexicon ἄνθρωπος               Look up a Greek headword (exact or accent-insensitive)
  ./lexicon "a)/nqrwpos"           Look up using TLG Beta Code
  ./lexicon --search "justice"     Search English definitions via SQLite FTS5
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sqlite3
import sys
import tempfile
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "drills"))
import betacode  # noqa: E402

LEX_DIR = ROOT / "texts" / "lexicon"
DB_PATH = LEX_DIR / "lsj.sqlite3"
LSJ_BASE = "https://raw.githubusercontent.com/PerseusDL/lexica/master/CTS_XML_TEI/perseus/pdllex/grc/lsj"
TOTAL_CHUNKS = 27


def strip_diacritics(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text)
    return "".join(
        ch for ch in nfd if unicodedata.category(ch) != "Mn" and ch not in ("-", "‐", "'", "ʼ", "’")
    ).lower()


def clean_ws(text: str) -> str:
    return unicodedata.normalize("NFC", " ".join(text.split()))


def local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def render_lsj_elem(elem: ET.Element) -> str:
    """Recursively render LSJ XML, converting Beta Code <orth> and <foreign lang='greek'> to Unicode."""
    tag = local_tag(elem.tag)
    is_greek = tag in ("orth", "quote") or (
        tag == "foreign" and elem.attrib.get("lang", "").startswith("gr")
    )
    if is_greek:
        raw = "".join(elem.itertext()).replace("^", "").replace("_", "")
        return betacode.beta_to_unicode(raw) if not betacode.has_greek(raw) else raw
    parts: list[str] = []
    if elem.text:
        parts.append(elem.text)
    for child in elem:
        parts.append(render_lsj_elem(child))
        if child.tail:
            parts.append(child.tail)
    return "".join(parts)


def parse_lsj_chunk(xml_bytes: bytes) -> list[tuple[str, str, str]]:
    """Return list of (headword_nfc, headword_plain, entry_text)."""
    rows: list[tuple[str, str, str]] = []
    root = ET.fromstring(xml_bytes)
    for elem in root.iter():
        if local_tag(elem.tag) != "entryFree":
            continue
        raw_key = elem.attrib.get("key", "")
        orth_el = None
        for ch in elem:
            if local_tag(ch.tag) == "orth":
                orth_el = ch
                break
        head = clean_ws("".join(orth_el.itertext())) if orth_el is not None else clean_ws(raw_key)
        head = head.replace("^", "").replace("_", "")
        if not head:
            continue
        if not betacode.has_greek(head):
            head = betacode.beta_to_unicode(head)
        plain = strip_diacritics(head)
        body = clean_ws(render_lsj_elem(elem))
        if len(body) > 2000:
            body = body[:1997] + "..."
        rows.append((head, plain, body))
    return rows


def setup_db(chunks: list[int]) -> int:
    for num in chunks:
        if not (1 <= num <= TOTAL_CHUNKS):
            print(f"Invalid chunk number {num}: must be between 1 and {TOTAL_CHUNKS}.", file=sys.stderr)
            return 1
    LEX_DIR.mkdir(parents=True, exist_ok=True)
    fd, tmp_db = tempfile.mkstemp(prefix=".lsj_", suffix=".sqlite3", dir=str(LEX_DIR))
    os.close(fd)
    conn: sqlite3.Connection | None = None
    try:
        conn = sqlite3.connect(tmp_db)
        conn.execute("PRAGMA journal_mode=OFF;")
        conn.execute("PRAGMA synchronous=OFF;")
        conn.execute(
            """
            CREATE TABLE entries (
                id INTEGER PRIMARY KEY,
                head TEXT NOT NULL,
                plain TEXT NOT NULL,
                body TEXT NOT NULL
            )
            """
        )
        conn.execute("CREATE INDEX idx_plain ON entries(plain);")
        conn.execute("CREATE VIRTUAL TABLE entries_fts USING fts5(head, body, content='entries', content_rowid='id');")

        total_entries = 0
        for num in chunks:
            url = f"{LSJ_BASE}/grc.lsj.perseus-eng{num}.xml"
            print(f"[{num:02d}/{max(chunks):02d}] Fetching {url} ...", flush=True)
            req = urllib.request.Request(url, headers={"User-Agent": "attic-greek-socratic-lexicon/1.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                xml_bytes = resp.read()
            rows = parse_lsj_chunk(xml_bytes)
            conn.executemany("INSERT INTO entries(head, plain, body) VALUES (?, ?, ?)", rows)
            total_entries += len(rows)

        conn.execute("INSERT INTO entries_fts(entries_fts) VALUES('rebuild');")
        conn.commit()
        conn.close()
        conn = None
        os.replace(tmp_db, DB_PATH)
        mb = DB_PATH.stat().st_size / (1024 * 1024)
        print(f"\nIndexed {total_entries:,} LSJ entries -> {DB_PATH.relative_to(ROOT)} ({mb:.1f} MB)")
        return 0
    except Exception:
        if conn is not None:
            conn.close()
        if os.path.exists(tmp_db):
            os.unlink(tmp_db)
        raise


def require_db() -> sqlite3.Connection:
    if not DB_PATH.exists():
        print(
            "Offline LSJ database not found. Build it once with:\n  ./lexicon --setup",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)


def lookup_word(query: str, limit: int) -> int:
    conn = require_db()
    try:
        q = clean_ws(query)
        if not betacode.has_greek(q):
            q = betacode.beta_to_unicode(q)
        plain = strip_diacritics(q)

        cur = conn.execute(
            "SELECT head, body FROM entries WHERE plain = ? LIMIT ?",
            (plain, limit),
        )
        rows = cur.fetchall()
        if not rows:
            cur = conn.execute(
                "SELECT head, body FROM entries WHERE plain LIKE ? ORDER BY length(plain) ASC LIMIT ?",
                (f"{plain}%", limit),
            )
            rows = cur.fetchall()
    finally:
        conn.close()

    if not rows:
        print(f"No LSJ entry found for '{q}' (plain: {plain}).")
        return 1

    for head, body in rows:
        print(f"=== {head} ===")
        print(body)
        print()
    return 0


def search_english(term: str, limit: int) -> int:
    conn = require_db()
    try:
        safe_term = '"' + term.replace('"', '""') + '"'
        cur = conn.execute(
            """
            SELECT e.head, e.body
            FROM entries_fts f
            JOIN entries e ON e.id = f.rowid
            WHERE entries_fts MATCH ?
            LIMIT ?
            """,
            (safe_term, limit),
        )
        rows = cur.fetchall()
    finally:
        conn.close()
    if not rows:
        print(f"No LSJ entries matching '{term}'.")
        return 1
    for head, body in rows:
        snippet = body[:240] + ("..." if len(body) > 240 else "")
        print(f"• {head}: {snippet}\n")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="100% Offline LSJ Greek-English Lexicon (SQLite FTS5).")
    parser.add_argument("word", nargs="?", help="Greek headword (Unicode or TLG Beta Code).")
    parser.add_argument("--setup", action="store_true", help="Download & index LSJ XML chunks locally.")
    parser.add_argument("--chunks", type=str, default=None, help="Optional comma-separated chunk numbers (e.g. '1,2') for partial/test setup.")
    parser.add_argument("--search", type=str, default=None, help="Full-text English search across LSJ definitions.")
    parser.add_argument("--limit", type=int, default=5, help="Max results to display (default: 5).")

    args = parser.parse_args(argv)
    if args.setup:
        if args.chunks:
            chunks = [int(x.strip()) for x in args.chunks.split(",") if x.strip()]
        else:
            chunks = list(range(1, TOTAL_CHUNKS + 1))
        return setup_db(chunks)
    if args.search:
        return search_english(args.search, args.limit)
    if args.word:
        return lookup_word(args.word, args.limit)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
