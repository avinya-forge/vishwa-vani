import React from 'react'
import { getDynamicLibraryStats } from '@/lib/server-lake'
import { getVedicHierarchy } from '@/lib/texts'
import { PROJECT_STATUS } from '@/lib/status'
import LibraryClient from './LibraryClient'

export const metadata = {
  title: 'Sacred Library | सम्पूर्ण वैदिक ग्रन्थागार — Vishwa-Vani',
  description: `Explore the ${PROJECT_STATUS.books.total} scriptures in the library across Veda Saṁhitās, Upaniṣads, Itihāsa, Purāṇas, and Darśana Sūtras. Each book shows its stage (GOLD, SILVER, BRONZE or DRAFT) and the sources for its verses.`,
}

export default async function LibraryPage() {
  const stats = await getDynamicLibraryStats()
  const hierarchy = getVedicHierarchy()
  return <LibraryClient stats={stats} hierarchy={hierarchy} />
}
