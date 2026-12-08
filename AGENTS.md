# vishwa-vani: rules for AI agents

**What it is:** A project to gather all the Sanskrit verses in one place

## Project facts
- Stack: Next.js, React, TypeScript, Tailwind, SQLite (better-sqlite3), Jest
- install: `npm install`
- dev: `npm run dev`
- build: `npm run build`
- start: `npm run start`
- test: `npm run test`
- lint: `npm run lint`
- Top-level folders: `__tests__/`, `app/`, `components/`, `core/`, `data/`, `design-system/`, `docs/`, `i18n/`, `lib/`, `messages/`, `public/`, `scripts/`, `test-results/`, `types/`, `utils/`
- Code style for this repo: [`docs/code-style.md`](docs/code-style.md)
- See [`docs/vision.md`](docs/vision.md)
- See [`docs/backlog.md`](docs/backlog.md) (one ranked register) and [`docs/roadmap.md`](docs/roadmap.md) (releases R0–R4)

<!-- dhi:begin (managed by nyaya-pramanas/dhi; edit there, not here) -->
## Workspace rules (Dhi)
- Work on a branch and open a pull request; a human merges. Never push to `main`, force-push, `reset --hard` or delete branches.
- Run the project's own build, lint and tests before you say a change is done; paste what you ran.
- Never commit secrets, tokens or `.env` files. No real personal data in code, tests or fixtures.
- Do not create files at the repo root or anywhere else unless the task needs them; put scratch files in `$TMPDIR` and remove what you created but did not commit.
- Plans, audit reports and notes go to the `nyaya-pramanas/plans` repo, not here.
- Skills and agents come from the `dhi` marketplace (Claude Code: `/plugin`); other tools read `~/code/nyaya-pramanas/dhi/AGENTS.md` and `SKILLS.md`.
<!-- dhi:end -->
