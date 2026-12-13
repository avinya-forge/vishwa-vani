/**
 * Diacritic folding for search (SEARCH-001).
 * "dhārma", "dharma" and "Dharma" fold to the same key. The folded key is what a search index
 * stores and what a query is compared with. Pure function: no I/O.
 */
const DIACRITIC_MAP: Record<string, string> = {
  ā: 'a', ī: 'i', ū: 'u', ṛ: 'r', ṝ: 'r', ḷ: 'l', ḹ: 'l', ē: 'e', ō: 'o',
  ṁ: 'm', ṃ: 'm', ḥ: 'h', ś: 's', ṣ: 's', ṭ: 't', ḍ: 'd', ṇ: 'n', ñ: 'n', ṅ: 'n', ṉ: 'n',
  'ṟ': 'r', 'ḻ': 'l',
}

export function foldForSearch(text: string): string {
  return text
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '') // combining marks (macron, dot below, acute, ...)
    .toLowerCase()
    .split('')
    .map(ch => DIACRITIC_MAP[ch] ?? ch)
    .join('')
    .replace(/\s+/g, ' ')
    .trim()
}

/** True when every word of the query appears (folded) in the text. */
export function matchesFolded(text: string, query: string): boolean {
  const haystack = foldForSearch(text)
  const words = foldForSearch(query).split(' ').filter(Boolean)
  return words.length > 0 && words.every(w => haystack.includes(w))
}
