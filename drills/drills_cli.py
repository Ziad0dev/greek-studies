#!/usr/bin/env python3
"""Zero-dependency CLI helper for interleaved Attic Greek drills and FSRS TSV export.

Run with: python3 -I drills/drills_cli.py --help
"""

from __future__ import annotations

import argparse
import os
import random
import sys
import tempfile
import unicodedata
from dataclasses import dataclass


@dataclass(frozen=True)
class DrillItem:
    unit: int
    category: str
    prompt: str
    answer: str
    note: str = ""


DRILL_BANK: tuple[DrillItem, ...] = (
    DrillItem(0, "accent", "Why is *ἄνθρωπου illegal while ἄνθρωποι is legal?", "Final -ου is long (blocks antepenult accent); final -οι in noun/verb endings is short for accentuation.", "Sotera / 3-syllable window"),
    DrillItem(0, "accent", "Apply Sotera Rule: accented long penult + short ultima (e.g. δωρον).", "δῶρον (must take a circumflex on the penult).", "Unit 00"),
    DrillItem(1, "morphology", "Genitive plural of ἡ τέχνη (with article & accent).", "τῶν τεχνῶν (all 1st-decl. gen. pl. are perispomenon -ῶν).", "Contracted from *-άων"),
    DrillItem(1, "pi-trap", "Contrast: τὸν φίλον ὁ ἀδελφὸς βλέπει vs. ὁ φίλος τὸν ἀδελφὸν βλέπει.", "1) The brother sees the friend (OVS). 2) The friend sees the brother (SOV).", "VanPatten First-Noun Trap"),
    DrillItem(2, "morphology", "1st Aorist Active Infinitive of λύω (with accent).", "λῦσαι (fixed penult accent; long ῡ + short final -αι -> circumflex).", "Unit 02"),
    DrillItem(2, "pi-trap", "Contrast: ἔπεμπε(ν) vs. ἔπεμψε(ν).", "ἔπεμπε(ν) = 3sg Imperfect Active ('was sending'); ἔπεμψε(ν) = 3sg 1st Aorist Active ('sent').", "Stop + σ = ψ"),
    DrillItem(3, "pi-trap", "Contrast: λῦσαι vs. λύσαι.", "λῦσαι = Aor. Act. Infinitive (-αι short); λύσαι = 3sg Aor. Act. Optative (-αι long!).", "Also 2sg Aor. Mid. Impv. in Unit 11"),
    DrillItem(3, "pi-trap", "Contrast: πέμψομεν vs. πέμψωμεν.", "πέμψομεν = 1pl Future Indicative ('we will send'); πέμψωμεν = 1pl Aorist Subjunctive ('let us send').", "Mood vowel ο vs. ω"),
    DrillItem(4, "syntax", "Classify: ἐὰν τοῦτο ποιῇ, σῴζει τὴν χώραν vs. ἐὰν τοῦτο ποιήσῃ, σώσει τὴν χώραν.", "1) Present General (ἐάν + subj. / pres. ind.). 2) Future More Vivid (ἐάν + subj. / fut. ind.).", "Unit 04"),
    DrillItem(4, "syntax", "Classify: εἰ τοῦτο ἐποίει, ἔσῳζεν ἄν vs. εἰ τοῦτο ἐποίησεν, ἔσωσεν ἄν.", "1) Present Contrary-to-Fact (impf. / impf. + ἄν). 2) Past Contrary-to-Fact (aor. / aor. + ἄν).", "Unit 04"),
    DrillItem(5, "morphology", "Perfect Passive Indicative 1sg, 2sg, 3sg of γράφω.", "γέγραμμαι, γέγραψαι, γέγραπται.", "Labial assimilation before μ/σ/τ"),
    DrillItem(5, "syntax", "What negative does an articular infinitive take (e.g. 'because of not doing wrong')?", "μή (διὰ τὸ μὴ ἀδικεῖν).", "Unit 05"),
    DrillItem(6, "morphology", "Dative plural of ὁ φύλαξ (φύλακος), τὸ σῶμα (σώματος), ὁ γέρων (γέροντος).", "φύλαξι(ν), σώμασι(ν), γέρουσι(ν).", "Velar/dental/-ντ- + σι"),
    DrillItem(6, "pi-trap", "Contrast: ἡ vs. ἥ vs. ᾗ.", "ἡ = fem. nom. sg. article (proclitic); ἥ = fem. nom. sg. relative pron.; ᾗ = fem. dat. sg. relative pron.", "Unit 06"),
    DrillItem(7, "pi-trap", "Contrast: ἔλειπον vs. ἔλιπον.", "ἔλειπον = Imperfect Act. ('was leaving', PP1 stem); ἔλιπον = 2nd Aorist Act. ('left', PP3 stem).", "Unit 07"),
    DrillItem(8, "pi-trap", "Contrast: οἱ φεύγοντες vs. φεύγοντες.", "οἱ φεύγοντες = substantive/attributive ('the exiles / those fleeing'); φεύγοντες = circumstantial ('while/because/although fleeing').", "Article test"),
    DrillItem(8, "syntax", "Distinguish καίπερ + ptcp., ὡς + ptcp., and μή + ptcp.", "καίπερ = concessive ('although'); ὡς = alleged cause / intended purpose; μή = conditional/generic ('if not').", "Unit 08"),
    DrillItem(8, "pi-trap", "Contrast: πᾶσα πόλις vs. πᾶσα ἡ πόλις.", "πᾶσα πόλις = every city (anarthrous); πᾶσα ἡ πόλις = the whole city (predicate).", "Unit 08 (§71)"),
    DrillItem(9, "morphology", "Present Active Infinitive of τιμάω (iota subscript or not?).", "τιμᾶν (NO iota subscript; contracted from *τιμά-εν).", "Unit 09"),
    DrillItem(9, "syntax", "How must demonstratives (οὗτος, ὅδε, ἐκεῖνος) be positioned with a noun + article?", "Predicate position: οὗτος ὁ λόγος or ὁ λόγος οὗτος (never *ὁ οὗτος λόγος).", "Unit 09 (§75–77)"),
    DrillItem(10, "morphology", "Genitive singular and Nominative plural of τὸ γένος.", "τοῦ γένους (< *γένεσος), τὰ γένη (< *γένεσα).", "Unit 10 (§82)"),
    DrillItem(10, "pi-trap", "Contrast: μένω vs. μενῶ.", "μένω = Present Act. Ind. ('I remain'); μενῶ = Liquid Future Act. Ind. ('I will remain', < *μενέσω).", "Unit 10"),
    DrillItem(10, "syntax", "Contrast: ὥστε + Infinitive vs. ὥστε + Indicative.", "ὥστε + inf. (neg. μή) = natural/intended result; ὥστε + ind. (neg. οὐ) = actual historical result.", "Unit 10"),
    DrillItem(11, "pi-trap", "Contrast: ὁ αὐτὸς ἀνήρ vs. αὐτὸς ὁ ἀνήρ vs. αὐτὸν εἶδον.", "1) the same man (attributive); 2) the man himself (predicate/intensive); 3) I saw him (oblique 3rd-person pron.).", "Unit 11"),
    DrillItem(11, "syntax", "Form an Aorist 2nd-person prohibition ('do not send!') of πέμπω.", "μὴ πέμψῃς (μή + Aorist Subjunctive; never μή + 2nd-person aorist imperative).", "Unit 11"),
    DrillItem(12, "pi-trap", "Contrast: φοβοῦμαι μὴ ἔλθῃ vs. φοβοῦμαι μὴ οὐκ ἔλθῃ.", "1) I fear THAT he may come. 2) I fear THAT he may NOT come.", "Fear clause reverse polarity"),
    DrillItem(12, "morphology", "Present Active Infinitives of δίδωμι, τίθημι, ἵστημι.", "διδόναι, τιθέναι, ἱστάναι.", "Unit 12"),
    DrillItem(13, "pi-trap", "Contrast: ἔστησα vs. ἔστην vs. ἕστηκα.", "ἔστησα = 1st Aor. trans. ('I set up X'); ἔστην = 2nd Aor. intrans. ('I stood'); ἕστηκα = Perf. intrans. ('I am standing').", "Unit 13"),
    DrillItem(13, "syntax", "Object clause of effort (after ἐπιμελοῦμαι): conjunction, negative, and tense/mood?", "ὅπως (neg. ὅπως μή) + Future Indicative (even after secondary main verb).", "Unit 13"),
    DrillItem(14, "pi-trap", "Contrast: ἱστάς vs. στάς vs. ἑστώς.", "ἱστάς = Pres. Act. Ptcp. ('setting up X'); στάς = 2nd Aor. Act. Ptcp. ('having stood'); ἑστώς = Perf. Act. Ptcp. ('standing').", "Unit 14"),
    DrillItem(15, "accent", "Accent these enclitic pairs: ανθρωπος τις | δωρον τι | λογος τις | λογος εστιν.", "ἄνθρωπός τις | δῶρόν τι | λόγος τις | λόγος ἐστίν.", "Unit 15"),
    DrillItem(15, "pi-trap", "Contrast: τίς ἦλθεν; vs. ἦλθέν τις.", "1) Who came? (interrogative τίς, always acute). 2) Someone came (indefinite enclitic τις).", "Unit 15"),
    DrillItem(16, "syntax", "Which indirect statement construction follows λέγω, φημί/νομίζω, and γιγνώσκω/ὁράω?", "λέγω -> ὅτι/ὡς + finite verb (opt. after secondary); φημί/νομίζω -> acc. + infinitive; γιγνώσκω/ὁράω -> acc. + participle.", "Unit 16"),
    DrillItem(16, "pi-trap", "Translate: οὐ φημὶ τοῦτο ἀληθὲς εἶναι.", "I say that this is NOT true / I deny that this is true (οὐ φημί negates the infinitive).", "Unit 16"),
    DrillItem(16, "morphology", "Genitive singular, Dative plural, and Accusative plural of ἡ ναῦς.", "τῆς νεώς, ταῖς ναυσί(ν), τὰς ναῦς.", "Unit 16 (§128)"),
    DrillItem(17, "syntax", "Distinguish Future Attainable, Present Unattainable, and Past Unattainable wishes.", "Future: (εἴθε) + Optative; Present Unattainable: εἴθε + Imperfect Ind.; Past Unattainable: εἴθε + Aorist Ind. (all neg. μή).", "Unit 17"),
    DrillItem(18, "pi-trap", "Contrast: εἶναι vs. εἷναι, and ὅτι vs. ὅ τι.", "εἶναι = pres. inf. of εἰμί ('to be'); εἷναι = aor. inf. of ἵημι ('to release'); ὅτι = 'that/because'; ὅ τι = 'whatever/what'.", "Unit 18"),
    DrillItem(18, "syntax", "Decode the 4 correlative prefixes: π- (accented), π- (enclitic), rough breathing, ὁπ-.", "Direct interrogative (ποῦ;), Indefinite (που), Relative (οὗ), Indirect interrogative / Indefinite relative (ὅπου).", "Unit 18"),
    DrillItem(19, "syntax", "State the πρίν rule for affirmative vs. negative main clauses.", "Affirmative main clause -> πρίν + Infinitive ('before'); Negative main clause -> πρίν + Finite mood (Ind. past / πρὶν ἄν + Subj. future, 'until').", "Unit 19"),
    DrillItem(19, "pi-trap", "Contrast: εἰδώς vs. ἰδών, and give both meanings of ἴσθι.", "εἰδώς = ptcp. of οἶδα ('knowing'); ἰδών = 2nd aor. ptcp. of ὁράω ('having seen'); ἴσθι = 'be!' (εἰμί) OR 'know!' (οἶδα).", "Unit 19"),
    DrillItem(20, "syntax", "Contrast Personal vs. Impersonal -τέος constructions (e.g. 'we must save the city').", "Personal: ἡ πόλις ἡμῖν σωστέα ἐστίν (passive framing, trans. only). Impersonal: σωστέον ἐστὶν ἡμῖν τὴν πόλιν (keeps verb's object case; works on intransitives).", "Unit 20"),
    DrillItem(20, "pi-trap", "Contrast: πρακτός vs. πρακτέος.", "πρακτός = capable of being done / done (-τός); πρακτέος = must be done (-τέος).", "Unit 20"),
)


