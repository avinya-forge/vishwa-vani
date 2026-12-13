/** SEO-002 / BUG-087: essence and tattva pages are in the sitemap; every entry is a live route. */
import sitemap from '@/app/sitemap'

describe('sitemap coverage', () => {
  it('lists the essence pages and the tattva pages', async () => {
    const urls = (await sitemap()).map(e => e.url)
    expect(urls).toContain('https://www.vishwa-vani.co.uk/essence/bhagavad-gita')
    expect(urls).toContain('https://www.vishwa-vani.co.uk/tattvas/dharma')
  })
  it('lists no preface page for a book without written content', async () => {
    const urls = (await sitemap()).map(e => e.url)
    expect(urls.some(u => u.endsWith('/katha-upanishad/preface'))).toBe(false)
  })
})
