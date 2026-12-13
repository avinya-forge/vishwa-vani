# Architecture

Vishwa-Vani is a Next.js (App Router) site that reads scripture data from files in the repository. It has three parts.

## 1. The site (`app/`, `components/`, `lib/`)

- Pages are server components where they can be, client components where they need state (`*Client.tsx`).
- Book and verse data comes from `lib/data-service.ts`, which reads `data/3-gold/<book>/` and checks each book's stage in `data/manifest.json` (through `lib/book-tiers.ts`).
- Project numbers shown on pages come from `data/project-status.json` through `lib/status.ts`. They are written only at milestones.
- API routes (`app/api/*`) use `lib/api-guard.ts` for rate limits, same-origin checks and body validation.

## 2. The lake database (`data/private/vedic-lake.db`)

- A SQLite file read on the server (`lib/server-lake.ts`, `lib/lake-path.ts`). It holds the search index, knowledge tokens and newsletter subscribers.
- It is never served as a static file. Next bundles it into the server routes (`outputFileTracingIncludes` in `next.config.ts`).
- Set `TURSO_DATABASE_URL` in production to use a hosted database instead.

## 3. The data pipeline (`data/`, `scripts/pipeline/`, `scripts/sources/`)

- `data/1-bronze/` raw source text; `data/2-silver/` sourced records; `data/3-gold/` served verses.
- `data/sources/` holds one record per source (edition, licence, parser). `data/sources/not-allowed/` holds refused sources.
- A book's stage (NOT STARTED, DRAFT, BRONZE, SILVER, GOLD) is computed by `scripts/pipeline/compute_tiers.py`. The rules are in [`data-checklist.md`](./data-checklist.md).
- `scripts/pipeline/project_status.py` writes the milestone status file.
- `scripts/legacy/` holds the earlier one-off ingest scripts. They are kept for provenance and are not run.

## Checks

- Unit and component tests: `npm test` (Jest). Pipeline tests: `python3 -m pytest scripts/pipeline/tests`.
- Live gate: `npm run qa:live` checks the deployed site (sitemap host, status codes, titles, empty pages).
- CI (`.github/workflows/ci-cd.yml`) runs lint, typecheck, the tier and status checks, both test suites and the build.
