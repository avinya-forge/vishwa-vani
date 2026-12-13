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
