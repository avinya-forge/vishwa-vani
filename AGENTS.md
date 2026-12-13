# vishwa-vani: rules for AI agents

**What it is:** A free web reader for the core Hindu scriptures: original text, IAST, a sourced translation and attributed commentary for each verse (see [`docs/vision.md`](docs/vision.md), rewritten 10 Dec 2026)

## Project facts
- Stack: Next.js, React, TypeScript, Tailwind, SQLite (better-sqlite3), Jest
- install: `npm install`
- dev: `npm run dev`
- build: `npm run build`
- start: `npm run start`
- test: `npm run test`
- lint: `npm run lint`
- Top-level folders: `__tests__/`, `app/`, `components/`, `data/` (including `data/private/`), `design-system/`, `docs/`, `i18n/`, `lib/`, `messages/`, `public/` (static files only), `scripts/`, `sources/` (run-source configs), `types/`, `utils/`
- Code style for this repo: [`docs/code-style.md`](docs/code-style.md)
- See [`docs/vision.md`](docs/vision.md)
- **Before any data work on a book:** read [`docs/data-checklist.md`](docs/data-checklist.md) (the stage checks) and the book's row in [`docs/backlog-books.md`](docs/backlog-books.md) (its stage and next open check). A book moves up only when every check passes. Agents never tick a `manual_signoff` line in `data/quality/signoff.json`.
- See [`docs/backlog.md`](docs/backlog.md) (one ranked register, grouped into milestones M1–M3) and [`docs/roadmap.md`](docs/roadmap.md) (milestones M1–M3, releases R0–R4, capability scorecard)

<!-- dhi:begin (managed by nyaya-pramanas/dhi; edit there, not here) -->
## Workspace rules (Dhi)
- Work on a branch and open a pull request; a human merges. Never push to `main`, force-push, `reset --hard` or delete branches.
- Run the project's own build, lint and tests before you say a change is done; paste what you ran.
- Never commit secrets, tokens or `.env` files. No real personal data in code, tests or fixtures.
- Do not create files at the repo root or anywhere else unless the task needs them; put scratch files in `$TMPDIR` and remove what you created but did not commit.
- Plans, audit reports and notes go to the `nyaya-pramanas/plans` repo, not here.
- Skills and agents come from the `dhi` marketplace (Claude Code: `/plugin`); other tools read `~/code/nyaya-pramanas/dhi/AGENTS.md` and `SKILLS.md`.
<!-- dhi:end -->
