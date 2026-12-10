import React from 'react'
import { render, screen } from '@testing-library/react'
import '@testing-library/jest-dom'
import { vedicDataService } from '@/lib/data-service'
import VerseCommentarySection from '@/components/shloka/verse-commentary-section'
import { SourcedTranslations, VerseTextCredit } from '@/components/shloka/provenance'
import { licenceLabel, coversRange } from '@/lib/provenance'

jest.mock('@/lib/server-lake', () => ({ getVersesFromLakeServer: jest.fn().mockResolvedValue([]) }))
jest.mock('@/components/shloka/rating-telemetry', () => ({ __esModule: true, default: () => null }))

const src = (id: string, extra: Record<string, unknown> = {}) => ({
  source_id: id, work: `Work ${id}`, edition: `Ed ${id}`, translator_or_editor: `Tr ${id}`,
  year: 1898, licence: 'public-domain', source_ref: 'Kh. 1.1', ...extra,
})
const layer = (author: string, id: string, extra: Record<string, unknown> = {}) => ({
  author, type: 'commentary', lang: 'en', content: `text by ${author}`, source: src(id), review: 'sampled', ...extra,
})
const enrich = (verses: unknown[]) =>
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  (vedicDataService as any).enrichVerses(verses) as Promise<Array<{ id: string; layers: Array<Record<string, unknown>> }>>

describe('UI-PROV-01 data service', () => {
  it('keeps more than 2 authors when layers carry a source', async () => {
    const [v] = await enrich([{ id: 'b_1_1', layers: ['a', 'b', 'c', 'd'].map((a) => layer(a, `s-${a}`)) }])
    expect(v.layers).toHaveLength(4)
  })

  it('still caps unsourced layers at 2 authors', async () => {
    const plain = (a: string) => ({ author: a, type: 'commentary', lang: 'en', content: `unsourced distinct text ${a} xyz` })
    const [v] = await enrich([{ id: 'b_1_1', layers: ['a', 'b', 'c'].map(plain) }])
    expect(v.layers).toHaveLength(2)
  })

  it('attaches a covers passage to the covered verses with inherited_from', async () => {
    const covered = ['b_1_3', 'b_1_4']
    const [v3, v4, v5] = await enrich([
      { id: 'b_1_3', layers: [layer('sastri', 's-1', { covers: covered })] },
      { id: 'b_1_4', layers: [] },
      { id: 'b_1_5', layers: [] },
    ])
    expect(v3.layers).toHaveLength(1)
    expect(v3.layers[0].inherited_from).toBeUndefined()
    expect(v4.layers).toHaveLength(1)
    expect(v4.layers[0].inherited_from).toBe('b_1_3')
    expect(v5.layers).toHaveLength(0)
  })

  it('does not inherit when the verse has its own layer from that source', async () => {
    const [, v4] = await enrich([
      { id: 'b_1_3', layers: [layer('sastri', 's-1', { covers: ['b_1_3', 'b_1_4'] })] },
      { id: 'b_1_4', layers: [layer('sastri', 's-1', { content: 'own text of verse four' })] },
    ])
    expect(v4.layers).toHaveLength(1)
    expect(v4.layers[0].inherited_from).toBeUndefined()
  })
})

describe('UI-PROV-01 rendering', () => {
  const props = {
    languageSelection: 'all', scholarSelection: [] as string[],
    getScholarMeta: (k: string) => ({ name: k, bio: '', label: k, icon: '' }),
    normalizeScholarKey: (a: string) => a, getLanguageLabel: (l: string) => l,
    cleanText: (t: string) => t, verseId: 'b_1_1',
  }

  it('renders more than 2 authors, each with a provenance line', () => {
    const commentaries = ['a', 'b', 'c'].map((a) => layer(a, `s-${a}`))
    render(<VerseCommentarySection {...props} commentaries={commentaries} />)
    expect(screen.getAllByTestId('provenance-line')).toHaveLength(3)
    expect(screen.getByText(/text by c/)).toBeInTheDocument()
  })

  it('shows translator, work, edition, year, licence and a source link', () => {
    const l = layer('gretil-author', 'g-1', { source: src('g-1', { licence: 'cc-by-nc-sa-4.0', source_ref: 'p. 4 / https://gretil.sub.uni-goettingen.de/x.htm' }) })
    render(<VerseCommentarySection {...props} commentaries={[l]} />)
    const line = screen.getByTestId('provenance-line')
    expect(line).toHaveTextContent('Tr g-1 · Work g-1 · Ed g-1 · 1898 · CC BY-NC-SA 4.0 — GRETIL · p. 4')
    expect(screen.getByRole('link', { name: 'source' })).toHaveAttribute('href', 'https://gretil.sub.uni-goettingen.de/x.htm')
  })

  it('renders a covers group with a range note', () => {
    const l = layer('sastri', 's-1', { covers: ['k_1_17', 'k_1_18', 'k_1_19', 'k_1_20'] })
    render(<VerseCommentarySection {...props} commentaries={[l]} />)
    expect(screen.getByTestId('covers-note')).toHaveTextContent('Covers verses 1.17–1.20')
  })

  it('points to the first verse instead of repeating an inherited passage', () => {
    const l = layer('sastri', 's-1', { covers: ['k_1_3', 'k_1_4'], inherited_from: 'k_1_3', _pointer: true })
    render(<VerseCommentarySection {...props} commentaries={[l]} />)
    expect(screen.getByTestId('covers-note')).toHaveTextContent('This passage covers verses 1.3–1.4')
    expect(screen.queryByText(/text by sastri/)).toBeNull()
    expect(screen.getByTestId('covers-pointer')).toBeInTheDocument()
  })

  it('renders sourced translations with provenance and IAST in a Roman font', () => {
    const l = { type: 'translation', lang: 'en', script: 'iast', content: 'keneṣitaṃ', source: src('t-1') }
    render(<SourcedTranslations layers={[l]} />)
    expect(screen.getByText('keneṣitaṃ')).toHaveClass('font-sans')
    expect(screen.getByTestId('provenance-line')).toHaveTextContent('Public domain')
  })

  it('shows the Wikisource credit for Kena and none for other books', () => {
    const { unmount } = render(<VerseTextCredit textSlug="kena-upanishad" />)
    expect(screen.getByTestId('verse-text-credit')).toHaveTextContent('Sanskrit text: Wikisource, CC BY-SA 4.0')
    expect(screen.getByRole('link')).toHaveAttribute('href', expect.stringContaining('sa.wikisource.org'))
    unmount()
    render(<VerseTextCredit textSlug="isha-upanishad" />)
    expect(screen.queryByTestId('verse-text-credit')).toBeNull()
  })

  it('formats licences and ranges', () => {
    expect(licenceLabel('public-domain')).toBe('Public domain')
    expect(licenceLabel('cc-by-sa-4.0', 'https://sa.wikisource.org/x')).toBe('CC BY-SA 4.0 — Wikisource')
    expect(coversRange(['a_2_1'])).toBeNull()
  })
})
