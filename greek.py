#!/usr/bin/env python3
"""Attic Greek interactive exercise runner (Ziglings-inspired, Socratic diagnostics).

Usage:
  ./greek                  Run from exercise 1, stop at first unsolved/failing
  ./greek check <num>      Check a specific exercise number (e.g. 12)
  ./greek watch [num]      Re-run automatically whenever you save in your editor
  ./greek hint [num]       Show a Socratic question (never the answer)
  ./greek status           Show ASCII progress map across all phases
  ./greek list             List all exercises with completion status
  ./greek verify-all       (Maintainer) Verify all exercises against internal answer keys
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import os
import pathlib
import re
import sys
import time
import unicodedata
import zlib
from dataclasses import dataclass

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "drills"))
import betacode  # noqa: E402

EXERCISES_DIR = ROOT / "exercises"
ANSWERS_FILE = ROOT / "drills" / "answers.dat"

# ANSI colors (auto-disabled when not a TTY)
USE_COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def strip_diacritics(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


def norm_greek(text: str) -> str:
    cleaned = " ".join(text.strip().split())
    return unicodedata.normalize("NFC", cleaned)


@dataclass
class ExerciseMeta:
    num: int
    unit: int
    phase: str
    title: str
    path: pathlib.Path
    hint: str
    prompts: list[tuple[int, str, str]]  # (line_no, slot_id, user_value)


SLOT_RE = re.compile(r"^\s*([a-zA-Z0-9_-]+)\s*:\s*(.*)$")


def parse_exercise(path: pathlib.Path) -> ExerciseMeta:
    num = int(path.name.split("_", 1)[0])
    unit = 0
    phase = "I"
    title = path.stem
    hint = "Re-read the constraint and test your form against the morphology rules."
    prompts: list[tuple[int, str, str]] = []

    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            header = line.lstrip("#").strip()
            if header.lower().startswith("unit:"):
                unit = int(header.split(":", 1)[1].strip())
            elif header.lower().startswith("phase:"):
                phase = header.split(":", 1)[1].strip()
            elif header.lower().startswith("title:"):
                title = header.split(":", 1)[1].strip()
            elif header.lower().startswith("hint:"):
                hint = header.split(":", 1)[1].strip()
            continue
        # Strip trailing inline comments starting with " #"
        if " #" in raw:
            raw = raw.split(" #", 1)[0]
        m = SLOT_RE.match(raw)
        if m:
            prompts.append((lineno, m.group(1).strip(), m.group(2).strip()))

    return ExerciseMeta(
        num=num,
        unit=unit,
        phase=phase,
        title=title,
        path=path,
        hint=hint,
        prompts=prompts,
    )


def load_answers() -> dict[int, dict[str, list[str]]]:
    """Load obfuscated answer keys so learners aren't spoiled by casual grepping."""
    if not ANSWERS_FILE.exists():
        raise FileNotFoundError(f"Missing answer key store: {ANSWERS_FILE}")
    raw = ANSWERS_FILE.read_bytes().strip()
    decoded = zlib.decompress(base64.b64decode(raw)).decode("utf-8")
    answers: dict[int, dict[str, list[str]]] = {}
    current_num: int | None = None
    for line in decoded.splitlines():
        if not line.strip():
            continue
        if line.startswith("@"):
            current_num = int(line[1:].strip())
            answers[current_num] = {}
        elif current_num is not None and "=" in line:
            slot, alts = line.split("=", 1)
            answers[current_num][slot.strip()] = [
                norm_greek(a) for a in alts.split("|") if a.strip()
            ]
    return answers


def all_exercises() -> list[ExerciseMeta]:
    files = sorted(EXERCISES_DIR.glob("[0-9][0-9][0-9]_*.grc"))
    return [parse_exercise(f) for f in files]


