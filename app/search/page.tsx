import SearchClient from '@/components/search/search-client'
import { setRequestLocale } from 'next-intl/server'
import type { Metadata } from 'next'

export async function generateMetadata(): Promise<Metadata> {
  return {
    title: 'Universal Search | Vishwa-Vani',
    description: 'Search the scriptures on Vishwa-Vani by word or phrase.',
    openGraph: {
      title: 'Universal Search | Vishwa-Vani',
      description: 'Search the scriptures on Vishwa-Vani by word or phrase.'
    },
    twitter: {
      card: 'summary_large_image',
      title: 'Universal Search | Vishwa-Vani',
      description: 'Search the scriptures on Vishwa-Vani by word or phrase.'
    }
  }
}

export default function SearchPage() {
  setRequestLocale('en')

  // UX-310: the heading and the one-line description are in the server HTML; results load in the browser.
  return (
    <main className="max-w-3xl mx-auto px-4 pt-10 pb-16">
      <h1 className="text-3xl font-serif font-black text-stone-900 mb-2">Search the scriptures</h1>
      <p className="text-sm text-stone-600 mb-8">Type a word or phrase to find verses across the texts on Vishwa-Vani. Results show the verse, its source and its translation.</p>
      <SearchClient />
    </main>
  )
}
