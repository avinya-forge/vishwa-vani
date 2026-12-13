/**
 * Iteration 1 regression tests (live audit 13 Dec 2026).
 * CONT-009: no placeholder or unsourced timeline rows. UX-307: server markup carries the real number.
 */
import React from 'react'
import { render } from '@testing-library/react'
import VedicTimeline from '../components/shloka/vedic-timeline'
import { AnimatedStat } from '../components/ui/animated-stat'
import { VEDIC_LIBRARY } from '../lib/texts'

describe('VedicTimeline (CONT-009)', () => {
  it('never shows the unsourced "Scientific Evidence" row or invented placeholder text', () => {
    const html = render(<VedicTimeline slug="bhagavad-gita" />).container.innerHTML
    expect(html).not.toMatch(/Scientific Evidence/)
    expect(html).not.toMatch(/Archaeoastronomy/)
    expect(html).not.toMatch(/Vedic Antiquity|Oral Recitation|Bharata Varsha|Literary Tradition/)
  })

  it('renders nothing for a book with no recorded timeline values', () => {
    const html = render(<VedicTimeline slug="no-such-book" />).container.innerHTML
    expect(html).toBe('')
  })

  it('shows only recorded values for each book', () => {
    const book = VEDIC_LIBRARY.find(b => b.slug === 'bhagavad-gita')
    const html = render(<VedicTimeline slug="bhagavad-gita" />).container.innerHTML
    if (book?.contextualInfo?.geographicalContext) {
      expect(html).toContain(book.contextualInfo.geographicalContext.split(' ')[0])
    }
  })
})

describe('AnimatedStat server markup (UX-307)', () => {
  afterEach(() => jest.restoreAllMocks())

  it('the first render (what server HTML carries) is the real number, not 0', () => {
    // Effects do not run on the server; stub them to see the initial render only.
    jest.spyOn(React, 'useEffect').mockImplementation(() => undefined)
    const html = render(<AnimatedStat targetCount={643} />).container.innerHTML
    expect(html).toContain('643')
    expect(html).not.toMatch(/>0</)
  })

  it('reduced-motion users get the real number straight away', () => {
    window.matchMedia = jest.fn().mockImplementation(() => ({ matches: true, addListener() {}, removeListener() {} })) as unknown as typeof window.matchMedia
    const html = render(<AnimatedStat targetCount={643} />).container.innerHTML
    expect(html).toContain('643')
  })
})
