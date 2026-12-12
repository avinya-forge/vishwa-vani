# Local data agent: design (AGENT-002, AGENT-004), draft 11 Dec 2026

Goal: an agent that keeps gathering source data book by book, so the owner only audits. Principle: **tested deterministic code does the work; the model only fills in small declarative configs and triages problems.** An audit then reads a short YAML diff instead of a new parser.

## Pieces
| Piece | What | Status |
|---|---|---|
| `scripts/pipeline/engine/` | One tested engine: fetchers (http, MediaWiki API, archive.org djvu/abbyy), parsers (verse-number regex, speaker-heading, wikitext, OCR block), normaliser (NFC, hyphen join, page-head strip), mapper (offsets, shanti, ranges, `covers`), writers (bronze, source JSON, silver, report) | To build; it lifts the shared code out of the 24 one-off parsers in `scripts/sources/` |
| `sources/<source-id>.yaml` | One per source: url(s), licence evidence, parser kind plus regexes, numbering map, exclusions | Agents write these; review is the audit |
| `scripts/pipeline/run_source.py <yaml>` | Fetch → parse → map → validate → report, idempotent | To build |
| `scripts/pipeline/audit_branch.py` | The (auto) lines of the [audit checklist](./audit-checklist.md) | To build |
| `scripts/pipeline/compute_tiers.py` | Tiers and PROJECT_STATUS from the data (`TIER-001`) | Started; the agent was killed |
| `scripts/agent/loop.py` | Loop: pick item → ask the model for a YAML → run → validate → on failure, give the error back (max 3) → push branch → stop | To build |
| `.github/workflows/data-ci.yml` | Validator, pipeline pytest, `compute_tiers --check` and `audit_branch` on every push to `data/*` branches (today CI runs only on PRs) | To build |

## What the model does (and does not do)
- **Does:** propose candidate sources for a book (from a fixed allow-list of sites); fill a YAML from the engine's `inspect` output (sample lines, detected verse markers); read validator errors and adjust regexes or the map; write the report's notes.
- **Does not:** write or edit any record text (the engine copies text from bronze); choose a licence outside the allow-list; touch gold, app code or docs; merge.

## Which local model
- Hardware: GTX 1650 with 4 GB VRAM, 22 GB RAM, 12 cores. Ollama is installed with `qwen2.5-coder:7b` and `:3b`.
- **AirLLM** runs 70B-class models on 4 GB by loading one layer at a time from disk. On this card that is minutes per token: too slow for a loop that edits YAML and reacts to validator errors. It was also rejected for this laptop in the 6 Dec 2026 setup plan. Use it, if at all, only for a slow overnight second opinion on reports.
- **Recommended:** the loop runs on Ollama `qwen2.5-coder:7b`, local and free; the YAML-filling steps are small, structured tasks. The lead audits with Claude. If 7B quality is too low on the experiment (`AGENT-003`), the fallback is Claude Haiku on the same loop and YAML contract.

## Experiment plan (AGENT-003)
1. One agent (Claude Sonnet), one book (Mundaka: small, with known sources), following [`data-agent-runbook.md`](./data-agent-runbook.md). The lead logs every step: time, tool calls, failures, the human decisions it needed.
2. From the log, build the engine pieces the run needed, with tests that use that run's bronze files as fixtures.
3. Re-run the same book with `run_source.py` and a hand-written YAML: the output must equal step 1's silver files.
4. Run the loop with `qwen2.5-coder:7b` on the next book (Prashna). Compare its YAML and its audit result with a Claude-written YAML.
5. Decide (owner): the local model alone, the local model with a Claude fallback, or Claude Haiku.
