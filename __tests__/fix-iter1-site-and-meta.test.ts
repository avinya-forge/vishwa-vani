/**
 * Iteration 1 regression tests (live audit 13 Dec 2026).
 * OPS-001 / SEO-001: canonical host; BUG-091: written preface list; UX-304: titles.
 */
import fs from 'fs'
import path from 'path'
import { absoluteUrl } from '../lib/site'
import { hasWrittenPreface, hasWrittenPostface } from '../lib/preface'
import { getAllTattvaDigests } from '../lib/speed-reader'
import { generateMetadata } from '../app/essence/[slug]/page'

describe('SITE_URL host (OPS-001, SEO-001)', () => {
  const original = process.env.NEXT_PUBLIC_SITE_URL
  afterEach(() => {
    if (original === undefined) delete process.env.NEXT_PUBLIC_SITE_URL
    else process.env.NEXT_PUBLIC_SITE_URL = original
  })

  it('defaults to the www host, never the bare domain', () => {
    delete process.env.NEXT_PUBLIC_SITE_URL
    jest.isolateModules(() => {
      const site = require('../lib/site') as typeof import('../lib/site')
      expect(site.SITE_URL).toBe('https://www.vishwa-vani.co.uk')
      expect(site.absoluteUrl('/bhagavad-gita/2')).toBe('https://www.vishwa-vani.co.uk/bhagavad-gita/2')
    })
  })

  it('still honours NEXT_PUBLIC_SITE_URL and strips trailing slashes', () => {
    process.env.NEXT_PUBLIC_SITE_URL = 'https://staging.example.test//'
    jest.isolateModules(() => {
      const site = require('../lib/site') as typeof import('../lib/site')
      expect(site.SITE_URL).toBe('https://staging.example.test')
    })
  })

  it.each(['https://vishwa-vani.co.uk', 'https://vishwa-vani.co.uk/', 'http://vishwa-vani.co.uk'])(
    'maps the bare domain %s to the www host, so an environment value cannot bring it back',
    (value) => {
      process.env.NEXT_PUBLIC_SITE_URL = value
      jest.isolateModules(() => {
        const site = require('../lib/site') as typeof import('../lib/site')
        expect(site.SITE_URL).toBe('https://www.vishwa-vani.co.uk')
      })
    },
  )

  it('the sitemap and robots use SITE_URL (no hard-coded bare domain)', () => {
    const root = path.join(__dirname, '..')
    for (const file of ['app/sitemap.ts', 'app/robots.ts']) {
      const src = fs.readFileSync(path.join(root, file), 'utf8')
      expect(src).toMatch(/SITE_URL/)
      expect(src).not.toMatch(/https:\/\/vishwa-vani\.co\.uk/)
    }
    expect(typeof absoluteUrl).toBe('function')
  })
})

describe('sitemap lists only live URLs (BUG-090, BUG-091)', () => {
  it('filters chapters without data and preface or postface without content', () => {
    const src = fs.readFileSync(path.join(__dirname, '..', 'app/sitemap.ts'), 'utf8')
    expect(src).toMatch(/hasWrittenPreface\(p\.text\)/)
    expect(src).toMatch(/hasWrittenPostface\(p\.text\)/)
    expect(src).toMatch(/data\.verses\.length > 0/)
  })
})

describe('written preface and postface (BUG-091)', () => {
  it('only the Gita has written preface and postface content', () => {
    expect(hasWrittenPreface('bhagavad-gita')).toBe(true)
    expect(hasWrittenPostface('bhagavad-gita')).toBe(true)
    expect(hasWrittenPreface('katha-upanishad')).toBe(false)
    expect(hasWrittenPostface('katha-upanishad')).toBe(false)
  })

  it('the preface and postface routes return notFound for books without content', () => {
    const root = path.join(__dirname, '..')
    for (const file of ['app/[text]/preface/page.tsx', 'app/[text]/postface/page.tsx']) {
      const src = fs.readFileSync(path.join(root, file), 'utf8')
      expect(src).toMatch(/hasWritten(Preface|Postface)\(textSlug\)/)
    }
  })
})

describe('page titles are per page (UX-304)', () => {
  it.each([
    'app/essence/layout.tsx',
    'app/developer/layout.tsx',
    'app/knowledge/layout.tsx',
    'app/roadmap/page.tsx',
    'app/engine/page.tsx',
    'app/acknowledgments/page.tsx',
    'app/[text]/preface/page.tsx',
    'app/[text]/postface/page.tsx',
  ])('%s exports its own title', (file) => {
    const src = fs.readFileSync(path.join(__dirname, '..', file), 'utf8')
    expect(src).toMatch(/title: |generateMetadata/)
  })
})

describe('essence page titles (UX-304)', () => {
  it('each essence page has its own title and description', async () => {
    const digests = getAllTattvaDigests()
    const metas = await Promise.all(
      digests.map(d => generateMetadata({ params: Promise.resolve({ slug: d.slug }) })),
    )
    digests.forEach((d, i) => expect(metas[i].title).toContain(d.title))
    expect(new Set(metas.map(m => m.title)).size).toBe(digests.length)
    expect(new Set(metas.map(m => m.description)).size).toBe(digests.length)
  })
})
