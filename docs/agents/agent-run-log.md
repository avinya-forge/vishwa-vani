# Data-agent run log (10–11 Dec 2026)

What the first 17 agent runs did. This log is the evidence for [`data-agent-runbook.md`](./data-agent-runbook.md). Model: Claude Sonnet 5.5, one agent per item. The lead (Claude Opus) merged each branch into PR #194.

| # | Item | Book | Result | Records | What went wrong or was learned |
|---|---|---|---|---|---|
| 1 | PIPE-001 | (tooling) | Done | – | The `.gitignore` ignored bronze and silver data, so data could vanish silently. The app reads gold JSON at request time and needs no DB rebuild. It showed only 2 authors per verse. |
| 2 | DATA-GITA-01 | Gita | Partly done | Telang: 51 records cover 699 verses | The sacred-texts copy of Telang has no verse numbers, so the agent split it by speaker headings, giving speech-level text only. The sanskritdocuments.org terms forbid reposting. Gold verse text is wrong in ch. 1 vv. 20–46. |
| 3 | DATA-GITA-02 | Gita | Blocked (licence) | 3 commentaries parsed (552, 607, 643 records) | The GRETIL files name no printed edition, so the licence check refused them. The Gita Supersite and sanskritdocuments block AI crawlers. The ch. 13 numbering differs by edition (34 vs 35 verses). |
| 4 | DATA-GITA-03 | Gita | Done | Shankara EN 573 records cover 643 | OCR of a 1901 scan: 20% of records carry noise. Verse-number lines lost in OCR cause gaps. Checked against page images. |
| 5 | DATA-YS-01 | Yoga Sutras | Done (2 of 4) | Woods 195; GRETIL text 195 and Vyasa 194 | The OCR could not separate Vyasa, Vachaspati and footnotes, so the agent stopped after 3 tries (circuit breaker). |
| 6 | DATA-ISHA-01 | Isha | Done (2 of 4) | Müller 18, Sastri 19 | GRETIL is in IAST, not Devanagari. A page break inside a verse needed re-joining. The spot-check missed `¬` line-break hyphens (a false alarm). |
| 7 | DATA-KENA-01 | Kena | Partly done | Müller 9, Sastri 8 | Gold was broken: half-line duplicates, 20 verses missing, and a mixed id prefix (`kena_`). |
| 8 | DATA-GITA-05 (1) | Gita | Done (source only) | Wikisource 699 | Wikisource has its own typos, so it cannot be the only witness. The Wikimedia API returned 429 and needed back-off. The Sanskrit Wikisource robots.txt disallows `/w/`. |
| 9 | DATA-GITA-06 | Gita | Done | Besant 698, all 700 covered | Joint authorship (Besant and Das, 1905) is not public domain in the UK, so the agent used Besant's sole translation. Two verse numbers were misprinted in the transcription. |
| 10 | DATA-KENA-02 | Kena | Done | 35 verses; Müller 35, Sastri 27 | The auto-mode classifier refused the agent's edit to the validator's licence list. The lead had already made the same change on its own decision. |
| 11 | LIC-002 | Gita, Isha, Yoga Sutras | Done | 2 allowed, 5 refused | Most GRETIL files name no printed edition. A modern check-edition (1958) was treated as a risk. |
| 12 | UI-PROV-01 | (app) | Done | – | CI runs only on PRs to main, so agent branches are untested until merged into the PR. |
| 13 | DATA-GITA-05 (2) | Gita | Stopped, then killed | – | GRETIL has no Gita file that names its edition. BORI is a critical edition. Then the 5-hour rate limit was hit. |
| 14 | TIER-001 | (all) | Killed (rate limit) | – | Nothing pushed. Partial work is in a local worktree, unreviewed. |
| 15–17 | DATA-KATHA/MUNDAKA/PRASHNA/MANDUKYA-01 | 4 Upanishads | Killed (rate limit) | – | Nothing pushed. Partial work is in local worktrees, unreviewed. |

## Patterns
1. Every book has its own numbering problems: shanti verses, Gita ch. 13 numbered 34 vs 35, Kena khandas, range ids like `1_16-18`, and covers groups. The mapping must be explicit and reviewed.
2. Licence is the main blocker. The digital edition's terms matter as much as the age of the work.
3. OCR quality limits commentary splitting. Stop after 3 approaches, record the gaps, and do not hand-fix text.
4. Gold itself has errors. Check gold against two independent witnesses, and never against one alone.
5. Agents wrote one-off parsers: 24 scripts under `scripts/sources/`. Most of the code repeats the same fetch, parse, map and report steps. That code should be one tested engine, with a small per-source config (`AGENT-002`).
6. Running 8 agents in parallel hit the 5-hour limit and left 6 unfinished worktrees. Run one agent at a time (`AGENT-003`).

## Local-model runs (ENG-LOOP, 11 Dec 2026)
| Run | Model | Task | Result | Notes |
|---|---|---|---|---|
| 18 | qwen2.5-coder:7b (Ollama, 22 GB RAM, about 6 tok/s) | Kena Müller from a stub (benchmark: answer known) | FAIL, 3/3 tries | Put a regex in the literal `slice`; wrong `counts` shape and id template; the Python error gave it nothing to act on → added a schema check with plain messages, the harness now finds the id mapping itself, and the prompt has one worked example |
| 19 | same | same benchmark, after those fixes | **OK on try 1 (about 2 min)** | 35/35 texts identical to the hand-made parser's output. The model wrote parsing rules only |
| 20 | qwen2.5-coder:7b | **New data:** Yoga Sutras, Vivekananda 1896 aphorism translation (4 Wikisource pages) | Parsing OK on try 1. The id mapping failed: Vivekananda numbers padas 3 and 4 as 56 and 33 (gold 55 and 34) | The model cannot fix edition numbering, and should not. Added `engine/align.py`, a global alignment against the Woods translation |
| 21 | qwen2.5-coder:7b + aligner | same | OK on try 1; 194 records | The aligner was right on pada 3 (3.22 is an extra aphorism) but one place off on pada 4. A person corrected it: Vivekananda omits gold 4.16. Rows near a gap are now flagged REVIEW in the TOML, and a person must check them |
| 22 | (derived, no model) | Vivekananda's comment from the same pages | 174 records | Config derived mechanically from the reviewed translation config (`verse.keep = "continuations"`, Devanagari lines skipped). The audit's 5-gram check gave a false fail on a 4-word record; fixed |

**Process slip:** the lead started run 20 before adding its backlog item. `DATA-YS-02` was added afterwards. Rule for the loop: S0 must refuse a work order with no backlog ID.
