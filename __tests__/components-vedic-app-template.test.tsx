import React from 'react'
import { render, screen, fireEvent } from '@testing-library/react'
import VedicAppTemplate from '@/components/lab/vedic-app-template'

describe('VedicAppTemplate', () => {
  it('opens expanded so the lab is usable straight away', () => {
    render(<VedicAppTemplate title="Test Lab" subtitle="Sub" icon="🧪"><button>Inside</button></VedicAppTemplate>)
    const toggle = screen.getByRole('button', { name: 'Collapse Test Lab' })
    expect(toggle).toHaveAttribute('aria-expanded', 'true')
    expect(screen.queryByText('Open the lab with the arrow above')).not.toBeInTheDocument()
  })

  it('collapses and reopens with the labelled toggle', () => {
    render(<VedicAppTemplate title="Test Lab" subtitle="Sub" icon="🧪"><p>Body</p></VedicAppTemplate>)
    fireEvent.click(screen.getByRole('button', { name: 'Collapse Test Lab' }))
    expect(screen.getByRole('button', { name: 'Open Test Lab' })).toHaveAttribute('aria-expanded', 'false')
    fireEvent.click(screen.getByRole('button', { name: 'Open Test Lab' }))
    expect(screen.getByRole('button', { name: 'Collapse Test Lab' })).toBeInTheDocument()
  })
})
