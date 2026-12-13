# Data checklist: how a book climbs the stages

Owner rule (13 Dec 2026): a book is at a stage only when **every** check of that stage and the stages below it passes. One open check keeps the book where it is. The stages are computed by `scripts/pipeline/compute_tiers.py` and written to `data/manifest.json`, `docs/PROJECT_STATUS.md` and `docs/backlog-books.md`. CI fails if those files are stale.

Each check below has an ID. The ID is the rule name in the script. Before starting work on a book, read its row in `docs/backlog-books.md`: it shows the stage now and the first open check.

## Stages

| Stage | Means | Reached when |
|---|---|---|
| NOT STARTED | No verse is served. | Nothing in `data/3-gold/<book>/`. |
| DRAFT | Verse text is served, but not yet traceable to a source. | Any BRONZE check fails. |
| BRONZE | Every served verse has verified source text. | All BRONZE checks pass. |
| SILVER | BRONZE, plus a sourced translation for every served verse. | All SILVER checks pass as well. |
| GOLD | SILVER, plus the full verse set of a named edition, a sourced commentary for every verse, and a human sign-off. | All GOLD checks pass as well. |

## Stage 1: BRONZE (verse text in hand)

- [ ] **`verse_text_sourced`**: a source record with `kind: verse_text` covers every served verse, and its Devanagari equals the gold `original` after normalisation (NFC, spaces, danda, digits).
- [ ] **`no_unsourced_layer`**: no commentary or translation layer lacks a source, and no legacy `commentaries` text remains.
- [ ] **`validator_clean`**: `scripts/pipeline/validate_sourced.py` reports 0 errors for the book (source metadata, licence values, record kinds, verse ids).

## Stage 2: SILVER (translated)

- [ ] **`translation_sourced`**: a source record with `kind: translation` covers every served verse (a `covers` range counts).

## Stage 3: GOLD (complete, with commentary, signed off)

- [ ] **`edition_complete`**: the book names one edition with a verse count in `data/quality/expected-verses.json`, and the served count is at least that count. `expected: null` means no edition is named yet, so the book cannot be GOLD.
- [ ] **`commentary_sourced`**: a source record with `kind: commentary` covers every verse. One commentary source for one verse is not enough.
- [ ] **`manual_signoff`**: a named person ticked every line below in `data/quality/signoff.json`, with a date. Each line is a check no script can make (from `docs/agents/audit-checklist.md`):
  - [ ] **`licence_evidence_opened`**: the evidence names the printed edition, its year and the editor's death year, with a URL. The URL was opened.
  - [ ] **`no_excluded_text`**: no text from sources the licence policy excludes (sanskritdocuments.org, Gita Supersite, BBT, modern Gita Press). See `LIC-001`.
  - [ ] **`sample_records_read_against_scan`**: five records were read against the scan or page: wording, verse boundary and attribution match.
  - [ ] **`no_paraphrase_or_wrong_author`**: no record reads like a summary or a modern paraphrase, and none carries the wrong author.
  - [ ] **`numbering_map_explained`**: offsets, shanti, ranges and `covers` are explained in the report.
  - [ ] **`gaps_listed_with_reasons`**: every missing verse is listed with a reason; nothing is dropped silently.

## Work order for a new book

1. Read the book's row in `docs/backlog-books.md`. Note the stage and the first open check.
2. Fix that one check, on a branch, with a source record and the licence evidence in `data/sources/`.
3. Run `python3 -I scripts/pipeline/compute_tiers.py`, then `--check`. Read the new stage and the next open check.
4. Repeat until GOLD. Then the sign-off is done by a person, not by the agent.

An agent may gather sources and draft records. It may not tick a `manual_signoff` line.

## What this checklist does not cover yet

- Verse-level content review (wording against the scan for every verse). Only the five-record sample is required.
- Hindi and Marathi translations. They are optional for GOLD until `LANG-001` makes them part of the rule.

## Refused sources (LIC-002) and what blocks each book

A source that is in `data/sources/not-allowed/` must not appear in `data/sources/`, `data/2-silver/` or `data/3-gold/`. A test enforces this (`__tests__/chunk3c-data-hygiene.test.ts`). On 13 Dec 2026 five refused copies were still active on main (Gita Shankara, Ramanuja and Sridhara Sanskrit commentary; Isha verse text and Isha Shankara bhashya). They were removed, with their silver files and reports.

| Book | Stage blocker | What unblocks it |
|---|---|---|
| Isha (`isha-upanishad`) | Verse text: the only verse-text source was a GRETIL e-text, refused under LIC-002, and in IAST, not Devanagari. | A Devanagari verse-text source with a licence allowed under LIC-001/LIC-002 (for example Sanskrit Wikisource, as Kena uses). Backlog `DATA-ISHA-03`. |
| Gita (`bhagavad-gita`) | Verse text: 114 verses differ from the Wikisource text. Commentary: Shankara English covers 643 of 700 verses. | `DATA-GITA-05` (correct the text from a named edition); a second commentary for the verses not covered. |
| Yoga Sutras (`yoga-sutras`) | Verse text (IAST sutras); commentary for every sutra. | A sourced verse-text record; Vivekananda covers 174 of 194 comments. |
