# 🕉️ Vishwa-Vani: The Universal Voice of Vedic Wisdom

[![Version](https://img.shields.io/badge/version-v1.1.0-orange.svg)](./docs/release-notes.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://github.com/avinya-forge/vishwa-vani/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/avinya-forge/vishwa-vani/actions)

**Vishwa-Vani** is a high-performance, open-source digital sanctuary for exploring the vast depth of Vedic literature. Built with an unwavering focus on accessibility, clean UI, and performance, it combines ancient wisdom with Next.js 16 (Turbopack), React Server Components, and embedded AI.

> **Status:** see [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md). It is updated at milestones, and every number in the app comes from the same file.

---

## 🚀 Core Capabilities

- **📚 The Library**: every book shows its stage on its page (GOLD, SILVER, BRONZE, DRAFT or not started). A book is GOLD only when every check passes; see [docs/data-checklist.md](docs/data-checklist.md).
- **⚙️ Autonomous Data Engine**: A local data pipeline that systematically ingests, cleanses, and maps multi-author translations into a strict JSON schema and SQLite database. Its quality gate does not yet catch content errors such as reused translations (`CONT-002`).
- **🔎 Search**: Keyword search across all verses (`app/api/lake/route.ts`). Semantic search is not built yet (`SEARCH-001`, `AI-VEC-001` in the [backlog](./docs/backlog.md)). An optional Gemini summary on the verse page needs an API key (`app/api/synthesize/route.ts`).
- **🔬 Vedic Labs & Daily Verse**: Interactive study tools (`components/lab/`) and a daily verse on the home page. Lab fixes and the retirement of 5 labs are on a branch that is not yet deployed (`REL-001`, `LAB-008`).
- **🌐 Multilingual**: The interface is in English, Hindi and Marathi (`messages/`). Verse translations are in English only today; Hindi and Marathi appear in commentary layers (`LANG-001`).
- **⚡ Architecture**: Server-rendered Next.js App Router, strict TypeScript, and a bundled SQLite database (`public/vedic-lake.db`).

---

## 🛠️ Getting Started

### Prerequisites
- **Node.js**: v20.9 or higher (Next.js 16 requires it; CI uses Node 22)
- **npm**: v10.x or higher

### Local Installation
```bash
git clone https://github.com/avinya-forge/vishwa-vani.git
cd vishwa-vani
npm install
npm run dev
```
*Run `npm run verify` (lint, type check, Jest) before pushing; the pre-push hook runs it too.*

### Deploying
Production is https://www.vishwa-vani.co.uk on Vercel. Merging to `main` does **not** deploy. Run the CI/CD workflow with `deploy_to_vercel=true` (`gh workflow run ci-cd.yml -f deploy_to_vercel=true`), or put `[deploy]` in the commit message.

---

## 📂 Documentation (Single Source of Truth)

Vishwa-Vani maintains a strictly organized, single-source-of-truth documentation folder.

1. **[Backlog](./docs/backlog.md)** and **[Roadmap](./docs/roadmap.md)**: one ranked register of every open item, grouped into releases R0–R4. Retired items are in the [archive](./docs/backlog-archive.md).
2. **[Architecture Blueprint](./docs/architecture.md)**: The technical blueprint explaining how the Brain, Data Engine, and UI layers interact.
3. **[Massive Data Architecture (ADR-004)](./docs/adr/ADR-004-Massive-Data-Architecture.md)**: Decisions on handling the 10GB dataset scaling via Oracle/Turso/CDN decoupling.
4. **[Data Pipeline Guide](./docs/data-pipeline.md)**: Instructions on how books are processed from raw text (Bronze) to SQLite (Gold).
5. **[Project Status](./docs/PROJECT_STATUS.md)** (generated from `data/project-status.json` by `scripts/pipeline/project_status.py`, at milestones only) and **[Release Notes](./docs/release-notes.md)**.
6. **AI agent rules**: [`AGENTS.md`](./AGENTS.md) (loaded by `CLAUDE.md`).

---

## 🚦 Status

Open items, their status and their owners are in [docs/backlog.md](docs/backlog.md). The milestone summary (books by stage, verses, labs, backlog counts) is in [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

## 🔐 Security

Report vulnerabilities privately through GitHub's **Security → Report a vulnerability** on this repository, not in public issues.

---

<p align="center">Made with ❤️ by Avinya Forge</p>
