/**
 * UX-309: the saved-verses page lists saved verses with links and removes them. Covers add (via storage),
 * list, remove and the empty state.
 */
import React from 'react'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import '@testing-library/jest-dom'
import SavedVersesClient, { parseSavedId, SAVED_KEY } from '@/app/saved/SavedVersesClient'

describe('saved verses (UX-309)', () => {
  beforeEach(() => localStorage.clear())

  it('parses a saved id into book, chapter and verse', () => {
    expect(parseSavedId('bhagavad-gita_2_47')).toEqual({ slug: 'bhagavad-gita', chapter: 2, verse: 47 })
    expect(parseSavedId('../etc_1_1')).toBeNull()
    expect(parseSavedId('nonsense')).toBeNull()
  })

  it('shows the empty state when nothing is saved', async () => {
    render(<SavedVersesClient />)
    expect(await screen.findByTestId('saved-empty')).toBeInTheDocument()
  })

  it('lists saved verses with links to them', async () => {
    localStorage.setItem(SAVED_KEY, JSON.stringify(['bhagavad-gita_2_47', 'kena-upanishad_1_1']))
    render(<SavedVersesClient />)
    const list = await screen.findByTestId('saved-list')
    const links = list.querySelectorAll('a')
    expect(links).toHaveLength(2)
    expect(links[0].getAttribute('href')).toBe('/bhagavad-gita/2/47')
  })

  it('removes a verse and keeps the rest in storage', async () => {
    localStorage.setItem(SAVED_KEY, JSON.stringify(['bhagavad-gita_2_47', 'kena-upanishad_1_1']))
    render(<SavedVersesClient />)
    const removeButtons = await screen.findAllByRole('button', { name: 'Remove' })
    fireEvent.click(removeButtons[0])
    await waitFor(() => expect(JSON.parse(localStorage.getItem(SAVED_KEY) as string)).toEqual(['kena-upanishad_1_1']))
    expect(screen.getAllByRole('button', { name: 'Remove' })).toHaveLength(1)
  })
})
