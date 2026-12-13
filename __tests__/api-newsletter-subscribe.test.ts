jest.mock('next/server', () => ({
  NextResponse: {
    json: (data: unknown, options?: { status?: number }) => ({
      status: options?.status || 200,
      json: async () => data
    })
  }
}))

import { POST, GET } from '@/app/api/newsletter/subscribe/route'
import type { NextRequest } from 'next/server'

// Same-origin POST with a fresh client IP each call, so the per-minute limit does not leak between tests (SEC-019).
let ipCounter = 0
const createMockRequest = (body: unknown) => {
  const raw = JSON.stringify(body)
  const headers = new Map<string, string>([
    ['content-type', 'application/json'],
    ['x-forwarded-for', `203.0.113.${(ipCounter++ % 250) + 1}`],
    ['origin', 'https://www.vishwa-vani.co.uk'],
    ['host', 'www.vishwa-vani.co.uk'],
  ])
  return {
    method: 'POST',
    url: 'https://www.vishwa-vani.co.uk/api/newsletter/subscribe',
    json: async () => body,
    text: async () => raw,
    headers: { get: (k: string) => headers.get(k.toLowerCase()) ?? null },
  } as unknown as NextRequest
}

describe('API: /api/newsletter/subscribe', () => {
  it('subscribes a new email successfully with valid inputs', async () => {
    const testEmail = `seeker_${Date.now()}@vedic.org`
    const req = createMockRequest({
      email: testEmail,
      language: 'hi',
      visitorId: 'vv_test_123',
      scripturePreference: 'bhagavad-gita'
    })

    const res = await POST(req)
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res as unknown as { status: number }).status).toBe(200)
    expect(json.success).toBe(true)
    expect(json.isNew).toBe(true)
  })

  it('updates preferences idempotently when subscribing an existing email', async () => {
    const testEmail = `seeker_repeat_${Date.now()}@vedic.org`
    const req1 = createMockRequest({
      email: testEmail,
      language: 'en'
    })
    await POST(req1)

    const req2 = createMockRequest({
      email: testEmail,
      language: 'mr',
      scripturePreference: 'upanishad'
    })
    const res2 = await POST(req2)
    const json2 = await (res2 as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res2 as unknown as { status: number }).status).toBe(200)
    expect(json2.success).toBe(true)
    expect(json2.isNew).toBe(false)
  })

  it('rejects missing or non-string email with 400', async () => {
    const req = createMockRequest({ email: '' })
    const res = await POST(req)
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res as unknown as { status: number }).status).toBe(400)
    expect(json.error).toMatch(/valid email/i)
  })

  it('rejects invalid email formats with 400', async () => {
    const req = createMockRequest({ email: 'not-an-email-at-all' })
    const res = await POST(req)
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res as unknown as { status: number }).status).toBe(400)
    expect(json.error).toMatch(/valid email/i)
  })

  it('rejects malformed or empty payloads with 400', async () => {
    const req = {
      method: 'POST',
      url: 'https://www.vishwa-vani.co.uk/api/newsletter/subscribe',
      text: async () => '{not json',
      json: async () => { throw new Error('Malformed JSON') },
      headers: { get: (k: string) => (k === 'content-type' ? 'application/json' : k === 'x-forwarded-for' ? '198.51.100.9' : null) }
    } as unknown as NextRequest

    const res = await POST(req)
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res as unknown as { status: number }).status).toBe(400)
    expect(json.error).toMatch(/malformed json/i)
  })

  it('GET returns active subscribers telemetry count', async () => {
    const res = await GET()
    const json = await (res as unknown as { json: () => Promise<Record<string, unknown>> }).json()

    expect((res as unknown as { status: number }).status).toBe(200)
    expect(json.success).toBe(true)
    expect(typeof json.activeSubscribers).toBe('number')
  })
})
