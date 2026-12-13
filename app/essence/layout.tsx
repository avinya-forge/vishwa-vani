import type { Metadata } from 'next'
import type { ReactNode } from 'react'

// UX-304: client pages cannot export metadata, so their route layout does.
export const metadata: Metadata = {
  title: "Essence: 1-Hour Tattva Speed Reads | Vishwa-Vani",
  description: "Short, sourced summaries of each scripture, with chapter-level reading depths.",
}

export default function Layout({ children }: { children: ReactNode }) {
  return children
}
