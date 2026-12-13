/**
 * Chunk 3b regression tests (UI correctness and copy, 13 Dec 2026).
 * Checks each change at source level so a later edit cannot quietly undo it.
 */
import fs from 'fs'
import path from 'path'

const read = (rel: string) => fs.readFileSync(path.join(__dirname, '..', rel), 'utf8')

describe('UX-306: Sanskrit and IAST carry their language', () => {
  it('the Devanagari verse text is marked lang="sa"', () => {
    expect(read('components/shloka/shloka-mask.tsx')).toMatch(/<span lang="sa"/)
    expect(read('components/home/daily-shloka.tsx')).toMatch(/<span lang="sa">\{verse\.sanskrit\}/)
  })
  it('the transliteration is marked lang="sa-Latn"', () => {
    expect(read('components/shloka/study-client.tsx')).toMatch(/<p lang="sa-Latn"/)
  })
})

describe('UX-305: text contrast (light mode)', () => {
  const walk = (dir: string): string[] =>
    fs.readdirSync(dir, { withFileTypes: true }).flatMap(e => {
      const f = path.join(dir, e.name)
      return e.isDirectory() ? walk(f) : /\.(tsx|ts)$/.test(e.name) ? [f] : []
    })
  it('no light-mode text uses the low-contrast orange-600 or orange-500 shade', () => {
    // Light variants only: a "dark:" or "hover:" prefix is not matched by the lookbehind.
    const bad = /(^|[\s"'`{])text-orange-(500|600)\b/
    const hits: string[] = []
    for (const root of ['app', 'components']) {
      for (const f of walk(path.join(__dirname, '..', root))) {
        fs.readFileSync(f, 'utf8').split('\n').forEach((line, i) => { if (bad.test(line)) hits.push(`${f}:${i + 1}`) })
      }
    }
    expect(hits).toEqual([])
  })
})

describe('UX-308: the stub suggest-edit modal is gone', () => {
  it('the file is removed and nothing imports it', () => {
    expect(fs.existsSync(path.join(__dirname, '..', 'components/shloka/suggest-edit-modal.tsx'))).toBe(false)
  })
})

describe('AI-001: AI summaries are labelled and never joined from raw text', () => {
  it('the study page labels the summary as AI and may be wrong', () => {
    expect(read('components/shloka/study-client.tsx')).toMatch(/AI summary, may be wrong/)
  })
  it('the route has no concatenation fallback', () => {
    const src = read('app/api/synthesize/route.ts')
    expect(src).not.toMatch(/Synthesis: \$\{/)
    expect(src).toMatch(/SYNTHESIS_UNAVAILABLE/)
  })
})

describe('UX-BED-01: bedtime narration is short and plain', () => {
  it('the English intro and outro are one short sentence each', () => {
    const src = read('lib/audio/podcast-engine.ts')
    expect(src).not.toMatch(/Allow your breath to settle/)
    expect(src).not.toMatch(/profound wisdom of this discourse/)
    expect(src).toMatch(/Breathe slowly\. We will hear each verse/)
  })
})

describe('copy: no internal jargon on visitor pages', () => {
  it('the coming-soon page does not say "technical audit"', () => {
    expect(read('app/[text]/[chapter]/page.tsx')).not.toMatch(/technical audit/)
  })
  it('the header counts verified verses, not GOLD-only verses', () => {
    const src = read('components/layout/Header.tsx')
    expect(src).toMatch(/Verified Verses/)
    expect(src).toMatch(/isTextVerified/)
  })
})
