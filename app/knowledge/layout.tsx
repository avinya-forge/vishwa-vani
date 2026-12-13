import type { Metadata } from 'next'
import type { ReactNode } from 'react'

// UX-304: client pages cannot export metadata, so their route layout does.
export const metadata: Metadata = {
  title: "Vedic Knowledge | Vishwa-Vani",
  description: "Topics and cross-references across the scriptures on Vishwa-Vani.",
}

export default function Layout({ children }: { children: ReactNode }) {
  return children
}
