/**
 * Chunk 3a regression tests (security and ops, 13 Dec 2026).
 * BUG-089 signup failure is reported; SEC-020 CI pins; SEC-021 slug guard; dependency cleanup.
 */
import fs from 'fs'
import path from 'path'
import type { NextRequest } from 'next/server'

jest.mock('next/server', () => ({
  NextResponse: {
    json: (data: unknown, options?: { status?: number }) => ({
      status: options?.status || 200,
      json: async () => data,
    }),
  },
}))

jest.mock('@/lib/server-lake', () => ({
  addSubscriber: jest.fn(),
  getSubscribersCount: jest.fn(),
}))

import { addSubscriber } from '@/lib/server-lake'
import { POST } from '@/app/api/newsletter/subscribe/route'
import { vedicDataService } from '@/lib/data-service'

const root = path.join(__dirname, '..')
const read = (rel: string) => fs.readFileSync(path.join(root, rel), 'utf8')

function req(body: unknown, ip: string): NextRequest {
  const raw = JSON.stringify(body)
  return {
    method: 'POST',
    url: 'https://www.vishwa-vani.co.uk/api/newsletter/subscribe',
    json: async () => body,
    text: async () => raw,
    headers: {
      get: (k: string) => ({
        'content-type': 'application/json',
        'x-forwarded-for': ip,
        origin: 'https://www.vishwa-vani.co.uk',
        host: 'www.vishwa-vani.co.uk',
      } as Record<string, string>)[k.toLowerCase()] ?? null,
    },
  } as unknown as NextRequest
}

describe('BUG-089: a signup that is not stored is reported as a failure', () => {
  it('returns 503 and no success flag when the database write failed', async () => {
    ;(addSubscriber as jest.Mock).mockResolvedValueOnce({ success: false, isNew: false, message: 'Signups are temporarily unavailable.' })
    const res = await POST(req({ email: 'seeker@example.org' }, '198.51.100.20'))
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()
    expect((res as unknown as { status: number }).status).toBe(503)
    expect(json.success).toBeUndefined()
    expect(json.code).toBe('SIGNUP_UNAVAILABLE')
  })

  it('the server-lake fallback no longer claims success', () => {
    const src = read('lib/server-lake.ts')
    const fallback = src.slice(src.indexOf('BUG-089'), src.indexOf('export async function getAllSubscribers'))
    expect(fallback).toMatch(/success: false/)
    expect(fallback).not.toMatch(/success: true/)
  })
})

describe('SEC-021: a book slug is never used as an unchecked path', () => {
  it.each(['../../etc', '..%2f..%2fetc', 'bhagavad-gita/../x', 'Bhagavad-Gita', '.hidden'])(
    'refuses %s',
    async slug => {
      const chapters = await vedicDataService.getChapterData(slug, 1)
      expect(chapters).toBeNull()
    },
  )

  it('the loader itself refuses an unsafe slug', async () => {
    const loader = (vedicDataService as unknown as { loadFromJson: (s: string, n: number) => Promise<unknown[]> }).loadFromJson.bind(vedicDataService)
    await expect(loader('../../package', 1)).resolves.toEqual([])
    await expect(loader('bhagavad-gita', 0)).resolves.toEqual([])
  })
})

describe('SEC-020: CI runs with least privilege and a pinned deploy CLI', () => {
  const ci = read('.github/workflows/ci-cd.yml')

  it('does not leave the checkout token on disk', () => {
    expect(ci.match(/persist-credentials: false/g)?.length).toBeGreaterThanOrEqual(2)
  })

  it('pins the Vercel CLI instead of latest', () => {
    expect(ci).toMatch(/vercel@68\.0\.0/)
    expect(ci).not.toMatch(/vercel@latest/)
  })

  it('the production environment points at the www host', () => {
    expect(ci).toMatch(/url: https:\/\/www\.vishwa-vani\.co\.uk/)
    expect(ci).not.toMatch(/url: https:\/\/vishwa-vani\.co\.uk/)
  })

  it('the deploy job has a timeout and read-only token permissions', () => {
    expect(ci).toMatch(/deploy:[\s\S]*timeout-minutes: 20[\s\S]*permissions:\n\s+contents: read/)
  })
})

describe('dependency cleanup (SEC-DEP)', () => {
  const pkg = JSON.parse(read('package.json'))

  it('no longer depends on packages the app never imports', () => {
    for (const name of ['@xenova/transformers', 'crawlee', 'cheerio', 'playwright']) {
      expect(pkg.dependencies[name]).toBeUndefined()
    }
  })

  it('pins the transitive packages with advisories to fixed versions', () => {
    expect(pkg.overrides.ws).toBeDefined()
    expect(pkg.overrides['postcss-selector-parser']).toBeDefined()
  })

  it('zod is at a release with no open advisory (>= 4.6.6)', () => {
    expect(pkg.dependencies.zod).toMatch(/4\.6\.[7-9]|4\.[7-9]|[5-9]\./)
  })
})

