# The Science of Acquiring Ancient Greek

Traditional classical language instruction relies heavily on **grammar-translation** (reading a dense grammar explanation, memorizing isolated paradigm tables, and laboriously decoding sentences left-to-right with a dictionary). Modern cognitive psychology and Second Language Acquisition (SLA) research explain *why* that approach creates slow, fragile readers — and how to redesign Hansen & Quinn's rigorous grammar syllabus into a high-efficiency acquisition engine.

---

## 1. Skill Acquisition Theory (DeKeyser / Anderson ACT-R)

Robert DeKeyser's **Skill Acquisition Theory** models adult language learning as the progression of a complex cognitive skill across three stages:

1. **Declarative Stage (Explicit Knowledge)**: Knowing *that* a first aorist active indicative takes an augment and `-σα-`, or that `ὥστε` + indicative expresses actual result. Hansen & Quinn excels here.
2. **Procedural Stage (Rule Execution)**: Turning explicit facts into fast, low-error parsing and production routines through structured practice.
3. **Autonomous Stage (Automatization)**: Recognizing `-ουσι(ν)`, `ἐλύθησαν`, or a genitive absolute *instantly* without conscious rule lookup, freeing working memory for discourse-level meaning.

**Design consequence in this course**: Reading a Hansen & Quinn unit only builds Stage 1 (Declarative). Every module in this repo forces Stage 2 and Stage 3 via **Socratic retrieval**, **timed/interleaved parsing**, and **active production** before you move on.

---

## 2. Input Processing & Processing Instruction (VanPatten)

Bill VanPatten's **Input Processing (IP)** model demonstrates a universal bottleneck in adult learners of inflected languages:

- **Primacy of Meaning Principle**: Under working-memory load, brains scan for *content words* (lexical stems) first and ignore *grammatical morphology* (case endings, augments, mood vowels, accents).
- **First-Noun Principle**: English speakers default to treating the first noun in a clause as the subject/agent — a catastrophic habit in Attic Greek, where OVS and hyperbaton are routine (`τὸν στρατηγὸν ὁ πολίτης ἔπεμψεν`).

**Design consequence in this course**: Every unit includes **Processing Instruction (PI) Minimal-Pair Traps** — pairs of clauses where the lexical stems are identical and *only* an ending, accent, breathing, or mood marker changes the meaning. You cannot guess from vocabulary; you are forced to route attention through the morphology.

---

## 3. Baddeley's Phonological Loop & Restored Classical Attic

In Baddeley's working-memory model, reading relies on the **phonological loop** (a ~2-second auditory buffer + articulatory rehearsal / subvocalization).

- If Greek script is not mapped cleanly to automatic phonology (vowel length, diphthongs, aspirated stops `φ/θ/χ`, rough breathing, and pitch/stress accent), decoding each word consumes the entire phonological loop.
- Once the buffer overflows, you lose the beginning of a periodic Attic sentence before reaching the main verb.
- Reading aloud in **Restored Classical Attic** (distinguishing long vs. short vowels, `ε`/`η`, `ο`/`ω`, `π`/`φ`, `τ`/`θ`, `κ`/`χ`, and marking the accent consistently) builds a crisp auditory-visual trace, makes contraction rules and accentuation *audible* rather than arbitrary, and dramatically increases retention of morphological endings.

**Design consequence in this course**: Every unit includes a dedicated **Phonological Loop Drill** targeting the acoustic/prosodic contrasts introduced in that unit (e.g., vowel contraction, enclitic stress, aorist vs. present stem rhythm).

---

## 4. Algorithmic Spaced Repetition: FSRS vs. Legacy SM-2

Spaced repetition prevents the forgetting curve from wiping out Hansen & Quinn's fast-paced vocabulary and principal parts. Modern spaced repetition has moved from SuperMemo's 1987 **SM-2** heuristic to the **Free Spaced Repetition Scheduler (FSRS)** (built into modern Anki):

- FSRS models each memory trace with three state variables (**DSR model**):
  - **Difficulty ($D$)**: Intrinsic complexity of the item (e.g., `εἰμί` or `ἵστημι` principal parts vs. regular `παιδεύω`).
  - **Stability ($S$)**: Days until recall probability drops from 100% to 90%.
  - **Retrievability ($R$)**: Instantaneous probability of recall at time $t$.
