import { normalizeLayers } from '@/lib/data-service'
import * as fs from 'fs'
import * as path from 'path'

describe('normalizeLayers', () => {
  it('returns array layers unchanged and drops non-objects', () => {
    const layer = { author: 'a', type: 'commentary', lang: 'en', content: 'x' }
    expect(normalizeLayers([layer, 'junk', null])).toEqual([layer])
  })

  it('converts author → language objects into commentary layers and lifts the bracket label', () => {
    const out = normalizeLayers({
      'adi-shankara': { en: '[Adi Shankaracharya (Advaita)] The sacrifice...', hi: 'यज्ञ', mr: '' },
    })
    expect(out).toEqual([
      { author: 'adi-shankara', type: 'commentary', lang: 'en', content: 'The sacrifice...', author_name: 'Adi Shankaracharya (Advaita)' },
      { author: 'adi-shankara', type: 'commentary', lang: 'hi', content: 'यज्ञ' },
    ])
  })

  it('returns [] for missing or scalar input', () => {
    expect(normalizeLayers(undefined)).toEqual([])
    expect(normalizeLayers('text')).toEqual([])
  })

  it('finds commentary in every GOLD Katha Upanishad verse', () => {
    const file = path.join(process.cwd(), 'data/3-gold/katha-upanishad/katha-upanishad-chapter-1.json')
    const raw = JSON.parse(fs.readFileSync(file, 'utf8'))
    const verses = Array.isArray(raw) ? raw : raw.verses
    for (const v of verses) {
      expect(normalizeLayers(v.layers).some((l) => l.type === 'commentary' && l.lang === 'en')).toBe(true)
    }
  })
})
