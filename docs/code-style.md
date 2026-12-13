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
