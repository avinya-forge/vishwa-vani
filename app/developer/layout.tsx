import type { Metadata } from 'next'
import type { ReactNode } from 'react'

// UX-304: client pages cannot export metadata, so their route layout does.
export const metadata: Metadata = {
  title: "Developer API | Vishwa-Vani",
  description: "How to use the Vishwa-Vani data API.",
}

export default function Layout({ children }: { children: ReactNode }) {
  return children
}
