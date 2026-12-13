import type { Metadata } from 'next'
import SavedVersesClient from './SavedVersesClient'

export const metadata: Metadata = {
  title: 'Saved verses | Vishwa-Vani',
  description: 'The verses you saved on this device.',
}

export default function SavedPage() {
  return (
    <main className="max-w-3xl mx-auto px-4 pt-10 pb-16">
      <h1 className="text-3xl font-serif font-black text-stone-900 mb-2">Saved verses</h1>
      <p className="text-sm text-stone-600 mb-8">Verses you saved are kept in this browser only. Nothing is sent to us.</p>
      <SavedVersesClient />
    </main>
  )
}