def normalize_greek(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip())


def inspect_greek(word: str) -> int:
    nfc = normalize_greek(word)
    nfd = unicodedata.normalize("NFD", nfc)
    diacritics = []
    for ch in nfd:
        name = unicodedata.name(ch, "")
        if "COMBINING" in name:
            diacritics.append(name.replace("COMBINING ", "").lower())
    print(f"Word (NFC): {nfc}")
    print(f"Length (codepoints): {len(nfc)}")
    print(f"Detected diacritics: {', '.join(diacritics) if diacritics else 'none'}")
    return 0


def run_quiz(min_unit: int, max_unit: int, count: int, seed: int | None) -> int:
    pool = [item for item in DRILL_BANK if min_unit <= item.unit <= max_unit]
    if not pool:
        print(f"No drills found in units {min_unit}..{max_unit}.", file=sys.stderr)
        return 1
    rng = random.Random(seed)
    sample = rng.sample(pool, min(count, len(pool)))
    interactive = sys.stdin.isatty()
    print(f"Interleaved Attic Greek Drill (Units {min_unit}–{max_unit}, {len(sample)} items)\n")
    for idx, item in enumerate(sample, 1):
        print(f"[{idx}/{len(sample)}] (Unit {item.unit:02d} · {item.category})")
        print(f"  Q: {item.prompt}")
        if interactive:
            try:
                input("  Press Enter to reveal answer...")
            except EOFError:
                pass
        print(f"  A: {item.answer}")
        if item.note:
            print(f"     ({item.note})")
        print()
    return 0


