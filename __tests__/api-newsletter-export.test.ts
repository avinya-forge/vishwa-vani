jest.mock('next/server', () => ({
  NextResponse: {
    json: (body: unknown, init?: { status?: number }) => ({
      status: init?.status ?? 200,
      json: async () => body,
    }),
  },
}));

const getAllSubscribers = jest.fn().mockResolvedValue([
  { id: '1', email: 'seeker@example.org', language: 'en', scripturePreference: 'all', status: 'active', createdAt: '2026-01-01' },
]);
jest.mock('@/lib/server-lake', () => ({ getAllSubscribers: () => getAllSubscribers() }));

import type { NextRequest } from 'next/server';
import { GET } from '@/app/api/newsletter/export/route';

// Mutate process.env in place (never reassign it) and restore the keys we touch.
const env = process.env as Record<string, string | undefined>;
const TOUCHED = ['NODE_ENV', 'ADMIN_API_TOKEN'] as const;
const saved = Object.fromEntries(TOUCHED.map((k) => [k, env[k]]));
function restoreEnv() {
  for (const k of TOUCHED) {
    if (saved[k] === undefined) delete env[k];
    else env[k] = saved[k];
  }
}
const TOKEN = 't'.repeat(40);

function makeRequest(authorization?: string): NextRequest {
  return {
    url: 'https://www.vishwa-vani.co.uk/api/newsletter/export',
    headers: { get: (k: string) => (k.toLowerCase() === 'authorization' ? authorization ?? null : null) },
  } as unknown as NextRequest;
}

describe('GET /api/newsletter/export', () => {
  afterEach(() => {
    restoreEnv();
    getAllSubscribers.mockClear();
  });

  it('returns 404 in production without a token and does not read subscribers', async () => {
    env.NODE_ENV = 'production';
    env.ADMIN_API_TOKEN = TOKEN;

    const res = await GET(makeRequest());
    expect(res.status).toBe(404);
    expect(getAllSubscribers).not.toHaveBeenCalled();
  });

  it('returns 404 in production when ADMIN_API_TOKEN is not configured', async () => {
    env.NODE_ENV = 'production';
    delete env.ADMIN_API_TOKEN;

    const res = await GET(makeRequest(`Bearer ${TOKEN}`));
    expect(res.status).toBe(404);
    expect(getAllSubscribers).not.toHaveBeenCalled();
  });

  it('returns subscribers in production with the correct token', async () => {
    env.NODE_ENV = 'production';
    env.ADMIN_API_TOKEN = TOKEN;

    const res = await GET(makeRequest(`Bearer ${TOKEN}`));
    expect(res.status).toBe(200);
    const data = await res.json();
    expect(data.count).toBe(1);
  });
});
