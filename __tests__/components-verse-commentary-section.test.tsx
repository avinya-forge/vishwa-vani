import React from 'react'
import { render, screen } from '@testing-library/react'
import VerseCommentarySection from '@/components/shloka/verse-commentary-section'

jest.mock('@/components/shloka/rating-telemetry', () => ({ __esModule: true, default: () => null }))

const base = {
  languageSelection: 'all',
  scholarSelection: [] as string[],
  getScholarMeta: () => ({ name: 'N', bio: '', label: 'Label', icon: 'i' }),
  normalizeScholarKey: (a: string) => a,
  getLanguageLabel: (l: string) => l,
  cleanText: (t: string) => t,
  verseId: 'v1',
}

describe('VerseCommentarySection', () => {
  it('shows an honest note when the verse has no sourced commentary', () => {
    render(<VerseCommentarySection {...base} commentaries={[]} hasAnyCommentary={false} />)
    expect(screen.getByTestId('no-sourced-commentary')).toHaveTextContent('No sourced commentary yet')
  })

  it('renders nothing extra when commentary exists but none is selected', () => {
    const { container } = render(<VerseCommentarySection {...base} commentaries={[]} />)
    expect(container).toBeEmptyDOMElement()
  })

  it('renders a layer when present', () => {
    render(<VerseCommentarySection {...base} commentaries={[{ author: 'a', lang: 'en', content: 'Real text' }]} />)
    expect(screen.getByText('Real text')).toBeInTheDocument()
  })
})
