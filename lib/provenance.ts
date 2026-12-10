// UI-PROV-01: human-readable provenance for sourced layers and verse-text credits.

const LICENCE_NAMES: Record<string, string> = {
  'public-domain': 'Public domain',
  'cc-by-sa-4.0': 'CC BY-SA 4.0',
  'cc-by-nc-sa-4.0': 'CC BY-NC-SA 4.0',
  'cc-by-4.0': 'CC BY 4.0',
}

const HOST_NAMES: [RegExp, string][] = [
  [/wikisource\.org/i, 'Wikisource'],
  [/gretil/i, 'GRETIL'],
]

export function isUrl(value: unknown): value is string {
  return typeof value === 'string' && /^https?:\/\/\S+$/i.test(value.trim())
}

/** First http(s) URL inside a source_ref such as "Kh. 1.1 / https://example.org/x". */
export function extractUrl(ref: unknown): string | undefined {
  if (typeof ref !== 'string') return undefined
  return ref.match(/https?:\/\/[^\s]+/i)?.[0]
}

/** "Public domain", "CC BY-SA 4.0 — Wikisource", "CC BY-NC-SA 4.0 — GRETIL". */
export function licenceLabel(licence?: string, sourceRef?: string): string {
  if (!licence) return ''
  const name = LICENCE_NAMES[licence] || licence
  if (licence === 'public-domain') return name
  const host = HOST_NAMES.find(([re]) => re.test(sourceRef || ''))
  return host ? `${name} — ${host[1]}` : name
}

function verseNumber(id: string): string {
  const parts = id.split('_')
  return parts.length > 1 ? parts.slice(1).join('.') : id
}

/** "a–b" for a covers group; null when it covers a single verse or nothing. */
export function coversRange(covers?: string[]): string | null {
  if (!Array.isArray(covers) || covers.length < 2) return null
  return `${verseNumber(covers[0])}–${verseNumber(covers[covers.length - 1])}`
}

/** Credit for a book's verse text when its source licence demands attribution. */
export interface VerseTextCredit {
  text: string
  licenceText: string
  url: string
}

// Books whose gold verse text comes from a CC BY-SA / NC-SA source (see data/sources/registry.json,
// kind "verse_text"). Only Kena's records are used for gold so far.
const VERSE_TEXT_CREDITS: Record<string, VerseTextCredit> = {
  'kena-upanishad': {
    text: 'Sanskrit text: Wikisource',
    licenceText: 'CC BY-SA 4.0',
    url: 'https://sa.wikisource.org/wiki/%E0%A4%95%E0%A5%87%E0%A4%A8%E0%A5%8B%E0%A4%AA%E0%A4%A8%E0%A4%BF%E0%A4%B7%E0%A4%A6%E0%A5%8D',
  },
}

export function getVerseTextCredit(textSlug: string): VerseTextCredit | undefined {
  return VERSE_TEXT_CREDITS[textSlug]
}