def export_tsv(min_unit: int, max_unit: int, output: str) -> int:
    pool = [item for item in DRILL_BANK if min_unit <= item.unit <= max_unit]
    if not pool:
        print(f"No drills found in units {min_unit}..{max_unit}.", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(os.path.abspath(output)) or "."
    fd, tmp_path = tempfile.mkstemp(prefix=".hq_export_", suffix=".tsv", dir=out_dir)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            for item in pool:
                front = normalize_greek(item.prompt).replace("\t", " ")
                back = normalize_greek(item.answer).replace("\t", " ")
                if item.note:
                    back = f"{back} [{item.note}]"
                tags = f"hq::unit_{item.unit:02d} hq::{item.category}"
                fh.write(f"{front}\t{back}\t{tags}\n")
        os.replace(tmp_path, output)
    except Exception:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    print(f"Exported {len(pool)} FSRS cards (Units {min_unit}–{max_unit}) -> {output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Interleaved drill generator & FSRS TSV exporter for Hansen & Quinn."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_quiz = sub.add_parser("quiz", help="Run a randomized interleaved drill.")
    p_quiz.add_argument("--min-unit", type=int, default=0)
    p_quiz.add_argument("--max-unit", type=int, default=20)
    p_quiz.add_argument("--count", type=int, default=10)
    p_quiz.add_argument("--seed", type=int, default=None)

    p_exp = sub.add_parser("export-tsv", help="Export drills as Anki/FSRS-ready TSV.")
    p_exp.add_argument("--min-unit", type=int, default=0)
    p_exp.add_argument("--max-unit", type=int, default=20)
    p_exp.add_argument("--output", required=True)

    p_insp = sub.add_parser("inspect", help="Inspect Unicode NFC form & diacritics of a Greek word.")
    p_insp.add_argument("word")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "quiz":
        return run_quiz(args.min_unit, args.max_unit, args.count, args.seed)
    if args.cmd == "export-tsv":
        return export_tsv(args.min_unit, args.max_unit, args.output)
    if args.cmd == "inspect":
        return inspect_greek(args.word)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
