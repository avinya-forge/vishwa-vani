'use client'

import React, { useEffect, useState } from 'react'
import Link from 'next/link'
import { VEDIC_LIBRARY } from '@/lib/texts'

export const SAVED_KEY = 'vishwa_bookmarks'

/** A saved id looks like `bhagavad-gita_2_47`: book slug, chapter, verse. */
export function parseSavedId(id: string): { slug: string; chapter: number; verse: number } | null {
  const m = /^([a-z0-9-]+)_(\d+)_(\d+)$/.exec(id)
  if (!m) return null
  return { slug: m[1], chapter: Number(m[2]), verse: Number(m[3]) }
}

export function readSaved(): string[] {
  try {
    const raw = localStorage.getItem(SAVED_KEY)
    const parsed = raw ? JSON.parse(raw) : []
    return Array.isArray(parsed) ? parsed.filter((x): x is string => typeof x === 'string') : []
  } catch {
    return []
  }
}

export function writeSaved(ids: string[]): void {
  try {
    localStorage.setItem(SAVED_KEY, JSON.stringify(ids))
  } catch {
    // storage unavailable (private mode): the list simply does not persist
  }
}

export default function SavedVersesClient() {
  const [ids, setIds] = useState<string[] | null>(null)

  useEffect(() => {
    setIds(readSaved())
  }, [])

  if (ids === null) return null

  const remove = (id: string) => {
    const next = ids.filter(x => x !== id)
    writeSaved(next)
    setIds(next)
  }

  if (ids.length === 0) {
    return (
      <p data-testid="saved-empty" className="text-stone-600">
        No saved verses yet. Open a verse and choose &ldquo;Save this verse&rdquo;.
      </p>
    )
  }

  return (
    <ul data-testid="saved-list" className="space-y-3">
      {ids.map(id => {
        const p = parseSavedId(id)
        const book = p ? VEDIC_LIBRARY.find(b => b.slug === p.slug) : undefined
        if (!p || !book) {
          return (
            <li key={id} className="flex items-center justify-between gap-3 border border-stone-200 rounded-xl p-4">
              <span className="text-sm text-stone-500">Unknown verse ({id})</span>
              <button type="button" onClick={() => remove(id)} className="text-xs font-bold underline text-stone-600">Remove</button>
            </li>
          )
        }
        return (
          <li key={id} className="flex items-center justify-between gap-3 border border-stone-200 rounded-xl p-4">
            <Link href={`/${p.slug}/${p.chapter}/${p.verse}`} className="font-serif font-bold text-stone-900 hover:underline">
              {book.name} {p.chapter}.{p.verse}
            </Link>
            <button type="button" onClick={() => remove(id)} className="text-xs font-bold underline text-stone-600">Remove</button>
          </li>
        )
      })}
    </ul>
  )
}
