---
trigger: always_on
description: Project rules — loaded every session
---

# vishwa-vani: Agent Rules & Code Style Guide

## 🌌 Project Identity
**Project**: vishwa-vani
**Stack**: NodeJS
**Repo root**: D:\Code\avinya-forge\vishwa-vani

---

## 📋 Standardized SDLC Process (Agent Rules)

### 1. Session Bootstrap & State Analysis
- Read `docs/PROJECT_STATUS.md` and `docs/backlog.md` to resume.
- Assess the amount of work completed in the current iteration. If the current work is not yet substantial (e.g., less than 50 LOC or simple tweaks), **continue looping and executing tasks** until a meaningful, high-value work unit is achieved.
- Sync backlog with the vision.
- **Sequenced Skill Activation**: Load and evaluate skills in the correct execution order:
  - **Phase 1: Governance & Vision** (e.g., technical-architect, solution-architect) to set technical boundaries.
  - **Phase 2: Planning & Grooming** (e.g., business-analyst, delivery-manager, scrum-master) to structure backlog.
  - **Phase 3: Execution** (e.g., senior-developer, forward-deployment-dev, data-design-architect) to build.
  - **Phase 4: Verification** (e.g., tester, headroom) to verify and optimize context.

### 2. Continuous Background Loop
- Check out the latest task from the backlog.
- Refine design, code, and tests in a loop.
- Maintain **0 Bugs** and **95%+ Unit Test Coverage**.
- Optimize token usage by leveraging the headroom CLI context compressor.

### 3. Task Completion & Metric Updates
- Move completed tasks to release notes.
- Update `docs/PROJECT_STATUS.md` through `scripts/pipeline/project_status.py --milestone` when a milestone is reached (not on every change).
- Commit on a feature branch and open a pull request; a human merges. Do not push to `main` (see the workspace rules in `AGENTS.md`).

## Definition of "clean" (the repo, the docs, the UI)

A change is clean when every check below holds. The checks are run by `python3 -I scripts/qa/repo_clean.py` and in CI. A failing check is a backlog item, not a judgement call.

**Repository**
1. Nothing is tracked that is only session or cache state (`.state`, `.status`, `test-results/`, `*.bak`, `*.orig`, `*.obsolete`).
2. The repository root has only the files in the allow-list of `scripts/qa/repo_clean.py`.
3. No source file is unreferenced (no import, no script, no test). A file that is kept for provenance lives under `scripts/legacy/` or `docs/archive/`, with a line saying why.
4. No test asserts a constant (`expect(true)`, `toBeDefined()` as the only assertion of a whole feature).

**Docs**
5. `docs/` (top level) has only the active set: the files the allow-list names. Anything else goes to `docs/archive/` or `docs/adr/`.
6. Each active document has one purpose. Figures that change (counts, percentages, stages) live only in `docs/PROJECT_STATUS.md` or `data/project-status.json`, and nowhere else.
7. Generated files say they are generated and are not edited by hand: `PROJECT_STATUS.md`, `backlog-books.md`, `data/manifest.json`, `data/project-status.json`.
8. Every backlog item has an ID that is unique, a status, and a "Done when" check (see `docs/backlog.md`).

**UI**
9. Pages show only figures that come from the data or from `data/project-status.json`. No invented numbers, no claims without a source or a label.
10. Colours are solid. No gradient classes. (The orange accent is changed by `UI-THEME-001`.)
11. Every page has one `h1`, a title that is not the site default, and `lang` on Sanskrit, Hindi and Marathi text.

**Working rule**: a clean-up change deletes or moves; it does not change behaviour. Behaviour changes go in their own backlog item.
