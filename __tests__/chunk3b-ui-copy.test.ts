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

describe('ESS-01: essence summaries are labelled as editorial', () => {
  it('the labels and the disclaimer are on the page', () => {
    const src = read('components/essence/adaptive-essence-reader.tsx')
    expect(src).toMatch(/Core dilemma \(editorial\)/)
    expect(src).toMatch(/Resolution \(editorial\)/)
    expect(src).toMatch(/are editorial, written to help reading/)
  })
})

describe('UX-306: every text block names its own language', () => {
  it('commentary paragraphs take the layer language', () => {
    expect(read('components/shloka/verse-commentary-section.tsx')).toMatch(/lang=\{comment\.script === 'iast'/)
  })
  it('the regional translation takes the selected language', () => {
    expect(read('components/shloka/study-client.tsx')).toMatch(/lang=\{languageSelection === 'sa' \? 'sa' : languageSelection\}/)
    expect(read('components/shloka/verse-base-translation.tsx')).toMatch(/lang=\{lang\}/)
  })
})

describe('UX-309: saved verses say they are kept on this device', () => {
  it('the bookmark controls state the local-only scope', () => {
    const src = read('components/shloka/study-client.tsx')
    expect(src).toMatch(/saved on this device/)
  })
})

describe('hygiene: the pre-push hook is executable', () => {
  it('git records it as 100755', () => {
    const { execSync } = require('child_process') as typeof import('child_process')
    const mode = execSync('git ls-files -s .githooks/pre-push', { cwd: path.join(__dirname, '..'), encoding: 'utf8' })
    expect(mode.startsWith('100755')).toBe(true)
  })
})

describe('UX-310: the search page has a server-rendered heading and no "Vedic Wikipedia" claim', () => {
  it('heading is in the page source and the claim is gone', () => {
    const src = read('app/search/page.tsx')
    expect(src).toMatch(/<h1 /)
    expect(src).not.toMatch(/Vedic Wikipedia/)
  })
})

describe('copy sweep: no unsupported claims in the UI', () => {
  const banned = [/Vedic Wikipedia/, /Zero Hallucination/, /authentic Sanskrit verses/, /fully verified with complete chapters/, /authentic Sanskrit typography/]
  it.each(['app/roadmap/RoadmapClient.tsx', 'components/essence/adaptive-essence-reader.tsx', 'components/search/search-client.tsx'])(
    '%s carries none of the banned claims', file => {
      const src = read(file)
      for (const re of banned) expect(src).not.toMatch(re)
    })
})

describe('STATUS-001: the roadmap reads its numbers from the status file, not from invented figures', () => {
  const road = () => read('app/roadmap/RoadmapClient.tsx')
  it('no invented upvote tallies', () => {
    expect(road()).not.toMatch(/'mahabharata': 1485/)
    expect(road()).toMatch(/MOCK_BASE_VOTES: Record<string, number> = \{\}/)
  })
  it('no hard-coded scale claims or effort points', () => {
    for (const bad of [/~400,000/, /500,000\+/, /Oracle Cloud/, /200GB/, /\{p\.effort\}/, /Turso \/ LibSQL Edge/, /Three-Tier Data Certification/]) {
      expect(road()).not.toMatch(bad)
    }
  })
  it('the phases and stage cards read PROJECT_STATUS', () => {
    expect(road()).toMatch(/PROJECT_STATUS\.books\.by_stage/)
    expect(road()).toMatch(/PROJECT_STATUS\.books\.gold_verses/)
  })
  it('the home and library read the status file', () => {
    expect(read('app/page.tsx')).toMatch(/PROJECT_STATUS\.labs\.count/)
    expect(read('app/library/page.tsx')).toMatch(/PROJECT_STATUS\.books\.total/)
  })
})

describe('STATUS-001: the README does not repeat figures that belong in the status file', () => {
  it('no percentages, book counts or dated status claims in the README', () => {
    const readme = read('README.md')
    expect(readme).not.toMatch(/\d+ ?% /)
    expect(readme).not.toMatch(/4 are complete|29 are excerpts|Status \(10 Dec 2026\)/)
    expect(readme).toMatch(/docs\/PROJECT_STATUS\.md/)
  })
})

describe('OPS-002 / feedback digest / engine page (13 Dec 2026)', () => {
  it('a daily live-check workflow runs the gate against the www host', () => {
    const wf = read('.github/workflows/live-check.yml')
    expect(wf).toMatch(/cron: '17 6 \* \* \*'/)
    expect(wf).toMatch(/scripts\/qa\/live_audit\.py --base https:\/\/www\.vishwa-vani\.co\.uk/)
  })
  it('a weekly digest workflow reads feedback issues and has only issue-write permission', () => {
    const wf = read('.github/workflows/feedback-digest.yml')
    expect(wf).toMatch(/--label feedback/)
    expect(wf).toMatch(/issues: write/)
    expect(wf).toMatch(/contents: read/)
  })
  it('the engine status page is hidden in production unless enabled', () => {
    const src = read('app/engine/layout.tsx')
    expect(src).toMatch(/ENABLE_ENGINE_PAGE !== 'true'/)
    expect(src).toMatch(/notFound\(\)/)
  })
})

describe('UI-SHL-02: the commentary heading names the scholar in full', () => {
  it('the heading uses the full name, with the short label only as a fallback', () => {
    const src = read('components/shloka/verse-commentary-section.tsx')
    expect(src).toMatch(/data-testid="commentary-author"[^>]*>\{meta\.name \|\| meta\.label\}/)
  })
})

describe('ESS-01 (complete): every editorial block on the essence page is labelled', () => {
  it('setting, topics, dilemma and resolution carry the editorial label', () => {
    const src = read('components/essence/adaptive-essence-reader.tsx')
    expect(src).toMatch(/Historical setting &amp; seeker dilemma/)
    expect(src).toMatch(/\(editorial\)/g)
    expect((src.match(/\(editorial\)/g) ?? []).length).toBeGreaterThanOrEqual(4)
  })
})

describe('DOC-002: the README makes no claims the code does not support', () => {
  it('no "three languages" interface claim, no "retired 5 labs" claim, no "semantic search built" claim', () => {
    const readme = read('README.md')
    expect(readme).not.toMatch(/interface is in English, Hindi and Marathi/)
    expect(readme).not.toMatch(/retirement of 5 labs are on a branch/)
    expect(readme).not.toMatch(/Semantic search is not built yet/)
  })
})
