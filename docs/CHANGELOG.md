# Changelog

Short record of milestones. Milestones are added only when a milestone is reached (see `docs/PROJECT_STATUS.md`). The full history of release notes from 2026-06 to 2026-12-10 is in [`archive/release-notes-history.md`](./archive/release-notes-history.md).

## 13 Dec 2026: fix stream and clean-up

- Live-audit fixes: canonical host, sitemap of live URLs, chapters without verses return 404, admin and engine pages hidden in production, page titles, language attributes, contrast.
- Data: a book is GOLD only with every check passed (`data-checklist.md`). Lake database moved out of `public/`.
- Security and ops: signups and feedback report failure honestly, CI least privilege, rate limits on write routes, dependency advisories fixed for production.
- Status: one milestone file (`PROJECT_STATUS.md`), read by the UI. Backlog reorganised with owner actions.
- Not yet deployed at the time of writing; see the backlog's "Owner actions".
