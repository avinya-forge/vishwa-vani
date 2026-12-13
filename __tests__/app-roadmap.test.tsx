import React from 'react'
import { render, screen, fireEvent } from '@testing-library/react'
import '@testing-library/jest-dom'
import RoadmapClient from '@/app/roadmap/RoadmapClient'

const mockRoadmapStats = {
  totalBooks: 18,
  completedBooks: 7,
  pipelineBooks: 11,
  completedVerses: 1053,
  pipelineVerses: 290000,
  databaseVerses: 126306,
  completedChapters: 35,
  pipelineChapters: 4155,
  totalAuthors: 12,
  totalLangs: 4,
  categories: ['itihas', 'upanishad', 'purana', 'veda', 'other']
}

describe('RoadmapClient Component', () => {
  it('renders the roadmap header and standard scriptural metrics', () => {
    render(<RoadmapClient stats={mockRoadmapStats} />)

    expect(screen.getByText(/Roadmap & Standard Scriptural Metrics/i)).toBeInTheDocument()
    expect(screen.getByText(/Our Scriptural/i)).toBeInTheDocument()
    expect(screen.getAllByText('Pipeline').length).toBeGreaterThan(0)
  })

  it('shows the GOLD pool only when a book is GOLD in the manifest (owner rule, 13 Dec 2026)', () => {
    render(<RoadmapClient stats={mockRoadmapStats} />)

    // No book is GOLD yet, so the GOLD pool is not shown; the books stay in the pipeline pool.
    expect(screen.queryByText(/GOLD: complete and sourced/i)).not.toBeInTheDocument()
    expect(screen.getByText('Bhagavad Gita')).toBeInTheDocument()
    expect(screen.getByText('Kena Upanishad')).toBeInTheDocument()
  })

  it('filters by pool tabs (GOLD vs Ingestion Pipeline)', () => {
    render(<RoadmapClient stats={mockRoadmapStats} />)

    // With no GOLD book, the GOLD filter shows no pool and the pipeline pool stays visible.
    fireEvent.click(screen.getByRole('button', { name: /GOLD \(/i }))
    expect(screen.queryByText(/GOLD: complete and sourced/i)).not.toBeInTheDocument()

    fireEvent.click(screen.getByRole('button', { name: /Ingestion Pipeline/i }))
    expect(screen.getByText(/Pool 2: Ingestion & Pipeline/i)).toBeInTheDocument()
  })

  it('renders the Three-Tier Data Certification Standards and AppSec cards', () => {
    render(<RoadmapClient stats={mockRoadmapStats} />)

    expect(screen.getByText(/Three-Tier Data Certification Standards/i)).toBeInTheDocument()
    expect(screen.getByText('Gold Tier')).toBeInTheDocument()
    expect(screen.getAllByText('Silver Tier').length).toBeGreaterThan(0)
    expect(screen.getAllByText('Bronze Tier').length).toBeGreaterThan(0)
    expect(screen.getByText(/Application Security & Authentic Data Integrity/i)).toBeInTheDocument()
  })
})