- Compared to SM-2, FSRS achieves the same target retention (typically **88–92%**) with **20–30% fewer reviews**, and its optimizer fits parameters to *your* actual review history.

**Design consequence in this course**: See [FSRS_CARD_TEMPLATES.md](FSRS_CARD_TEMPLATES.md) for exact note designs that avoid "context collapse" (recognizing an isolated flashcard without being able to parse it in a sentence).

---

## 5. Retrieval Practice & Closing the Recognition–Production Gap

Roediger & Karpicke's **testing effect** shows that actively retrieving a memory trace strengthens it far more than re-reading or highlighting — even when retrieval initially feels effortful (*desirable difficulty*, Bjork).

Furthermore, recognition (`Greek → English`) does **not** automatically transfer to production (`English → Greek` or `stem → inflected form`). Learners who only translate Greek into English can pass recognition quizzes yet freeze when parsing an unfamiliar form in unadapted prose.

**Design consequence in this course**:
- The Socratic tutor **never lectures first** when you can derive or predict a form.
- Every unit requires **active production** (generating inflected forms with accents, transforming voice/mood/tense, and composing short Attic clauses).

---

## 6. Interleaving vs. Blocking (Rohrer)

Textbooks are necessarily **blocked**: Unit 5 drills only passive voice; Unit 6 drills only third declension. Blocked practice produces rapid short-term fluency that evaporates on real texts — because in real prose, no chapter header warns you whether the next word is a second aorist middle participle, a third-declension dative plural, or an indirect statement.

**Interleaving** (mixing disparate grammatical categories inside the same drill session) forces *discriminative contrast*: the brain must both **identify which rule applies** and **execute it**.

**Design consequence in this course**:
- Every unit specifies **Interleaved Review Hooks** from earlier units.
- The Socratic tutor injects unannounced reviews from earlier units every 4–6 turns.
- [drills/INTERLEAVING_MATRICES.md](../drills/INTERLEAVING_MATRICES.md) and `drills/drills_cli.py` generate mixed cross-unit drills and 5 cumulative checkpoint exams.

---

## 7. Lexical Coverage (95–98%) & Nation's Four Strands Adapted for Attic Greek

Paul Nation's **Four Strands** framework balances language study across:
1. **Meaning-focused input** (reading at 95–98% known-word coverage so grammar and unknown words can be inferred in context — *Incidental Vocabulary Acquisition*).
2. **Meaning-focused output** (guided Attic composition and paraphrasing).
3. **Language-focused learning** (Hansen & Quinn's grammar, Socratic interrogation, FSRS flashcards).
4. **Fluency development** (re-reading already-understood Greek passages aloud at speed until there is zero decoding friction).

**Why Hansen & Quinn needs a companion**: H&Q delivers world-class *Language-Focused Learning* (Strand 3) and decent *Output* (Strand 2), but almost zero *Fluency Development* (Strand 4) and very dense *Input* (Strand 1). This companion explicitly restores Strands 1, 2, and 4 alongside H&Q's Strand 3.

---

## Summary Mapping: Science → Course Mechanism

| Research Finding | Failure Mode in Traditional Study | Mechanism in This Course |
| :--- | :--- | :--- |
| Skill Acquisition Theory (DeKeyser) | Stalling in declarative rule-lookup | 0–5 mastery gates requiring unprompted speed & transfer |
| Input Processing (VanPatten) | Guessing from stems, ignoring endings | Minimal-pair form-meaning traps in every unit |
| Phonological Loop (Baddeley) | Slow visual decoding overflows working memory | Restored Attic reading-aloud drills per unit |
| FSRS (DSR Memory Model) | Review burnout or forgotten principal parts | Context-rich FSRS cards at 90% target retention |
| Testing Effect (Roediger/Karpicke) | Passive re-reading creates illusion of mastery | Socratic one-question-at-a-time retrieval loop |
| Interleaving (Rohrer) | Passing chapter quizzes, failing real prose | Mandatory cross-unit review hooks + 5 checkpoints |
| Four Strands (Nation) | Zero reading fluency despite finishing the book | Re-reading aloud + graded/unadapted prose bridge |
