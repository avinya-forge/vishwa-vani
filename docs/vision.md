# Vishwa-Vani: Vision

*Rewritten 10 Dec 2026 to match the code; the earlier text is in git history.*

## North star
A structured, per-shloka corpus of the core Hindu scriptures: all in one place, and all original. Owner decision, 10 Dec 2026: "We dont want fake commentary - we want original source and original commentaries all mapped for each shloka, so that its all in one-place - technically we are trying to structure the unstructured data."

For each verse we hold:
- the original text, from a named edition;
- every original commentary and translation that exists for it.

Each text record carries its author, work, edition, language, licence and a source reference (page, section or URL), and is mapped to its shloka. Generated or paraphrased text is never shown under a scholar's name. AI may only help to locate, align and OCR sources, and every result must carry provenance that a human can check. A verse with no sourced commentary says so.

## Target user
Readers and students who speak English, Hindi or Marathi and want to read a verse and its meaning on a phone, and trust where the text comes from.

## Problem
Free scripture sites either show one translation without saying where it comes from, or mix sources without labels. Readers cannot tell a scholar's real words from a paraphrase. Marathi readers have few options. Vishwa-Vani exists to fix this, and only if its own text is sourced. On 10 Dec 2026 it is not: most Gita translations and most commentary layers are reused or generated text (see [roadmap](./roadmap.md) and backlog items `CONT-001`, `CONT-006`, `CONT-007`).

## How the corpus is built: the Ingest Agent
Owner, 11 Dec 2026: the product's data is built by an independent AI agent, not by hand. The agent pulls unstructured text from copyright-free and open sources, structures it into the Vishwa-Vani JSON format, verifies it and moves each book up to GOLD. It then extracts derived material (labs, stotras, topics). It keeps working while the backlog has open book items. People audit; they do not do the data work.

**Division of labour.** Tested, deterministic code does all text handling: fetch, clean, split, map, copy. The model only decides: which source to use, how verses are numbered, and how to repair a parser config when a check fails. It writes small config files (`sources/<id>.yaml`), never scripture or commentary text. Every run ends on a branch that passes the validator and the automatic audit; a person merges it.

**Stages.** The agent works one book and one chapter at a time:

| Stage | Name | What it does | Output | Gate |
|---|---|---|---|---|
| S0 | Queue | Picks the next open book item; the book closest to GOLD comes first | work item | backlog item exists |
| S1 | Discover | Lists candidate editions from allow-listed sites | candidates | – |
| S2 | Licence | Checks the edition, the editor's or translator's death year, and the site terms | `data/sources/<id>.json` | licence on the allow-list |
| S3 | Acquire (bronze) | Downloads politely and hashes the files | `data/1-bronze/<book>/<id>/` | sha256 recorded |
| S4 | Structure (silver) | Parses, cleans and maps to verse ids, one chapter at a time | `data/2-silver/<book>/sourced/<id>.jsonl` | validator 0 errors |
| S5 | Verify | Compares the verse text against two independent witnesses; spot-checks records against the source | report | audit script passes |
| S6 | Promote (gold) | Writes sourced layers into gold and recomputes the tier | `data/3-gold/<book>/` + manifest | tier rules (`TIER-001`) |
| S7 | Enrich | From GOLD chapters only: lab candidates, stotra extraction, topics and cross-references; every item cites verse ids and is labelled "AI-derived index" | `data/4-derived/<book>/` | human review before display |

**Model.** The agent is model-agnostic. The default is a local model through Ollama (`qwen2.5-coder:7b`): free, and fast enough on this laptop. AirLLM can plug into the same interface on bigger hardware; on the current 4 GB GPU it takes minutes per token, so it is not the default. The fallback is Claude Haiku.

## Capabilities
Numbers match the scorecard in [`docs/roadmap.md`](./roadmap.md).

### MVP: core corpus, trustworthy
0. **C0 Ingest Agent.** Stages S0–S6 run on their own for one book, from backlog item to a merge-ready branch. The model writes configs only; the audit script and CI gate every run.
Corpus: Bhagavad Gita, Yoga Sutras, Isha Upanishad, Kena Upanishad. Other books are labelled "Excerpt (N of about M verses)" or hidden.
1. **C1 Reader.** Library → book → chapter → verse. Works on mobile, uses `lang` attributes, and returns real 404s.
2. **C2 Sourced translation.** Every translation shows its edition, translator and licence. Text without a source is hidden.
3. **C3 Attributed commentary or none.** Commentary appears only when it is the verified original text of the named author, with its edition and source reference. Templated or generated text is hidden. Any AI text is labelled "AI summary" and never carries a scholar's name.
4. **C4 Search.** Keyword search across verses. Matching ignores diacritics and works for IAST and Devanagari.
5. **C5 Hindi and Marathi.** Sourced Hindi and Marathi verse translations for the Gita. If none are available, the UI says so.
6. **C6 Content gate.** A CI check blocks duplicate translations, placeholders, templated layers and missing provenance.

### v1.0
7. **C7 Core corpus complete.** The 11 principal Upanishads and the Brahma Sutras are complete and sourced. Each book shows its completeness %.
8. **C8 Chapter summaries.** "Essence" summaries are made from verified text and labelled as summaries.
9. **C9 Curated labs.** About 15 labs, proposed by the agent's S7 stage from GOLD chapters. Each lab cites its verses and is checked by a person before it is shown.
10. **C10 Daily verse.** A daily verse on the home page. Optional email signup, stored outside `public/` and outside git.
11. **C11 Local bookmarks and progress.** Kept in the browser. No account.

### Vision (later)
- **V1** Semantic search with verse citations: full-text search first, embeddings later.
- **V2** Audio narration: Web Speech now, recorded audio later.
- **V3** More books, one at a time, each brought to GOLD by the Ingest Agent before it is listed (Ramayana, Bhagavata, Marathi saints).
- **V4** Community corrections with review.
- **V5** Knowledge views (people, places, concepts), built only from cited verses.

## Principles
1. Source before scale. A smaller corpus that is correct comes before a larger one.
2. Show the source next to the text.
3. Hide what is not verified. Do not label it complete.
4. Ship through the gate. A book is listed only when the content gate passes.
5. Privacy by default. Accounts are not needed to read. Keep personal data to a minimum.

## Non-goals
- A target of about 291,000 verses, or "all 18 canonical scriptures", as a plan.
- User accounts, social login or 2FA.
- In-browser LLM chat.
- Self-hosted infrastructure (Oracle Cloud, pgvector) before there is load that needs it.
- "Scientific facts" extracted from scripture and presented as empirical results.
- Text from copyrighted translations (for example BBT, modern Gita Press editions) without a licence.
- Commercial use. **Licence rule (owner, 10 Dec 2026):** Vishwa-Vani is non-commercial, with no ads, payments or paid tiers. Allowed sources, in order of preference: public domain (pre-1929, or the author dead more than 70 years); CC BY-SA (Wikisource); CC BY-NC-SA (GRETIL), after the printed edition behind the file is checked for editorial copyright (`LIC-002`). Every source is credited on the verse page.

## How we measure progress
Each capability is scored 0, 0.25, 0.5, 0.75 or 1, based on evidence in the code. The tracked number is the mean over C1–C11. See the status block and scorecard in [`docs/roadmap.md`](./roadmap.md). Technical decisions are in the ADRs (`docs/ADR-*.md`) and [`docs/architecture.md`](./architecture.md).
