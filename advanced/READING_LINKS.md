# Open-Access Reading Materials & Direct Text Catalog

Every canonical Greek text in Tiers 1–6 is available free and open-access (public domain / CC-BY-SA 4.0). You can either:
1. **Pull the entire offline library locally** right after cloning (recommended as an offline precaution so you never depend on external servers):
   ```fish
   ./fetch-texts --all
   ```
2. **Pull tier-by-tier or automatically track your progress**:
   ```fish
   ./fetch-texts --tier 1       # download Tier 1 into texts/tier-1/
   ./fetch-texts --next         # auto-pull the next tier based on your progress
   ./fetch-texts --list         # inspect all 39 works (LOCAL vs REMOTE)
   ```
3. **Read online with facing-page vocab, morphology, and commentaries** via the direct links below.

---

## Facing-Page Commentaries & Vocab (Best for Tiers 1–5)

- **Geoffrey Steadman (Free PDFs, facing-page vocab & grammar)**: [geoffreysteadman.com](https://geoffreysteadman.com/) — Lysias 1, Plato (*Apology*, *Crito*, *Symposium*, *Ion*), Xenophon (*Anabasis*), Herodotus, Homer (*Iliad* 6/22, *Odyssey* 6–8 & 9–12), Euripides (*Medea*, *Bacchae*), Sophocles (*OT*, *Antigone*).
- **Dickinson College Commentaries**: [dcc.dickinson.edu](https://dcc.dickinson.edu/) — Core 500 Greek Vocabulary (frequency-ranked) + digital commentaries on Lysias 1, Lucian *True History*, Homer, and more.
- **Scaife Viewer (Perseus Digital Library)**: [scaife.perseus.org](https://scaife.perseus.org/) — Clean online reader with side-by-side morphology & LSJ definitions.
- **Logeion Lexicon**: [logeion.uchicago.edu](https://logeion.uchicago.edu/) — LSJ, Middle Liddell, Slater, Autenrieth, and corpus frequency.

---

## Direct Text Links by Tier (58 Auto-Fetchable Works + Special Corpora)

### Tier 1 — Attic Prose Bridge (`./fetch-texts --tier 1`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Lysias, *Speech 1 (On the Murder of Eratosthenes)* | `lysias-1` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0540.tlg001/) |
| Lysias, *Speech 12 (Against Eratosthenes)* | `lysias-12` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0540.tlg012/) |
| Plato, *Ion* | `plato-ion` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg021/) |
| Plato, *Crito* | `plato-crito` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg003/) |
| Plato, *Apology* | `plato-apology` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg002/) |
| Plato, *Euthyphro* | `plato-euthyphro` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg001/) |
| Xenophon, *Anabasis* | `xenophon-anab` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0032.tlg006/) |
| Xenophon, *Memorabilia* | `xenophon-mem` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0032.tlg002/) |
| Xenophon, *Hellenica* | `xenophon-hell` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0032.tlg001/) |

### Tier 2 — High Attic Oratory & Philosophy (`./fetch-texts --tier 2`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Plato, *Meno* | `plato-meno` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg024/) |
| Plato, *Phaedo* | `plato-phaedo` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg004/) |
| Plato, *Symposium* | `plato-symp` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg011/) |
| Plato, *Phaedrus* | `plato-phaedrus` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg012/) |
| Plato, *Gorgias* | `plato-gorgias` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg023/) |
| Plato, *Republic* | `plato-republic` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg030/) |
| Plato, *Timaeus* | `plato-timaeus` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0059.tlg031/) |
| Demosthenes, *First Philippic* | `demosthenes-4` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0014.tlg004/) |
| Demosthenes, *On the Crown* | `demosthenes-18` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0014.tlg018/) |
| Isocrates, *Panegyricus* | `isocrates-pan` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0010.tlg011/) |
| Aristotle, *Nicomachean Ethics* | `aristotle-en` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0086.tlg010/) |
| Aristotle, *Poetics* | `aristotle-poet` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0086.tlg034/) |
| Aristotle, *Metaphysics* | `aristotle-met` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0086.tlg025/) |
| Aristotle, *Politics* | `aristotle-pol` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0086.tlg035/) |
| Aristotle, *Rhetoric* | `aristotle-rhet` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0086.tlg038/) |

### Tier 3 — Historiography (`./fetch-texts --tier 3`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Herodotus, *Histories* | `herodotus` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0016.tlg001/) |
| Thucydides, *History of the Peloponnesian War* | `thucydides` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0003.tlg001/) |
| Polybius, *Histories* | `polybius` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0543.tlg001/) |

