# 📖 Vishwa-Vani: Backlog

One register of every open item, ranked. **Roadmap:** [`docs/roadmap.md`](./roadmap.md) (releases R0–R4). **Archive:** [`docs/backlog-archive.md`](./backlog-archive.md) (189 templated scripture epics and the superseded 12-month plan, moved unchanged on 9 Dec 2026).

**How to use it**
- Work top to bottom: everything in R0 before R1, and so on. No P2/P3 feature work while any P0 is open.
- `Pri`: P0 = users or data at risk now; P1 = broken feature or needed for the release; P2 = planned; P3 = nice to have. `(was Px)` shows the priority before the 9 Dec 2026 re-baseline, so it can be reverted.
- `Status` "Done? (verify)" means every sub-task box is ticked but nobody has checked the result in production.
- A new item gets a row here first, with a "Done when" in its detail section. IDs are permanent (code comments cite them, e.g. `BUG-066`).
- Regenerate the table after editing details: `python3 -I vv_register.py .` (script in `nyaya-pramanas/plans` → `avinya-forge/vishwa-vani/scripts/`).

## Register (9 Dec 2026, 96 items)

| ID | Item | Pri | Status | Target | Evidence |
|---|---|---|---|---|---|
| `SEC-017` | Lock operator endpoints | P0 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R0 Stabilise | see NOW details below |
| `SEC-017a` | Subscriber data lives in a public file | P0 | Not started | R0 Stabilise | see NOW details below |
| `BUG-089` | Newsletter signups probably do not persist in production | P0 | Not started | R0 Stabilise | see NOW details below |
| `SEC-018` | Upgrade Next.js 16.3.8 → ≥ 16.4.5 | P0 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R0 Stabilise | see NOW details below |
| `OPS-001` | Bare domain serves the wrong TLS certificate | P0 | Not started | R0 Stabilise | see NOW details below |
| `CONT-001` | Bhagavad Gita translations do not match their verses | P0 | Not started | R0 Stabilise | see NOW details below |
| `CONT-005` | Copyrighted text, wrongly attributed, in Gita commentaries | P0 | Not started | R0 Stabilise | see NOW details below |
| `CONT-002` | Make the GOLD gate catch content errors, and run it in CI | P0 | Not started | R0 Stabilise | see NOW details below |
| `BUG-086` | Feedback and commentary ratings never arrive | P1 | Not started | R1 Trust | see NOW details below |
| `BUG-087` | Every `/essence/<book>` and `/tattvas/<book>` page returns 404 | P1 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R1 Trust | see NOW details below |
| `BUG-002` | Engine tests rewrite `data/manifest.json` | P1 | Fix ready: branch `fix/prod-stabilise-2026-12-09` | R0 Stabilise | see NOW details below |
| `BUG-088` | Newsletter tests insert fake subscribers into the shipped DB | P1 | Not started | R1 Trust | see NOW details below |
| `BUG-090` | Unknown book or chapter URLs return 200 with a wrong title | P1 | Not started | R1 Trust | see NOW details below |
| `LAB-007` | Decide the three overlapping lab pairs | P1 | Not started | R1 Trust | see NOW details below |
| `UX-307` | Header verse counter shows 0 without JavaScript | P1 | Not started | R1 Trust | see NOW details below |
| `SEC-019` | Rate limiting does not work on Vercel | P1 | Not started | R1 Trust | see NOW details below |
| `SEC-020` | Harden CI and turn on GitHub secret scanning | P1 | Not started | R1 Trust | see NOW details below |
| `UX-304` | Mobile tap targets and page titles | P1 | Not started | R1 Trust | see NOW details below |
| `UX-305` | Saffron text fails contrast; design docs disagree with code | P1 | Not started | R1 Trust | see NOW details below |
| `UX-306` | Devanagari and IAST lack `lang` attributes | P1 | Not started | R1 Trust | see NOW details below |
| `OPS-002` | Continuous live verification | P1 | Not started | R1 Trust | see NOW details below |
| `SEC-021` | Allow-list scripture slugs against the manifest before building file paths | P3 | Not started | R2 Depth | `lib/data-service.ts:183` |
| `CONT-003` | Re-baseline GOLD: 4 of 33 books are complete, 29 are samples labelled 100%; record real completeness per edition | P1 | Not started | R2 Depth | `scripts/content_audit.py` in plans repo |
| `CONT-004` | Orphan and mis-numbered shards: garuda 1-2.json, bhagavata canto-* placeholders, chapterless shards, Gita manifest 701 (duplicate copies removed on `fix/prod-stabilise-2026-12-09`) | P2 | Not started | R2 Depth | audit 9 Dec 2026 |
| `DOC-001` | One version number: README badge v1.3.0, package.json 1.1.0, release notes 1.9.0 | P3 | Not started | R1 Trust | `README.md`, `package.json` |
| `BUG-001` | Content-integrity audit pipeline is dead: `scripts/audit_gold.js`, `audit_multilang.js`,… | P1 | Not started (folded into CONT-002) | R1 Trust | `scripts/audit_gold.js` missing; `audit_multilang.js` missing; `audit_standards.js` missing |
| `TEST-COV-001` | Unit Test Coverage: `components/shloka/study-client.tsx` | P2 (was P0) | Not started | R1 Trust | `components/shloka/study-client.tsx` exists |
| `TEST-COV-003` | Unit Test Coverage: Multi-Scholar Philosophical Synthesis Route | P2 (was P1) | Not started | R1 Trust |  |
| `TEST-COV-004` | Unit Test Coverage: Server Lake SQLite Edge Provider | P2 (was P1) | Not started | R1 Trust |  |
| `TEST-COV-005` | Unit Test Coverage: Search Client & Multi-Scripture Filtering | P2 (was P1) | Not started | R1 Trust |  |
| `TEST-COV-006` | Unit Test Coverage: Native Vedic Format (NVF 1.3) Parser Helpers | P2 (was P1) | Not started | R1 Trust |  |
| `EPIC-LOCAL-LLM-CHAT-SEARCH` | Epic: local llm chat search | P2 (was P0) | Not started | R3 Experience |  |
| `LLM-001` | WebGPU In-Browser Inference Engine | P2 (was P0) | Not started | R3 Experience |  |
| `LLM-002` | Vedic Saṁvāda Conversational UI | P2 (was P1) | Not started | R3 Experience |  |
| `LLM-003` | Decoupled Edge API & Token-Bucket Rate Limiter | P2 (was P1) | Not started | R3 Experience |  |
| `LLM-004` | Concurrency & Load Benchmark Suite | P2 (was P1) | Not started | R3 Experience |  |
| `EPIC-VEDIC-LABS-STUDIO-REFACTOR` | Epic: vedic labs studio refactor | P2 (was P1) | Not started | R3 Experience |  |
| `LAB-004` | Scripture Companion Extraction for 25 Canonical Scriptures | P2 (was P1) | Not started | R3 Experience |  |
| `LAB-006` | Vedic Labs Category Grouping & Performance Lazy-Loading | P2 | Not started | R3 Experience |  |
| `EPIC-SPEED-READER-TATTVA-SAMGRAHA` | Epic: speed reader tattva samgraha | P2 (was P1) | Not started | R3 Experience |  |
| `SPEED-004` | Offline Distillation CLI Pipeline | P2 (was P1) | Not started | R3 Experience | `scripts/distill_tattva_samgraha.py` missing |
| `EPIC-AUTH-ZERO-PII-2FA` | Epic: auth zero pii 2fa | P2 (was P0) | Not started | R3 Experience |  |
| `AUTH-004` | User Profile & Encrypted Cloud Bookmark Sync | P2 (was P1) | Not started | R3 Experience | `components/auth/user-sync-drawer.tsx` missing |
| `EPIC-BEDTIME-PODCAST-AND-VOICE-SAMVADA` | Epic: bedtime podcast and voice samvada | P2 (was P0) | Not started | R3 Experience |  |
| `POD-001` | Chapter-Level Bedtime Scripture Podcast Narration Engine | P2 (was P0) | Done? (verify) | R3 Experience | `lib/audio/podcast-engine.ts` exists |
| `POD-002` | Hierarchical Dual-Context RAG Voice Companion Host | P2 (was P0) | Done? (verify) | R3 Experience | `lib/audio/voice-host.ts` exists |
| `POD-003` | Zero-PII Seeker Topical Interest & Theme Affinity Tracker | P2 (was P1) | Done? (verify) | R3 Experience | `lib/analytics/interest-tracker.ts` exists |
| `POD-004` | Chapter Bedtime Audio Player UI & Sleep Timer | P2 (was P0) | Not started | R3 Experience | `components/audio/bedtime-player.tsx` exists |
| `POD-005` | Background Audio & PWA MediaSession Lock-Screen Controls | P2 (was P1) | Not started | R3 Experience | `lib/audio/media-session.ts` missing |
| `POD-006` | Edge / Neural Indic-TTS & Pre-Rendered Audio Pipeline | P2 (was P1) | Not started | R3 Experience | `scripts/generate_podcast_audio.py` missing |
| `RAM-EXP-001` | Valmiki Ramayana: Bala Kanda Verse Ingestion (~2,250 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `RAM-EXP-002` | Valmiki Ramayana: Ayodhya Kanda Verse Ingestion (~6,250 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `RAM-GEO-001` | Interactive Ayodhya-to-Lanka Sacred Trail Geospatial Explorer | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-CONC-001` | Baroda Oriental Institute vs. Gita Press Concordance Resolver | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-DIA-001` | Diamond Science Extraction: Ramayana Archaeoastronomy & Botany | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-002` | Kamba Ramayanam (Iramavataram) Autonomous Onboarding (Kamban, Tamil) | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-003` | Adhyatma Ramayana Autonomous Onboarding (Brahmanda Purana, Advaita) | P2 (was P1) | Not started | R4 Expansion |  |
| `RAM-BOOK-004` | Bhavartha Ramayana Autonomous Onboarding (Sant Eknath, Marathi) | P2 (was P1) | Not started | R4 Expansion |  |
| `BHAG-EXP-001` | Srimad Bhagavatam: Cantos 1 & 2 Ingestion (~1,200 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAG-EXP-002` | Srimad Bhagavatam: Cantos 3 & 4 Ingestion (~2,000 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAG-LAB-001` | Navadha Bhakti & Sankhya Cosmology Visual Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `TURSO-SHARD-001` | Turso LibSQL Edge Database Sharding & Cost Scaling | P1 | Not started | R2 Depth |  |
| `BHAG-DIA-001` | Diamond Science Extraction: Embryology & Cosmic Cycles | P2 (was P1) | Not started | R4 Expansion |  |
| `MAHA-EXP-001` | Mahabharata: Virata & Udyoga Parvas Ingestion (~6,500 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `MAHA-EXP-002` | Mahabharata: Bhishma Parva Complete Ingestion (~7,500 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `MAHA-LAB-001` | Kurukshetra Akshauhini & Vyuha Tactical Formation Lab | P2 (was P1) | Not started | R4 Expansion |  |
| `MAHA-GRAPH-001` | Cross-Parva Genealogical Graph & Historical Timeline Engine | P2 (was P1) | Not started | R4 Expansion |  |
| `MAHA-DIA-001` | Diamond Science Extraction: Kurukshetra Eclipses & Statecraft | P2 (was P1) | Not started | R4 Expansion |  |
| `VEDA-RIG-001` | Rigveda Samhita: Mandala 1 Complete Ingestion (~2,006 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `VEDA-SAMA-001` | Samaveda Samhita: Complete Ingestion (~1,875 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `VEDA-SVARA-001` | Unicode Vedic Accent Mark (Svara) Typography & Parser | P2 (was P1) | Not started | R4 Expansion |  |
| `VEDA-LAB-001` | Interactive Vedic Chanting Trainer & Metronome Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `VEDA-DIA-001` | Diamond Science Extraction: Vedic Cosmology & Hymn Physics | P2 (was P1) | Not started | R4 Expansion |  |
| `UPA-CHAN-001` | Chandogya Upanishad Complete Ingestion (~628 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `UPA-BRIH-001` | Brihadaranyaka Upanishad Complete Ingestion (~435 Mantras) | P2 (was P0) | Not started | R4 Expansion |  |
| `DAR-BRAH-001` | Badarayana's Brahma Sutras: All 555 Sutras with Trilateral Bhashya | P2 (was P0) | Not started | R4 Expansion |  |
| `AI-VEC-001` | Cross-Scripture 768-Dimensional Local Semantic Vector Search | P2 (was P1) | Not started | R4 Expansion |  |
| `DAR-DIA-001` | Diamond Science Extraction: Epistemology & Quantum Consciousness | P2 (was P1) | Not started | R4 Expansion |  |
| `DHARMA-MANU-001` | Manusmriti: All 12 Adhyayas Complete Ingestion (~2,694 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-MANAS-001` | Goswami Tulsidas's Ramcharitmanas Complete Ingestion (~2,600 Verses) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-TUKA-001` | Sant Tukaram Maharaj's Abhanga Gatha Ingestion (~4,500 Abhangas) | P2 (was P0) | Not started | R4 Expansion |  |
| `BHAKTI-LAB-001` | Awadhi & Marathi Meter Recitation Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `AYUR-CHAR-001` | Charaka Samhita: Sutra Sthana Ingestion (30 Chapters / ~1,200 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `AYUR-SUSH-001` | Sushruta Samhita: Sutra & Sharira Sthanas Ingestion (~1,000 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `JYOT-SURYA-001` | Surya Siddhanta: All 14 Adhyayas Complete Ingestion (~500 Shlokas) | P2 (was P0) | Not started | R4 Expansion |  |
| `AYUR-LAB-001` | Vaidika Vijñāna Empirical Simulator & Prakriti Diagnostic Studio | P2 (was P1) | Not started | R4 Expansion |  |
| `SPIKE-RAMAYANA-CRITICAL-ED` | Baroda Oriental Institute vs. Gita Press Textual Concordance | P2 (was P1) | Not started | R2 Depth |  |
| `SPIKE-TURSO-SHARDING` | Turso LibSQL Edge Database Sharding & Multi-Region Free Tier Scaling | P1 | Not started | R2 Depth |  |
| `SPIKE-VEDIC-SVARAS` | Unicode Vedic Accent Mark Rendering & Mobile Font Compatibility | P2 (was P1) | Not started | R2 Depth |  |
| `SPIKE-WEB-LLM-QUANT` | In-Browser WebLLM 4-bit Quantization Memory Footprint Benchmark | P3 (was P2) | Not started | R3 Experience |  |
| `SPIKE-METRICAL-TTS` | Metrical Sanskrit Speech Synthesis Prosody Modeling | P3 (was P2) | Not started | R3 Experience |  |
| `OCI-001` | Oracle Cloud Always-Free ARM Sovereign Metal Provisioning | P3 (was P1) | Not started | Later |  |
| `OCI-002` | Dockerized PostgreSQL + pgvector Sovereign Deployment | P3 (was P1) | Not started | Later |  |
| `PWA-001` | Full Offline Progressive Web App (PWA) with SQLite WASM | P2 (was P1) | Not started | R3 Experience |  |
| `TTS-001` | Multilingual Metrical Sanskrit Text-to-Speech Engine | P3 (was P2) | Not started | Later |  |
| `COMM-001` | Distributed Scholar Peer Review & Community Annotation Framework | P3 (was P2) | Not started | Later |  |

# Item details
## 🎯 NOW: Curated Priority List (9 Dec 2026)
*Ranked by risk to users of the live site (https://www.vishwa-vani.co.uk). Every item below was observed on production or in a clean checkout of `main` on 9 Dec 2026; evidence is quoted. Work this list top to bottom before any item in Tiers 1–5. Priorities are AI-suggested: please confirm. Full audit: `nyaya-pramanas/plans` → `avinya-forge/vishwa-vani/2026-12-09-backlog-curation.md`.*

### P0: production is exposing data or showing wrong scripture (this week)

- [ ] **`SEC-017` Lock operator endpoints.** `GET /api/newsletter/export` returns HTTP 200 with every subscriber record to anyone (the 41 rows today are test data at `@example.com`/`@vedic.org`, but any real signup would be exposed). `GET/POST /api/engine/onboard` (runs the engine, and Gemini when a key is set) and `/admin` (the engine console) are also public. *Fix ready on branch `fix/sec-lock-admin-endpoints`* (fails closed: 404 unless `Authorization: Bearer $ADMIN_API_TOKEN` matches; `/admin` hidden unless `ENABLE_ADMIN_CONSOLE=true`). **Done when:** merged and deployed (merging does not deploy: run the CI/CD workflow with `deploy_to_vercel=true`); the three URLs return 404. Set `ADMIN_API_TOKEN` later, only if you need the export or console.
- [ ] **`SEC-017a` Subscriber data lives in a public file.** The `subscribers` table is inside `public/vedic-lake.db`, which is committed to this public repo and downloadable from production at `/vedic-lake.db` (HTTP 206, 89 MB). Current `main` holds only test rows; the 24 earlier versions of the DB in git history were not checked. **Done when:** subscribers are stored outside `public/` and outside git (e.g. Turso or KV), the table is dropped from the shipped DB, and every historical DB version is checked for real emails. If any are found, record a UK GDPR breach assessment (ICO: 72 hours from awareness).
- [ ] **`BUG-089` Newsletter signups probably do not persist in production.** `/api/health` reports `mode: local-sqlite`, so `addSubscriber` writes to the bundled DB on Vercel's read-only, per-instance filesystem. **Done when:** a signup on a preview deploy is still readable after a redeploy (fixed together with SEC-017a's storage move).
- [ ] **`SEC-018` Upgrade Next.js 16.3.8 → ≥ 16.4.5.** osv-scanner lists 9 advisories: two are unauthenticated RCE fixed in 16.4.1 (GHSA-2464-fhr4-w9xw in the Image Optimization API, CVSS 9.5, and `/_next/image` answers 200 in production; GHSA-673q-mjm6-r5xr, 9.5), plus GHSA-p3m5-59mp-jv5r (DoS, 16.4.1) and six fixed in 16.4.5 (SVG bypass, cookie exposure, cache disclosure). Also bump `handlebars` → 4.7.10 (9.8), `undici`, `ws`, `sharp` (`npm audit fix`). Bump `zod` → 4.6.6 in the same PR. **Done when:** `osv-scanner scan source -r .` shows no critical advisories in runtime dependencies.
- [ ] **`OPS-001` Bare domain serves the wrong TLS certificate.** `https://vishwa-vani.co.uk` presents a certificate for `www.vishwa-vani.co.uk` only, so browsers show a security warning. `sitemap.xml`, `robots.txt`, `og:url` and `NEXT_PUBLIC_SITE_URL` all point at the bare domain. **Done when:** the bare domain is added in Vercel (certificate issued) with a 308 redirect to `www`, or the canonical URL changes to `www`; `curl https://vishwa-vani.co.uk/` succeeds without `-k`.
- [ ] **`CONT-001` Bhagavad Gita translations do not match their verses.** In `data/3-gold/bhagavad-gita`, 654 of 700 verses (93%) share 53 translation strings. One sentence ("Therefore, at all times remember Me and fight…") is attached to 105 verses. Live: 1.9 shows that sentence; 13.1 is Arjuna's question but shows "The Blessed Lord said: Renunciation of action…" (5.2). This breaks the vision's "zero hallucinations" promise. **Done when:** every misaligned translation is replaced from a verified public-domain source, or hidden behind a "translation pending" label, and there are 0 duplicate translations across different verses.
- [ ] **`CONT-005` Copyrighted text, wrongly attributed, in Gita commentaries.** 220 commentary layers labelled Sant Dnyaneshwar across 89 verses (88 hi, 88 mr, 44 en) quote the *Bhagavad-gita As It Is* translation and word glosses ("śrī-bhagavān uvāca — the Supreme Personality of Godhead said; idam — this"); the `verse-guna-analyzer` lab paraphrases the same translation. **Done when:** these layers are removed or replaced with public-domain or own text, and a CI check rejects the phrases. Evidence: `plans/avinya-forge/vishwa-vani/2026-12-09-ui-labs-books-audit.md`.
- [ ] **`CONT-002` Make the GOLD gate catch content errors, and run it in CI.** `npm run audit:engine` reports "33/33 meet Gold" despite CONT-001. Add checks for duplicate translations, speaker mismatch, placeholder text, empty `original`, and shard count vs manifest. Current hits: 12 placeholder texts (bhagavata-purana 1.1), 2 empty originals (garuda-purana, chapter `None`), 5 count mismatches (bhagavad-gita 700 vs 701, bhagavata-purana 19 vs 13, garuda-purana 28 vs 20, dasbodh 40 vs 20 and skanda-purana 14 vs 7, both from duplicate shards). Point the dead `audit:*` scripts at the engine (closes **BUG-001**). **Done when:** CI fails on any of these checks.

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

### `TEST-COV-001` [P0-CRITICAL] Unit Test Coverage: `components/shloka/study-client.tsx` (8 pts)
- **Description**: Expand branch and interaction unit test coverage for the primary reading canvas from current baseline to >=95%, covering scholar switching, commentary tabs, audio player controls, font scaling, translation toggle, and ADR-008 empirical knowledge token badges.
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

### `TEST-COV-003` [P1-HIGH] Unit Test Coverage: Multi-Scholar Philosophical Synthesis Route (5 pts)
- **Description**: Expand API unit and integration tests for `app/api/synthesize/route.ts` from 56.8% to >=95%, covering streaming response chunks, scholar persona prompt construction, fallback models, rate limit errors, and invalid payload handling.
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

### `TEST-COV-004` [P1-HIGH] Unit Test Coverage: Server Lake SQLite Edge Provider (5 pts)
- **Description**: Expand edge/node SQLite database query tests in `lib/server-lake.ts` from 50.9% to >=95%, validating error handling for uninitialized databases, parameterized SQL injection safety, composite verse queries, and knowledge token retrievals.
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

### `TEST-COV-005` [P1-HIGH] Unit Test Coverage: Search Client & Multi-Scripture Filtering (5 pts)
- **Description**: Authored comprehensive UI tests for `components/search/search-client.tsx` testing debounced keyword input, multi-scripture faceted filters, language selectors, pagination, empty state recovery, and deep-link routing.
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

### `TEST-COV-006` [P1-HIGH] Unit Test Coverage: Native Vedic Format (NVF 1.3) Parser Helpers (5 pts)
- **Description**: Expand test suites for `lib/nvf.ts` from 4.5% to >=95%, verifying schema validation, author normalization, linguistic layer extraction, IAST transliteration verification, and malformed shard repair.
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

#### `LLM-003` [P1-HIGH] Decoupled Edge API & Token-Bucket Rate Limiter (8 pts)
- **Description**: Host Ollama/vLLM on an Oracle Cloud Always-Free ARM instance (24GB RAM) with Redis/in-memory token-bucket concurrency queue for low-spec devices lacking WebGPU hardware, capping compute utilization safely.
- **Lead Tradition**: Sovereign Infrastructure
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

#### `LLM-004` [P1-HIGH] Concurrency & Load Benchmark Suite (5 pts)
- **Description**: Formulate load tests simulating 100+ concurrent queries against the edge gateway to verify p95 latency < 1.5s and validate circuit breaker protection against server OOM crashes.
- **Lead Tradition**: Systems Reliability Engineering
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

### 🛡️ EPIC-AUTH-ZERO-PII-2FA [P0-CRITICAL / ACTIVE]
*Zero-PII Social OAuth Authentication Gateway, RFC 6238 TOTP Two-Factor Security, and Encrypted Cloud Sync.*

#### `AUTH-004` [P1-HIGH] User Profile & Encrypted Cloud Bookmark Sync (`components/auth/user-sync-drawer.tsx`) (8 pts)
- **Description**: Build user drawer allowing seamless synchronization of bookmarks, highlights, reading progress, and scholar preferences to encrypted database storage, with one-click instantaneous account deletion (GDPR/CCPA "Right to be Forgotten").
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

#### `RAM-GEO-001` [P1-HIGH] Interactive Ayodhya-to-Lanka Sacred Trail Geospatial Explorer (`/ramayana/trail`) (13 pts)
- **Description**: Build an interactive GIS map plotting Sri Rama's journey: Ayodhya $\to$ Shringaverapura $\to$ Prayagraj $\to$ Chitrakuta $\to$ Dandakaranya $\to$ Panchavati $\to$ Kishkindha $\to$ Rameshwaram $\to$ Lanka. Overlay archaeological GPS coordinates, river crossings, botanical references, and direct verse citations.
- **Lead Tradition**: Sacred Geography & Archaeo-Historical Topography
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

#### `RAM-DIA-001` [P1-HIGH] Diamond Science Extraction: Ramayana Archaeoastronomy & Botany (8 pts)
- **Description**: Extract 20+ empirical knowledge tokens from Bala and Ayodhya Kandas covering planetary configurations (e.g. Sri Rama's birth chart in Chaitra Shukla Navami, 5 exalted planets), ancient metallurgy (Ayas, Suvarna), and Dandakaranya medicinal flora.
- **Lead Tradition**: Archaeoastronomy & Ethnobotany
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

#### `BHAG-LAB-001` [P1-HIGH] Navadha Bhakti & Sankhya Cosmology Visual Studio (13 pts)
- **Description**: Build an interactive studio exploring the 9 limbs of devotion (*Shravanam, Kirtanam, Smaranam, Pada-sevanam, Archanam, Vandanam, Dasyam, Sakhyam, Atma-nivedanam*) and Kapila's 24 Tattva cosmological evolution tree from Prakriti to gross elements.
- **Lead Tradition**: Gaudiya & Bhagavata Darshana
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

#### `BHAG-DIA-001` [P1-HIGH] Diamond Science Extraction: Embryology & Cosmic Cycles (8 pts)
- **Description**: Extract 15+ empirical knowledge tokens from Bhagavatam Canto 3 on human embryology (garbha-avstha month-by-month fetal development) and universal time calculations (Truti to Mahayuga and Kalpa).
- **Lead Tradition**: Ancient Embryology & Chronometry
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

#### `MAHA-LAB-001` [P1-HIGH] Kurukshetra Akshauhini & Vyuha Tactical Formation Lab (13 pts)
- **Description**: Build an interactive mathematical and tactical simulation visualizing ancient war formations: Krauncha Vyuha (Heron), Garuda Vyuha (Eagle), Mandala Vyuha (Circular), Padma / Chakra Vyuha (Lotus Wheel), calculating troop densities (1 Akshauhini = 21,870 chariots, 21,870 elephants, 65,610 horses, 109,350 infantry).
- **Lead Tradition**: Dhanurveda & Ancient Military Science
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

#### `MAHA-GRAPH-001` [P1-HIGH] Cross-Parva Genealogical Graph & Historical Timeline Engine (13 pts)
- **Description**: Build a dynamic D3/SVG node graph charting the complete Lunar Dynasty (Chandra Vamsha: Yayati $\to$ Puru $\to$ Bharata $\to$ Shantanu $\to$ Pandavas/Kauravas) with kinship relations, curses, boons, and timeline events spanning all 18 Parvas.
- **Lead Tradition**: Vamshavali & Itihasa Chronology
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

#### `MAHA-DIA-001` [P1-HIGH] Diamond Science Extraction: Kurukshetra Eclipses & Statecraft (8 pts)
- **Description**: Extract 15+ empirical knowledge tokens from Udyoga and Bhishma Parvas on the 13-day solar-lunar eclipse pair (Trayodashi solar eclipse), comet sightings, and Vidura Niti statecraft / diplomatic principles.
- **Lead Tradition**: Archaeoastronomy & Rajaniti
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

#### `VEDA-DIA-001` [P1-HIGH] Diamond Science Extraction: Vedic Cosmology & Hymn Physics (8 pts)
- **Description**: Extract 15+ empirical knowledge tokens from Rigveda Mandala 1 covering solar rays (Sapta Haritah / 7 colors of sunlight), hydrology and evaporation cycle, and atomic vibration in cosmic space.
- **Lead Tradition**: Vedic Physics & Heliophysics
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

#### `DAR-DIA-001` [P1-HIGH] Diamond Science Extraction: Epistemology & Quantum Consciousness (8 pts)
- **Description**: Extract 15+ empirical knowledge tokens from Chandogya, Brihadaranyaka, and Brahma Sutras on Vedic epistemology (Pramana theory: Pratyaksha, Anumana, Shabda), non-local consciousness, and subtle energy circulation (Nadis & Pranas).
- **Lead Tradition**: Epistemology (Pramana Shastra) & Cognitive Neurophilosophy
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

#### `AYUR-LAB-001` [P1-HIGH] Vaidika Vijñāna Empirical Simulator & Prakriti Diagnostic Studio (13 pts)
- **Description**: Build an interactive scientific workbench featuring: (1) Prakriti Tridosha diagnostic calculator with dietetic recommendations based on Charaka Sutra 5–6; (2) Marma points interactive 3D anatomy viewer based on Sushruta Sharira 6; (3) Surya Siddhanta celestial ephemeris computing planetary positions using classical trigonometric formulas.
- **Lead Tradition**: Systems Biology, Surgical Anatomy, and Mathematical Astronomy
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

### `OCI-001` [P1-HIGH] Oracle Cloud Always-Free ARM Sovereign Metal Provisioning (8 pts)
- **Description**: Provision and harden 4-core Ampere Altra ARM compute instance with 24GB RAM and 200GB NVMe storage under Oracle Cloud Always Free tier, configuring UFW, fail2ban, Docker, and reverse proxy with automated SSL.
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

### `OCI-002` [P1-HIGH] Dockerized PostgreSQL + pgvector Sovereign Deployment (8 pts)
- **Description**: Deploy production PostgreSQL 17 with `pgvector` extension inside Docker on ARM instance, creating normalized tables for all 291k+ verses, multi-lingual commentary layers, and 768-dim embeddings with HNSW indexing.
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

---

---

*Tier 5 (189 `EPIC-BOOK-*` scripture epics) and Tier 6 moved to [`backlog-archive.md`](./backlog-archive.md).*
