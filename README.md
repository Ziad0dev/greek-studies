# Attic Greek Socratic Companion (Hansen & Quinn)

A comprehensive, science-backed, Socratic helper course built to accompany **Hardy Hansen & Gerald M. Quinn, *Greek: An Intensive Course* (2nd Revised Edition, Fordham University Press)**.

Instead of passive re-reading and rote paradigm tables, this repository combines:
1. **Maieutic (Socratic) Tutoring** — an agent-ready skill (`.agents/skills/greek-socratic-tutor/SKILL.md` + `AGENTS.md`) that diagnoses your starting level (0–5 per subskill), teaches by questioning rather than lecturing, enforces strict mastery gates, and interleaves unannounced spaced reviews.
2. **Modern Second Language Acquisition (SLA) & Cognitive Science** — FSRS spaced repetition, DeKeyser's Skill Acquisition Theory (declarative → procedural → autonomous), VanPatten's Processing Instruction (minimal-pair inflection traps), Baddeley's Phonological Loop (Restored Classical Attic reading aloud), Roediger & Karpicke's retrieval practice, and Rohrer's interleaving.
3. **Full 21-Module Coverage** — Unit 0 (Introduction) through Unit 20, aligned with Hansen & Quinn's exact progression, with original drills, diagnostic questions, minimal-pair traps, composition prompts, and FSRS card blueprints.

> **Copyright Notice**: This is an independent, original study companion. It contains **no** copyrighted text, exercises, or readings copied from Hansen & Quinn. You will need a copy of *Greek: An Intensive Course* (available via libraries, Fordham University Press, or [Internet Archive](https://archive.org/details/greekintensiveco0000hans)) to work through the textbook's readings and exercises alongside this course.

---

## Quick Start

### Option A: Ziglings-Style Interactive Loop (Neovim + Live Runner)
Edit plain-text `.grc` exercises in `exercises/` (`001_accent_window.grc` .. `050_phd_final_oral_gauntlet.grc`) with zero boilerplate and no hand-holding. Open your editor on the left and the live watcher on the right:

```fish
./greek watch            # auto-checks every time you :w in Neovim
./greek                  # run once, stop at first unsolved exercise
./greek status           # ASCII mastery map across Phases I–V
./greek check 13         # jump straight to exercise 13
./greek hint             # opt-in Socratic question (never spoils the answer)
```

The runner gives surgical structural diagnostics without leaking answers (e.g., *"letters match — check your accent"*, *"letters match — check iota subscript"*, *"stem start looks right — check your ending"*).

### Option B: With an AI Socratic Tutor (Antigravity / Compatible Agents)
1. Clone this repository and open your agent inside it (`AGENTS.md` and `.agents/skills/greek-socratic-tutor/SKILL.md` are discovered automatically).
2. Say:
   - `"Help me master Ancient Greek starting with a diagnostic"` (full placement across all tracks), or
   - `"Tutor me on Unit 3"` (focused Socratic session on a specific Hansen & Quinn unit), or
   - `"Drill me on Checkpoint 2"` (interleaved cross-unit exam).
3. At the end of any session, say `"save state"` and store the compact snapshot in your personal `PROGRESS.md` (copy from [docs/PROGRESS_TEMPLATE.md](docs/PROGRESS_TEMPLATE.md)). Next session, paste it back with `"resume from:"`.

### Option C: Solo Textbook + FSRS Study
1. Read [docs/SCIENCE_OF_ACQUISITION.md](docs/SCIENCE_OF_ACQUISITION.md) and choose a cadence in [docs/STUDY_PROTOCOL.md](docs/STUDY_PROTOCOL.md).
2. Configure Anki with FSRS using [docs/FSRS_CARD_TEMPLATES.md](docs/FSRS_CARD_TEMPLATES.md).
3. Export starter FSRS flashcards or run randomized quizzes:
   ```fish
   python3 -I drills/drills_cli.py quiz --max-unit 4 --count 10
   python3 -I drills/drills_cli.py export-tsv --max-unit 20 --output hq_fsrs.tsv
   ```

---

## Core Design Principles

- **No passive recognition illusions**: Every unit targets *active production* (generating forms, accents, and clauses) alongside *morphological parsing*.
- **Interleaving by default**: New grammar is never practiced in isolation for long; every unit specifies exact earlier units to mix back in.
- **Form-first Processing Instruction**: Minimal-pair drills force you to read case endings, augments, mood vowels, and accents instead of guessing from lexical roots.
- **Auditory-visual integration**: Every unit includes a Restored Classical Attic reading-aloud focus to train the phonological loop and free up working memory for syntax.

## License

Released under the [MIT License](LICENSE).
