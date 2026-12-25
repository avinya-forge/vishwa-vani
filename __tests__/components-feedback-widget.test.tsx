import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import DeveloperPage from '../app/developer/page'
import FeedbackWidget from '../components/ui/feedback-widget'

// Mock fetch
global.fetch = jest.fn(() =>
  Promise.resolve({
    ok: true,
    json: () => Promise.resolve({ issueUrl: 'https://github.com/vishwa-vani/issues/1' }),
  })
) as jest.Mock

describe('FeedbackWidget', () => {
  beforeEach(() => {
    jest.clearAllMocks()
  })

  it('renders the floating button', () => {
    render(<FeedbackWidget />)
    const button = screen.getByRole('button', { name: /Report an issue/i })
    expect(button).toBeInTheDocument()
  })

  it('opens the modal when the button is clicked', () => {
    render(<FeedbackWidget />)
    const button = screen.getByRole('button', { name: /Report an issue/i })
    fireEvent.click(button)
    expect(screen.getAllByText('Feedback')[0]).toBeInTheDocument()
  })

  it('shows error if message is less than 50 characters', async () => {
    render(<FeedbackWidget />)
    fireEvent.click(screen.getByRole('button', { name: /Report an issue/i }))

    const textarea = screen.getByPlaceholderText(/describe the issue/i)
    fireEvent.change(textarea, { target: { value: 'Too short' } })

    const submitBtn = screen.getByRole('button', { name: /submit/i })
    fireEvent.click(submitBtn)

    expect(await screen.findByText(/at least 50 characters/i)).toBeInTheDocument()
  })

  it('submits successfully and shows confirmation', async () => {
    render(<FeedbackWidget />)
    fireEvent.click(screen.getByRole('button', { name: /Report an issue/i }))

    const longMessage = 'A'.repeat(201);
    const textarea = screen.getByPlaceholderText(/describe the issue/i)
    fireEvent.change(textarea, { target: { value: longMessage } })

    const submitBtn = screen.getByRole('button', { name: /submit/i })
    fireEvent.click(submitBtn)

    await waitFor(() => {
      expect(screen.getByText(/Your feedback has been submitted successfully/i)).toBeInTheDocument()
    })
  })

  const openAndSubmit = (message: string) => {
    fireEvent.click(screen.getByRole('button', { name: /Report an issue/i }))
    fireEvent.change(screen.getByPlaceholderText(/describe the issue/i), { target: { value: message } })
    fireEvent.click(screen.getByRole('button', { name: /submit/i }))
  }

  it('offers a prefilled GitHub issue when the server cannot deliver the report', async () => {
    ;(global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: false,
      json: () => Promise.resolve({ error: 'Feedback is temporarily unavailable.' }),
    })
    render(<FeedbackWidget />)
    const message = 'The third verse & its translation do not match each other at all.'
    openAndSubmit(message)

    const link = await screen.findByRole('link', { name: /post it on GitHub/i })
    const url = new URL(link.getAttribute('href') as string)
    expect(url.origin + url.pathname).toBe('https://github.com/avinya-forge/vishwa-vani/issues/new')
    expect(url.searchParams.get('body')).toBe(message)
  })

  it('does not count surrounding spaces, as the server does not', async () => {
    render(<FeedbackWidget />)
    openAndSubmit('short' + ' '.repeat(60))
    expect(await screen.findByText(/at least 50 characters/i)).toBeInTheDocument()
    expect(global.fetch).not.toHaveBeenCalled()
  })

  it('warns that reports are public and asks for no email', () => {
    render(<FeedbackWidget />)
    fireEvent.click(screen.getByRole('button', { name: /Report an issue/i }))
    expect(screen.getByText(/public GitHub issue/i)).toBeInTheDocument()
    expect(screen.queryByLabelText(/email/i)).not.toBeInTheDocument()
  })

  it.each([
    ['the close button', () => fireEvent.click(screen.getAllByRole('button', { name: /close/i })[0])],
    ['Escape', () => fireEvent.keyDown(window, { key: 'Escape' })],
  ])('starts a fresh report after a sent one is closed with %s', async (_name, close) => {
    render(<FeedbackWidget />)
    openAndSubmit('A'.repeat(60))
    await screen.findByText(/submitted successfully/i)
    close()
    fireEvent.click(screen.getByRole('button', { name: /Report an issue/i }))
    expect(screen.getByPlaceholderText(/describe the issue/i)).toHaveValue('')
  })

  it('opens from the developer page, which has no form of its own', () => {
    render(<><DeveloperPage /><FeedbackWidget /></>)
    expect(screen.queryByRole('textbox')).not.toBeInTheDocument()
    fireEvent.click(screen.getByRole('button', { name: /leave feedback/i }))
    expect(screen.getByPlaceholderText(/describe the issue/i)).toBeInTheDocument()
  })
})
