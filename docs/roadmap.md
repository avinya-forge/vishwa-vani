# 🗺️ Vishwa-Vani: Roadmap

*Re-baselined 9 Dec 2026 after a production audit. The plan before this (12 months of 70–90-point ingestion sprints, ~8,500 verses a month) is kept in [`backlog-archive.md`](./backlog-archive.md). Every item named here is a row in the [backlog register](./backlog.md#register-9-dec-2026-92-items).*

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

- The vision says **18** canonical scriptures; the manifest lists **33** GOLD books. Which is the target?
- Which public-domain Gita translation should replace the misaligned text (CONT-001)? One candidate is K. T. Telang's 1882 *Sacred Books of the East* vol. 8; please confirm.
- Is the R0–R2 order acceptable, given it pauses feature epics that were marked P0?
