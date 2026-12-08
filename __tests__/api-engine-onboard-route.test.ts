jest.mock('next/server', () => {
    return {
        NextResponse: {
            json: jest.fn().mockImplementation((body, init) => {
                return {
                    status: init?.status ?? 200,
                    json: async () => body,
                };
            }),
        },
    };
});

// The engine writes to data/manifest.json and public/vedic-lake.db under its
// rootDir. Mock it so tests never touch real scripture content (BUG-002).
const processBookEndToEnd = jest.fn().mockResolvedValue({
    success: true,
    totalVerses: 0,
    shardsCount: 0,
    extractedTokensCount: 0,
});
jest.mock('@/lib/engine/orchestrator', () => ({
    VishwaVaniEngine: jest.fn().mockImplementation(() => ({ processBookEndToEnd })),
}));

import { POST } from '../app/api/engine/onboard/route';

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

function makeRequest(body: unknown, authorization?: string): Request {
    return {
        json: async () => body,
        headers: { get: (k: string) => (k.toLowerCase() === 'authorization' ? authorization ?? null : null) },
    } as unknown as Request;
}

describe('POST /api/engine/onboard', () => {
    afterEach(() => {
        restoreEnv();
        processBookEndToEnd.mockClear();
    });

    it('should reject invalid slugs for directory traversal', async () => {
        const res = await POST(makeRequest({ slug: '../secrets' }));
        expect(res.status).toBe(400);

        const data = await res.json();
        expect(data.error).toMatch(/Invalid slug format detected: \.\.\/secrets/);
        expect(processBookEndToEnd).not.toHaveBeenCalled();
    });

    it('should accept valid slugs and pass them to the engine', async () => {
        const res = await POST(makeRequest({ slug: 'bhagavad-gita', dryRun: true }));
        expect(res.status).toBe(200);
        expect(processBookEndToEnd).toHaveBeenCalledTimes(1);
        expect(processBookEndToEnd.mock.calls[0][0].slug).toBe('bhagavad-gita');
    });

    it('returns 404 in production without the admin token and never runs the engine', async () => {
        env.NODE_ENV = 'production';
        env.ADMIN_API_TOKEN = 'x'.repeat(40);

        const res = await POST(makeRequest({ slug: 'bhagavad-gita' }));
        expect(res.status).toBe(404);
        expect(processBookEndToEnd).not.toHaveBeenCalled();
    });
});
