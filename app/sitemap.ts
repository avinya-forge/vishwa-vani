import type { MetadataRoute } from 'next'
import { SITE_URL } from '@/lib/site'
import { getAllTextChapterPaths } from '@/lib/texts'
import { hasWrittenPreface, hasWrittenPostface } from '@/lib/preface'
import { vedicDataService } from '@/lib/data-service'
import { getAllTattvaDigests } from '@/lib/speed-reader'
import tattvasData from '@/data/ontology/tattvas.json'

/**
 * Sitemap lists only URLs that answer 200 (SEO-001, BUG-090, BUG-091).
 * - chapters: only those with verse data (other chapters are 404 now)
 * - preface / postface: only books with written content
 */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = SITE_URL

  const routes = ['', '/search', '/lab', '/acknowledgments'].map(route => ({
    url: `${baseUrl}${route}`,
    lastModified: new Date(),
    changeFrequency: 'weekly' as const,
    priority: 1,
  }))

  const candidates = getAllTextChapterPaths().filter(p => {
    if (p.chapter === 'preface') return hasWrittenPreface(p.text)
    if (p.chapter === 'postface') return hasWrittenPostface(p.text)
    return true
  })

  const numeric = candidates.filter(p => /^\d+$/.test(p.chapter))
  const hasVerses = await Promise.all(numeric.map(async p => {
    // Mahabharata chapter pages pick an adhyaya; keep them, the page guards the rest.
    if (p.text === 'mahabharata') return true
    const data = await vedicDataService.getChapterData(p.text, parseInt(p.chapter, 10), { includeAI: false, language: 'en' })
    return Boolean(data && Array.isArray(data.verses) && data.verses.length > 0)
  }))
  const chapterPaths = numeric.filter((_, i) => hasVerses[i])
  const written = candidates.filter(p => !/^\d+$/.test(p.chapter))

  // SEO-002 / BUG-087: the essence pages and the tattva pages are live, so they are listed too.
  const essence = getAllTattvaDigests().map(d => ({
    url: `${baseUrl}/essence/${d.slug}`,
    lastModified: new Date(),
    changeFrequency: 'monthly' as const,
    priority: 0.7,
  }))
  const tattvas = Object.keys(tattvasData.tattvas as Record<string, unknown>).map(slug => ({
    url: `${baseUrl}/tattvas/${slug}`,
    lastModified: new Date(),
    changeFrequency: 'monthly' as const,
    priority: 0.5,
  }))

  return [...routes, ...essence, ...tattvas, ...[...chapterPaths, ...written].map(path => ({
    url: `${baseUrl}/${path.text}/${path.chapter}`,
    lastModified: new Date(),
    changeFrequency: 'monthly' as const,
    priority: 0.8,
  }))]
}
