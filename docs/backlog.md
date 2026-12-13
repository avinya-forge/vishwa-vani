# 📖 Vishwa-Vani: Backlog

One register of every open item, ranked. Milestones M1 (MVP), M2 (v1.0) and M3 (Vision) were added on 10 Dec 2026; see [Milestones](#milestones-10-dec-2026) and the scorecard in [`docs/roadmap.md`](./roadmap.md). **Roadmap:** [`docs/roadmap.md`](./roadmap.md) (releases R0–R4). **Archive:** [`docs/backlog-archive.md`](./backlog-archive.md) (189 templated scripture epics and the superseded 12-month plan, moved unchanged on 9 Dec 2026).

**How to use it**
- Work top to bottom: everything in R0 before R1, and so on. No P2/P3 feature work while any P0 is open.
- **Agent first (owner, 11 Dec 2026):** the Ingest Agent (`ENG-*`, see `docs/vision.md`) does the data work. Build and test its stages before ingesting more by hand. From then on, `DATA-*` items are the agent's queue: the agent works them one book and one chapter at a time, and people audit and merge.
- **Data first (owner, 10 Dec 2026):** "prioritize the backlog to get maximum data first and then we can worry more about the application code." The sourced-data items (`PIPE-001`, `DATA-*`) run before application work in M1, except P0 security and release items. Among books, work the one closest to complete first. No work starts without a backlog item.
- `Pri`: P0 = users or data at risk now; P1 = broken feature or needed for the release; P2 = planned; P3 = nice to have. `(was Px)` shows the priority before the 9 Dec 2026 re-baseline, so it can be reverted.
- `Status` "Done? (verify)" means every sub-task box is ticked but nobody has checked the result in production.
- A new item gets a row here first, with a "Done when" in its detail section. IDs are permanent (code comments cite them, e.g. `BUG-066`).
- Regenerate the table after editing details: `python3 -I vv_register.py .` (script in `nyaya-pramanas/plans` → `avinya-forge/vishwa-vani/scripts/`).

## Register (10 Dec 2026)

| ID | Item | Pri | Status | Target | Evidence |
|---|---|---|---|---|---|
| `CONT-006` | Templated commentary attributed to real scholars: hide (owner decided 10 Dec 2026) | P0 | In PR (#194) | M1 (R0 Stabilise) | `data/3-gold/**`; 4,883 of 6,305 layers |
| `REL-001` | Merge and deploy the fix branches; production = `main` | P0 | Not started | M1 (R0 Stabilise) | 4 unmerged fix branches; live `/essence/bhagavad-gita` 404 |
| `CONT-007` | Gita word-meanings are filler | P0 | Done in PR (#194): meaning fields cleared in promoted books; no sourced word-meanings yet | M1 (R0 Stabilise) | 656 of 700 `meaning` fields |
| `PIPE-001` | Sourced-data pipeline: bronze source files, source records, per-shloka silver records, validator, promotion to gold that drops unsourced layers | P0 | In PR (#194) | M1 (R1 Trust) | no sourced records today; folds the tooling half of `ING-001` |
| `DATA-ISHA-01` | Isha: verify verse text; add Shankara bhashya (Sanskrit), Müller 1879 English, Sitarama Sastri 1898 English bhashya | P0 | Partly done in PR (#194): Müller 18/19, Sastri 19/19; Sanskrit held by `LIC-001` | M1 (R1 Trust) | 19/19 verses; 0 sourced layers |
| `DATA-GITA-01` | Gita: verify verse text; add Telang 1882 English translation for all 700 verses (data half of `CONT-001`) | P0 | Done in PR (#194): Telang 699/700, speech-level; verse text moved to `DATA-GITA-05` | M1 (R1 Trust) | 700/700 verses; 93% of translations mismatched |
| `DATA-GITA-02` | Gita: Sanskrit commentaries per verse: Shankara, Ramanuja, Sridhara (public-domain works) | P0 | Blocked by `LIC-002`: the GRETIL files name no printed edition; moved to `DATA-GITA-07` | M1 (R1 Trust) | 0 sourced commentary |
| `DATA-GITA-03` | Gita: Shankara bhashya in English (A. Mahadeva Sastri, 1897) | P1 | Done in PR (#194): 573 records cover 643/700 (1901 2nd ed.; about 20% of records carry OCR noise); promoted | M1 (R1 Trust) | 0 sourced English commentary |
| `DATA-YS-01` | Yoga Sutras: verify sutra text; add Vyasa bhashya (Sanskrit) and Woods 1914 English (sutras and bhashya) | P0 | Done in PR (#194): sutra text (IAST) 195/195, Vyasa bhashya (Sanskrit, IAST) 194/195, Woods sutras 195/195; promoted | M1 (R1 Trust) | 195/195 sutras; 0 sourced layers |
| `DATA-YS-02` | Yoga Sutras: Vivekananda, Raja-Yoga (1896): aphorism translation and comment, first data run of the Ingest Agent (local model) | P1 | Done in PR (#194): translation 194, comment 174; promoted | M1 (R1 Trust) | `sources/ys-vivekananda-1896-*.toml`; item added after the run (process slip, logged) |
| `DATA-KENA-01` | Kena: complete the verse text (34 of 35); add Shankara bhashya (Sanskrit), Müller 1879 English, Sitarama Sastri 1898 English bhashya | P0 | Done in PR (#194) through `DATA-KENA-02`; Sanskrit bhashya held by `LIC-001` | M1 (R1 Trust) | 34/35 verses; 0 sourced layers |
| `DATA-GITA-05` | Gita: correct the served Sanskrit verse text from a named, reusable edition (586 of 700 match exactly; ch. 1 vv. 20–46 shifted) | P0 | In PR (#194): apply fixes where two independent texts agree (Wikisource + GRETIL) | M1 (R1 Trust) | report `data/sources/reports/gita-verse-text-sa.md` on branch data/gita-telang-and-text |
| `DATA-GITA-07` | Gita Sanskrit commentaries (Shankara, Ramanuja, Sridhara) and Isha Shankara bhashya from pre-1929 printed editions on archive.org (Anandashrama, Nirnayasagar): OCR, then proofread against the GRETIL text as a comparison-only witness | P1 | Not started | M1 (R1 Trust) | five GRETIL sources refused by `LIC-002` |
| `DATA-GITA-06` | Gita: a public-domain English translation with per-verse numbering (Telang 1882 is speech-level only) | P1 | Done in PR (#194): Besant 1922 ed. (1895 translation), 698 records, all 700 ids covered | M1 (R1 Trust) | Telang: 51 records cover 699 verses |
| `UI-PROV-01` | Show every sourced layer and its provenance (source, edition, page) on the verse page; lift the 2-authors-per-verse cap; add `source`, `review`, `covers` to `types/nvf.ts` | P0 | Fixed in PR #199, awaiting manual deploy and live check | M1 (R1 Trust) | `lib/data-service.ts` keeps the first 2 authors |
| `DATA-KENA-02` | Kena: rebuild the verse set as 35 sequential ids in khanda order (gold has Kh1 whole, then duplicated half-lines; Kh3.2–4.9 missing), then re-run the Müller and Sastri parsers | P0 | Done in PR (#194): 35 verses from Wikisource; Müller 35/35, Sastri 27 records cover 35; promoted. Old-id redirects (`data/quality/kena-id-remap.json`) not wired yet | M1 (R1 Trust) | `data/sources/reports/kena-verse-text-sa.md` (moved to `not-allowed/`) |
| `LIC-001` | Licence policy for digital editions: GRETIL (CC BY-NC-SA), sanskritdocuments.org and the Gita Supersite (no reuse without permission) hold most Sanskrit commentary e-texts | P0 | Decided (owner, 10 Dec 2026): non-commercial; CC BY-NC-SA accepted after a per-file copyright check (`LIC-002`) | M1 (R1 Trust) | Sanskrit sources held back on branches `data/gita-sanskrit-commentaries`, `data/yoga-sutras-sources`, `data/isha-sources` |
| `LIC-002` | Verify every GRETIL file: name the printed edition it was keyed from, its year and editor, and confirm no editorial copyright applies; only then ingest | P0 | Done in PR (#194): 2 allowed (Yoga Sutras text and Vyasa bhashya, Anandashrama 1904); 5 not allowed (no printed edition named) — `data/sources/reports/lic-002-gretil-verification.md` | M1 (R1 Trust) | GRETIL headers; branches `data/gita-sanskrit-commentaries`, `data/yoga-sutras-sources`, `data/isha-sources` |
| `TIER-001` | Tier rules (GOLD/SILVER/BRONZE) computed from the data by a script; manifest set from it; CI fails if they differ; the web UI, PROJECT_STATUS, README and pipeline doc show the real tier and coverage | P0 | Started; agent killed by rate limit, nothing pushed; redo after `AGENT-003` | M1 (R1 Trust) | all 33 books are `GOLD` in `data/manifest.json`; only 4 are sourced |
| `AGENT-001` | Data-agent runbook, run log and audit checklist from the first 17 agent runs | P0 | Done in PR (#194) | M1 (R1 Trust) | `docs/agents/` |
| `AGENT-003` | Experiment: 1 agent, 1 book (Mundaka), every step logged; the runbook updated from the log | P0 | In progress: runs 18–22 logged in `docs/agents/agent-run-log.md` | M1 (R1 Trust) | `docs/agents/local-agent-design.md` |
| `AGENT-002` | Config-driven ingest engine (`sources/<id>.yaml` + `run_source.py`), `audit_branch.py`, data CI on `data/*` branches; tests use real bronze files as fixtures | P0 | Not started | M1 (R1 Trust) | 24 one-off parsers in `scripts/sources/` |
| `AGENT-004` | Local agent loop on Ollama `qwen2.5-coder:7b` (AirLLM too slow on a 4 GB GPU); it fills YAML only, never text; compare against a Claude run | P1 | Not started | M1 (R1 Trust) | `docs/agents/local-agent-design.md` |
| `ENG-S0` | Agent queue: `data/queue.yaml` generated from the backlog's `DATA-*` items and the tiers; next item = book closest to GOLD, then chapter order | P0 | Not started | M1 (R1 Trust) | `docs/vision.md` (Ingest Agent) |
| `ENG-S1S2` | Discover and Licence: allow-listed site search; licence evidence builder (edition, death year, site terms) | P0 | Not started | M1 (R1 Trust) | `LIC-002` rules |
| `ENG-S3` | Acquire: fetchers (HTTP, MediaWiki API, archive.org djvu/abbyy), polite rate limits, sha256, the 5 MB rule | P0 | In PR (#194): acquire (HTTP, MediaWiki parse, allow-list, 5 MB rule) | M1 (R1 Trust) | code repeated in 24 parsers |
| `ENG-S4` | Structure: config-driven parser engine (`sources/<id>.yaml`): verse-marker regex, speaker headings, wikitext, OCR blocks; normaliser; numbering mapper (shanti, offsets, ranges, `covers`); per-chapter runs | P0 | In PR (#194): engine + 2 configs (Kena, Isha Müller) reproduce silver byte for byte; 8 tests | M1 (R1 Trust) | `scripts/sources/*.py` |
| `ENG-S5` | Verify: two-witness verse-text check; `audit_branch.py` (automatic checklist lines); data CI on `data/*` branches | P0 | In PR (#194): `audit_branch.py`; data CI still to add | M1 (R1 Trust) | `docs/agents/audit-checklist.md` |
| `ENG-S6` | Promote: wrap `promote_sourced.py` and `compute_tiers.py` (`TIER-001`) per book | P0 | Not started | M1 (R1 Trust) | `scripts/pipeline/` |
| `ENG-LOOP` | Agent loop and model interface: Ollama (default), Claude, AirLLM adapters; tool sandbox (allowed paths only); 3-try circuit breaker; branch, push and run log | P0 | In PR (#194): `scripts/agent/run.py` on Ollama qwen2.5-coder:7b; benchmark and first data run passed | M1 (R1 Trust) | `docs/agents/local-agent-design.md` |
| `ENG-S7` | Enrich: from GOLD chapters, lab candidates, stotra extraction, topics and cross-references in `data/4-derived/`; each item cites verse ids, is labelled "AI-derived index" and needs human review before display | P2 | Not started | M2 | `LAB-008`, `stotras` |
| `DATA-ISHA-02` | Isha: a public-domain translation of the shanti invocation (verse 0), which Müller leaves out | P2 | Not started | M1 (R1 Trust) | `isha-upanishad_1_0` has no translation |
| `DATA-KATHA-01` | Katha: full verse set (Wikisource), Müller SBE 15 (1884), Shankara in English (Sitarama Sastri vol. 2, 1898), Shankara Sanskrit if GRETIL passes `LIC-002` | P1 | Not started (first agent killed by rate limit; one agent at a time from now on, `AGENT-003`) | M2 | 12 of 119 verses |
| `DATA-MUNDAKA-01` | Mundaka: full verse set, Müller SBE 15, Shankara in English (Sitarama Sastri vol. 1, 1898) | P1 | Not started (first agent killed by rate limit; one agent at a time from now on, `AGENT-003`) | M2 | 7 of 64 verses |
| `DATA-PRASHNA-01` | Prashna: full verse set, Müller SBE 15, Shankara in English (Sitarama Sastri vol. 2, 1898) | P1 | Not started (first agent killed by rate limit; one agent at a time from now on, `AGENT-003`) | M2 | 7 of 67 verses |
| `DATA-MANDUKYA-01` | Mandukya: 12 verses, Hume 1921 translation, Gaudapada karika with Shankara in English (Manilal Dvivedi 1894) where it aligns | P1 | Not started (first agent killed by rate limit; one agent at a time from now on, `AGENT-003`) | M2 | 2 of 12 verses |
| `DATA-AITAREYA-01` | Aitareya: full verse set, Müller SBE 1, Shankara in English (public-domain edition) | P2 | Not started | M2 | 6 of about 33 |
| `DATA-TAITTIRIYA-01` | Taittiriya: full text, Müller SBE 15, Shankara in English (A. Mahadeva Sastri 1903) | P2 | Not started | M2 | 7 of about 53 sections |
| `DATA-SHVET-01` | Shvetashvatara: full verse set, Müller SBE 15 | P2 | Not started | M2 | 2 of 113 |
| `DATA-GITA-04` | Gita: Dnyaneshwari (Marathi, 13th c.) mapped to each shloka; replaces the BBT text of `CONT-005` | P1 | Not started | M1 (R1 Trust) | next wave |
| `DATA-HI-01` | Hindi: find public-domain Hindi translations and commentaries for the four MVP books; record them in the registry | P1 | Not started | M1 (R1 Trust) | no Hindi source known yet |
| `DATA-UPA-02` | Next books by completeness: full verse text plus Müller and Shankara for Katha, Mundaka, Prashna, Mandukya (data half of `CORE-001`) | P1 | Not started | M2 | Katha 12/119, Mundaka 7/64, Prashna 7/67, Mandukya 2/12 |
| `CONT-008` | Provenance schema (edition, translator, licence, source reference) for every verse, translation and commentary | P1 | Not started | M1 (R1 Trust) | no source field in `lib/schema.ts` or shards |
| `SRC-001` | Source registry: public-domain editions per book, with licence status | P1 | Not started | M1 (R1 Trust) | Gita English (Telang 1882), Shankara bhashya editions; none recorded today |
| `ING-001` | Pipeline: structure unstructured sources (OCR, scanned PDFs, HTML) into per-shloka records, with alignment checks and human review | P1 | Not started | M1 (R1 Trust) | `scripts/ingest_*.py` write generated text; no review step |
| `SCOPE-001` | Label excerpt books in the library and header counts | P0 | In PR (#194) through `TIER-001` | M1 (R1 Trust) | `app/library/page.tsx`, `components/ui/shloka-counter.tsx` |
| `DOC-002` | Make README, release notes and PROJECT_STATUS match the code | P1 | In PR (#194) through `TIER-001` (PROJECT_STATUS generated) | M1 (R1 Trust) | `docs/release-notes.md` "Reality check" |
| `DOC-003` | Owner confirms the rewritten vision (10 Dec 2026) | P1 | Not started | M1 (R1 Trust) | `docs/vision.md` |
| `TEST-001` | Hermetic tests that can fail (replaces TEST-COV-001…006) | P2 | Not started | M1 (R1 Trust) | BUG-002, BUG-088; `expect(true)` assertions |
| `SEARCH-001` | Full-text search with diacritic folding; remove the mock worker | P2 | Partly fixed in PR #199: mock worker removed; diacritic folding still open, awaiting deploy | M2 | `lib/semantic-search.worker.ts`, `app/api/lake/route.ts` |
| `PERF-001` | Stop serving the 89 MB database from `public/` | P1 | Fixed in PR #199, awaiting manual deploy and live check (database no longer in public/; the client worker that fetched it was removed) | M2 | `public/vedic-lake.db` |
| `STATUS-001` | One status file for the UI, README and PROJECT_STATUS: `data/project-status.json` written only at milestones by `scripts/pipeline/project_status.py --milestone`; UI reads `lib/status.ts`; PROJECT_STATUS.md is a rendering of it | P1 | Fixed in PR #199, awaiting deploy (milestone 'STATUS-001: one status file, read by the UI') | R0 Stabilise | docs/PROJECT_STATUS.md; the roadmap and home had invented counts |
| `LANG-001` | Sourced Hindi and Marathi verse translations | P1 | Not started | M2 | `translation` is English only in all shards |
| `LAB-008` | Review every lab for accuracy and sources; keep about 15 | P2 | Not started | M2 | `lib/vedic-labs-registry.ts` |
| `CORE-001` | Complete principal Upanishads and Brahma Sutras through the gate | P2 | Not started | M2 | Katha 12 of ~119; Brahma Sutras 20 of ~555 |
| `UX-308` | Suggest-edit modal only saves to localStorage | P2 | Fixed in PR #199, awaiting manual deploy and live check (modal was never rendered; removed) | M2 | `components/shloka/suggest-edit-modal.tsx:27` |
| `UX-309` | Bookmarks list page for local bookmarks | P3 | Partly fixed in PR #199: the saved-verse list page is still open; labels now say saved on this device, awaiting deploy | M2 | `components/shloka/reading-progress.tsx` |
| `AI-001` | Gemini synthesis: label, cite and throttle, or remove | P2 | Fixed in PR #199, awaiting manual deploy and live check (labelled; no fallback) | M2 | `app/api/synthesize/route.ts` |
| `CLEAN-001` | Remove or flag-gate code that only tests import | P3 | Partly fixed in PR #199: four dead modules removed; the rest of the list still open, awaiting deploy | M3 | `lib/auth/*`, `lib/audio/voice-host.ts`, `lib/ramayana-synopsis.ts`, `lib/semantic-search.worker.ts` |
| `KG-001` | Knowledge tokens carry the verse and edition they come from | P3 | Not started | M3 | `data/knowledge_tokens.json`, `lib/vedic-science.ts` |
| `BOOK-NEXT` | Next book through the gate (owner picks) | P3 | Not started | M3 | R4 rule "one book in flight" |
| `SEC-017` | Lock operator endpoints | P0 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R0 Stabilise | see NOW details below |
| `SEC-017a` | Subscriber data lives in a public file | P0 | Fixed in PR #199, awaiting manual deploy and live check (database moved to data/private/, not served) | R0 Stabilise | see NOW details below |
| `BUG-089` | Newsletter signups probably do not persist in production | P0 | Fixed in PR #199, awaiting manual deploy and live check (needs TURSO_DATABASE_URL on Vercel to persist) | R0 Stabilise | see NOW details below |
| `SEC-018` | Upgrade Next.js 16.3.8 → ≥ 16.4.5 | P0 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R0 Stabilise | see NOW details below |
| `OPS-001` | Bare domain serves the wrong TLS certificate | P0 | Partly fixed in PR #199: redirect to www still to set in Vercel (owner), awaiting deploy | R0 Stabilise | see NOW details below |
| `QA-LIVE-001` | Live HTTP audit gate: `scripts/qa/live_audit.py` checks every sitemap URL and key route after each deploy; exits 1 on a broken rule | P0 | Fixed in PR #199, awaiting manual deploy and live check (gate: `npm run qa:live`) | R0 Stabilise | 13 Dec 2026: 40 of 434 pages fail the gate on the live site |
| `SEO-001` | Sitemap and canonicals list the bare domain (all 419 `<loc>`), which fails TLS for browsers | P0 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | sitemap.xml; `curl` hostname mismatch |
| `CONT-009` | Chapter metadata is templated and unsourced: "Scientific Evidence: Archaeoastronomy (Solar Eclipses in MS)" on Gita ch. 1 and 18 | P0 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | live `/bhagavad-gita/1`, `/bhagavad-gita/18`; `scripts/backfill_chapter_metadata.js` |
| `BUG-091` | Preface and postface pages (28 pages, 14 books) have no body text | P1 | Fixed in PR #199, awaiting manual deploy and live check | R1 Trust | live `/katha-upanishad/preface` (about 600 characters, chrome only) |
| `BUG-092` | Header links to `/admin`, which returns 404 for everyone (the admin route is not public) | P1 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | live home page nav link |
| `UX-310` | `/lab` has no `<h1>`; `/search` renders results only with JavaScript | P2 | Partly fixed in PR #199: `/lab` h1 and `/search` heading done; search results still load in the browser, awaiting deploy | R1 Trust | live audit 13 Dec 2026 |
| `UI-SHL-01` | Verse page: Sanskrit, English verse, plain meaning, commentary, AI summary, in that order | P1 | Not started | R1 Trust | `components/shloka/study-client.tsx`; plan 13 Dec 2026 |
| `UI-SHL-02` | Commentary dropdown lists scholar names and editions from sourced layers only (today: keys such as `sant`) | P1 | Not started | R1 Trust | `components/shloka/study-client.tsx` |
| `UX-BED-01` | Bedtime narration script: short English sentences, Sanskrit read once, readability test | P1 | Partly fixed in PR #199: intro and outro shortened; the middle script still open, awaiting deploy | R1 Trust | `lib/audio/podcast-engine.ts` |
| `ESS-01` | 1-page summary (`/essence/<book>`): every claim sourced, labelled or removed | P1 | Partly fixed in PR #199: summaries labelled editorial; claim-by-claim sourcing still open, awaiting deploy | R1 Trust | live `/essence/bhagavad-gita` |
| `CONT-001` | Bhagavad Gita translations do not match their verses | P0 | Data fixed in PR (#194): Gita promoted; translations are Besant per verse | R0 Stabilise | see NOW details below |
| `CONT-005` | Copyrighted text, wrongly attributed, in Gita commentaries | P0 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | see NOW details below |
| `CONT-002` | Make the GOLD gate catch content errors, and run it in CI | P0 | Partly fixed in PR #199: the tier check runs in CI; content audit of the Gita text still open, awaiting deploy | R0 Stabilise | see NOW details below |
| `BUG-086` | Feedback and commentary ratings never arrive | P1 | Fixed in PR #199, awaiting manual deploy and live check (feedback and commentary ratings) | R1 Trust | see NOW details below |
| `BUG-087` | Every `/essence/<book>` and `/tattvas/<book>` page returns 404 | P1 | Fixed in PR #199, awaiting manual deploy and live check | R1 Trust | see NOW details below |
| `BUG-002` | Engine tests rewrite `data/manifest.json` | P1 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | see NOW details below |
| `BUG-088` | Newsletter tests insert fake subscribers into the shipped DB | P1 | Fixed in PR #199, awaiting manual deploy and live check | R1 Trust | see NOW details below |
| `BUG-090` | Unknown book or chapter URLs return 200 with a wrong title; chapter 99 of the Gita is an empty shell (13 Dec 2026) | P1 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | live audit 13 Dec 2026 |
| `LAB-007` | Decide the three overlapping lab pairs | P1 | Not started | R1 Trust | see NOW details below |
| `UX-307` | Header verse counter shows 0 without JavaScript (escalated 13 Dec 2026: on 433 of 433 pages crawled) | P0 | Fixed in PR #199, awaiting manual deploy and live check | R0 Stabilise | live audit 13 Dec 2026 |
| `SEC-019` | Rate limiting does not work on Vercel | P1 | Partly fixed in PR #199: per-instance limiter only; Vercel firewall rate rule is an owner action, awaiting deploy | R1 Trust | see NOW details below |
| `SEC-020` | Harden CI and turn on GitHub secret scanning | P1 | Fixed in PR #199, awaiting manual deploy and live check | R1 Trust | see NOW details below |
| `UX-304` | Mobile tap targets and page titles (13 Dec 2026: 39 pages share one title) | P1 | Partly fixed in PR #199: tap targets need the browser pass (QA-001), awaiting deploy | R1 Trust | see NOW details below |
| `UX-305` | Saffron text fails contrast; design docs disagree with code | P1 | Fixed in PR #199, awaiting manual deploy and live check (112 light-mode sites) | R1 Trust | see NOW details below |
| `UX-306` | Devanagari and IAST lack `lang` attributes (13 Dec 2026: 432 of 433 pages say `lang="en"`) | P1 | Partly fixed in PR #199: commentary, translation and Sanskrit blocks done; hi/mr verse text still to source (LANG-001), awaiting deploy | R1 Trust | see NOW details below |
| `OPS-002` | Continuous live verification | P1 | Not started | R1 Trust | see NOW details below |
| `SEC-021` | Allow-list scripture slugs against the manifest before building file paths | P3 | Fixed in PR #199, awaiting manual deploy and live check | R2 Depth | `lib/data-service.ts:183` |
| `CONT-003` | Re-baseline GOLD: 4 of 33 books are complete, 29 are samples labelled 100%; record real completeness per edition | P1 | Fixed in PR #199, awaiting manual deploy and live check (manifest re-baselined: 1 SILVER, 32 DRAFT) | R2 Depth | `scripts/content_audit.py` in plans repo |
| `CONT-004` | Orphan and mis-numbered shards: garuda 1-2.json, bhagavata canto-* placeholders, chapterless shards, Gita manifest 701 (duplicate copies removed on `fix/prod-stabilise-2026-12-09`) | P2 | Not started | R2 Depth | audit 9 Dec 2026 |
| `DOC-001` | One version number: README badge v1.3.0, package.json 1.1.0, release notes 1.9.0 | P3 | Fixed in PR #199, awaiting manual deploy and live check (badge = package.json 1.1.0) | R1 Trust | `README.md`, `package.json` |
| `BUG-001` | Content-integrity audit pipeline is dead: `scripts/audit_gold.js`, `audit_multilang.js`,… | P1 | Fixed in PR #199, awaiting manual deploy and live check | R1 Trust | `scripts/audit_gold.js` missing; `audit_multilang.js` missing; `audit_standards.js` missing |
| `EPIC-LOCAL-LLM-CHAT-SEARCH` | Epic: local llm chat search | P2 (was P0) | Not started | R3 Experience |  |
| `LLM-001` | WebGPU In-Browser Inference Engine | P2 (was P0) | Not started | R3 Experience |  |
| `LLM-002` | Vedic Saṁvāda Conversational UI | P2 (was P1) | Not started | R3 Experience |  |
| `EPIC-VEDIC-LABS-STUDIO-REFACTOR` | Epic: vedic labs studio refactor | P2 (was P1) | Not started | R3 Experience |  |
| `LAB-004` | Scripture Companion Extraction for 25 Canonical Scriptures | P2 (was P1) | Not started | R3 Experience |  |
| `LAB-006` | Vedic Labs Category Grouping & Performance Lazy-Loading | P2 | Not started | R3 Experience |  |
| `EPIC-SPEED-READER-TATTVA-SAMGRAHA` | Epic: speed reader tattva samgraha | P2 (was P1) | Not started | R3 Experience |  |
| `SPEED-004` | Offline Distillation CLI Pipeline | P2 (was P1) | Not started | R3 Experience | `scripts/distill_tattva_samgraha.py` missing |
| `EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA` | Epic: bedtime podcast and voice samvada | P2 (was P0) | Not started | R3 Experience |  |
| `POD-001` | Chapter-Level Bedtime Scripture Podcast Narration Engine | P2 (was P0) | Done? (verify) | R3 Experience | `lib/audio/podcast-engine.ts` exists |
| `POD-002` | Hierarchical Dual-Context RAG Voice Companion Host | P2 (was P0) | Done? (verify) | R3 Experience | `lib/audio/voice-host.ts` exists |
| `POD-003` | Zero-PII Seeker Topical Interest & Theme Affinity Tracker | P2 (was P1) | Done? (verify) | R3 Experience | `lib/analytics/interest-tracker.ts` exists |
| `POD-004` | Chapter Bedtime Audio Player UI & Sleep Timer | P2 (was P0) | Done? (verify) | R3 Experience | `components/audio/bedtime-player.tsx` exists |
| `POD-005` | Background Audio & PWA MediaSession Lock-Screen Controls | P2 (was P1) | Not started | R3 Experience | `lib/audio/media-session.ts` missing |
| `POD-006` | Edge / Neural Indic-TTS & Pre-Rendered Audio Pipeline | P2 (was P1) | Not started | R3 Experience | `scripts/generate_podcast_audio.py` missing |
| `RAM-EXP-001` | Valmiki Ramayana: Bala Kanda Verse Ingestion (~2,250 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `RAM-EXP-002` | Valmiki Ramayana: Ayodhya Kanda Verse Ingestion (~6,250 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `RAM-CONC-001` | Baroda Oriental Institute vs. Gita Press Concordance Resolver | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-002` | Kamba Ramayanam (Iramavataram) Autonomous Onboarding (Kamban, Tamil) | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-003` | Adhyatma Ramayana Autonomous Onboarding (Brahmanda Purana, Advaita) | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-004` | Bhavartha Ramayana Autonomous Onboarding (Sant Eknath, Marathi) | P2 (was P1) | Not started | R4 Expansion |  |
| `BHAG-EXP-001` | Srimad Bhagavatam: Cantos 1 & 2 Ingestion (~1,200 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAG-EXP-002` | Srimad Bhagavatam: Cantos 3 & 4 Ingestion (~2,000 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `TURSO-SHARD-001` | Turso LibSQL Edge Database Sharding & Cost Scaling | P1 | Not started | R2 Depth |  |
| `MAHA-EXP-001` | Mahabharata: Virata & Udyoga Parvas Ingestion (~6,500 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `MAHA-EXP-002` | Mahabharata: Bhishma Parva Complete Ingestion (~7,500 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `VEDA-RIG-001` | Rigveda Samhita: Mandala 1 Complete Ingestion (~2,006 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `VEDA-SAMA-001` | Samaveda Samhita: Complete Ingestion (~1,875 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `VEDA-SVARA-001` | Unicode Vedic Accent Mark (Svara) Typography & Parser | P2 (was P1) | Not started | R4 Expansion |  |
| `VEDA-LAB-001` | Interactive Vedic Chanting Trainer & Metronome Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `UPA-CHAN-001` | Chandogya Upanishad Complete Ingestion (~628 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `UPA-BRIH-001` | Brihadaranyaka Upanishad Complete Ingestion (~435 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `DAR-BRAH-001` | Badarayana's Brahma Sutras: All 555 Sutras with Trilateral Bhashya | P2 (was P0) | Not started | R4 Expansion |  |
| `AI-VEC-001` | Cross-Scripture 768-Dimensional Local Semantic Vector Search | P2 (was P1) | Not started | R4 Expansion |  |
| `DHARMA-MANU-001` | Manusmriti: All 12 Adhyayas Complete Ingestion (~2,694 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-MANAS-001` | Goswami Tulsidas's Ramcharitmanas Complete Ingestion (~2,600 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-TUKA-001` | Sant Tukaram Maharaj's Abhanga Gatha Ingestion (~4,500 Abhangas) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-LAB-001` | Awadhi & Marathi Meter Recitation Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `AYUR-CHAR-001` | Charaka Samhita: Sutra Sthana Ingestion (30 Chapters / ~1,200 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `AYUR-SUSH-001` | Sushruta Samhita: Sutra & Sharira Sthanas Ingestion (~1,000 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `JYOT-SURYA-001` | Surya Siddhanta: All 14 Adhyayas Complete Ingestion (~500 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `SPIKE-RAMAYANA-CRITICAL-ED` | Baroda Oriental Institute vs. Gita Press Textual Concordance | P2 (was P1) | Not started | R2 Depth |  |
| `SPIKE-TURSO-SHARDING` | Turso LibSQL Edge Database Sharding & Multi-Region Free Tier Scaling | P1 | Not started | R2 Depth |  |
| `SPIKE-VEDIC-SVARAS` | Unicode Vedic Accent Mark Rendering & Mobile Font Compatibility | P2 (was P1) | Not started | R2 Depth |  |
| `SPIKE-WEB-LLM-QUANT` | In-Browser WebLLM 4-bit Quantization Memory Footprint Benchmark | P3 (was P2) | Not started | R3 Experience |  |
| `SPIKE-METRICAL-TTS` | Metrical Sanskrit Speech Synthesis Prosody Modeling | P3 (was P2) | Not started | R3 Experience |  |
| `PWA-001` | Full Offline Progressive Web App (PWA) with SQLite WASM | P2 (was P1) | Not started | R3 Experience |  |
| `TTS-001` | Multilingual Metrical Sanskrit Text-to-Speech Engine | P3 (was P2) | Not started | Later |  |
| `COMM-001` | Distributed Scholar Peer Review & Community Annotation Framework | P3 (was P2) | Not started | Later |  |

## Milestones (10 Dec 2026)
*Added after the vision alignment of 10 Dec 2026 ([vision](./vision.md), [roadmap scorecard](./roadmap.md)). Each register item belongs to one milestone. Work M1 before M2. The R0–R4 targets stay; this is the mapping. Items removed on 10 Dec 2026 are in [`backlog-archive.md`](./backlog-archive.md#removed-10-dec-2026-vision-alignment).*

### M1 MVP: the four core books are correct, sourced and safe to read
Items, in order (data first, owner 10 Dec 2026): `CONT-006`, `REL-001`, `PIPE-001`, `DATA-ISHA-01`, `DATA-GITA-01`, `DATA-GITA-02`, `DATA-YS-01`, `DATA-KENA-01`, `DATA-KENA-02`, `LIC-001`, `LIC-002`, `AGENT-001`, `AGENT-003`, `ENG-S4`, `ENG-S3`, `ENG-S5`, `ENG-S6`, `TIER-001`, `ENG-S1S2`, `ENG-S0`, `ENG-LOOP`, `AGENT-002`, `AGENT-004`, `DATA-GITA-05`, `DATA-GITA-03`, `DATA-GITA-06`, `UI-PROV-01`, `DATA-GITA-04`, `DATA-HI-01`, `SEC-017`, `SEC-017a`, `BUG-089`, `SEC-018`, `OPS-001`, `CONT-001`, `CONT-005`, `CONT-007`, `CONT-002`, `BUG-002`, `CONT-008`, `SRC-001`, `ING-001`, `SCOPE-001`, `CONT-003`, `CONT-004`, `BUG-086`, `BUG-087`, `BUG-088`, `BUG-090`, `LAB-007`, `UX-307`, `SEC-019`, `SEC-020`, `UX-304`, `UX-305`, `UX-306`, `OPS-002`, `BUG-001`, `DOC-001`, `DOC-002`, `DOC-003`, `TEST-001`, `SEC-021`.

- [ ] **`CONT-006` Templated commentary attributed to real scholars, all books.** **Decided (owner, 10 Dec 2026): "We dont want fake commentary - we want original source and original commentaries all mapped for each shloka, so that its all in one-place - technically we are trying to structure the unstructured data." Hide every layer that fails the check below; done in PR #194** (`lib/commentary-guard.ts`, `data/quality/templated-layer-keys.json`, `scripts/report_templated_layers.py`; source data files are filtered, not deleted). Replacement with real commentary is `ING-001`. Measured on `data/3-gold` at commit `de542e8` (also checked on `main`: same result). *Method A (corpus):* take every commentary layer of every verse (6,305 layers, verses de-duplicated by `id`); key each layer by author + language + its first 50 characters with digits and dots replaced by `#`; a layer is "templated" when 5 or more layers share its key. Result: **4,883 of 6,305 layers (77%)** in bhagavad-gita (3,754), yoga-sutras (590), vishnu-purana (150 + 150 without `text_slug`), yajurveda (142), kena-upanishad (49), bhagavata-purana (36), garuda-purana (12). *Method B (one author, full text):* `adi-shankara` layers in `bhagavad-gita`: **656 layers per language (en, hi, mr), 3 distinct full texts per language** (246, 218 and 192 repeats in English). Across all books the `adi-shankara` layers are en 702 / 49 distinct, hi 698 / 45, mr 675 / 22; the difference is the 46 real layers in brahma-sutras, isha-upanishad, samaveda and stotras. Other examples: `vyasa` and `vivekananda` in yoga-sutras (195 each), `sri-aurobindo` and `max_muller` in kena-upanishad (34 each; 29 layers read "Translation text from public domain source for Ken…"), `mahidhara` and `uvvata` in yajurveda. `sant-dnyaneshwar` Gita layers wrap the English translation in a Marathi template (656 per language); `CONT-005` covers the 220 of them that hold BBT text. **Done when:** (owner decision taken) no displayed layer fails Method A unless it is on a reviewed allow-list of real refrains; 0 layers contain "Translation text from public domain source"; `CONT-002` runs both checks in CI.
- [ ] **`REL-001` Merge and deploy the fix branches.** `fix/sec-lock-admin-endpoints`, `fix/sec-next-16.4.5`, `fix/ui-labs-books-audit` and `fix/prod-stabilise-2026-12-09` hold the fixes for SEC-017, SEC-018, BUG-002 and BUG-087, plus the lab, commentary-loader and IAST fixes. Production runs none of them. **Done when:** each is merged through a PR; the CI/CD workflow has run with `deploy_to_vercel=true`; `/api/newsletter/export`, `/api/engine/onboard` and `/admin` return 404 and `/essence/bhagavad-gita` returns 200 on www.
- [ ] **`CONT-007` Gita word-meanings are filler.** 656 of 700 `meaning` fields in `data/3-gold/bhagavad-gita` read "<word> — the spiritual principle or aspect; …" (substring count at `de542e8`). **Hide half in PR #194:** the data layer drops a filler `meaning` instead of using it as a translation fallback (word-meanings are not rendered elsewhere). **Done when:** 0 `meaning` fields contain "the spiritual principle or aspect"; each field is sourced word by word (with `CONT-008` provenance) or empty, and the UI hides an empty section.
- [ ] **`CONT-008` Provenance for every verse and layer.** Add `source: {edition, translator, year, licence, url}` to verses and layers in the NVF schema; show it under each translation and commentary. **Done when:** every served verse and layer of the four MVP books has provenance, and the gate fails a GOLD book without it. **Extended 10 Dec 2026 (owner vision: one place per shloka):** the schema covers three record kinds: verse text, translation and commentary. Each carries `author`, `work`, `edition`, `translator_or_editor`, `year`, `language`, `licence` and `source_ref` (page, section or URL). Layers get a stable `id` and a `verse_id` so one shloka maps to all of its texts. **Done when (adds to the line above):** the schema is documented in `docs/`, validated in the gate, and `SRC-001` ids are used in `edition`.
- [ ] **`SRC-001` Source registry of editions per book.** One file (`data/sources/registry.json`) lists, per book, each edition we may use: title, editor or translator, year, language, publisher, licence status (public domain / licensed / unknown / not allowed), scan or text URL and a note on how the licence was checked. Start with Bhagavad Gita English (Telang, 1882, Sacred Books of the East vol. 8), Shankara's Gita bhashya editions, and the Yoga Sutras, Isha and Kena editions already named in `docs/`. Copyrighted editions (for example BBT) are listed as "not allowed". **Done when:** each MVP book has at least one registered edition for the verse text and one for translation, every record is licence-checked, and `CONT-008` `edition` fields refer to registry ids.
- [ ] **`ING-001` Structure unstructured sources into per-shloka records.** Pipeline from a registered edition (`SRC-001`): OCR for scanned PDFs, HTML or text parsers, split into verses, align each translation or commentary to its verse id, write records with `CONT-008` provenance. Checks: verse count per chapter equals the manifest, the Sanskrit in the source matches the verse text, no two verses share a text. A human reviews every aligned record (accept or reject, stored with reviewer and date) before it is served. AI may help find, align and OCR, never write the text. **Done when:** one MVP chapter runs end to end from a registered public-domain source (Gita chapter 1 English translation first), the alignment checks pass in CI, and each served record shows its review status. **Changed 10 Dec 2026 (owner: maximum data first):** the review is per source, not per record: the owner accepts or rejects each source on a 10-record sample (`PIPE-001`). Records carry `review: "sampled"` until a per-record review exists.
- [ ] **`PIPE-001` Sourced-data pipeline (tooling half of `ING-001`).** Layout:
  - **Bronze:** `data/1-bronze/<book>/<source-id>/` holds the raw downloaded text (HTML or text; scans over 5 MB are not committed, only their URL and sha256).
  - **Source records:** `data/sources/<source-id>.json`, one per edition (the `SRC-001` registry is generated from these files).
  - **Silver:** `data/2-silver/<book>/sourced/<source-id>.jsonl`, one record per verse and layer, in the `CONT-008` fields, with `review: "sampled"`.
  - **Scripts:** `scripts/pipeline/validate_sourced.py` checks the schema, that every verse id exists, the counts per chapter, that no two verses share a text, and the Devanagari match for verse text. `scripts/pipeline/promote_sourced.py` rebuilds the gold layers of a book from its sourced records and drops every unsourced layer of that book.

  **Done when:** the validator and the promotion script have pytest tests; the validator passes on every sourced file; the promotion runs on the four MVP books; the app still builds.
- [ ] **`DATA-ISHA-01`, `DATA-KENA-01`, `DATA-GITA-01..03`, `DATA-YS-01` One book, one source at a time.** Each source is a public-domain edition with its licence check written down: a pre-1929 publication, or an ancient work in its original language with the digital edition's terms checked. Each parser is a script under `scripts/sources/`. The AI may find, download, OCR and align text. It never writes or paraphrases the text itself.

  **Done when:** every verse of the book has its record from that source, or a listed reason why not (for example, the edition has no comment on that verse). The validator passes. A report at `data/sources/reports/<source-id>.md` holds the counts and 10 random records with their source page, ready for the owner to accept or reject the source.
- [ ] **`DATA-GITA-05` Correct the Gita verse text.** The sanskritdocuments.org e-text matches gold exactly for 586 of 700 verses. Gold has real errors: ch. 1 vv. 20–46 are shifted, plus 2.26, 2.33, 3.36 and 4.29–31. sanskritdocuments forbids reposting and commercial use without permission, so its text is not committed. Use a reusable edition instead (Sanskrit Wikisource, CC BY-SA, with attribution), or get permission (owner decision). **Done when:** a `verse_text` source with a reusable licence covers 700 verses, every mismatch with gold is listed, and gold `original` is corrected from that source.
- [ ] **`DATA-GITA-06` Per-verse public-domain English Gita.** The candidate is Annie Besant and Bhagavan Das, 1905: numbered verses, public domain in the US and UK. **Done when:** 700 per-verse translation records exist and pass the validator; Telang stays as a second, speech-level translation.
- [ ] **`UI-PROV-01` (In PR #194) Show all sourced layers with provenance** (application code; P0 because the CC BY-SA verse text of Kena needs a visible credit to Wikisource, with licence and link, before deploy). **Done when:** a verse page lists every sourced translation and commentary with its edition and page reference, `covers` groups display once for their whole range, and a jest test covers more than 2 authors.
- [ ] **`DATA-KENA-02` Rebuild the Kena verse set.** Gold `kena-upanishad_1_1..1_9` are khanda 1 verses 1–9. Ids 1_10..1_33 are half-lines, mostly duplicates, and some carry a `kena_` prefix. 1_34 is Kh3.1. Kh3.2–12 and Kh4.1–9 are missing. The text has 35 verses (9+5+12+9). **Done when:** gold holds 35 whole verses with ids `kena-upanishad_1_1..1_35` in khanda order, taken from Sanskrit Wikisource (CC BY-SA, attributed); the Müller and Sastri records cover all 35; old ids redirect or are listed as removed.
- [x] **`LIC-001` Licence policy for digital editions.** **Decided 10 Dec 2026: the project stays non-commercial; CC BY-NC-SA e-texts are allowed after `LIC-002`; CC BY-SA and public-domain sources stay preferred.** The works are ancient, but their digital texts carry terms. GRETIL is CC BY-NC-SA 4.0: non-commercial, share-alike. sanskritdocuments.org forbids reposting and AI ingestion without permission. The Gita Supersite forbids harvesting. Options: (a) the app stays non-commercial and accepts CC BY-NC-SA with attribution; (b) ask the site owners for permission; (c) OCR and proofread public-domain printed editions (for example Anandashrama, 1890s–1910s) from archive.org. Default until decided: Sanskrit Wikisource (CC BY-SA) and pre-1929 printed editions only. **Done when:** the owner picks an option and `docs/vision.md` records the licence rule.
- [ ] **`LIC-002` Verify GRETIL files before ingesting.** Owner decision 10 Dec 2026: "yes non-commercial, add the GRETIL commentaries - but verify if there are no copyrights on them - we want open sources so that there is no legal trouble." For each file, record the printed edition it was keyed from: title, editor, year, and the editor's death year where known. A modern critical edition can carry an editorial copyright. **Done when:** each GRETIL source JSON carries `licence: cc-by-nc-sa-4.0` and edition evidence, and a file with a doubtful edition is set to `not-allowed`.
- [ ] **`TIER-001` Tiers that follow the data.** The rules:
  - **GOLD:** the book's full verse set for a named edition; verse text from a source; every verse has a sourced translation (a verse inside a `covers` group counts); at least one sourced commentary source; validator 0 errors; no unsourced layer.
  - **SILVER:** verse text is present and served, but the book fails a GOLD rule (excerpt, unsourced text, or no sourced translation). Served with an "Incomplete: N of about M verses, not yet verified" label and no unsourced commentary.
  - **BRONZE:** raw or planned only; not served.

  `scripts/pipeline/compute_tiers.py` computes the tier and coverage of every book. It writes `data/manifest.json` (`status`, `served_verses`, `expected_verses`, `coverage`, `sourced`) and `docs/PROJECT_STATUS.md`. CI fails when the manifest differs from the computed tiers, so a tier changes only when the data changes.

  **Done when:**
  - the gate serves GOLD and SILVER;
  - the library, book pages, home page, admin page and header counter show the tier and coverage, with no "100% GOLD" claim for a book that is not GOLD;
  - README and `docs/data-pipeline.md` state the rules;
  - jest tests cover the labels.
- [ ] **`DATA-KATHA-01`, `DATA-MUNDAKA-01`, `DATA-PRASHNA-01`, `DATA-MANDUKYA-01`, `DATA-AITAREYA-01`, `DATA-TAITTIRIYA-01`, `DATA-SHVET-01` Next books, one agent each.** Each works the same way as `DATA-KENA-02`:
  - rebuild gold from the full verse set on Sanskrit Wikisource (CC BY-SA), with an old-id remap file;
  - add public-domain English: Müller, SBE 1 and 15; Hume 1921 for Mandukya;
  - add Shankara in English from a pre-1929 edition where one exists;
  - validate, then promote.

  **Done when:** `compute_tiers.py` reports the book as GOLD, or lists the rule that fails.
- [ ] **`AGENT-001`..`AGENT-004` Data agent that works on its own; humans audit.** Owner, 11 Dec 2026: "run only 1 agent, observe what and how it works, note each step, then use the same as the instruction set for the AI agent that keeps gathering data for each book; have all tested code ready; all we have to do is audit it." One agent at a time from now on. Order:
  1. `AGENT-001` the runbook;
  2. `AGENT-003` the observed run;
  3. `AGENT-002` the engine and audit script built from that run;
  4. `AGENT-004` the local model loop.

  **Done when:** a book goes from backlog item to merged sourced data with the model writing only a YAML file, and `audit_branch.py` plus the checklist pass.
- [ ] **`ENG-*` Ingest Agent stages (owner, 11 Dec 2026).** The agent pulls open-licence sources, structures them into the Vishwa-Vani JSON format, verifies them and moves books to GOLD, one book and one chapter at a time. It keeps going while `DATA-*` items are open. Stages S0–S7 are described in `docs/vision.md`. Build order:
  1. S4 (the parser engine is the most reused code);
  2. S3, S5, S6;
  3. S1/S2;
  4. S0 and the loop;
  5. S7 (M2).

  Each stage has pytest tests that use real bronze files from `data/1-bronze` as fixtures, and re-running the engine on Isha, Kena and the Gita sources must reproduce today's silver files byte for byte. **Done when:** `python3 -I scripts/agent/run.py --once` takes the next queue item to a pushed `data/*` branch that passes `audit_branch.py` and data CI, with the model writing only `sources/<id>.yaml`. `AGENT-002` and `AGENT-004` are folded into these items.
- [ ] **`DATA-GITA-04` Dnyaneshwari per shloka.** Marathi ovi ranges mapped to each Gita shloka from a public-domain edition that marks the ranges. **Done when:** 700 shlokas are mapped (or listed as gaps); the 220 BBT layers of `CONT-005` are removed.
- [ ] **`DATA-HI-01` Hindi sources.** **Done when:** the registry lists, for each MVP book, the public-domain Hindi editions found (or says "none found" with the places searched).
- [ ] **`DATA-UPA-02` Next books.** **Done when:** Katha, Mundaka, Prashna and Mandukya have their full verse text from a named edition, plus Müller (SBE 1879/1884) and Shankara bhashya records, and pass the validator.
- [ ] **`SCOPE-001` Label excerpt books.** 29 of 33 books serve 2–60 verses but are shown as complete, and the header counts them. This brings the user-facing part of `CONT-003` into M1. **Done when:** library cards and book pages show "Excerpt: N of about M verses" for any book below 100% of its chosen edition, and the header counter says "verses available" or counts complete books only.
- [ ] **`DOC-002` Docs match the code.** **Done when:** README describes keyword search (not AI semantic search) and excerpt books; every row in the release-notes "Reality check (10 Dec 2026)" table is closed or still true; `docs/PROJECT_STATUS.md` is generated from served verses divided by edition size.
- [ ] **`DOC-003` Owner confirms the rewritten vision.** **Done when:** the owner accepts or edits `docs/vision.md` (MVP corpus, non-goals) and the roadmap's open questions are answered.
- [ ] **`TEST-001` Hermetic tests that can fail.** Replaces TEST-COV-001…006 (archived). **Done when:** `npm test` leaves `git status` clean; there are no `expect(true)` assertions; each test fails when the code it covers is removed.

### M2 v1.0: a complete core corpus with the study features working on it
Items: `CORE-001` (folds `UPA-CHAN-001`, `UPA-BRIH-001`, `DAR-BRAH-001`), `SEARCH-001`, `LANG-001`, `PERF-001`, `LAB-008`, `EPIC-VEDIC-LABS-STUDIO-REFACTOR`, `LAB-004`, `LAB-006`, `EPIC-SPEED-READER-TATTVA-SAMGRAHA`, `SPEED-004`, `AI-001`, `UX-308`, `UX-309`, `EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA`, `POD-001`, `POD-003`, `POD-004`, `PWA-001`, `SPIKE-VEDIC-SVARAS`, `SPIKE-TURSO-SHARDING` and `TURSO-SHARD-001` (only if `SEC-017a` chooses Turso).

- [ ] **`CORE-001` Complete the core corpus.** Katha 12 of about 119 verses, Mundaka 7 of 64, Prashna 7 of 67, Mandukya 2 of 12, Brahma Sutras 20 of about 555. **Done when:** the 11 principal Upanishads and the Brahma Sutras pass the gate at 100% of their chosen edition, with `CONT-008` provenance.
- [ ] **`SEARCH-001` Full-text search.** `lib/semantic-search.worker.ts` returns hard-coded results and nothing imports it; search uses SQL `LIKE` (`app/api/lake/route.ts`). **Done when:** search uses SQLite FTS5 with IAST and Devanagari normalisation; "karmanye" finds Gita 2.47; a test covers it; the mock worker is removed.
- [ ] **`LANG-001` Hindi and Marathi verse translations.** **Done when:** the four MVP books have sourced hi and mr translations, or the UI says the language is not available; the verse page shows the translation for the selected locale.
- [ ] **`PERF-001` Database not served from `public/`.** `public/vedic-lake.db` is 89 MB and downloadable. **Done when:** `/vedic-lake.db` returns 404 on production; the reader still works (server-side reads or per-book shards under 5 MB); the subscriber table is gone (with `SEC-017a`).
- [ ] **`LAB-008` Lab review.** Factual errors were found on 9 Dec 2026 (Akshauhini comparisons, Gita 8.17), and `verse-guna-analyzer` paraphrases BBT text. **Done when:** each kept lab cites its verses, has a test and has passed a fact check; about 15 labs remain; `LAB-007` is closed.
- [ ] **`AI-001` Gemini synthesis.** `app/api/synthesize/route.ts` calls a paid model with an in-memory rate limit. **Done when:** output is labelled "AI summary, may be wrong", lists the verse ids used, and is limited by shared storage (`SEC-019`); or the route is removed.
- [ ] **`UX-308` Suggest-edit is a stub.** `components/shloka/suggest-edit-modal.tsx` saves edits to localStorage only. **Done when:** a submission creates a GitHub issue through the `BUG-086` path, or the button is removed.
- [ ] **`UX-309` Bookmarks list.** `components/shloka/reading-progress.tsx` stores bookmarks in localStorage, but no page lists them. **Done when:** a page lists bookmarks with links and a test covers add, list and remove.

### M3 Vision: depth and new ways to read
Items: `BOOK-NEXT`, `AI-VEC-001` (after `SEARCH-001`), `KG-001`, `CLEAN-001`, `POD-002`, `POD-005`, `POD-006`, `EPIC-LOCAL-LLM-CHAT-SEARCH`, `LLM-001`, `LLM-002`, `SPIKE-WEB-LLM-QUANT` (all three only if the owner reverses the "no LLM chat" non-goal), `SPIKE-RAMAYANA-CRITICAL-ED`, `RAM-EXP-001`, `RAM-EXP-002`, `RAM-CONC-001`, `RAM-BOOK-002`, `RAM-BOOK-003`, `RAM-BOOK-004`, `BHAG-EXP-001`, `BHAG-EXP-002`, `MAHA-EXP-001`, `MAHA-EXP-002`, `VEDA-RIG-001`, `VEDA-SAMA-001`, `VEDA-SVARA-001`, `DHARMA-MANU-001`, `BHAKTI-MANAS-001`, `BHAKTI-TUKA-001`, `AYUR-CHAR-001`, `AYUR-SUSH-001`, `JYOT-SURYA-001`. Book items run one at a time through `BOOK-NEXT`.

- [ ] **`BOOK-NEXT` Next book through the gate.** The owner picks one (for example Ramayana, Bhagavata or Dasbodh). **Done when:** that book is at 100% of its chosen edition with provenance and passes the gate before it is listed.
- [ ] **`KG-001` Knowledge tokens with sources.** **Done when:** every token in `data/knowledge_tokens.json` names the verse and edition it comes from, and tokens without a source are not shown on `/knowledge`.
- [ ] **`CLEAN-001` Code that only tests import.** `lib/auth/gateway.ts`, `lib/auth/totp.ts`, `lib/flags.ts` (auth flags), `lib/audio/voice-host.ts`, `lib/ramayana-synopsis.ts`, `lib/semantic-search.worker.ts`. **Done when:** each module is imported by app code, or is removed, or sits behind a documented flag with its own backlog item.

### Later / ideas
`TTS-001`, `COMM-001` (after `UX-308`), `SPIKE-METRICAL-TTS`, `VEDA-LAB-001`, `BHAKTI-LAB-001`.

# Item details
## 🔎 LIVE AUDIT (13 Dec 2026): page-by-page findings

Source: `docs/backlog.md` rows above; full write-up `nyaya-pramanas/plans/avinya-forge/vishwa-vani/2026-12-13-live-page-audit.md`; gate `scripts/qa/live_audit.py`. Fix order: iteration 1 (P0, deploy 1) `OPS-001`, `SEO-001`, `CONT-009`, `UX-307`, `BUG-090`, `BUG-092`, `QA-LIVE-001`; iteration 2 `BUG-091`, `UX-304`, `UX-306`, `UX-310`, `BUG-089`, `SEC-017`/`SEC-018` re-test, `UX-308`, `UX-309`; iteration 3 `UI-SHL-01`, `UI-SHL-02`, `AI-001`, `UX-BED-01`, `ESS-01`; iteration 4 browser pass `QA-001`.

- [ ] **`OPS-001` and `SEO-001`.** Done when: `https://vishwa-vani.co.uk` returns 308 to `www` with a valid certificate, and every sitemap `<loc>` is on `www` (gate: `sitemap-host`).
- [ ] **`CONT-009`.** Done when: no chapter shows a "Scientific Evidence" or "Ancient Era" claim unless a source is recorded for it; the chapter title and verses are unchanged.
- [ ] **`BUG-090`.** Done when: out-of-range chapters return 404 (gate: `status`, `empty-body`).
- [ ] **`BUG-091`.** Done when: each preface and postface has body text with a source, or its links are hidden and the page is `noindex`.
- [ ] **`BUG-092`.** Done when: every header and footer link returns 200 (gate: `nav-link`).
- [ ] **`UX-307`.** Done when: the server HTML shows the real gold-verse number.
- [ ] **`QA-LIVE-001`.** Done when: the gate is in `scripts/qa/live_audit.py`, runs in CI on deploy, and passes on live after the owner's manual deploy.

## 🎯 NOW: Curated Priority List (9 Dec 2026)
*Ranked by risk to users of the live site (https://www.vishwa-vani.co.uk). Every item below was observed on production or in a clean checkout of `main` on 9 Dec 2026; evidence is quoted. Work this list top to bottom before any item in Tiers 1–5. Priorities are AI-suggested: please confirm. Full audit: `nyaya-pramanas/plans` → `avinya-forge/vishwa-vani/2026-12-09-backlog-curation.md`.*

### P0: production is exposing data or showing wrong scripture (this week)

- [ ] **`SEC-017` Lock operator endpoints.** `GET /api/newsletter/export` returns HTTP 200 with every subscriber record to anyone (the 41 rows today are test data at `@example.com`/`@vedic.org`, but any real signup would be exposed). `GET/POST /api/engine/onboard` (runs the engine, and Gemini when a key is set) and `/admin` (the engine console) are also public. *Fix ready on branch `fix/sec-lock-admin-endpoints`* (fails closed: 404 unless `Authorization: Bearer $ADMIN_API_TOKEN` matches; `/admin` hidden unless `ENABLE_ADMIN_CONSOLE=true`). **Done when:** merged and deployed (merging does not deploy: run the CI/CD workflow with `deploy_to_vercel=true`); the three URLs return 404. Set `ADMIN_API_TOKEN` later, only if you need the export or console.
- [ ] **`SEC-017a` Subscriber data lives in a public file.** The `subscribers` table is inside `public/vedic-lake.db`, which is committed to this public repo and downloadable from production at `/vedic-lake.db` (HTTP 206, 89 MB). Current `main` holds only test rows; the 24 earlier versions of the DB in git history were not checked. **Done when:** subscribers are stored outside `public/` and outside git (e.g. Turso or KV), the table is dropped from the shipped DB, and every historical DB version is checked for real emails. If any are found, record a UK GDPR breach assessment (ICO: 72 hours from awareness).
- [ ] **`BUG-089` Newsletter signups probably do not persist in production.** `/api/health` reports `mode: local-sqlite`, so `addSubscriber` writes to the bundled DB on Vercel's read-only, per-instance filesystem. **Done when:** a signup on a preview deploy is still readable after a redeploy (fixed together with SEC-017a's storage move).
- [ ] **`SEC-018` Upgrade Next.js 16.3.8 → ≥ 16.4.5.** osv-scanner lists 9 advisories: two are unauthenticated RCE fixed in 16.4.1 (GHSA-2464-fhr4-w9xw in the Image Optimization API, CVSS 9.5, and `/_next/image` answers 200 in production; GHSA-673q-mjm6-r5xr, 9.5), plus GHSA-p3m5-59mp-jv5r (DoS, 16.4.1) and six fixed in 16.4.5 (SVG bypass, cookie exposure, cache disclosure). Also bump `handlebars` → 4.7.10 (9.8), `undici`, `ws`, `sharp` (`npm audit fix`). Bump `zod` → 4.6.6 in the same PR. **Done when:** `osv-scanner scan source -r .` shows no critical advisories in runtime dependencies.
- [ ] **`OPS-001` Bare domain serves the wrong TLS certificate.** `https://vishwa-vani.co.uk` presents a certificate for `www.vishwa-vani.co.uk` only, so browsers show a security warning. `sitemap.xml`, `robots.txt`, `og:url` and `NEXT_PUBLIC_SITE_URL` all point at the bare domain. **Done when:** the bare domain is added in Vercel (certificate issued) with a 308 redirect to `www`, or the canonical URL changes to `www`; `curl https://vishwa-vani.co.uk/` succeeds without `-k`.
- [ ] **`CONT-001` Bhagavad Gita translations do not match their verses.** In `data/3-gold/bhagavad-gita`, 654 of 700 verses (93%) share 53 translation strings. One sentence ("Therefore, at all times remember Me and fight…") is attached to 105 verses. Live: 1.9 shows that sentence; 13.1 is Arjuna's question but shows "The Blessed Lord said: Renunciation of action…" (5.2). This breaks the vision's "zero hallucinations" promise. **Done when:** every misaligned translation is replaced from a verified public-domain source, or hidden behind a "translation pending" label, and there are 0 duplicate translations across different verses. **Rewritten 10 Dec 2026:** also choose sourced Hindi and Marathi editions (or state that they are not offered, see `LANG-001`), and record `CONT-008` provenance for each verse. **Done when (replaces the line above):** each offered language has 700 distinct translations, every verse has provenance, and live 1.9 and 13.1 show the correct text.
- [ ] **`CONT-005` Copyrighted text, wrongly attributed, in Gita commentaries.** 220 commentary layers labelled Sant Dnyaneshwar across 89 verses (88 hi, 88 mr, 44 en) quote the *Bhagavad-gita As It Is* translation and word glosses ("śrī-bhagavān uvāca — the Supreme Personality of Godhead said; idam — this"); the `verse-guna-analyzer` lab paraphrases the same translation. **Done when:** these layers are removed or replaced with public-domain or own text, and a CI check rejects the phrases. Evidence: `plans/avinya-forge/vishwa-vani/2026-12-09-ui-labs-books-audit.md`.
- [ ] **`CONT-002` Make the GOLD gate catch content errors, and run it in CI.** `npm run audit:engine` reports "33/33 meet Gold" despite CONT-001. Add checks for duplicate translations, speaker mismatch, placeholder text, empty `original`, and shard count vs manifest. Current hits: 12 placeholder texts (bhagavata-purana 1.1), 2 empty originals (garuda-purana, chapter `None`), 5 count mismatches (bhagavad-gita 700 vs 701, bhagavata-purana 19 vs 13, garuda-purana 28 vs 20, dasbodh 40 vs 20 and skanda-purana 14 vs 7, both from duplicate shards). Point the dead `audit:*` scripts at the engine (closes **BUG-001**). **Done when:** CI fails on any of these checks. **Rewritten 10 Dec 2026:** also fail on templated layers (`CONT-006`), filler word-meanings (`CONT-007`) and missing provenance (`CONT-008`), using the methods written in those items. **Done when (replaces the line above):** a CI job runs the gate on every PR and fails on any hit, and `audit:engine` no longer reports 33/33.

### P1: broken features and test hygiene (next sprint)

- [ ] **`BUG-086` Feedback and commentary ratings never arrive.** `app/api/feedback/route.ts:24` and `app/api/commentary-rating/route.ts:28` test `if (githubToken)` where they mean `if (!githubToken)`. With the token set, production returns 503; without it, they post with `Bearer undefined`. **Done when:** the condition is inverted, a test covers both paths, and one real submission creates an issue.
- [ ] **`BUG-087` (fixed on `fix/prod-stabilise-2026-12-09`; `/tattvas/<concept>` pages work, they are not per book) Every `/essence/<book>` and `/tattvas/<book>` page returns 404.** 11 broken links on `/essence` and the verse study page. Cause: `app/essence/[slug]/page.tsx` and `app/tattvas/[slug]/page.tsx` read `params.slug` without `await` (Next 15+ passes `params` as a Promise; `app/[text]/[chapter]` already awaits it). Also fix `/labs` (should be `/lab`) and the missing `/resume.pdf` linked from `/developer`. **Done when:** a link check of the live site finds 0 internal 404s.
- [ ] **`BUG-002` (fixed on `fix/prod-stabilise-2026-12-09`) and `BUG-088` Tests write to real data.** BUG-002 also had a second source, `__tests__/engine-orchestrator.test.ts` (now uses a temp `rootDir`). Still open: `__tests__/api-newsletter-subscribe.test.ts` and `__tests__/newsletter.test.ts` insert fake subscribers (`seeker_*@vedic.org`) into the committed and deployed `public/vedic-lake.db`. **Done when:** `npm test` leaves `git status` clean, and the production subscriber table has no `@vedic.org` test rows.
- [ ] **`BUG-090` Unknown book or chapter URLs return 200 with a wrong title.** `/bhagavad-gita/99` is titled "Bhagavad Gita - Chapter 99" and `/nonexistent-book/1` "Chapter 1" (soft 404, `noindex`). **Done when:** `generateMetadata` checks the book and chapter range and these URLs return 404.
- [ ] **`LAB-007` Decide the three overlapping lab pairs.** dharma-decision-matrix vs dharmic-conflict-resolver; meditation-state-tracker vs yoga-mind-control; time-consciousness-wheel vs vishnu-purana-cosmic-explorer. Five labs were already retired on `fix/prod-stabilise-2026-12-09`. **Done when:** each pair is merged or given a distinct purpose in its description.
- [ ] **`UX-307` Header verse counter shows 0 without JavaScript.** `components/ui/animated-stat.tsx` starts at 0, so search engines and no-JS readers see "0 Gold Verses". **Done when:** the server render shows the real number and the animation respects `prefers-reduced-motion`.
- [ ] **`SEC-019` Rate limiting does not work on Vercel.** `lib/api-guard.ts` keeps counters in memory per serverless instance, so `/api/synthesize` (Gemini, paid) and `/api/newsletter/subscribe` are effectively unthrottled. **Done when:** limits live in shared storage (Upstash/Vercel KV) or a Vercel Firewall rule, verified with a burst test against a preview deploy.
- [ ] **`SEC-020` Harden CI and turn on GitHub secret scanning.** zizmor: 4 unpinned actions, 2 checkouts without `persist-credentials: false`; `npm install --global vercel@latest` is unpinned; `--token=${{ secrets.VERCEL_TOKEN }}` puts the token in argv (use the `VERCEL_TOKEN` env var). Add the shared security workflow (gitleaks + zizmor + osv-scanner; see the org scan matrix). Turn on secret scanning and push protection (free; the repo is public). **Done when:** zizmor reports 0 high findings and the security job is required on `main`.
- [ ] **`UX-304` Mobile tap targets and page titles.** On an iPhone 13 viewport, 245 links or buttons on `/bhagavad-gita/1` (and 9–31 per page elsewhere) are smaller than 24×24 px (WCAG 2.2 SC 2.5.8). 18 of 42 audited pages share the generic title "Vishwa-Vani | The Universal Voice of Vedic Wisdom". Scripture pages need their own title and description. **Done when:** 0 undersized targets on audited pages, and each scripture, chapter and verse page has a unique title.
- [ ] **`UX-305` Saffron text fails contrast; design docs disagree with code.** Saffron `#EA580C` on parchment `#FDFBF7` is 3.44:1 and `#F97316` is 2.71:1, below the WCAG AA 4.5:1 minimum for normal text. `design-system/MASTER.md` specifies an amber accent while the code uses orange/saffron (503 `orange-*` vs 152 `amber-*` class uses) and the shared `.card-premium`/`.btn-primary` classes are used 6 and 4 times. **Done when:** small text uses `#C2410C` (5.01:1) or darker; `MASTER.md` matches `app/globals.css`; the draft `vishwa-vani-ui` skill (plans repo) is adopted.
- [ ] **`UX-306` Devanagari and IAST lack `lang` attributes.** Only one element in `app/` and `components/` sets `lang="sa"`; `<html lang="en">` is fixed, so screen readers read Sanskrit, Hindi and Marathi with English rules. **Done when:** every scripture element sets `lang` (`sa`, `hi`, `mr`, `sa-Latn` for IAST) and the page `lang` follows the UI locale.
- [ ] **`OPS-002` Continuous live verification.** Add the Playwright smoke audit (status, console errors, internal 404s, horizontal overflow, tap targets) as a CI job against each Vercel preview, plus a weekly scheduled run against production. **Done when:** a broken internal link fails the preview check.

### P3: hardening
- [ ] **`SEC-021`** `lib/data-service.ts:183` builds a file path from the URL slug without an allowlist. Today it is not exploitable (shard name forced to `<slug>-chapter-N.json`; Next rejects encoded `../`), but check slugs against the manifest.

### Re-prioritisation proposals (need your OK; nothing deleted)
- **Freeze new feature epics until P0 is done.** `EPIC-LOCAL-LLM-CHAT-SEARCH` and `EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA` are marked P0-CRITICAL. Proposal: P1.
- **TEST-COV-001…006 (P0/P1, "raise coverage to 95%").** The real test problem was assertions that could never fail (`catch { expect(true).toBe(true) }`) and tests that write real data. Proposal: P2; replace with "every test asserts behaviour and is hermetic".
- **Tier 5 (189 templated `EPIC-BOOK-*` epics, ~3,600 lines) and Tier 4 OCI and sovereign hosting.** The vision targets 18 scriptures; 33 are already marked GOLD, but their shards hold only 1,388 verses (vision: ~291,000). Proposal: move Tier 5 unchanged to `docs/backlog-archive.md`, and re-baseline what "GOLD" means (depth of each book) before adding books.

---

## 🐛 TIER BUG-HUNT: Automated Findings (8 Dec 2026)
*Findings from an automated agent pass running the project's own verification tooling (`npm run lint`, `npx tsc --noEmit`, `npm test -- --ci --maxWorkers=50%`, `npm run audit:all`) against a clean checkout of `main`. No fixes were attempted — this section only records what broke, why, and how to reproduce it. Priorities below are AI-suggested and need human confirmation.*

### `BUG-001` [P1-HIGH — AI-suggested priority, needs your confirmation] Content-integrity audit pipeline is dead: `scripts/audit_gold.js`, `audit_multilang.js`, `audit_standards.js` were deleted but `package.json` still calls them
- **Description**: `npm run audit:all` (and each of its constituents, `audit:gold`, `audit:multilang`, `audit:standards`, plus `audit:silver`) fails immediately with `Error: Cannot find module '/…/vishwa-vani/scripts/audit_gold.js'` (`MODULE_NOT_FOUND`). `git log --oneline -- scripts/audit_gold.js` shows commit `4a05aa3` ("chore: final cleanup of redundant scripts, docs consolidation, update README and mark backlog tasks as complete", Oct 7 2026) deleted `scripts/audit_gold.js`, `scripts/audit_multilang.js`, `scripts/audit_standards.js` (and two others, `audit_kmg_bronze.js`/`audit_kmg_misalignments.js`) as part of a cleanup, but only removed one unrelated line from `package.json` — the five `audit:*` script entries that reference the deleted files were never updated or removed. README.md no longer mentions these scripts at all, suggesting the cleanup intended to retire them but left the `package.json` wiring behind. A working successor exists and passes cleanly — `npm run audit:engine` (`node scripts/vishwa_engine.js audit --all`) — reporting "33/33 Scriptures Meet Gold Invariant Standards" on this checkout — so this is a dead/orphaned script reference rather than a sign of broken content, but it means the project's documented content-integrity audit entry points are non-functional today.
- **Reproduce**: `npm run audit:all` from the repo root (or individually: `npm run audit:gold`, `npm run audit:multilang`, `npm run audit:standards`, `npm run audit:silver`) — each exits 1 with `MODULE_NOT_FOUND`.

### `BUG-002` [P0-CRITICAL — AI-suggested priority, needs your confirmation] `npm test` silently corrupts real, already-GOLD scripture content in `data/manifest.json` (and writes to the live `public/vedic-lake.db`) via an unmocked live API-route test
- **Description**: Running the project's own mandated test command (`npm test -- --ci --maxWorkers=50%`) leaves the working tree dirty: `data/manifest.json` and `public/vedic-lake.db` are modified even though every test reports PASS. Root cause, traced via `git diff` plus reading the implicated source: `__tests__/api-engine-onboard-route.test.ts`'s second test ("should accept valid slugs") calls the real `POST` handler from `app/api/engine/onboard/route.ts` with `{ slug: 'bhagavad-gita' }` — a real, already-promoted GOLD scripture — with no mocking of the engine, the filesystem, or the data paths. Because `data/specs/bhagavad-gita.json` does not exist, the route's fallback path (`app/api/engine/onboard/route.ts:119-131`) synthesizes a placeholder `BookSpec` where `nameDevanagari`/`nameHi`/`nameMr` are all just set to the literal slug string `"bhagavad-gita"`, with `totalChapters: 1` and no real verse data. It then runs `engine.processBookEndToEnd(spec, undefined, { dryRun: false, autoPromote: true, syncToLake: true, ... })` against `new VishwaVaniEngine({ rootDir: process.cwd() })` — i.e. the *real* repo root, not a fixture — which calls `updateManifest()` (`lib/engine/orchestrator.ts:422-467`) and writes straight to the live `data/manifest.json`. Observed result on a clean checkout: the committed `bhagavad-gita` entry's Hindi/Marathi/Sanskrit titles ("श्रीमद भगवद गीता" / "श्रीमद् भगवद्गीता") were overwritten with the plain string `"bhagavad-gita"`, chapter 13's `verse_count` dropped from 35 to 34, `total_verses` dropped from 701 to 700, and `last_promoted` was rewritten to the run date — real translated content silently destroyed by running tests. `public/vedic-lake.db` also grew by ~280KB in the same run (`syncToLake: true`), i.e. the live SQLite content database is written to as well. None of this surfaces as a test failure: the test's own assertions are vacuous (`try { ...soft check... } catch { expect(true).toBe(true) }`), so any outcome — success, corruption, or a thrown error — reports as a pass.
- **Reproduce**: on a clean checkout, run `git status` (clean) → `npm test -- --ci --maxWorkers=50%` (or just `npx jest __tests__/api-engine-onboard-route.test.ts`) → `git status` / `git diff data/manifest.json` again. The `bhagavad-gita` entry's `title.hi`/`title.mr`/`title.sa`, `total_verses`, and the chapter-13 `verse_count` will have changed, and `public/vedic-lake.db` will show as modified, despite Jest reporting the suite as passing.

### Lint (`npm run lint`): no findings
`eslint . --ext .ts,.tsx,.js,.jsx` ran clean with zero errors and zero warnings on this checkout.

### Type-check (`npx tsc --noEmit`): no findings
Clean run, zero type errors.

### Tests (`npm test -- --ci --maxWorkers=50%`): all 466 tests across 83 suites report PASS — but see `BUG-002`
No test *failures*. The `console.error` output visible in `__tests__/lib-server-lake.test.ts` for "DB missing"/"JSON parse fail"/"Connection or Query error" is expected — those are deliberate error-path assertions within a passing test, not failures. However, a passing suite (`api-engine-onboard-route.test.ts`) has a live, destructive side effect on real content data — recorded as `BUG-002` above rather than here, since it's a data-integrity bug the green test run masks, not a failing check.

---

## 🛑 TIER 0: CRITICAL QUALITY GATES & DEFECT REMEDIATION [P0-CRITICAL / ACTIVE]
*Highest priority engineering hygiene: eliminate test coverage gaps across UI components and API routes, optimize responsive layouts, and verify zero regressions across all 65 test suites.*

---

## 🚀 TIER 1: ACTIVE SPRINT EPICS (MONTH 1 / SPRINTS 1–2 / DAYS 1–30)
*Target: Edge AI conversational Vedic Saṁvāda interface, 33 scripture companion studio workspaces, offline Tattva Saṁgraha CLI distillation, user engagement telemetry, and test coverage perfection.*

### 🤖 EPIC-LOCAL-LLM-CHAT-SEARCH [P0-CRITICAL / ACTIVE]
*Redesign search into conversational Vedic Saṁvāda interface powered by lightweight local LLM with zero-server-load WebGPU in-browser inference and decoupled token-bucket edge fallback (governed by ADR-005).*

#### `LLM-001` [P0-CRITICAL] WebGPU In-Browser Inference Engine (13 pts)
- **Description**: Integrate `@mlc-ai/web-llm` running quantized Qwen-2.5-0.5B-Instruct / SmolLM-135M directly inside the user's browser, eliminating 100% server compute and memory pressure under arbitrary concurrent load. Include WebGPU capability detection and graceful fallbacks.
- **Lead Tradition**: Universal Canonical Vedic Knowledge Base
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `LLM-002` [P1-HIGH] Vedic Saṁvāda Conversational UI (`/search`) (8 pts)
- **Description**: Redesign `/search` from a static keyword filter into an interactive philosophical dialogue workbench with stream rendering, contextual question suggestions, and verified scriptural citations (`[BG 2.47]`, `[Katha 1.2.1]`, `[Isha 1]`) that link directly to the shloka study canvas.
- **Lead Tradition**: Classical Samvada Tradition (Krishna-Arjuna, Nachiketa-Yama, Yajnavalkya-Maitreyi)
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🏛️ EPIC-VEDIC-LABS-STUDIO-REFACTOR [P1-HIGH / ACTIVE]
*Refactor Vedic Labs into dedicated, focused companion studios for all 25 canonical scriptures and de-clutter primary study canvas.*

#### `LAB-004` [P1-HIGH] Scripture Companion Extraction for 25 Canonical Scriptures (13 pts)
- **Description**: Extract and refine dedicated interactive companion labs for each of the 25 canonical Gold scriptures (e.g., Gita Kurukshetra Vyuha, Katha Nachiketa Fire Lab, Mundaka Two-Birds Consciousness Tree, Yoga Sutra Citta Vritti Wheel, Mandukya AUM State Waveform, Taittiriya Pancha Kosha Layering).
- **Lead Tradition**: Classical Darshanas & Upabrahmanas
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `LAB-006` [P2-MEDIUM] Vedic Labs Category Grouping & Performance Lazy-Loading (5 pts)
- **Description**: Group the 25+ companion lab modules into categorized split chunks (`Philosophical Disciplines`, `Scripture Companions`, `Empirical Science`, `Rituals & Chanting`) with dynamic code splitting to maintain blazing-fast sub-second initial route transitions.
- **Lead Tradition**: Frontend Architecture
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### ⚡ EPIC-SPEED-READER-TATTVA-SAMGRAHA [P1-HIGH / ACTIVE]
*Offline distillation CLI and automated executive digest generation for rapid learners.*

#### `SPEED-004` [P1-HIGH] Offline Distillation CLI Pipeline (`scripts/distill_tattva_samgraha.py`) (8 pts)
- **Description**: Implement `scripts/distill_tattva_samgraha.py` to automatically draft Tattva Saṁgraha JSON from raw Silver/Gold NVF shards using local LLM, extracting core crisis context, 8–12 pinnacle signposts, philosophical conclusions, and word-count-based reading duration with mandatory schema audit.
- **Lead Tradition**: Tattva Samgraha Literary Exegesis
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🎙️ EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA [P0-CRITICAL / ACTIVE]
*Chapter-Level Multilingual Bedtime Scripture Podcast Narration, Sleep Timer, Hierarchical Dual-Context RAG Voice Companion, and Zero-PII Topical Interest Tracking.*

#### `POD-001` [P0-CRITICAL] Chapter-Level Bedtime Scripture Podcast Narration Engine (`lib/audio/podcast-engine.ts`) (13 pts) [COMPLETED]
- **Description**: Build narration engine converting full chapter verse records and multi-scholar layers into structured, serene bedtime audio manifests with 110 wpm relaxing cadence, Sanskrit verse chanting followed by vernacular meanings (English, Hindi, Marathi), sage commentary excerpts, and meditative intro/outro reflections.
- **Sub-tasks**:
  - [x] Auditing for implementation
  - [x] Bug hunter for finding out more bugs
  - [x] 0 linting errors
  - [x] 0 build errors
  - [x] 95+% unit test coverage
  - [x] Clean up
  - [x] Update documentation
  - [x] Update backlog
  - [x] Update release notes

#### `POD-002` [P0-CRITICAL] Hierarchical Dual-Context RAG Voice Companion Host (`lib/audio/voice-host.ts`) (13 pts) [COMPLETED]
- **Description**: Implement bedtime voice companion answering seeker queries while playing audio. Guarantees Priority 1 anchor context: the specific book and chapter being listened to remains the primary source of truth, enriched by Priority 2 global corpus connections across the 33 sacred texts with concise (2–4 sentence) peaceful responses.
- **Sub-tasks**:
  - [x] Auditing for implementation
  - [x] Bug hunter for finding out more bugs
  - [x] 0 linting errors
  - [x] 0 build errors
  - [x] 95+% unit test coverage
  - [x] Clean up
  - [x] Update documentation
  - [x] Update backlog
  - [x] Update release notes

#### `POD-003` [P1-HIGH] Zero-PII Seeker Topical Interest & Theme Affinity Tracker (`lib/analytics/interest-tracker.ts`) (8 pts) [COMPLETED]
- **Description**: Track seeker's topical interests (Bhakti, Jnana, Karma, Dhyana, Vairagya, Dharma, Sant Vani) purely client-side in localStorage (v_seeker_affinity). Computes normalized affinity weights and provides personalized bedtime chapter recommendations and sleep reading lists without storing any PII.
- **Sub-tasks**:
  - [x] Auditing for implementation
  - [x] Bug hunter for finding out more bugs
  - [x] 0 linting errors
  - [x] 0 build errors
  - [x] 95+% unit test coverage
  - [x] Clean up
  - [x] Update documentation
  - [x] Update backlog
  - [x] Update release notes

#### `POD-004` [P0-CRITICAL] Chapter Bedtime Audio Player UI & Sleep Timer (`components/audio/bedtime-player.tsx`) (13 pts)
- **Description**: Build accessible, distraction-free bedtime audio player modal with verse-by-verse continuous audio playback, audio ducking during voice companion interaction, gentle volume fade-out sleep timer (15m, 30m, 45m, 60m, End of Chapter), and ambient Tanpura drone overlay.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `POD-005` [P1-HIGH] Background Audio & PWA MediaSession Lock-Screen Controls (`lib/audio/media-session.ts`) (8 pts)
- **Description**: Integrate W3C MediaSession API (`navigator.mediaSession`) for hands-free background playback with phone screen turned off in bed, displaying chapter title, book cover art, and lock-screen play/pause/skip controls.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `POD-006` [P1-HIGH] Edge / Neural Indic-TTS & Pre-Rendered Audio Pipeline (`scripts/generate_podcast_audio.py`) (13 pts)
- **Description**: Build offline batch generation pipeline utilizing neural Indic-TTS (AI4Bharat / Edge-TTS / Kokoro) to pre-render studio-grade Sanskrit recitation and vernacular chapter podcasts, caching MP3/WebM audio assets on CDN/Turso Lake for zero-latency bedtime streaming.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

## 🗺️ TIER 2: MID-TERM SCRIPTURAL & ARCHITECTURAL HORIZONS (MONTHS 2–8)

---

### 🏹 MONTH 2 (SPRINTS 3–4 / DAYS 31–60): VALMIKI RAMAYANA DEEP EXPANSION
*Target: ~8,500 verses across Bala Kanda (77 Sargas) and Ayodhya Kanda (119 Sargas) with authentic multi-scholar commentaries, interactive trail mapping, and critical edition concordance.*

#### `RAM-EXP-001` [P0-CRITICAL] Valmiki Ramayana: Bala Kanda Verse Ingestion (~2,250 Verses) (21 pts)
- **Description**: Ingest all 77 Sargas of Bala Kanda (Sage Valmiki's composition, Narada's Samkshepa Ramayana, Putrakameshti Yajna, Vishvamitra's protection, Tadaka Vadha, Mithila arrival, Shiva Dhanus breaking, Sita Kalyanam) into NVF 1.3 shards with Sanskrit Devanagari, IAST transliteration, and English/Hindi/Marathi meanings.
- **Lead Tradition**: Sage Valmiki (Root Adi Kavya), Govindaraja Bhushana Bhashya, Ralph T.H. Griffith, Gita Press
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `RAM-EXP-002` [P0-CRITICAL] Valmiki Ramayana: Ayodhya Kanda Verse Ingestion (~6,250 Verses) (21 pts)
- **Description**: Ingest all 119 Sargas of Ayodhya Kanda (Coronation preparation, Manthara's counsel, Kaikeyi's boons, Dasharatha's grief, Rama's exile, Lakshmana and Sita's departure, Shringaverapura crossing, Bharata's return and Paduka consecration at Chitrakuta) into NVF 1.3 shards.
- **Lead Tradition**: Sage Valmiki, Rama Tilaka Commentary by Rama Sharma, Mahamahopadhyaya M.N. Dutt
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `RAM-CONC-001` [P1-HIGH] Baroda Oriental Institute vs. Gita Press Concordance Resolver (8 pts)
- **Description**: Resolve text variant numbering and Sarga offsets between the Baroda Critical Edition (BCE) and Gita Press / Nirnaya Sagar editions to eliminate verse offset bugs in cross-referencing and search citations.
- **Lead Tradition**: Textual Criticism & Indological Philology
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `RAM-BOOK-002` [P1-HIGH] Kamba Ramayanam (Iramavataram) Autonomous Onboarding (Kamban, Tamil) (13 pts)
- **Description**: Onboard Kavichakravarthi Kamban's 12th-century classical Tamil masterpiece (*Kamba Ramayanam* / *Iramavataram*) as an independent canonical book across 6 Kandams (~10,000 Virutham stanzas), capturing sublime Tamil poetic grandeur with English and Sanskrit glosses.
- **Lead Tradition**: Kamban (Tamil Classical Sangam/Bhakti Heritage)
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `RAM-BOOK-003` [P1-HIGH] Adhyatma Ramayana Autonomous Onboarding (Brahmanda Purana, Advaita) (13 pts)
- **Description**: Ingest the *Adhyatma Ramayana* (from Brahmanda Purana) across 7 Kandas and ~4,200 Sanskrit verses, introducing the theological concept of *Maya Sita*, the foundational Advaita Vedanta exegesis of Rama as Non-Dual Brahman, and Sri Rama Gita.
- **Lead Tradition**: Vyasa, Advaita Vedanta, Swami Chinmayananda
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `RAM-BOOK-004` [P1-HIGH] Bhavartha Ramayana Autonomous Onboarding (Sant Eknath, Marathi) (13 pts)
- **Description**: Ingest Sant Eknath's 16th-century Marathi devotional epic *Bhavartha Ramayana* in traditional Ovi meter, celebrating the socio-spiritual empowerment and inner esoteric meaning of Sri Rama's life for Marathi seekers.
- **Lead Tradition**: Sant Eknath (Warkari Sampradaya, Paithan)
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🌊 MONTH 3 (SPRINTS 5–6 / DAYS 61–90): SRIMAD BHAGAVATA PURANA EXPANSION
*Target: ~3,200 verses across Cantos 1 through 4 with Gaudiya, Advaita, and Warkari commentary alignments and Turso LibSQL Edge Sharding.*

#### `BHAG-EXP-001` [P0-CRITICAL] Srimad Bhagavatam: Cantos 1 & 2 Ingestion (~1,200 Verses) (21 pts)
- **Description**: Ingest Canto 1 (19 chapters: Creation, Narada's past life, Parikshit's curse, Sukadeva's arrival) and Canto 2 (10 chapters: Cosmic Manifestation, Virata Rupa meditation, Chatushloki Bhagavatam) into NVF 1.3 shards with Devanagari Sanskrit, IAST, word-by-word meanings, and trilingual commentaries.
- **Lead Tradition**: Sridhara Swami (Bhavartha Dipika), Srila Prabhupada (Bhaktivedanta Purports), Sant Eknath
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `BHAG-EXP-002` [P0-CRITICAL] Srimad Bhagavatam: Cantos 3 & 4 Ingestion (~2,000 Verses) (21 pts)
- **Description**: Ingest Canto 3 (33 chapters: Vidura-Maitreya dialogue, Varaha Avatara, Kapila's Sankhya philosophy and devotion) and Canto 4 (31 chapters: Daksha Yajna, Dhruva Charitra, King Prithu, Puranjana allegory) into NVF 1.3 shards with full multi-scholar commentary layers.
- **Lead Tradition**: Kapila Deva Sankhya, Vishvanatha Chakravarti Thakura (Sarartha Darshini), Gita Press
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `TURSO-SHARD-001` [P1-HIGH] Turso LibSQL Edge Database Sharding & Cost Scaling (13 pts)
- **Description**: Implement database partitioning strategy splitting 291k+ verses across multi-tenant Turso / LibSQL edge instances by scripture category (`itihas`, `purana`, `veda`, `upanishad`) with transparent client-side query routing, connection pooling, and automated failover.
- **Lead Tradition**: Cloud Architecture & Distributed Systems
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### ⚔️ MONTH 4 (SPRINTS 7–8 / DAYS 91–120): MAHABHARATA EPIC PARVA SCALING
*Target: ~14,000 verses across Virata Parva, Udyoga Parva, and Bhishma Parva with BORI Critical Edition concordance, war formation modeling, and cross-Parva genealogical graphs.*

#### `MAHA-EXP-001` [P0-CRITICAL] Mahabharata: Virata & Udyoga Parvas Ingestion (~6,500 Verses) (21 pts)
- **Description**: Ingest Virata Parva (Pandavas' year of incognito life in Matsya Desha, Kichaka Vadha, Uttara Go-grahana) and Udyoga Parva (War preparations, Sanjaya's mission, Vidura Niti, Krishna's peace embassy, Karna-Krishna dialogue) into NVF 1.3 shards with multi-lingual commentary layers.
- **Lead Tradition**: BORI Critical Edition, Kisari Mohan Ganguli (KMG), Nilakantha Chaturdhara
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `MAHA-EXP-002` [P0-CRITICAL] Mahabharata: Bhishma Parva Complete Ingestion (~7,500 Verses) (21 pts)
- **Description**: Ingest complete Bhishma Parva (Jambu-khanda Vinirmana geography, the full 10-day battle under Bhishma's generalship, and battlefield context surrounding the Bhagavad Gita) into NVF 1.3 shards with cross-references linking to the existing 700 Gita verses.
- **Lead Tradition**: BORI Critical Edition, Mahamahopadhyaya Haridas Siddhantabagish, Gita Press
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🔥 MONTH 5 (SPRINTS 9–10 / DAYS 121–150): FOUR VEDA SAMHITAS FOUNDATION
*Target: ~3,800 mantras across Rigveda Mandala 1 and complete Samaveda with Sayanacharya bhashya, Unicode Vedic pitch accents (Svaras), and an interactive Vedic Chanting Trainer.*

#### `VEDA-RIG-001` [P0-CRITICAL] Rigveda Samhita: Mandala 1 Complete Ingestion (~2,006 Mantras) (21 pts)
- **Description**: Ingest all 191 Suktas of Rigveda Mandala 1 (Madhucchandas Agni Sukta `1.1.1` through Agastya and Dirghatamas Suktas) into NVF 1.3 with metrical Sanskrit, Pada-patha word decomposition, Rishi, Chandas (meter), Devata metadata, and Sayanacharya's Vedartha Prakasha commentary.
- **Lead Tradition**: Sayanacharya, Ralph T.H. Griffith, Max Müller, Swami Dayananda Saraswati
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `VEDA-SAMA-001` [P0-CRITICAL] Samaveda Samhita: Complete Ingestion (~1,875 Mantras) (21 pts)
- **Description**: Ingest Purvarchika (6 Prapathakas: Agneya, Aindra, Pavamana kandas) and Uttararchika (9 Prapathakas) of Samaveda into NVF 1.3 with musical notation marks, corresponding Rigvedic cross-citations, and liturgical commentaries.
- **Lead Tradition**: Jaiminiya & Kauthuma Shakhas, Sayanacharya, Griffith
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `VEDA-SVARA-001` [P1-HIGH] Unicode Vedic Accent Mark (Svara) Typography & Parser (13 pts)
- **Description**: Implement rendering and phonetic tokenizer for Vedic pitch accents: Udatta (high pitch, unmarked or vertical line above `U+0951`), Anudatta (low pitch, horizontal line below `U+0952`), and Svarita (circumflex pitch). Ensure perfect cross-browser typography on mobile and desktop viewports.
- **Lead Tradition**: Shiksha Vedanga & Vedic Phonetics
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `VEDA-LAB-001` [P1-HIGH] Interactive Vedic Chanting Trainer & Metronome Studio (13 pts)
- **Description**: Build an interactive chanting laboratory featuring real-time syllable pitch tracking, Chandas meter guides (Gayatri 24, Trishtubh 44, Anushtubh 32, Jagati 48 syllables), and audio playback synchronization for authentic Veda recitation.
- **Lead Tradition**: Saman Musical Tradition & Chandas Vedanga
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🧘 MONTH 6 (SPRINTS 11–12 / DAYS 151–180): MUKHYA UPANISHADS & COMPARATIVE DARSHANA
*Target: ~1,600 sutras/mantras across Chandogya, Brihadaranyaka, and complete Brahma Sutras with comparative Shankara/Ramanuja/Madhva bhashyas and local semantic vector embeddings.*

#### `UPA-CHAN-001` [P0-CRITICAL] Chandogya Upanishad Complete Ingestion (~628 Mantras) (21 pts)
- **Description**: Ingest all 8 Prapathakas of the Samavedic Chandogya Upanishad (Udgitha meditation, Shandilya Vidya, Samvargavidya, Satyakama Jabala, Tat Tvam Asi dialogue between Uddalaka Aruni and Shvetaketu, Dahara Vidya, and Prajapati's instruction to Indra) into NVF 1.3 shards with multi-scholar commentary layers.
- **Lead Tradition**: Adi Shankaracharya Chandogya Bhashya, Sri Ramanujacharya, Max Müller, Gita Press
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `UPA-BRIH-001` [P0-CRITICAL] Brihadaranyaka Upanishad Complete Ingestion (~435 Mantras) (21 pts)
- **Description**: Ingest all 6 Adhyayas of the Shukla Yajurvedic Brihadaranyaka Upanishad (Ashvamedha allegory, Madhu Vidya, Janaka's philosophical assembly, Gargi-Yajnavalkya debate, Maitreyi dialogue, Neti Neti doctrine, and the three Da's) into NVF 1.3 shards with classical bhashyas.
- **Lead Tradition**: Adi Shankaracharya Brihadaranyaka Bhashya, Anandagiri Tika, Swami Madhavananda
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `DAR-BRAH-001` [P0-CRITICAL] Badarayana's Brahma Sutras: All 555 Sutras with Trilateral Bhashya (21 pts)
- **Description**: Ingest all 4 Adhyayas (Samanvaya, Avirodha, Sadhana, Phala) across 16 Padas and 555 sutras of the Brahma Sutras. Layer side-by-side comparative commentaries: Advaita (Adi Shankara), Vishishtadvaita (Ramanuja's Sri Bhashya), and Dvaita (Madhvacharya's Bhashya).
- **Lead Tradition**: Prasthanatraya Vedanta (Advaita, Vishishtadvaita, Dvaita)
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `AI-VEC-001` [P1-HIGH] Cross-Scripture 768-Dimensional Local Semantic Vector Search (13 pts)
- **Description**: Generate 768-dimensional sentence transformer embeddings (`@xenova/transformers` / local ONNX runtime) across all completed Gold scriptures, enabling semantic concept retrieval (e.g. searching "surrender and grace" finds Gita 18.66, Katha 1.2.23, and Bhagavatam 1.2.11 simultaneously).
- **Lead Tradition**: Neural Retrieval & Semantic Search
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 📜 MONTH 7 (SPRINTS 13–14 / DAYS 181–210): DHARMASHASTRAS & VERNACULAR BHAKTI CLASSICS
*Target: ~9,800 verses across complete Manusmriti (12 Adhyayas), Tulsidas's Ramcharitmanas, and Sant Tukaram Maharaj's Abhanga Gatha.*

#### `DHARMA-MANU-001` [P0-CRITICAL] Manusmriti: All 12 Adhyayas Complete Ingestion (~2,694 Shlokas) (21 pts)
- **Description**: Ingest all 12 Adhyayas of Manusmriti (Cosmology, Ashrama duties, Grihastha dharma, Dietetics, Judicial procedure / 18 titles of law, Statecraft / Rajadharma, Prayaschitta penances, Transmigration of souls) into NVF 1.3 with Medhatithi's Manubhashya, Kulluka Bhatta, and Georg Bühler's translation.
- **Lead Tradition**: Dharmashastra, Medhatithi, Kulluka Bhatta, Sacred Books of the East Vol. 25
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `BHAKTI-MANAS-001` [P0-CRITICAL] Goswami Tulsidas's Ramcharitmanas Complete Ingestion (~2,600 Verses) (21 pts)
- **Description**: Ingest all 7 Kandas (Balkand, Ayodhyakand, Aranyakand, Kishkindhakand, Sundarkand, Lankakand, Uttarkand) of Goswami Tulsidas's Ramcharitmanas in authentic 16th-century Awadhi with Chaupais, Dohas, Sorthas, Chhands, and Hindi/English verse translations.
- **Lead Tradition**: Ramanandi Sampradaya, Goswami Tulsidas, Hanuman Prasad Poddar (Gita Press)
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `BHAKTI-TUKA-001` [P0-CRITICAL] Sant Tukaram Maharaj's Abhanga Gatha Ingestion (~4,500 Abhangas) (21 pts)
- **Description**: Ingest 4,500 Marathi Abhangas of Sant Tukaram Maharaj into NVF 1.3 shards with archaic 17th-century Marathi text, modern Marathi Bhavartha, English prose synthesis, and thematic categorization (Vithoba devotion, social reform, Vivek, detachment).
- **Lead Tradition**: Warkari Sampradaya, Dehu Sansthan, Sant Tukaram Gatha scholars
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `BHAKTI-LAB-001` [P1-HIGH] Awadhi & Marathi Meter Recitation Studio (13 pts)
- **Description**: Build an interactive recitation studio for Awadhi Chaupai/Doha meter and Marathi Abhanga rhythmic Ovi meter with syllable accent guides and audio singing accompaniment.
- **Lead Tradition**: Bhakti Musicology & Regional Metrics
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

### 🌿 MONTH 8 (SPRINTS 15–16 / DAYS 211–240): CLASSICAL AYURVEDA & JYOTISHA SAMHITAS
*Target: ~2,700 shlokas across Charaka Samhita, Sushruta Samhita, and Surya Siddhanta, unlocking the full potential of Diamond Tier Vaidika Vijñāna.*

#### `AYUR-CHAR-001` [P0-CRITICAL] Charaka Samhita: Sutra Sthana Ingestion (30 Chapters / ~1,200 Shlokas) (21 pts)
- **Description**: Ingest all 30 chapters of Charaka Samhita Sutra Sthana (Bhesaja, Svastha, Nirdesa, Kalpana, Roga, Yojana, and Annapana Catuskas) covering Tridosha dynamics, Dincharya daily regimen, Ritucharya seasonal adjustments, 14 non-suppressible natural urges (Vega), and dietary pharmacology.
- **Lead Tradition**: Maharshi Atreya & Agnivesha, Chakrapani Datta (Ayurveda Dipika), Dr. P.V. Sharma
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `AYUR-SUSH-001` [P0-CRITICAL] Sushruta Samhita: Sutra & Sharira Sthanas Ingestion (~1,000 Shlokas) (21 pts)
- **Description**: Ingest key chapters of Sushruta Samhita Sutra Sthana (Yantra & Shastra 121 surgical instruments, Jalaukavacharana bloodletting) and Sharira Sthana (Anatomy, 107 Marma vital points, embryology, and plastic surgery techniques / rhinoplasty) into NVF 1.3 shards.
- **Lead Tradition**: Dhanvantari Sampradaya, Dalhana (Nibandha Samgraha), K.L. Bhishagratna
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

#### `JYOT-SURYA-001` [P0-CRITICAL] Surya Siddhanta: All 14 Adhyayas Complete Ingestion (~500 Shlokas) (13 pts)
- **Description**: Ingest all 14 chapters of Surya Siddhanta (Mean planetary motions, True places of planets, Gnomon shadow & direction, Lunar & Solar eclipses, Planetary conjunctions, Heliacal risings, Astronomical instruments / Armillary sphere) into NVF 1.3 shards with mathematical calculations.
- **Lead Tradition**: Ancient Mathematical Astronomy, Rev. Ebenezer Burgess, Bapu Deva Sastri
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

## 🔬 TIER 3: DEDICATED RESEARCH SPIKES (`EPIC-RESEARCH-SPIKES`)
*Exploratory research and prototyping spikes to de-risk high-complexity architectural, philological, and technical challenges.*

### `SPIKE-RAMAYANA-CRITICAL-ED` [P1-HIGH] Baroda Oriental Institute vs. Gita Press Textual Concordance (5 pts)
- **Description**: Prototype automated concordance mapping algorithms to harmonize Sarga and verse numbering between the Baroda Critical Edition (BCE) and Gita Press across all 7 Kandas, ensuring verified citation stability.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `SPIKE-TURSO-SHARDING` [P1-HIGH] Turso LibSQL Edge Database Sharding & Multi-Region Free Tier Scaling (5 pts)
- **Description**: Benchmark database latency and storage limits across partitioned Turso LibSQL instances when scaled to 291k+ verses and 1.5M+ words, validating replication across Mumbai, Frankfurt, and Virginia regions within free tier constraints.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `SPIKE-VEDIC-SVARAS` [P1-HIGH] Unicode Vedic Accent Mark Rendering & Mobile Font Compatibility (5 pts)
- **Description**: Evaluate CSS rendering, open-type ligature substitution, and font fallback behavior (Siddhanta, Noto Sans Devanagari, Shobhika) for Vedic pitch accents across iOS Safari, Android Chrome, and Windows edge browsers.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `SPIKE-WEB-LLM-QUANT` [P2-MEDIUM] In-Browser WebLLM 4-bit Quantization Memory Footprint Benchmark (5 pts)
- **Description**: Profile GPU VRAM consumption, shader compilation time, and token generation speed of 4-bit AWQ quantized Qwen-2.5-0.5B and SmolLM-135M on mobile GPUs (Adreno, Mali, Apple Silicon A-series).
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `SPIKE-METRICAL-TTS` [P2-MEDIUM] Metrical Sanskrit Speech Synthesis Prosody Modeling (5 pts)
- **Description**: Research open-source neural TTS architectures (e.g. VITS, Piper, Kokoro) fine-tuned on classical Sanskrit metric chanting prosody (Anushtubh, Trishtubh, Mandakranta) for automated recitation audio generation.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

## 🏛️ TIER 4: LONG-TERM SOVEREIGN INFRASTRUCTURE (MONTHS 9–12+)
*Perpetual digital sovereignty, zero vendor lock-in, client-side offline PWA, and dedicated hardware hosting.*

### `PWA-001` [P1-HIGH] Full Offline Progressive Web App (PWA) with SQLite WASM (13 pts)
- **Description**: Transform Vishwa-Vani into a 100% offline-first PWA leveraging WebAssembly SQLite (`@sqlite.org/sqlite-wasm`) and Origin Private File System (OPFS), allowing seekers to download entire canonical scriptures for offline study in remote areas.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `TTS-001` [P2-MEDIUM] Multilingual Metrical Sanskrit Text-to-Speech Engine (13 pts)
- **Description**: Deploy self-hosted neural speech synthesis pipeline generating pristine audio recitation for any Sanskrit verse with accurate metrical pause, sandhi elongation, and pitch accentuation.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

### `COMM-001` [P2-MEDIUM] Distributed Scholar Peer Review & Community Annotation Framework (13 pts)
- **Description**: Design and build cryptographic scholar verification framework allowing authenticated Sanskrit acharyas and university researchers to submit scholarly errata, variant readings, and translation improvements with Git-backed pull-request workflows.
- **Sub-tasks**:
  - [ ] Auditing for implementation
  - [ ] Bug hunter for finding out more bugs
  - [ ] 0 linting errors
  - [ ] 0 build errors
  - [ ] 95+% unit test coverage
  - [ ] Clean up
  - [ ] Update documentation
  - [ ] Update backlog
  - [ ] Update release notes

---

*Tier 5 (189 `EPIC-BOOK-*` scripture epics) and Tier 6 moved to [`backlog-archive.md`](./backlog-archive.md).*
