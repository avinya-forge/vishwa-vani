# Audit checklist: before merging a data-agent branch

The lead runs this checklist on every agent branch. Each line is a yes/no check; any "no" blocks the merge. Lines marked (auto) are covered by `scripts/pipeline/audit_branch.py` (`AGENT-002`).

**Scope**
- [ ] (auto) The diff touches only the allowed paths from the runbook (`git diff --stat origin/<base>...<branch>`).
- [ ] (auto) No file over 5 MB, no binaries except listed scans, no `__pycache__`, `.env` or keys.
- [ ] The diff names exactly one backlog item, and that item exists.

**Licence**
- [ ] (auto) The licence value is in the allow-list.
- [ ] The evidence names a printed edition, its year and the editor's death year, with a URL. I opened the URL.
- [ ] No text from sanskritdocuments.org, the Gita Supersite, BBT or a modern Gita Press edition.

**Text is from the source**
- [ ] (auto) The validator reports 0 errors.
- [ ] (auto) 20 random records are found in the bronze file after normalising (joining hyphens, removing page heads), with at least 90% of 40-character chunks matching.
- [ ] I read 5 records against the scan or page: wording, verse boundary and attribution all match.
- [ ] No record reads like a summary or a modern paraphrase, and none is labelled with the wrong author.

**Mapping**
- [ ] The numbering map is explained in the report: offsets, shanti, ranges, covers.
- [ ] Gaps are listed with reasons; nothing was silently dropped.

**Code**
- [ ] (auto) Parsers run with `python3 -I` and the stdlib (or a listed `uv --with` package); no network calls outside the fetch step.
- [ ] (auto) Pipeline pytest passes; after merging into the PR, CI passes.
- [ ] No changes to gold, manifest, app code or docs unless the item says so.

**After merge**
- [ ] `promote_sourced.py --book <book>` was run, and the counts look sane (no unsourced layers left).
- [ ] `compute_tiers.py` was run; the tier changed only if the data supports it.
- [ ] Backlog status updated with the PR number and the counts.
