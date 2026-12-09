# Vishwa-Vani: Vision

*Rewritten 10 Dec 2026 to match the code; the earlier text is in git history.*

## North star
A free, trustworthy reader for the core Hindu scriptures. Every verse shown has its original text, IAST and a translation from a named public-domain or licensed edition. Commentary is shown only when it is the real text of the named author.

## Target user
Readers and students who speak English, Hindi or Marathi and want to read a verse and its meaning on a phone, and trust where the text comes from.

## Problem
Free scripture sites either show one translation without saying where it comes from, or mix sources without labels. Readers cannot tell a scholar's real words from a paraphrase. Marathi readers have few options. Vishwa-Vani exists to fix this, and only if its own text is sourced. On 10 Dec 2026 it is not: most Gita translations and most commentary layers are reused or generated text (see [roadmap](./roadmap.md) and backlog items `CONT-001`, `CONT-006`, `CONT-007`).

## Capabilities
Numbers match the scorecard in [`docs/roadmap.md`](./roadmap.md).

### MVP: core corpus, trustworthy
Corpus: Bhagavad Gita, Yoga Sutras, Isha Upanishad, Kena Upanishad. Other books are labelled "Excerpt (N of about M verses)" or hidden.
1. **C1 Reader.** Library → book → chapter → verse. Works on mobile, uses `lang` attributes, and returns real 404s.
2. **C2 Sourced translation.** Every translation shows its edition, translator and licence. Text without a source is hidden.
3. **C3 Attributed commentary or none.** Commentary appears only when it is the verified text of the named author. Any AI text is labelled "AI summary" and never carries a scholar's name.
4. **C4 Search.** Keyword search across verses. Matching ignores diacritics and works for IAST and Devanagari.
5. **C5 Hindi and Marathi.** Sourced Hindi and Marathi verse translations for the Gita. If none are available, the UI says so.
6. **C6 Content gate.** A CI check blocks duplicate translations, placeholders, templated layers and missing provenance.

### v1.0
7. **C7 Core corpus complete.** The 11 principal Upanishads and the Brahma Sutras are complete and sourced. Each book shows its completeness %.
8. **C8 Chapter summaries.** "Essence" summaries are made from verified text and labelled as summaries.
9. **C9 Curated labs.** About 15 labs. Each lab cites its verses and has been checked for accuracy.
10. **C10 Daily verse.** A daily verse on the home page. Optional email signup, stored outside `public/` and outside git.
11. **C11 Local bookmarks and progress.** Kept in the browser. No account.

### Vision (later)
- **V1** Semantic search with verse citations: full-text search first, embeddings later.
- **V2** Audio narration: Web Speech now, recorded audio later.
- **V3** More books, one at a time, each passing the content gate before it is listed (Ramayana, Bhagavata, Marathi saints).
- **V4** Community corrections with review.
- **V5** Knowledge views (people, places, concepts), built only from cited verses.

## Principles
1. Source before scale. A smaller corpus that is correct comes before a larger one.
2. Show the source next to the text.
3. Hide what is not verified. Do not label it complete.
4. Ship through the gate. A book is listed only when the content gate passes.
5. Privacy by default. Accounts are not needed to read. Keep personal data to a minimum.

## Non-goals
- A target of about 291,000 verses, or "all 18 canonical scriptures", as a plan.
- User accounts, social login or 2FA.
- In-browser LLM chat.
- Self-hosted infrastructure (Oracle Cloud, pgvector) before there is load that needs it.
- "Scientific facts" extracted from scripture and presented as empirical results.
- Text from copyrighted translations (for example BBT, modern Gita Press editions) without a licence.

## How we measure progress
Each capability is scored 0, 0.25, 0.5, 0.75 or 1, based on evidence in the code. The tracked number is the mean over C1–C11. See the status block and scorecard in [`docs/roadmap.md`](./roadmap.md). Technical decisions are in the ADRs (`docs/ADR-*.md`) and [`docs/architecture.md`](./architecture.md).
