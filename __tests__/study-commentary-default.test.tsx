/**
 * Commentary UI (owner, 13 Dec 2026): commentaries are OFF by default. The reader turns them on,
 * then chooses one or more scholars. Sourced layers follow the same rule as every other layer.
 */
import React from 'react'
import { render, screen, fireEvent, within } from '@testing-library/react'
import '@testing-library/jest-dom'
import StudyClient from '@/components/shloka/study-client'

jest.mock('next/navigation', () => ({
  useRouter: () => ({ push: jest.fn(), replace: jest.fn(), prefetch: jest.fn() }),
}))
jest.mock('next/link', () => {
  return function MockLink({ href, children, className }: { href: string; children: React.ReactNode; className?: string }) {
    return <a href={href} className={className}>{children}</a>
  }
})

const verses = [
  {
    id: 'bg_2_47', chapter: 2, verse: 47,
    original: 'कर्मण्येवाधिकारस्ते',
    transliteration: 'karmaṇy evādhikāras te',
    translation: 'You have a right to action alone.',
    layers: [
      { type: 'commentary', author: 'shankara', author_name: 'Shankara', author_label: 'Shankara', lang: 'en', content: 'Shankara on the right to action and not to its fruit.', source: { edition: 'Sastri 1898' } },
      { type: 'commentary', author: 'telang', author_name: 'Telang', author_label: 'Telang', lang: 'en', content: 'Telang on action without attachment to results.' },
    ],
  },
]

describe('StudyClient commentaries', () => {
  beforeAll(() => {
    HTMLCanvasElement.prototype.getContext = jest.fn(() => ({
      measureText: jest.fn(() => ({ width: 100 })), fillText: jest.fn(), fillRect: jest.fn(),
      scale: jest.fn(), clearRect: jest.fn(),
    })) as unknown as typeof HTMLCanvasElement.prototype.getContext
  })
  beforeEach(() => { localStorage.clear() })

  it('shows no commentary text by default, even for sourced layers', () => {
    render(<StudyClient textSlug="bhagavad-gita" chapter={2} verses={verses} />)
    expect(screen.queryByText(/Shankara on the right to action/)).not.toBeInTheDocument()
    expect(screen.queryByText(/Telang on action without attachment/)).not.toBeInTheDocument()
    const toggle = screen.getByRole('button', { name: /Commentary/i })
    expect(toggle).toHaveAttribute('aria-pressed', 'false')
  })

  it('turning commentaries on shows every scholar as a chip, all selected', () => {
    render(<StudyClient textSlug="bhagavad-gita" chapter={2} verses={verses} />)
    fireEvent.click(screen.getByRole('button', { name: /Commentary/i }))
    const group = screen.getByRole('group', { name: /Commentary scholars/i })
    expect(within(group).getByRole('button', { name: 'Shankara' })).toHaveAttribute('aria-pressed', 'true')
    expect(within(group).getByRole('button', { name: 'Telang' })).toHaveAttribute('aria-pressed', 'true')
    expect(screen.getByText(/Shankara on the right to action/)).toBeInTheDocument()
    expect(screen.getByText(/Telang on action without attachment/)).toBeInTheDocument()
  })

  it('a scholar chip hides only that scholar', () => {
    render(<StudyClient textSlug="bhagavad-gita" chapter={2} verses={verses} />)
    fireEvent.click(screen.getByRole('button', { name: /Commentary/i }))
    fireEvent.click(screen.getByRole('button', { name: 'Telang' }))
    expect(screen.getByText(/Shankara on the right to action/)).toBeInTheDocument()
    expect(screen.queryByText(/Telang on action without attachment/)).not.toBeInTheDocument()
  })

  it('turning commentaries off hides them again', () => {
    render(<StudyClient textSlug="bhagavad-gita" chapter={2} verses={verses} />)
    const toggle = screen.getByRole('button', { name: /Commentary/i })
    fireEvent.click(toggle)
    fireEvent.click(toggle)
    expect(screen.queryByText(/Shankara on the right to action/)).not.toBeInTheDocument()
  })
})