describe('BUG-086: feedback is delivered or honestly refused', () => {
  const { POST: feedbackPost } = jest.requireActual('@/app/api/feedback/route') as typeof import('@/app/api/feedback/route')
  const body = { type: 'Bug', message: 'x'.repeat(60), email: '' }
  const feedbackReq = (ip: string) => {
    const raw = JSON.stringify(body)
    return {
      method: 'POST',
      url: 'https://www.vishwa-vani.co.uk/api/feedback',
      json: async () => body,
      text: async () => raw,
      headers: { get: (k: string) => ({ 'content-type': 'application/json', 'x-forwarded-for': ip, origin: 'https://www.vishwa-vani.co.uk', host: 'www.vishwa-vani.co.uk' } as Record<string, string>)[k.toLowerCase()] ?? null },
    } as unknown as Request
  }
  // jsdom has no fetch: install a stub for the test and return it so calls can be checked.
  const installFetch = (r: { status: number }) => {
    const f = jest.fn(async () => ({ ok: r.status < 300, status: r.status, json: async () => ({ html_url: 'https://github.com/x/y/issues/1' }) }))
    ;(globalThis as unknown as { fetch: unknown }).fetch = f
    return f
  }
  const env = process.env as Record<string, string | undefined>
  const saved = { node: env.NODE_ENV, token: env.GITHUB_TOKEN }
  afterEach(() => {
    env.NODE_ENV = saved.node
    if (saved.token === undefined) delete env.GITHUB_TOKEN
    else env.GITHUB_TOKEN = saved.token
    jest.restoreAllMocks()
  })

  it('production without a token answers 503 and does not call GitHub', async () => {
    env.NODE_ENV = 'production'
    delete env.GITHUB_TOKEN
    const fetchSpy = installFetch({ status: 201 })
    const res = await feedbackPost(feedbackReq('198.51.100.40'))
    expect((res as unknown as { status: number }).status).toBe(503)
    expect(fetchSpy).not.toHaveBeenCalled()
  })

  it('with a token, the report is sent to GitHub', async () => {
    env.NODE_ENV = 'production'
    env.GITHUB_TOKEN = 'test-token'
    const fetchSpy = installFetch({ status: 201 })
    const res = await feedbackPost(feedbackReq('198.51.100.41'))
    expect((res as unknown as { status: number }).status).toBe(200)
    expect(fetchSpy).toHaveBeenCalledWith('https://api.github.com/repos/avinya-forge/vishwa-vani/issues', expect.anything())
  })
})

describe('RATE-01/02: commentary ratings are delivered (BUG-086 class)', () => {
  const { POST: ratingPost } = jest.requireActual('@/app/api/commentary-rating/route') as typeof import('@/app/api/commentary-rating/route')
  // The exact body components/shloka/rating-telemetry.tsx sends.
  const body = { verseId: 'isha-upanishad_1_18', scholarId: 'shankara', language: 'en', rating: 4 }
  const ratingReq = (ip: string) => {
    const raw = JSON.stringify(body)
    return {
      method: 'POST',
      url: 'https://www.vishwa-vani.co.uk/api/commentary-rating',
      json: async () => body,
      text: async () => raw,
      headers: { get: (k: string) => ({ 'content-type': 'application/json', 'x-forwarded-for': ip, origin: 'https://www.vishwa-vani.co.uk', host: 'www.vishwa-vani.co.uk' } as Record<string, string>)[k.toLowerCase()] ?? null },
    } as unknown as Request
  }
  const env = process.env as Record<string, string | undefined>
  const saved = { node: env.NODE_ENV, token: env.GITHUB_TOKEN }
  afterEach(() => {
    env.NODE_ENV = saved.node
    if (saved.token === undefined) delete env.GITHUB_TOKEN; else env.GITHUB_TOKEN = saved.token
    jest.restoreAllMocks()
  })
  const stub = (status: number) => {
    const f = jest.fn(async () => ({ ok: status < 300, status, json: async () => ({ html_url: 'https://github.com/x/y/issues/2' }) }))
    ;(globalThis as unknown as { fetch: unknown }).fetch = f
    return f
  }

  it('production without a token answers 503 and does not call GitHub', async () => {
    env.NODE_ENV = 'production'; delete env.GITHUB_TOKEN
    const f = stub(201)
    const res = await ratingPost(ratingReq('198.51.100.60'))
    expect((res as unknown as { status: number }).status).toBe(503)
    expect(f).not.toHaveBeenCalled()
  })

  it('with a token, a successful GitHub issue is reported as success', async () => {
    env.NODE_ENV = 'production'; env.GITHUB_TOKEN = 'test-token'
    const f = stub(201)
    const res = await ratingPost(ratingReq('198.51.100.61'))
    expect((res as unknown as { status: number }).status).toBe(200)
    expect(f).toHaveBeenCalled()
  })
})

describe('BUG-001: npm audit scripts point at files that exist', () => {
  const scripts = JSON.parse(read('package.json')).scripts as Record<string, string>
  it('every audit script names an existing file', () => {
    for (const [name, cmd] of Object.entries(scripts)) {
      if (!name.startsWith('audit')) continue
      for (const f of cmd.match(/scripts\/[\w./-]+/g) ?? []) {
        expect({ name, exists: fs.existsSync(path.join(root, f)) }).toEqual({ name, exists: true })
      }
    }
  })
})

describe('DOC-001: one version number', () => {
  it('the README version badge matches package.json', () => {
    const version = JSON.parse(read('package.json')).version as string
    expect(read('README.md')).toContain(`version-v${version}-orange`)
  })
})

describe('CI workflows are valid YAML with one key per name', () => {
  it.each(['ci-cd.yml', 'live-check.yml', 'feedback-digest.yml'])('%s parses', file => {
    const y = require('js-yaml') as { load: (s: string) => unknown }
    const doc = y.load(read(`.github/workflows/${file}`)) as { jobs: Record<string, unknown> }
    expect(Object.keys(doc.jobs).length).toBeGreaterThan(0)
  })
})
