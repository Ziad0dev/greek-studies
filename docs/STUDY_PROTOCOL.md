# Study Protocol & Daily Workflow

Hansen & Quinn was designed for the CUNY Greek Institute's 10-week intensive summer program (~1 unit every 1–2 days with 6–8 hours/day of study). Self-learners burn out when they imitate that pace without scaffolding — or stall out when they drift through chapters without mastery checks.

This protocol translates modern cognitive science into a repeatable **4-Phase Unit Loop** and three sustainable schedules.

---

## The 4-Phase Unit Loop

Do not move to Unit $N+1$ until Phase 4 is complete.

### Phase 1: Diagnostic & First Pass (~20% of unit time)
1. **Pre-test first** (Pretesting Effect): Open `curriculum/unit-XX-*.md` (or ask the Socratic tutor for a diagnostic on Unit $N$). Attempting to predict patterns *before* reading the chapter primes attention for the exact distinctions that matter.
2. **Read Hansen & Quinn's grammar sections** for Unit $N$ once, reading every Greek example **aloud** in Restored Classical Attic. Do not copy out giant paradigm tables passively.
3. **Build the mental model**: Read the *Core Conceptual Architecture* in `curriculum/unit-XX-*.md` to compress the chapter into 3–5 generative rules.

### Phase 2: Socratic Interrogation & Processing Instruction (~35% of unit time)
1. Run a **Socratic Tutor session** on Unit $N$ (or work through the unit's Socratic Inquiry Bank and VanPatten Minimal-Pair Traps on paper, covering answers).
2. Target **Level 4/5** on every subskill in the unit's skill tree.
3. Log every error you make — errors are the exact blueprint for your FSRS cards.

### Phase 3: Active Production & Textbook Exercises (~30% of unit time)
1. Do the **Hansen & Quinn Drills** aloud first (cover the answers; speak the inflected form before checking).
2. Do **50–100% of H&Q's Greek → English sentences** and **at least 50% of English → Greek composition sentences**. Never skip composition: English → Greek closes the recognition–production gap faster than anything else.
3. Complete the **Active Production Challenges** in `curriculum/unit-XX-*.md`.
4. Add FSRS flashcards for:
   - Unit vocabulary (in short contextual phrases, not bare glosses)
   - Principal parts (6-slot chains for irregular verbs)
   - Any morphological/syntactic traps you missed in Phase 2–3

### Phase 4: Interleaved Consolidation & Fluency (~15% of unit time)
1. Run an **interleaved review drill** mixing Unit $N$ with its listed earlier units (`python3 -I drills/drills_cli.py quiz --max-unit N --count 15`).
2. **Fluency Re-Reading (Nation's Strand 4)**: Take 5–10 Greek sentences you already translated from Unit $N$ and Unit $N-2$, and read them **aloud cleanly at natural speed** without translating into English in your head, understanding the Greek directly. Repeat 2–3 times until decoding feels effortless.
3. At Checkpoint boundaries (after Units **4, 10, 14, 17, 20**), pause new units for 2–3 days and pass the cumulative checkpoint in [drills/INTERLEAVING_MATRICES.md](../drills/INTERLEAVING_MATRICES.md).

---

## Choosing a Sustainable Cadence

### Track A: Intensive (90 min/day — ~10–14 weeks for all 20 units)
- **20 min**: FSRS Anki reviews (strictly first, every morning)
- **35 min**: Current unit (Phase 1–3)
- **20 min**: Socratic tutoring / active production / composition
- **15 min**: Interleaved review + reading aloud previous units' passages

### Track B: Standard (45 min/day — ~5–7 months for all 20 units)
- **15 min**: FSRS Anki reviews
- **20 min**: Current unit (alternating Grammar/Socratic days with Exercise/Composition days)
- **10 min**: Interleaved drill or aloud fluency re-reading

### Track C: Maintenance / Heavy-Work Week (20 min/day)
- **15 min**: FSRS Anki reviews (zero new cards; protect retention)
- **5 min**: Read 5 previously mastered Greek sentences aloud + 2 Socratic review questions

---

## Anti-Burnout & High-Yield Rules

1. **Cap new FSRS cards** at **10–15/day** (standard) or **20–25/day** (intensive). If daily reviews exceed 30 minutes, pause new units for 2 days until the queue stabilizes.
2. **Never look up a form before guessing**: Even a 3-second failed retrieval attempt before checking the paradigm doubles subsequent retention (*pretesting / retrieval practice*).
3. **Read aloud every single day**: Silent eye-scanning leaves the phonological loop untrained and makes contract verbs, accent shifts, and enclitics feel like arbitrary ink marks.
4. **Prioritize high-frequency syntax over rare exceptions**: Master the core 80% of Attic prose (article, participles, indirect statement, conditions, `αὐτός`, `-μι` verbs, relative clauses) to Level 5 before agonizing over rare dual forms.
5. **Save your Socratic state**: At the end of each AI tutoring session, run `save state` and paste the block into your local `PROGRESS.md`.
