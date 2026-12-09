jest.mock('next/server', () => ({
  NextResponse: {
    json: (body: unknown, init?: { status?: number }) => ({
      status: init?.status ?? 200,
      json: async () => body,
    }),
  },
}));

import { requireAdmin } from '@/lib/admin-guard';

const TOKEN = 'a'.repeat(40);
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

function req(authorization?: string): Request {
  return {
    headers: { get: (k: string) => (k.toLowerCase() === 'authorization' ? authorization ?? null : null) },
  } as unknown as Request;
}

describe('requireAdmin', () => {
  afterEach(() => {
    restoreEnv();
  });

  it('allows requests outside production', () => {
    env.NODE_ENV = 'development';
    expect(requireAdmin(req())).toBeNull();
  });

  describe('in production', () => {
    beforeEach(() => {
      env.NODE_ENV = 'production';
      env.ADMIN_API_TOKEN = TOKEN;
    });

    it('returns 404 when no Authorization header is sent', () => {
      expect(requireAdmin(req())?.status).toBe(404);
    });

    it('returns 404 for a wrong token', () => {
      expect(requireAdmin(req(`Bearer ${'b'.repeat(40)}`))?.status).toBe(404);
    });

    it('returns 404 for a non-Bearer scheme', () => {
      expect(requireAdmin(req(`Basic ${TOKEN}`))?.status).toBe(404);
    });

    it('allows the correct bearer token', () => {
      expect(requireAdmin(req(`Bearer ${TOKEN}`))).toBeNull();
    });

    it('disables the endpoint when ADMIN_API_TOKEN is unset', () => {
      delete env.ADMIN_API_TOKEN;
      expect(requireAdmin(req(`Bearer ${TOKEN}`))?.status).toBe(404);
    });

    it('disables the endpoint when ADMIN_API_TOKEN is too short', () => {
      env.ADMIN_API_TOKEN = 'short';
      expect(requireAdmin(req('Bearer short'))?.status).toBe(404);
    });
  });
});