def diagnose_mismatch(user_val: str, valid_answers: list[str]) -> str:
    """Give structural Socratic feedback without leaking the answer."""
    if "???" in user_val or not user_val:
        return "unsolved (replace `???`)"

    u_nfc = norm_greek(user_val)
    u_base = strip_diacritics(u_nfc).lower()

    for ans in valid_answers:
        a_base = strip_diacritics(ans).lower()
        if u_base == a_base:
            # Letters match; only diacritics or case differ!
            u_nfd = unicodedata.normalize("NFD", u_nfc)
            a_nfd = unicodedata.normalize("NFD", ans)
            u_breath = [ch for ch in u_nfd if ch in ("\u0313", "\u0314")]
            a_breath = [ch for ch in a_nfd if ch in ("\u0313", "\u0314")]
            u_iota = "\u0345" in u_nfd
            a_iota = "\u0345" in a_nfd
            if u_breath != a_breath:
                return "letters match — check your breathing mark (smooth ᾿ vs. rough ῾)"
            if u_iota != a_iota:
                return "letters match — check iota subscript (ͅ)"
            return "letters match — check your accent (position or acute/circumflex/grave)"

    # Compare word counts for multi-word clauses
    u_words = u_base.split()
    a_words_lens = {len(strip_diacritics(a).split()) for a in valid_answers}
    if len(u_words) not in a_words_lens:
        expected_len = min(a_words_lens)
        return f"word count mismatch (got {len(u_words)}, expected {expected_len})"

    # Check if first word (often article/preposition/negative) is off
    if len(u_words) >= 2:
        first_matches = any(
            u_words[0] == strip_diacritics(a).lower().split()[0]
            for a in valid_answers
            if len(strip_diacritics(a).split()) == len(u_words)
        )
        if not first_matches:
            return "check the first word (article, negative, conjunction, or word order)"

    # Check ending vs stem on single-word forms
    if len(u_words) == 1 and len(u_base) >= 3:
        for ans in valid_answers:
            a_base = strip_diacritics(ans).lower()
            if len(a_base) >= 3 and u_base[:2] == a_base[:2]:
                return "stem start looks right — check your ending, suffix, or contraction"
            if len(a_base) >= 3 and u_base[-2:] == a_base[-2:]:
                return "ending looks right — check your stem, augment, or reduplication"

    return "mismatch — re-check morphology, case/mood, or syntax"


def maybe_beta(user_val: str, valid_answers: list[str]) -> str:
    """If the expected answer contains Greek and the learner typed ASCII Beta Code, convert it."""
    u_nfc = norm_greek(user_val)
    if not u_nfc or "???" in u_nfc or betacode.has_greek(u_nfc):
        return u_nfc
    if any(betacode.has_greek(a) for a in valid_answers):
        return norm_greek(betacode.beta_to_unicode(u_nfc))
    return u_nfc


def evaluate(ex: ExerciseMeta, ans_map: dict[str, list[str]]) -> tuple[bool, list[str]]:
    errors: list[str] = []
    seen: set[str] = set()
    for lineno, slot, val in ex.prompts:
        if slot not in ans_map:
            continue
        seen.add(slot)
        u_nfc = maybe_beta(val, ans_map[slot])
        if u_nfc not in ans_map[slot]:
            diag = diagnose_mismatch(u_nfc, ans_map[slot])
            errors.append(f"  line {lineno:<3} [{slot}] {c('31', diag)}")
    for slot in ans_map:
        if slot not in seen:
            errors.append(f"  missing slot [{slot}] (was it deleted?)")
    return (len(errors) == 0, errors)


def render_bar(done: int, total: int, width: int = 24) -> str:
    if total == 0:
        return "░" * width
    filled = round((done / total) * width)
    return "█" * filled + "░" * (width - filled)


def cmd_status(exercises: list[ExerciseMeta], answers: dict[int, dict[str, list[str]]]) -> int:
    phase_names = {
        "I": "Phase I   (Units 00–03: Foundations & Moods)",
        "II": "Phase II  (Units 04–07: Cond., Passive, 3rd, Mid.)",
        "III": "Phase III (Units 08–10: Participles & Contracts)",
        "IV": "Phase IV  (Units 11–14: Imperatives & -μι Verbs)",
        "V": "Phase V   (Units 15–20: Indirect Disc. & Capstone)",
        "VI": "Phase VI  (PhD Philology: Particles, Dialects, Meter)",
    }
    phase_counts: dict[str, list[int]] = {k: [0, 0] for k in phase_names}
    total_done = 0
    for ex in exercises:
        ok, _ = evaluate(ex, answers.get(ex.num, {}))
        phase_counts.setdefault(ex.phase, [0, 0])[1] += 1
        if ok:
            phase_counts[ex.phase][0] += 1
            total_done += 1

    pct = int((total_done / len(exercises)) * 100) if exercises else 0
    print(c("1", f"Attic Greek Progress  [{render_bar(total_done, len(exercises), 20)}]  {total_done}/{len(exercises)} ({pct}%)"))
    print("-" * 74)
    for key, label in phase_names.items():
        done, tot = phase_counts[key]
        if tot == 0:
            continue
        bar = render_bar(done, tot, 12)
        mark = c("32", "✓") if done == tot else " "
        print(f"{mark} {label:<50} [{bar}] {done:>2}/{tot:<2}")
    print("-" * 74)
    return 0


def cmd_list(exercises: list[ExerciseMeta], answers: dict[int, dict[str, list[str]]]) -> int:
    for ex in exercises:
        ok, _ = evaluate(ex, answers.get(ex.num, {}))
        badge = c("32", "PASS") if ok else c("33", "TODO")
        print(f"  {ex.num:03d}  [{badge}]  U{ex.unit:02d}  {ex.title}  ({ex.path.name})")
    return 0


