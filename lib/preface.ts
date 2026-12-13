/**
 * Books with a written preface or postface page (BUG-091).
 * Other books have no body text, so their preface and postface routes return 404 and
 * no link points at them. Add a slug here only together with its page content.
 */
export const WRITTEN_PREFACE_SLUGS: ReadonlySet<string> = new Set(['bhagavad-gita'])

export function hasWrittenPreface(slug: string): boolean {
  return WRITTEN_PREFACE_SLUGS.has(slug)
}

export function hasWrittenPostface(slug: string): boolean {
  return WRITTEN_PREFACE_SLUGS.has(slug)
}
