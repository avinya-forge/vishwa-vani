# 🗺️ Vishwa-Vani: Roadmap

*Re-baselined 9 Dec 2026 after a production audit. The plan before this (12 months of 70–90-point ingestion sprints, ~8,500 verses a month) is kept in [`backlog-archive.md`](./backlog-archive.md). Every item named here is a row in the [backlog register](./backlog.md#register-10-dec-2026).*

## Status (10 Dec 2026)

| Measure | Value |
|---|---|
| Stage | Alpha: live at https://www.vishwa-vani.co.uk, but it shows content known to be wrong and has open P0 security items |
| Tracked completion (v1.0, corrected vision, C1–C11 cumulative) | **45%** (5.0 of 11) |
| MVP (C1–C6) | **46%** (2.75 of 6) |
| Verdict | Focus: core corpus and provenance first |
| Method | Each capability in [`vision.md`](./vision.md) is scored 0 / 0.25 / 0.5 / 0.75 / 1 on code evidence only (0 absent; 0.25 stub or fake content; 0.5 real but not wired end to end or untested; 0.75 works with tests but has gaps; 1 done and shipped). Docs are not evidence. Content was measured on `data/3-gold` at commit `de542e8` |

### Capability scorecard

| # | Capability | Milestone | Score | Evidence | Closing backlog IDs |
|---|---|---|---|---|---|
| C1 | Reader: library → book → chapter → verse | M1 | 0.75 | `app/[text]/[chapter]/page.tsx`, `app/[text]/[chapter]/[verse]/page.tsx`, `lib/data-service.ts`; live 200. Gaps: soft 404s, no `lang` attributes, small tap targets | `REL-001`, `BUG-090`, `UX-304`, `UX-306`, `UX-307` |
| C2 | Sourced translation per verse | M1 | 0.25 | Gita: 53 distinct translations for 700 verses; no source or licence field in shards or `lib/schema.ts` | `CONT-001`, `CONT-007`, `CONT-008` |
| C3 | Attributed commentary or none | M1 | 0.5 | `lib/commentary-guard.ts` hides the 4,883 templated layers (of 6,680 layers read) at load time, tested in `__tests__/lib-commentary-guard.test.ts`; UI shows "No sourced commentary yet". Gaps: the remaining layers are not verified as the real text of the named author, 220 BBT-derived layers (`CONT-005`) are not yet removed, no provenance | `CONT-006`, `CONT-005`, `CONT-008` |
| C4 | Keyword search | M1 | 0.75 | `components/search/search-client.tsx` → `lib/lake.ts` → `app/api/lake/route.ts` (SQL `LIKE`); tests exist; no diacritic folding | `SEARCH-001` |
| C5 | Hindi and Marathi verse translations | M1 | 0.25 | `messages/{en,hi,mr}.json` cover part of the UI; verse `translation` is English only | `LANG-001` |
| C6 | Content gate in CI | M1 | 0.25 | `lib/engine/rules.ts` exists but reports 33/33 GOLD; `audit:*` scripts point at deleted files; not in `.github/workflows/ci-cd.yml` | `CONT-002`, `BUG-001`, `TEST-001` |
| C7 | Core corpus complete, completeness shown | M2 | 0.25 | 4 of 33 books complete by count; Katha 12 of about 119, Brahma Sutras 20 of about 555 | `CORE-001`, `CONT-003`, `CONT-004`, `SCOPE-001` |
| C8 | Chapter summaries ("essence") | M2 | 0.5 | `lib/chapter-summaries.ts`, `lib/speed-reader.ts`, `components/essence/adaptive-essence-reader.tsx`; `/essence/<book>` returns 404 live (fixed on a branch) | `REL-001`, `EPIC-SPEED-READER-TATTVA-SAMGRAHA`, `SPEED-004`, `AI-001` |
| C9 | Curated labs | M2 | 0.5 | `components/lab/*.tsx`, `lib/vedic-labs-registry.ts`, `__tests__/components-lab-apps*.test.ts`; unusable on `main`; factual errors found 9 Dec | `REL-001`, `LAB-007`, `LAB-008`, `LAB-006` |
| C10 | Daily verse and optional email | M2 | 0.25 | `components/home/daily-shloka.tsx` works; signups do not persist and the export is public | `SEC-017`, `SEC-017a`, `BUG-089`, `PERF-001` |
| C11 | Local bookmarks and reading progress | M2 | 0.75 | `components/shloka/reading-progress.tsx` (localStorage), `__tests__/components-reading-progress.test.tsx`; no page that lists bookmarks | `UX-309` |
| V1 | Semantic search with citations | M3 | 0.25 | `lib/semantic-search.worker.ts` is a mock | `AI-VEC-001` |
| V2 | Audio narration | M3 | 0.5 | `components/audio/bedtime-player.tsx` wired (Web Speech); `lib/audio/voice-host.ts` unused | `POD-004`, `POD-005`, `POD-006` |
| V3 | More books through the gate | M3 | 0.25 | 29 excerpt books; pipeline in `lib/engine/` | `BOOK-NEXT`, R4 book items |
| V4 | Community corrections with review | M3 | 0.25 | `components/shloka/suggest-edit-modal.tsx` saves to localStorage only | `UX-308`, `COMM-001` |
| V5 | Knowledge views from cited verses | M3 | 0.5 | `lib/vedic-science.ts`, `app/knowledge/page.tsx`, `data/knowledge_tokens.json`; no source per fact | `KG-001` |

### Milestones

| Milestone | Goal | Exit criteria (all must be true, checked on the live site) | Releases it contains |
|---|---|---|---|
| **M1 MVP** | The four core books are correct, sourced and safe to read | Every R0 and R1 exit criterion; 0 templated or placeholder layers shown; every Gita, Yoga Sutras, Isha and Kena verse shows a sourced translation with provenance; excerpt books are labelled; the content gate runs in CI | R0, R1, and the M1 items of R2 (`CONT-003`, `CONT-004`, `SEC-021`) |
| **M2 v1.0** | A complete core corpus with the study features working on it | 11 principal Upanishads and Brahma Sutras pass the gate; FTS search; hi/mr translations or a clear "not available"; about 15 reviewed labs; email signups persist outside `public/`; `/vedic-lake.db` returns 404 | Rest of R2; R3 items `EPIC-SPEED-READER-TATTVA-SAMGRAHA`, `EPIC-VEDIC-LABS-STUDIO-REFACTOR`, `POD-004`, `PWA-001`; R4 items `UPA-CHAN-001`, `UPA-BRIH-001`, `DAR-BRAH-001` |
| **M3 Vision** | Add depth and new ways to read | Each new book passes the gate before it is listed; semantic search cites verses; audio narration verified on mobile | Rest of R3 and R4; Later |

Mapping from releases: **R0 + R1 → M1**. **R2 → M1** (content re-baseline) **and M2** (storage, Vedic accents). **R3 → M2** (summaries, labs, audio player, PWA) **and M3** (LLM chat, podcast pipeline). **R4 → M2** (core corpus books) **and M3** (all other books). Items removed on 10 Dec 2026 are listed in [`backlog-archive.md`](./backlog-archive.md#removed-10-dec-2026-vision-alignment).

## Where we are (9 Dec 2026)

| Measure | Value | Source |
|---|---|---|
| Live site | https://www.vishwa-vani.co.uk (Vercel, `fra1`, manual deploy) | `vercel.json`, CI/CD workflow |
| Books marked GOLD | 33 | `data/manifest.json` |
| Verses in GOLD shards | 1,388 (vision: ~291,000 across 18 canonical scriptures) | content audit |
| Bhagavad Gita verses with a translation of their own | 46 of 700 (the other 654 share 53 strings; the 46 are not yet verified) | content audit (CONT-001) |
| Tests on `main` | 83 suites, 466 tests, lint and tsc clean (but see BUG-002, BUG-088) | `npm run verify` |
| Open P0 items | 7 | register |

The vision promises "zero hallucinations". Today the most-read book shows the wrong translation on 93% of its verses, and the quality gate does not notice. So the order is: **safety, then correctness, then depth, then features, then more books.**

## Releases

| Release | Goal | Exit criteria (all must be true) | Items |
|---|---|---|---|
| **R0 Stabilise** (now, ~1 week) | Nobody can misuse the live site and nobody sees content we know is wrong | Admin/export/engine URLs 404; Next.js ≥ 16.4.5; bare domain serves a valid certificate; wrong Gita translations hidden or replaced; subscriber table out of `public/` | SEC-017, SEC-017a, BUG-089, SEC-018, OPS-001, CONT-001, CONT-002, BUG-002 |
| **R1 Trust** (Jan 2027) | Every feature that looks like it works does work, and CI proves it | Feedback reaches GitHub; 0 internal 404s; tests leave `git status` clean; rate limits hold on Vercel; security workflow required on `main`; Playwright smoke test runs on every preview | BUG-086, BUG-087, BUG-088, SEC-019, SEC-020, UX-304, UX-305, UX-306, OPS-002, BUG-001, DOC-001, TEST-COV-* |
| **R2 Depth** (Feb–Mar 2027) | "GOLD" means a complete, verified book | Written per-book depth targets; duplicate shards removed; subscriber/user data in Turso or KV; Vedic accent rendering decided | CONT-003, CONT-004, SPIKE-TURSO-SHARDING, TURSO-SHARD-001, SPIKE-VEDIC-SVARAS, SPIKE-RAMAYANA-CRITICAL-ED, SEC-021 |
| **R3 Experience** (Q2 2027) | Features from Tier 1, built on verified content | Each epic ships behind a flag with tests; podcast items marked "Done? (verify)" checked in production first | EPIC-LOCAL-LLM-CHAT-SEARCH, EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA (POD-*), EPIC-VEDIC-LABS-STUDIO-REFACTOR, EPIC-SPEED-READER-TATTVA-SAMGRAHA, EPIC-AUTH-ZERO-PII-2FA, PWA-001 |
| **R4 Expansion** (H2 2027 onward) | Add books, one at a time, each passing the CONT-002 gate before it is listed | A book is listed only when the gate passes; one book in flight at a time | RAM-*, BHAG-*, MAHA-*, VEDA-*, UPA-*, DAR-*, DHARMA-*, BHAKTI-*, AYUR-*, JYOT-*, AI-VEC-001 |
| **Later** | Not scheduled | Revisit when Vercel Hobby limits are reached | OCI-001, OCI-002, TTS-001, COMM-001 |

## Rules for changing this roadmap

1. A new idea becomes a register row first, with a priority and a release.
2. Nothing moves into an earlier release unless something of equal size moves out.
3. A release closes only when its exit criteria are checked on the live site, not just in tests.

## Open questions for the owner

- The vision says **18** canonical scriptures; the manifest lists **33** GOLD books. Which is the target? (10 Dec 2026: the rewritten [vision](./vision.md) proposes a 4-book MVP corpus and 12 more books for v1.0; please confirm.)
- Hide all templated and unsourced commentary on the live site now, before replacements exist (`CONT-006`)? Recommended: yes.
- Which public-domain Gita translation should replace the misaligned text (CONT-001)? One candidate is K. T. Telang's 1882 *Sacred Books of the East* vol. 8; please confirm.
- Is the R0–R2 order acceptable, given it pauses feature epics that were marked P0?
