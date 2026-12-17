#!/usr/bin/env python3
"""Offline Ancient Greek canon fetcher & TEI-XML -> Markdown reader converter.

Downloads open-license (CC-BY-SA 4.0 / public domain) TEI XML Greek texts from
PerseusDL/canonical-greekLit and OpenGreekAndLatin/First1KGreek and renders
clean, Neovim-ready polytonic Greek Markdown files into ./texts/ (gitignored).

Usage:
  ./fetch-texts --all              Download the entire 39-text offline canon
  ./fetch-texts --tier 1           Download all texts in Tier 1 (1..6)
  ./fetch-texts --work lysias-1    Download a single work by slug
  ./fetch-texts --next             Auto-download the next tier not yet cached locally
  ./fetch-texts --list             List all 39 works and LOCAL/REMOTE status
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sys
import tempfile
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXTS_DIR = ROOT / "texts"

BASE_PERSEUS = "https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data"
BASE_FIRST1K = "https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/master/data"


@dataclass(frozen=True)
class Work:
    slug: str
    tier: int
    author: str
    title: str
    url: str


CATALOG: tuple[Work, ...] = (
    # Tier 1: Attic Prose Bridge
    Work("lysias-1", 1, "Lysias", "Speech 1 (On the Murder of Eratosthenes)", f"{BASE_PERSEUS}/tlg0540/tlg001/tlg0540.tlg001.perseus-grc2.xml"),
    Work("lysias-12", 1, "Lysias", "Speech 12 (Against Eratosthenes)", f"{BASE_PERSEUS}/tlg0540/tlg012/tlg0540.tlg012.perseus-grc2.xml"),
    Work("plato-ion", 1, "Plato", "Ion", f"{BASE_PERSEUS}/tlg0059/tlg021/tlg0059.tlg021.perseus-grc2.xml"),
    Work("plato-crito", 1, "Plato", "Crito", f"{BASE_PERSEUS}/tlg0059/tlg003/tlg0059.tlg003.perseus-grc2.xml"),
    Work("plato-apology", 1, "Plato", "Apology", f"{BASE_PERSEUS}/tlg0059/tlg002/tlg0059.tlg002.perseus-grc2.xml"),
    Work("plato-euthyphro", 1, "Plato", "Euthyphro", f"{BASE_PERSEUS}/tlg0059/tlg001/tlg0059.tlg001.perseus-grc1.xml"),
    Work("xenophon-anab", 1, "Xenophon", "Anabasis", f"{BASE_PERSEUS}/tlg0032/tlg006/tlg0032.tlg006.perseus-grc2.xml"),
    Work("xenophon-mem", 1, "Xenophon", "Memorabilia", f"{BASE_PERSEUS}/tlg0032/tlg002/tlg0032.tlg002.perseus-grc2.xml"),
    Work("xenophon-hell", 1, "Xenophon", "Hellenica", f"{BASE_PERSEUS}/tlg0032/tlg001/tlg0032.tlg001.perseus-grc2.xml"),
    # Tier 2: High Attic Oratory & Philosophy
    Work("plato-meno", 2, "Plato", "Meno", f"{BASE_PERSEUS}/tlg0059/tlg024/tlg0059.tlg024.perseus-grc2.xml"),
    Work("plato-phaedo", 2, "Plato", "Phaedo", f"{BASE_PERSEUS}/tlg0059/tlg004/tlg0059.tlg004.perseus-grc2.xml"),
    Work("plato-symp", 2, "Plato", "Symposium", f"{BASE_PERSEUS}/tlg0059/tlg011/tlg0059.tlg011.perseus-grc2.xml"),
    Work("plato-phaedrus", 2, "Plato", "Phaedrus", f"{BASE_PERSEUS}/tlg0059/tlg012/tlg0059.tlg012.perseus-grc2.xml"),
    Work("plato-gorgias", 2, "Plato", "Gorgias", f"{BASE_PERSEUS}/tlg0059/tlg023/tlg0059.tlg023.perseus-grc2.xml"),
    Work("plato-republic", 2, "Plato", "Republic", f"{BASE_PERSEUS}/tlg0059/tlg030/tlg0059.tlg030.perseus-grc2.xml"),
    Work("plato-timaeus", 2, "Plato", "Timaeus", f"{BASE_PERSEUS}/tlg0059/tlg031/tlg0059.tlg031.perseus-grc2.xml"),
    Work("demosthenes-4", 2, "Demosthenes", "First Philippic", f"{BASE_PERSEUS}/tlg0014/tlg004/tlg0014.tlg004.perseus-grc2.xml"),
    Work("demosthenes-18", 2, "Demosthenes", "On the Crown", f"{BASE_PERSEUS}/tlg0014/tlg018/tlg0014.tlg018.perseus-grc2.xml"),
    Work("isocrates-pan", 2, "Isocrates", "Panegyricus", f"{BASE_PERSEUS}/tlg0010/tlg011/tlg0010.tlg011.perseus-grc2.xml"),
    Work("aristotle-en", 2, "Aristotle", "Nicomachean Ethics", f"{BASE_PERSEUS}/tlg0086/tlg010/tlg0086.tlg010.perseus-grc2.xml"),
    Work("aristotle-poet", 2, "Aristotle", "Poetics", f"{BASE_PERSEUS}/tlg0086/tlg034/tlg0086.tlg034.perseus-grc2.xml"),
    Work("aristotle-met", 2, "Aristotle", "Metaphysics", f"{BASE_PERSEUS}/tlg0086/tlg025/tlg0086.tlg025.perseus-grc2.xml"),
    Work("aristotle-pol", 2, "Aristotle", "Politics", f"{BASE_PERSEUS}/tlg0086/tlg035/tlg0086.tlg035.perseus-grc2.xml"),
    Work("aristotle-rhet", 2, "Aristotle", "Rhetoric", f"{BASE_PERSEUS}/tlg0086/tlg038/tlg0086.tlg038.perseus-grc2.xml"),
    # Tier 3: Historiography
    Work("herodotus", 3, "Herodotus", "Histories", f"{BASE_PERSEUS}/tlg0016/tlg001/tlg0016.tlg001.perseus-grc2.xml"),
    Work("thucydides", 3, "Thucydides", "History of the Peloponnesian War", f"{BASE_PERSEUS}/tlg0003/tlg001/tlg0003.tlg001.perseus-grc2.xml"),
    Work("polybius", 3, "Polybius", "Histories", f"{BASE_PERSEUS}/tlg0543/tlg001/tlg0543.tlg001.perseus-grc2.xml"),
    # Tier 4: Attic Drama
    Work("euripides-alc", 4, "Euripides", "Alcestis", f"{BASE_PERSEUS}/tlg0006/tlg002/tlg0006.tlg002.perseus-grc2.xml"),
    Work("euripides-med", 4, "Euripides", "Medea", f"{BASE_PERSEUS}/tlg0006/tlg003/tlg0006.tlg003.perseus-grc2.xml"),
    Work("euripides-hipp", 4, "Euripides", "Hippolytus", f"{BASE_PERSEUS}/tlg0006/tlg005/tlg0006.tlg005.perseus-grc2.xml"),
    Work("euripides-bacc", 4, "Euripides", "Bacchae", f"{BASE_PERSEUS}/tlg0006/tlg017/tlg0006.tlg017.perseus-grc2.xml"),
    Work("sophocles-ant", 4, "Sophocles", "Antigone", f"{BASE_PERSEUS}/tlg0011/tlg002/tlg0011.tlg002.perseus-grc2.xml"),
    Work("sophocles-ajax", 4, "Sophocles", "Ajax", f"{BASE_PERSEUS}/tlg0011/tlg003/tlg0011.tlg003.perseus-grc2.xml"),
    Work("sophocles-ot", 4, "Sophocles", "Oedipus Tyrannus", f"{BASE_PERSEUS}/tlg0011/tlg004/tlg0011.tlg004.perseus-grc2.xml"),
    Work("sophocles-oc", 4, "Sophocles", "Oedipus at Colonus", f"{BASE_PERSEUS}/tlg0011/tlg007/tlg0011.tlg007.perseus-grc2.xml"),
    Work("aeschylus-pv", 4, "Aeschylus", "Prometheus Bound", f"{BASE_PERSEUS}/tlg0085/tlg003/tlg0085.tlg003.perseus-grc2.xml"),
    Work("aeschylus-ag", 4, "Aeschylus", "Agamemnon (Oresteia I)", f"{BASE_PERSEUS}/tlg0085/tlg005/tlg0085.tlg005.perseus-grc2.xml"),
    Work("aeschylus-cho", 4, "Aeschylus", "Libation Bearers (Oresteia II)", f"{BASE_PERSEUS}/tlg0085/tlg006/tlg0085.tlg006.perseus-grc2.xml"),
    Work("aeschylus-eum", 4, "Aeschylus", "Eumenides (Oresteia III)", f"{BASE_PERSEUS}/tlg0085/tlg007/tlg0085.tlg007.perseus-grc2.xml"),
    Work("aristoph-clouds", 4, "Aristophanes", "Clouds", f"{BASE_PERSEUS}/tlg0019/tlg003/tlg0019.tlg003.perseus-grc2.xml"),
    Work("aristoph-frogs", 4, "Aristophanes", "Frogs", f"{BASE_PERSEUS}/tlg0019/tlg009/tlg0019.tlg009.perseus-grc2.xml"),
    # Tier 5: Epic & Lyric
    Work("homer-iliad", 5, "Homer", "Iliad", f"{BASE_PERSEUS}/tlg0012/tlg001/tlg0012.tlg001.perseus-grc2.xml"),
    Work("homer-odyssey", 5, "Homer", "Odyssey", f"{BASE_PERSEUS}/tlg0012/tlg002/tlg0012.tlg002.perseus-grc2.xml"),
    Work("homeric-hymns", 5, "Homeric Hymns", "Hymn to Demeter", f"{BASE_PERSEUS}/tlg0013/tlg002/tlg0013.tlg002.perseus-grc2.xml"),
    Work("hesiod-theog", 5, "Hesiod", "Theogony", f"{BASE_PERSEUS}/tlg0020/tlg001/tlg0020.tlg001.perseus-grc2.xml"),
    Work("hesiod-wd", 5, "Hesiod", "Works and Days", f"{BASE_PERSEUS}/tlg0020/tlg002/tlg0020.tlg002.perseus-grc2.xml"),
    Work("pindar-ol", 5, "Pindar", "Olympian Odes", f"{BASE_PERSEUS}/tlg0033/tlg001/tlg0033.tlg001.perseus-grc2.xml"),
    Work("theocritus", 5, "Theocritus", "Idylls", f"{BASE_PERSEUS}/tlg0005/tlg001/tlg0005.tlg001.perseus-grc2.xml"),
    Work("apollonius-arg", 5, "Apollonius of Rhodes", "Argonautica", f"{BASE_PERSEUS}/tlg0001/tlg001/tlg0001.tlg001.perseus-grc2.xml"),
    # Tier 6: Koine, Imperial, Stoic & Late Antiquity
    Work("lucian-vh", 6, "Lucian", "True History", f"{BASE_PERSEUS}/tlg0062/tlg012/tlg0062.tlg012.perseus-grc2.xml"),
    Work("plutarch-alex", 6, "Plutarch", "Life of Alexander", f"{BASE_PERSEUS}/tlg0007/tlg047/tlg0007.tlg047.perseus-grc2.xml"),
    Work("plutarch-caes", 6, "Plutarch", "Life of Caesar", f"{BASE_PERSEUS}/tlg0007/tlg048/tlg0007.tlg048.perseus-grc2.xml"),
    Work("epictetus-ench", 6, "Epictetus", "Enchiridion", f"{BASE_PERSEUS}/tlg0557/tlg002/tlg0557.tlg002.perseus-grc2.xml"),
    Work("epictetus-disc", 6, "Epictetus", "Discourses", f"{BASE_PERSEUS}/tlg0557/tlg001/tlg0557.tlg001.perseus-grc2.xml"),
    Work("marcus-med", 6, "Marcus Aurelius", "Meditations", f"{BASE_PERSEUS}/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml"),
    Work("lxx-gen", 6, "Septuagint (LXX)", "Genesis", f"{BASE_FIRST1K}/tlg0527/tlg001/tlg0527.tlg001.1st1K-grc1.xml"),
    Work("nt-john", 6, "New Testament", "Gospel of John", f"{BASE_PERSEUS}/tlg0031/tlg004/tlg0031.tlg004.perseus-grc2.xml"),
    Work("plotinus-enn", 6, "Plotinus", "Enneads", f"{BASE_FIRST1K}/tlg2000/tlg001/tlg2000.tlg001.1st1K-grc1.xml"),
)


def local_path(work: Work) -> pathlib.Path:
    return TEXTS_DIR / f"tier-{work.tier}" / f"{work.slug}.md"


def local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def clean_ws(text: str) -> str:
    return unicodedata.normalize("NFC", " ".join(text.split()))


def extract_text_without_notes(elem: ET.Element) -> str:
    """Recursively collect Greek text while skipping editorial apparatus notes."""
    tag = local_tag(elem.tag)
    if tag in ("note", "bibl", "teiHeader", "figDesc", "head"):
        return ""
    parts: list[str] = []
    if elem.text:
        parts.append(elem.text)
    for child in elem:
        ctag = local_tag(child.tag)
        if ctag == "milestone":
            n = child.attrib.get("n", "")
            unit = child.attrib.get("unit", "")
            if n and unit in ("section", "stephpage", "bekker page", "card"):
                parts.append(f" [{n}] ")
        elif ctag == "lb":
            parts.append(" ")
        else:
            parts.append(extract_text_without_notes(child))
        if child.tail:
            parts.append(child.tail)
    return "".join(parts)


def tei_to_markdown(xml_bytes: bytes, work: Work) -> str:
    root = ET.fromstring(xml_bytes)
    body = None
    for el in root.iter():
        if local_tag(el.tag) == "body":
            body = el
            break
    if body is None:
        raise ValueError(f"No <body> element found in TEI XML for {work.slug}")

    out: list[str] = [
        f"# {work.author} — {work.title}",
        "",
        f"> Tier {work.tier} · Source: Open-license TEI XML (`{work.url}`)",
        "",
    ]

    def walk(node: ET.Element) -> None:
        tag = local_tag(node.tag)
        if tag in ("note", "teiHeader"):
            return
        if tag == "div":
            subtype = node.attrib.get("subtype", "").lower()
            n = node.attrib.get("n", "")
            if subtype in ("book", "chapter", "poem", "speech", "tractate") and n:
                level = "##" if subtype in ("book", "poem", "speech", "tractate") else "###"
                out.append(f"{level} {subtype.capitalize()} {n}")
                out.append("")
            elif subtype == "section" and n:
                # Emit compact section paragraphs directly if leaf div
                has_child_divs = any(local_tag(c.tag) == "div" for c in node)
                if not has_child_divs:
                    txt = clean_ws(extract_text_without_notes(node))
                    if txt:
                        out.append(f"**{n}.** {txt}")
                        out.append("")
                    return
            for child in node:
                walk(child)
            return
        if tag == "sp":
            speaker = ""
            lines_buf: list[str] = []
            for child in node:
                ctag = local_tag(child.tag)
                if ctag == "speaker":
                    speaker = clean_ws("".join(child.itertext()))
                elif ctag == "l":
                    ln = child.attrib.get("n", "")
                    lt = clean_ws(extract_text_without_notes(child))
                    if lt:
                        prefix = f"`{ln}` " if ln else ""
                        lines_buf.append(f"{prefix}{lt}  ")
                elif ctag == "p":
                    pt = clean_ws(extract_text_without_notes(child))
                    if pt:
                        lines_buf.append(pt)
            if speaker:
                out.append(f"**{speaker}**  ")
            if lines_buf:
                out.extend(lines_buf)
                out.append("")
            return
        if tag == "l":
            ln = node.attrib.get("n", "")
            lt = clean_ws(extract_text_without_notes(node))
            if lt:
                prefix = f"`{ln}` " if ln else ""
                out.append(f"{prefix}{lt}  ")
            return
        if tag == "p":
            pt = clean_ws(extract_text_without_notes(node))
            if pt:
                out.append(pt)
                out.append("")
            return
        for child in node:
            walk(child)

    walk(body)
    return "\n".join(out).rstrip() + "\n"


def atomic_write(path: pathlib.Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".fetch_", suffix=".md", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(content)
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def download_work(work: Work, force: bool = False) -> tuple[bool, str]:
    dest = local_path(work)
    if dest.exists() and not force:
        return True, f"SKIP (cached) {work.slug} -> {dest.relative_to(ROOT)}"
    req = urllib.request.Request(
        work.url,
        headers={"User-Agent": "attic-greek-socratic-fetcher/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_bytes = resp.read()
        md = tei_to_markdown(xml_bytes, work)
        atomic_write(dest, md)
        kb = len(md.encode("utf-8")) / 1024
        return True, f"OK   ({kb:5.1f} KB) {work.slug} -> {dest.relative_to(ROOT)}"
    except urllib.error.HTTPError as e:
        return False, f"FAIL [HTTP {e.code}] {work.slug}: {work.url}"
    except Exception as e:
        return False, f"FAIL [{e}] {work.slug}"


def cmd_list() -> int:
    cached = 0
    for w in CATALOG:
        exists = local_path(w).exists()
        if exists:
            cached += 1
        badge = "LOCAL " if exists else "REMOTE"
        print(f"  T{w.tier}  [{badge}]  {w.slug:<16}  {w.author} — {w.title}")
    print(f"\nCached offline: {cached}/{len(CATALOG)} works in texts/")
    return 0


def next_uncached_tier() -> int | None:
    for tier in range(1, 7):
        works = [w for w in CATALOG if w.tier == tier]
        if any(not local_path(w).exists() for w in works):
            return tier
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Fetch open-access Ancient Greek texts into texts/ for offline Neovim reading.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="Download all 58 canonical works (full offline archive).")
    group.add_argument("--tier", type=int, choices=range(1, 7), help="Download all works in a specific tier (1–6).")
    group.add_argument("--work", type=str, help="Download a single work by slug (see --list).")
    group.add_argument("--next", action="store_true", help="Auto-download the next uncached tier.")
    group.add_argument("--list", action="store_true", help="List all 58 works and LOCAL/REMOTE status.")
    parser.add_argument("--force", action="store_true", help="Re-download even if already cached locally.")

    args = parser.parse_args(argv)
    if args.list:
        return cmd_list()

    targets: list[Work] = []
    if args.all:
        targets = list(CATALOG)
    elif args.tier is not None:
        targets = [w for w in CATALOG if w.tier == args.tier]
    elif args.work:
        targets = [w for w in CATALOG if w.slug == args.work]
        if not targets:
            print(f"Unknown work slug: {args.work}. Run --list to see valid slugs.", file=sys.stderr)
            return 1
    elif args.next:
        tier = next_uncached_tier()
        if tier is None:
            print("All 6 tiers are already cached offline in texts/!")
            return 0
        print(f"Next uncached tier: Tier {tier}")
        targets = [w for w in CATALOG if w.tier == tier]

    failures = 0
    for w in targets:
        ok, msg = download_work(w, force=args.force)
        print(msg)
        if not ok:
            failures += 1

    if failures:
        print(f"\nCompleted with {failures} failure(s).", file=sys.stderr)
        return 1
    print(f"\nDone ({len(targets)} work(s) ready in texts/).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
