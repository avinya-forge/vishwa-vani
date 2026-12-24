/**
 * Single source of truth for the public site origin.
 * Set NEXT_PUBLIC_SITE_URL per environment (Vercel → Settings → Environment Variables).
 */
const CANONICAL_ORIGIN = 'https://www.vishwa-vani.co.uk'
// The bare domain has no valid certificate (OPS-001), so sitemap and canonicals must not use it,
// even when an environment still sets it (SEO-001).
const BARE_DOMAIN = /^https?:\/\/vishwa-vani\.co\.uk$/i

function resolveSiteUrl(value: string | undefined): string {
  const origin = (value || CANONICAL_ORIGIN).trim().replace(/\/+$/, '')
  return BARE_DOMAIN.test(origin) ? CANONICAL_ORIGIN : origin
}

export const SITE_URL = resolveSiteUrl(process.env.NEXT_PUBLIC_SITE_URL)

/** Build an absolute URL on the public site origin, e.g. absoluteUrl('/og-image.jpg'). */
export function absoluteUrl(path = '/'): string {
  return new URL(path, `${SITE_URL}/`).toString()
}
