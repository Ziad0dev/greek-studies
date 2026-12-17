# FSRS & Anki Card Architecture for Ancient Greek

Most language learners sabotage spaced repetition with **isolated word-to-gloss cards** (`λόγος` → `word`). Those cards train fast recognition of a dictionary headword in a white box, while leaving the learner unable to parse `λόγων` or produce `τοῖς λόγοις` in a real sentence.

This guide defines an evidence-based **Anki + FSRS** setup tailored to Hansen & Quinn.

---

## 1. Anki FSRS Configuration

In Anki Desktop (24.x / 25.x+):
1. Open **Deck Options** → enable **FSRS**.
2. **Desired Retention**: Set to **`0.90`** (90%).
   - Higher (0.95+) explodes review volume for minimal gain.
   - Lower (0.85) is fine for pure passive vocab, but for *core morphology* (endings, principal parts, syntax triggers), 0.90 keeps procedural speed high.
3. **Learning Steps**: Keep short and simple (e.g., `15m`). Do **not** add multi-day learning steps (`1d 3d`) — let FSRS schedule all day-level intervals.
4. **Optimize FSRS Parameters**: Click **Optimize** once you have ~400–1,000 reviews, and re-optimize monthly.
5. **Bury Related Siblings**: Enable **Bury new siblings** and **Bury review siblings** so recognition and production cards for the same lexeme don't spoil each other on the same day.
6. **Card Grading Discipline**:
   - **Again**: Could not recall, or got the case/voice/mood/accent wrong on a production card.
   - **Hard**: Recalled accurately, but with noticeable hesitation (>5 seconds).
   - **Good**: Accurate, reasonably brisk recall (your default button).
   - **Easy**: Instantaneous, effortless recall.

---

## 2. The 5 High-Yield Card Types

### Type 1: Contextual Vocabulary (Cloze / Sentence Recognition)
Never memorize a naked noun without its **article and genitive singular** (which encode gender and declension stem).

- **Front**:
  > `ὁ πολίτης τὸν {{c1::νόμον}} φυλάττει.`
  > *(gloss hint if needed: "law, custom")*
- **Back**:
  > `ὁ νόμος, τοῦ νόμου` (masc., 2nd decl.) — law, custom
  > Full sentence: "The citizen guards the law."

### Type 2: Morphological Production (Anti-Recognition-Gap)
Forces active generation of the exact inflected form with accent.

- **Front**:
  > Produce **Aorist Active Optative, 3rd sg.** of `παιδεύω` (with accent).
- **Back**:
  > `παιδεύσειε(ν)` or `παιδεύσαι`
  > *(Note: final `-αι` is **long** in the optative! Accent cannot recede past the penult.)*

### Type 3: Principal Parts 6-Slot Chain (Chunked Production)
Do not test all 6 principal parts on one giant card if you keep failing part 4. Use **cloze-by-part** on a single note so FSRS tracks the difficulty of *each* irregular stem independently:

- **Note text**:
  > `λαμβάνω` ("take"): `{{c1::λήψομαι}}`, `{{c2::ἔλαβον}}`, `{{c3::εἴληφα}}`, `{{c4::εἴλημμαι}}`, `{{c5::ἐλήφθην}}`

### Type 4: VanPatten Minimal-Pair Discrimination
Targets the exact morphological contrasts that brains tend to skip.

- **Front**:
  > Contrast the meaning and grammar:
  > A) `εἰ τοῦτο ποιεῖ, ἀδικεῖ.`
  > B) `εἰ τοῦτο ἐποίει, ἠδίκει ἄν.`
- **Back**:
  > A) Present Simple Condition (pres. ind. / pres. ind.): "If he is doing this, he is doing wrong."
  > B) Present Contrary-to-Fact (impf. ind. / impf. ind. + `ἄν`): "If he were doing this (but he isn't), he would be doing wrong."

### Type 5: Syntactic Trigger → Construction
Maps Attic signal words directly to the mood/case they govern.

- **Front**:
  > Fear clause after a **secondary** main verb: what conjunctions mean "fear that..." vs. "fear that... not...", and what mood(s) follow?
- **Back**:
  > - "fear that": `μή` + **optative** (or vivid **subjunctive**)
  > - "fear that ... not": `μὴ οὐ` + **optative** (or vivid **subjunctive**)
  > - (Indicative if the fear is about a present/past fact.)

---

## 3. Card Hygiene Rules (Anti-Bloat)

- **Atomic**: One cognitive decision per card. If you consistently fail a card because it asks 4 things at once, split it.
- **Leech threshold**: Set Anki's leech threshold to **4 lapses** (Tag Only, don't auto-suspend silently). Whenever a card becomes a leech, bring it to a Socratic tutoring session to fix the underlying conceptual confusion, then rewrite the card.
- **Exporting starter drills**: You can generate tab-separated Anki import files directly from this repo's drill bank:
  ```sh
  python3 -I drills/drills_cli.py export-tsv --max-unit 4 --output hq_u1_4.tsv
  ```
  Import into Anki with field separator = Tab and "Allow HTML in fields" disabled.
