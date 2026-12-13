import type { Metadata } from 'next'
import React from 'react'
import { getDynamicLibraryStats } from '@/lib/server-lake'
import RoadmapClient from './RoadmapClient'

export default async function RoadmapPage() {
  const stats = await getDynamicLibraryStats();
  return <RoadmapClient stats={stats} />
}

export const metadata: Metadata = {
  title: "Roadmap & Metrics | Vishwa-Vani",
  description: "What is sourced today, what is next, and how each book is progressing.",
}
