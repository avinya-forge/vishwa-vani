import {
  filterOriginalLayers,
  isFillerMeaning,
  isPlaceholderText,
  layerKey,
  cleanMeaning,
} from '@/lib/commentary-guard'
import { normalizeLayers } from '@/lib/data-service'
import type { NVFLayer } from '@/types/nvf'

const layer = (author: string, content: string, lang = 'en'): NVFLayer =>
  ({ author, lang, type: 'commentary', content }) as NVFLayer

describe('commentary guard (CONT-006, CONT-007)', () => {
  it('hides layers whose first 50 characters (digits masked) repeat 5 or more times for one author and language', () => {
    const templated = Array.from({ length: 5 }, (_, i) => [
      layer('adi-shankara', `On verse ${i + 1} of this chapter, the self is said to be beyond doing. Varies after.${i}`),
    ])
    const real = [layer('adi-shankara', 'A genuinely distinct passage written by the named author about this verse alone.')]
    const out = filterOriginalLayers([...templated, real])
    expect(out.slice(0, 5).every((l) => l.length === 0)).toBe(true)
    expect(out[5]).toEqual(real)
  })

  it('keeps a layer when only 4 share the key', () => {
    const lists = Array.from({ length: 4 }, (_, i) => [layer('vyasa', `Same opening text for these few verses ${i} extra`)])
    expect(filterOriginalLayers(lists).every((l) => l.length === 1)).toBe(true)
  })

  it('does not group across authors or languages', () => {
    const text = 'Identical opening sentence that is longer than fifty characters in total.'
    const lists = [
      [layer('a', text)], [layer('b', text)], [layer('a', text, 'hi')], [layer('b', text, 'hi')], [layer('c', text)],
    ]
    expect(filterOriginalLayers(lists).every((l) => l.length === 1)).toBe(true)
  })

  it('hides placeholder text even for a single layer', () => {
    const out = filterOriginalLayers([[layer('max_muller', 'Translation text from public domain source for Kena 1.1')]])
    expect(out[0]).toEqual([])
    expect(isPlaceholderText('Translation text from public domain source')).toBe(true)
    expect(isPlaceholderText('A real commentary.')).toBe(false)
  })

  it('masks digits and dots in the key', () => {
    expect(layerKey(layer('x', 'Verse 1.2 says'))).toBe(layerKey(layer('x', 'Verse 9.8 says')))
  })

  it('detects filler word-meanings and drops them', () => {
    expect(isFillerMeaning('dharma — the spiritual principle or aspect; kṣetre — in the field')).toBe(true)
    expect(isFillerMeaning('dharma — righteousness')).toBe(false)
    expect(cleanMeaning('uvāca — the spiritual principle or aspect')).toBeUndefined()
    expect(cleanMeaning('dharma — righteousness')).toBe('dharma — righteousness')
  })

  it('works with layers from the author-keyed object shape', () => {
    const raw = { 'adi-shankara': { en: '[Bhashya] Translation text from public domain source for verse 1' } }
    const out = filterOriginalLayers([normalizeLayers(raw)])
    expect(out[0]).toEqual([])
  })
})


describe('sourced layers', () => {
  it('never hides a layer that carries provenance, even if its key repeats', () => {
    const sourced = { author: 'x', lang: 'en', type: 'commentary', content: 'Same opening words repeated across many verses here.', source: { source_id: 's' } } as unknown as NVFLayer;
    const lists = Array.from({ length: 6 }, () => [sourced]);
    expect(filterOriginalLayers(lists).every((l) => l.length === 1)).toBe(true);
  });
});
