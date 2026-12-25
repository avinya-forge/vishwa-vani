import type { Metadata } from 'next'
import React from 'react'
import { notFound } from 'next/navigation'
import { getTattvaDigestBySlug, getAllTattvaDigests } from '@/lib/speed-reader'
import { getChapterSummariesBySlug } from '@/lib/chapter-summaries'
import { getKnowledgeTokensByScripture } from '@/lib/vedic-science'
import AdaptiveEssenceReader from '@/components/essence/adaptive-essence-reader'

export async function generateStaticParams() {
  const digests = getAllTattvaDigests()
  return digests.map(d => ({ slug: d.slug }))
}

// UX-304: without this, every essence page inherits the hub title from app/essence/layout.tsx.
export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params
  const digest = getTattvaDigestBySlug(slug)
  if (!digest) return { title: 'Essence not found' }
  return {
    title: `${digest.title}: Essence | Vishwa-Vani`,
    description: `A short summary of the ${digest.title}. Central question: ${digest.crisisAndContext.centralQuestion}`,
  }
}

export default async function TattvaDetailPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const digest = getTattvaDigestBySlug(slug)

  if (!digest) {
    notFound()
  }

  const chapterSummaries = getChapterSummariesBySlug(slug)
  const knowledgeTokens = getKnowledgeTokensByScripture(slug)

  return (
    <main className="min-h-screen bg-[#FDFBF7] text-stone-900 selection:bg-orange-500/30 pb-32 pt-16 relative overflow-hidden">
      {/* Background ambient accents */}

      <AdaptiveEssenceReader
        digest={digest}
        chapterSummaries={chapterSummaries}
        knowledgeTokens={knowledgeTokens}
      />
    </main>
  )
}
