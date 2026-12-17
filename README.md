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

## Repository Map

| Path | Purpose |
| :--- | :--- |
| [greek](greek) / [greek.py](greek.py) | Ziglings-style interactive runner (`./greek`, `./greek watch`, `./greek status`, `./greek hint`, `./greek beta`) — accepts Unicode Polytonic Greek **or** TLG Beta Code |
| `exercises/001_*.grc` .. `050_*.grc` | 50 concise, non-hand-holdy exercises: 40 for H&Q 2nd ed. (`§1–§153`) + 10 Phase VI PhD Philology drills |
| [fetch-texts](fetch-texts) / [advanced/fetch_texts.py](advanced/fetch_texts.py) | Offline canon fetcher (`./fetch-texts --all`, `--tier N`, `--next`) pulling **58** open-license TEI XML Greek texts into gitignored `texts/` as clean Neovim Markdown |
| [lexicon](lexicon) / [advanced/lexicon.py](advanced/lexicon.py) | **100% Offline LSJ Lexicon** (`./lexicon --setup`, `./lexicon ἄνθρωπος`, `./lexicon --search`) powered by SQLite FTS5 |
| [advanced/](advanced/README.md) | **Graduate / PhD Expansion**: Particles, Prose Composition, Dialectology (Mycenaean → Koine), Quantitative Metrics, Textual Criticism, 6-Tier Original Texts Canon, [READING_LINKS.md](advanced/READING_LINKS.md) & Qualifying Exams |
| [docs/POLYTONIC_TYPING.md](docs/POLYTONIC_TYPING.md) | Typing Polytonic Ancient Greek (Beta Code cheat sheet, Neovim keymap, Hyprland/Sway XKB `gr(polytonic)`) |
| [AGENTS.md](AGENTS.md) | Automatic repo-level Socratic Tutor protocol for AI coding/study agents |
| [.agents/skills/greek-socratic-tutor/SKILL.md](.agents/skills/greek-socratic-tutor/SKILL.md) | Domain-specialized Ancient Greek Socratic Tutor skill (0–5 skill map, strict mastery rules, PI traps) |
| [docs/SCIENCE_OF_ACQUISITION.md](docs/SCIENCE_OF_ACQUISITION.md) | Research synthesis: FSRS, Skill Acquisition Theory, Input Processing, Phonological Loop, Interleaving, Lexical Coverage |
| [docs/STUDY_PROTOCOL.md](docs/STUDY_PROTOCOL.md) | Daily/weekly routines (intensive, standard, maintenance) and the 4-phase unit study loop |
| [docs/FSRS_CARD_TEMPLATES.md](docs/FSRS_CARD_TEMPLATES.md) | Evidence-based Anki/FSRS card designs (production, cloze-in-context, principal parts, syntax) |
| [docs/DIAGNOSTIC_PLACEMENT.md](docs/DIAGNOSTIC_PLACEMENT.md) | Multi-track diagnostic assessment to place learners with prior Greek background |
| [docs/PROGRESS_TEMPLATE.md](docs/PROGRESS_TEMPLATE.md) | Personal progress log and Socratic session state template |
| [curriculum/SYLLABUS.md](curriculum/SYLLABUS.md) | Master 20-Unit + Intro map, prerequisite graph, interleaving schedule, and 5 checkpoints |
| `curriculum/unit-00-*.md` .. `unit-20-*.md` | Comprehensive Socratic companion modules for every unit of Hansen & Quinn |
| [drills/INTERLEAVING_MATRICES.md](drills/INTERLEAVING_MATRICES.md) | Cross-unit interleaved drill matrices and 5 cumulative checkpoint exams |
| [drills/drills_cli.py](drills/drills_cli.py) | Zero-dependency Python CLI for interleaved quiz generation, polytonic accent checking, and Anki TSV export |

---

## Core Design Principles

- **No passive recognition illusions**: Every unit targets *active production* (generating forms, accents, and clauses) alongside *morphological parsing*.
- **Interleaving by default**: New grammar is never practiced in isolation for long; every unit specifies exact earlier units to mix back in.
- **Form-first Processing Instruction**: Minimal-pair drills force you to read case endings, augments, mood vowels, and accents instead of guessing from lexical roots.
- **Auditory-visual integration**: Every unit includes a Restored Classical Attic reading-aloud focus to train the phonological loop and free up working memory for syntax.

## License

Released under the [MIT License](LICENSE).
