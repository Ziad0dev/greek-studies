# Graduate & PhD Expansion: Classical Greek Philology & Original Texts

This folder takes you from the end of **Hansen & Quinn (Unit 20)** to **independent, PhD-level mastery of Ancient Greek** across every major dialect, genre, meter, and era — from Mycenaean Linear B and Homeric Epic through High Attic Prose, Tragedy, Hellenistic/Imperial literature, the Corpus Hermeticum, and the Greek Magical Papyri.

Every module follows the same **Socratic + modern SLA** discipline as the main course:
- **95–98% lexical coverage** via Dickinson Core Vocabulary + narrow reading inside a single author before branching out.
- **No dictionary-thrashing**: Start with running commentaries, graduate to bare OCT/Teubner texts with an apparatus criticus.
- **Active production**: Prose composition, metrical scansion, dialectal back-translation, and textual criticism.
- **Phonological loop mastery**: Reading prose aloud in Restored Classical Attic and poetry aloud in strict **quantitative meter**.

---

## Directory Map

| Path | Scope |
| :--- | :--- |
| [SYLLABUS_PHD.md](SYLLABUS_PHD.md) | Master 6-Tier Reading Canon, pacing tracks (1-year intensive vs. 3-year graduate), and exam gates |
| [READING_LINKS.md](READING_LINKS.md) | Direct Scaife/Steadman/Dickinson links + offline fetcher guide for all 58 canonical Greek texts |
| [fetch_texts.py](fetch_texts.py) | Offline TEI-XML → Neovim Markdown fetcher (`../fetch-texts --all`, `--tier N`, `--next`, `--list`) |
| [lexicon.py](lexicon.py) | 100% Offline LSJ Greek-English Lexicon (`../lexicon --setup`, `../lexicon <word>`, `--search`) |
| [core/01_PARTICLES_AND_PRAGMATICS.md](core/01_PARTICLES_AND_PRAGMATICS.md) | Attic particles (Denniston / CGCG), discourse structure, Topic/Focus, hyperbaton |
| [core/02_PROSE_COMPOSITION.md](core/02_PROSE_COMPOSITION.md) | Periodic Attic prose composition, subordination, antithesis, rhythm |
| [core/03_DIALECTOLOGY_AND_HISTORICAL.md](core/03_DIALECTOLOGY_AND_HISTORICAL.md) | Historical phonology & all Greek dialects (Mycenaean/Linear B, Ionic, Attic, Doric, Aeolic, Epic, Koine) |
| [core/04_METRICS_AND_PROSODY.md](core/04_METRICS_AND_PROSODY.md) | Quantitative scansion: Hexameter, Elegiac, Iambic Trimeter, Lyric/Choral meters, Porson's & Hermann's Bridges |
| [core/05_TEXTUAL_CRITICISM_EPIGRAPHY_PAPYROLOGY.md](core/05_TEXTUAL_CRITICISM_EPIGRAPHY_PAPYROLOGY.md) | Apparatus criticus, stemmatics, *lectio difficilior*, Attic epigraphy (Leiden conventions), papyrology |
| [core/06_REFERENCE_ARSENAL.md](core/06_REFERENCE_ARSENAL.md) | Complete philologist's bibliography, corpora (TLG, PHI, Papyri.info), lexica, and digital tools |
| [canon/tier-1-attic-prose-bridge.md](canon/tier-1-attic-prose-bridge.md) | Tier 1: Lysias, Early Plato (*Ion*, *Crito*, *Apology*), Xenophon (*Anabasis*) |
| [canon/tier-2-high-attic-oratory-philosophy.md](canon/tier-2-high-attic-oratory-philosophy.md) | Tier 2: Middle/Late Plato, Demosthenes, Isocrates, Aristotle (*EN*, *Poetics*, *Categories*) |
| [canon/tier-3-historiography.md](canon/tier-3-historiography.md) | Tier 3: Herodotus (Ionic), Thucydides (narrative & speeches), Polybius |
| [canon/tier-4-attic-drama.md](canon/tier-4-attic-drama.md) | Tier 4: Euripides, Sophocles, Aeschylus, Aristophanes |
| [canon/tier-5-epic-and-lyric.md](canon/tier-5-epic-and-lyric.md) | Tier 5: Homer (*Iliad*, *Odyssey*), Hesiod, Sappho/Alcaeus (Aeolic), Pindar (Doric choral), Theocritus |
| [canon/tier-6-koine-imperial-esoteric.md](canon/tier-6-koine-imperial-esoteric.md) | Tier 6: Lucian, Plutarch, Greek Novels, Septuagint/NT, Corpus Hermeticum, Greek Magical Papyri (PGM), Plotinus |
| [exams/PHD_QUALIFYING_EXAMS.md](exams/PHD_QUALIFYING_EXAMS.md) | PhD-style Qualifying Exams (Sight Translation, Scansion, Dialect ID, Prose Composition, Apparatus Criticus) |

---

## Using This With the Socratic Tutor & `./greek`

- Run `./greek check 41` (through `050`) to practice **Phase VI: Graduate Philology** exercises directly in your editor.
- Ask the Socratic Tutor:
  - `"Tutor me on Attic particles and discourse pragmatics using advanced/core/01_PARTICLES_AND_PRAGMATICS.md"`
  - `"Drill me on quantitative scansion (hexameter & trimeter)"`
  - `"Run a Tier 1 sight-reading Socratic session on Lysias 1"`
  - `"Administer the PhD Qualifying Exam (Sight + Apparatus + Composition)"`