### Tier 4 — Attic Drama (`./fetch-texts --tier 4`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Euripides, *Alcestis* | `euripides-alc` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0006.tlg002/) |
| Euripides, *Medea* | `euripides-med` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0006.tlg003/) |
| Euripides, *Hippolytus* | `euripides-hipp` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0006.tlg005/) |
| Euripides, *Bacchae* | `euripides-bacc` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0006.tlg017/) |
| Sophocles, *Antigone* | `sophocles-ant` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0011.tlg002/) |
| Sophocles, *Ajax* | `sophocles-ajax` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0011.tlg003/) |
| Sophocles, *Oedipus Tyrannus* | `sophocles-ot` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0011.tlg004/) |
| Sophocles, *Oedipus at Colonus* | `sophocles-oc` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0011.tlg007/) |
| Aeschylus, *Prometheus Bound* | `aeschylus-pv` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0085.tlg003/) |
| Aeschylus, *Agamemnon* (*Oresteia* I) | `aeschylus-ag` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0085.tlg005/) |
| Aeschylus, *Libation Bearers* (*Oresteia* II) | `aeschylus-cho` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0085.tlg006/) |
| Aeschylus, *Eumenides* (*Oresteia* III) | `aeschylus-eum` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0085.tlg007/) |
| Aristophanes, *Clouds* | `aristoph-clouds` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0019.tlg003/) |
| Aristophanes, *Frogs* | `aristoph-frogs` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0019.tlg009/) |

### Tier 5 — Epic, Lyric & Hellenistic Poetry (`./fetch-texts --tier 5`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Homer, *Iliad* | `homer-iliad` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0012.tlg001/) |
| Homer, *Odyssey* | `homer-odyssey` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0012.tlg002/) |
| Homeric Hymns (*Hymn to Demeter*) | `homeric-hymns` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0013.tlg002/) |
| Hesiod, *Theogony* | `hesiod-theog` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0020.tlg001/) |
| Hesiod, *Works and Days* | `hesiod-wd` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0020.tlg002/) |
| Pindar, *Olympian Odes* | `pindar-ol` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0033.tlg001/) |
| Theocritus, *Idylls* | `theocritus` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0005.tlg001/) |
| Apollonius of Rhodes, *Argonautica* | `apollonius-arg` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0001.tlg001/) |
| Sappho & Alcaeus (Lesbian Lyric) | *(online)* | [Digital Sappho](https://digitalsappho.org/) / [Bibliotheca Augustana](https://www.hs-augsburg.de/~harsch/graeca/Chronologia/S_ante06/Sappho/sap_intr.html) |

### Tier 6 — Koine, Imperial, Stoic, Esoteric & Late Antiquity (`./fetch-texts --tier 6`)
| Work | Slug | Scaife / Online Greek |
| :--- | :--- | :--- |
| Lucian, *True History* | `lucian-vh` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0062.tlg012/) |
| Plutarch, *Life of Alexander* | `plutarch-alex` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0007.tlg047/) |
| Plutarch, *Life of Caesar* | `plutarch-caes` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0007.tlg048/) |
| Epictetus, *Enchiridion* | `epictetus-ench` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0557.tlg002/) |
| Epictetus, *Discourses* | `epictetus-disc` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0557.tlg001/) |
| Marcus Aurelius, *Meditations* | `marcus-med` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0562.tlg001/) |
| Septuagint (LXX), *Genesis* | `lxx-gen` | [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek) |
| New Testament, *Gospel of John* | `nt-john` | [Scaife](https://scaife.perseus.org/library/urn:cts:greekLit:tlg0031.tlg004/) |
| Plotinus, *Enneads* | `plotinus-enn` | [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek) |
| *Corpus Hermeticum* & *PGM* | *(online)* | [Papyri.info](https://papyri.info/) / [PHI Epigraphy](https://epigraphy.packhum.org/) |

---

## Public-Domain Reference Grammars & Composition Books
- **Smyth**, *Greek Grammar* — [Perseus](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0007)
- **Goodwin**, *Syntax of the Moods and Tenses of the Greek Verb* — [Internet Archive](https://archive.org/details/syntaxofmoodsten00gooduoft)
- **North & Hillard**, *Greek Prose Composition* — [Internet Archive](https://archive.org/details/greekprosecompos00nort)
- **Cunliffe**, *A Lexicon of the Homeric Dialect* — [Internet Archive](https://archive.org/details/lexiconofhomeric00cunluoft)
