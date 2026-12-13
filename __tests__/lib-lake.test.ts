/**
 * TEST-001: lib/lake.ts is the browser client for /api/lake. These tests call the real module
 * with fetch stubbed, and check the request it sends and the result it returns.
 */
import { getVersesFromLake, searchLake } from '@/lib/lake'

describe('lib/lake.ts (client for /api/lake)', () => {
  const fetchMock = jest.fn()
  beforeEach(() => {
    fetchMock.mockReset()
    ;(globalThis as unknown as { fetch: unknown }).fetch = fetchMock
  })

  const ok = (body: unknown) => ({ ok: true, json: async () => body })

  it('getVersesFromLake posts a QUERY_VERSES request and returns the verses', async () => {
    fetchMock.mockResolvedValueOnce(ok({ verses: [{ verse: 1 }] }))
    const verses = await getVersesFromLake('kena-upanishad', 1)
    expect(verses).toEqual([{ verse: 1 }])
    const [url, init] = fetchMock.mock.calls[0]
    expect(url).toBe('/api/lake')
    expect(JSON.parse(init.body)).toMatchObject({ action: 'QUERY_VERSES', textSlug: 'kena-upanishad', chapter: 1 })
  })

  it('getVersesFromLake throws when the API answers with an error', async () => {
    fetchMock.mockResolvedValueOnce({ ok: false, json: async () => ({}) })
    await expect(getVersesFromLake('kena-upanishad', 1)).rejects.toThrow('Failed to fetch from lake API')
  })

  it('searchLake returns nothing for a query shorter than two characters, without calling the API', async () => {
    const result = await searchLake('a')
    expect(result).toEqual({ results: [], summary: null })
    expect(fetchMock).not.toHaveBeenCalled()
  })

  it('searchLake sends SEARCH_LAKE for each lake shard and flattens the results', async () => {
    fetchMock.mockResolvedValue(ok({ results: [{ id: 'x' }], summary: 'one' }))
    const result = await searchLake('dharma')
    expect(fetchMock).toHaveBeenCalled()
    const actions = fetchMock.mock.calls.map(c => JSON.parse(c[1].body).action)
    expect(new Set(actions)).toEqual(new Set(['SEARCH_LAKE']))
    expect(result.summary).toBe('one')
    expect(result.results.length).toBeGreaterThan(0)
  })
})