def run_from(exercises: list[ExerciseMeta], answers: dict[int, dict[str, list[str]]], target: int | None = None) -> int:
    if target is not None:
        matches = [e for e in exercises if e.num == target]
        if not matches:
            print(c("31", f"Exercise {target:03d} not found."), file=sys.stderr)
            return 1
        ex = matches[0]
        ok, errs = evaluate(ex, answers.get(ex.num, {}))
        if ok:
            print(c("32;1", f"✓ {ex.num:03d} {ex.title} — PASSED"))
            return 0
        print(c("1", f"✗ {ex.num:03d} {ex.title}") + f"  (Unit {ex.unit:02d} · {ex.path.relative_to(ROOT)})")
        for err in errs:
            print(err)
        print(f"\n  Need a Socratic nudge? Run: {c('36', f'./greek hint {ex.num}')}")
        return 1

    passed = 0
    for ex in exercises:
        ok, errs = evaluate(ex, answers.get(ex.num, {}))
        if ok:
            passed += 1
            continue
        print(c("32", f"Passed: {passed}/{len(exercises)}") + f"  [{render_bar(passed, len(exercises), 20)}]\n")
        print(c("1", f"→ Next: {ex.num:03d} {ex.title}") + f"  (Unit {ex.unit:02d})")
        print(f"  Edit: {c('36', str(ex.path.relative_to(ROOT)))}\n")
        for err in errs:
            print(err)
        print(f"\n  Socratic nudge: {c('36', f'./greek hint {ex.num}')}  |  Theory: {c('36', f'curriculum/unit-{ex.unit:02d}-*.md')}")
        return 1

    print(c("32;1", f"★ ALL {len(exercises)} EXERCISES PASSED — εὖγε! Ready for unadapted Attic prose."))
    return 0


def cmd_hint(exercises: list[ExerciseMeta], answers: dict[int, dict[str, list[str]]], target: int | None) -> int:
    if target is None:
        for ex in exercises:
            ok, _ = evaluate(ex, answers.get(ex.num, {}))
            if not ok:
                target = ex.num
                break
    if target is None:
        print(c("32", "All exercises already passed!"))
        return 0
    matches = [e for e in exercises if e.num == target]
    if not matches:
        print(c("31", f"Exercise {target:03d} not found."), file=sys.stderr)
        return 1
    ex = matches[0]
    print(c("36;1", f"Socratic nudge for {ex.num:03d} ({ex.title}):"))
    print(f"  {ex.hint}")
    return 0


def cmd_watch(exercises: list[ExerciseMeta], answers: dict[int, dict[str, list[str]]], target: int | None) -> int:
    print(c("36", "Watching exercises/ for changes (Ctrl-C to stop)...\n"))
    last_hash = ""
    try:
        while True:
            h = hashlib.sha256()
            for p in sorted(EXERCISES_DIR.glob("[0-9][0-9][0-9]_*.grc")):
                st = p.stat()
                h.update(f"{p.name}:{st.st_mtime_ns}:{st.st_size}".encode())
            cur = h.hexdigest()
            if cur != last_hash:
                last_hash = cur
                if USE_COLOR:
                    sys.stdout.write("\033[2J\033[H")
                current_exercises = all_exercises()
                run_from(current_exercises, answers, target)
            time.sleep(0.4)
    except KeyboardInterrupt:
        print("\nStopped watching.")
        return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Attic Greek interactive exercise runner.")
    sub = parser.add_subparsers(dest="cmd")

    p_check = sub.add_parser("check", help="Check a specific exercise number.")
    p_check.add_argument("num", type=int)

    p_watch = sub.add_parser("watch", help="Watch exercises/ and re-check on save.")
    p_watch.add_argument("num", type=int, nargs="?", default=None)

    p_hint = sub.add_parser("hint", help="Show a Socratic hint (never the answer).")
    p_hint.add_argument("num", type=int, nargs="?", default=None)

    sub.add_parser("status", help="Show ASCII progress map across phases.")
    sub.add_parser("list", help="List all exercises.")

    p_beta = sub.add_parser("beta", help="Convert TLG Beta Code to Unicode Polytonic Greek.")
    p_beta.add_argument("text", nargs="+", help="Beta Code text (e.g. 'a)/nqrwpos').")

    args = parser.parse_args(argv)
    if args.cmd == "beta":
        print(betacode.beta_to_unicode(" ".join(args.text)))
        return 0

    exercises = all_exercises()
    answers = load_answers()

    if args.cmd == "check":
        return run_from(exercises, answers, args.num)
    if args.cmd == "watch":
        return cmd_watch(exercises, answers, args.num)
    if args.cmd == "hint":
        return cmd_hint(exercises, answers, args.num)
    if args.cmd == "status":
        return cmd_status(exercises, answers)
    if args.cmd == "list":
        return cmd_list(exercises, answers)
    return run_from(exercises, answers, None)


if __name__ == "__main__":
    raise SystemExit(main())
