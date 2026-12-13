# Backlog: legacy tier sections (archived 13 Dec 2026)

Moved from `docs/backlog.md` during the 13 Dec 2026 cleanup. These are the 8 Dec 2026 bug hunt, tier 0 to tier 4 epics and the research spikes. Their items are in the register of `docs/backlog.md` or in `docs/archive/backlog-archive.md`. Nothing here is deleted; use it as history.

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
