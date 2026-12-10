import React from 'react'
import { coversRange, extractUrl, licenceLabel, getVerseTextCredit } from '@/lib/provenance'

type Layer = Record<string, unknown>

/** Provenance line under a sourced layer: translator, work, edition, year, licence, source_ref. */
export function ProvenanceLine({ layer }: { layer: Layer }) {
  const source = layer.source as Record<string, unknown> | undefined
  if (!source) return null
  const ref = typeof source.source_ref === 'string' ? source.source_ref : ''
  const url = extractUrl(ref)
  const refText = url ? ref.replace(url, '').replace(/[\s/]+$/, '').trim() : ref
  const parts = [source.translator_or_editor, source.work, source.edition, source.year]
    .filter((p) => p !== undefined && p !== null && String(p).trim() !== '')
    .map(String)
  const licence = licenceLabel(source.licence as string | undefined, ref)
  if (licence) parts.push(licence)
  return (
    <p data-testid="provenance-line" className="mt-2 text-[10px] text-stone-500 dark:text-stone-400 leading-relaxed break-words">
      {parts.join(' · ')}
      {refText ? ` · ${refText}` : ''}
      {url ? (
        <>
          {' · '}
          <a href={url} target="_blank" rel="noopener noreferrer" className="underline">source</a>
        </>
      ) : null}
    </p>
  )
}

/** "Covers verses a–b" for the verse that holds the passage; a pointer on the covered verses. */
export function CoversNote({ layer }: { layer: Layer }) {
  const range = coversRange(layer.covers as string[] | undefined)
  if (!range) return null
  const inherited = typeof layer.inherited_from === 'string'
  return (
    <p data-testid="covers-note" className="mb-2 text-[11px] italic text-stone-500 dark:text-stone-400">
      {inherited ? `This passage covers verses ${range}` : `Covers verses ${range}`}
    </p>
  )
}

/** Sourced translation layers, each with its provenance line. */
export function SourcedTranslations({ layers }: { layers: Layer[] }) {
  const sourced = layers.filter((l) => l.type === 'translation' && l.source && l.content)
  if (sourced.length === 0) return null
  return (
    <div data-testid="sourced-translations" className="px-4 sm:px-6 pb-3 space-y-4">
      {sourced.map((l, i) => (
        <div key={i}>
          <CoversNote layer={l} />
          <p className={`text-stone-700 dark:text-stone-300 leading-[1.8] text-[15px] sm:text-[17px] whitespace-pre-line break-words ${l.script === 'iast' ? 'font-sans' : 'font-serif'}`}>
            {String(l.content)}
          </p>
          <ProvenanceLine layer={l} />
        </div>
      ))}
    </div>
  )
}

/** Legally required credit for verse text taken from a CC BY-SA source. */
export function VerseTextCredit({ textSlug }: { textSlug: string }) {
  const credit = getVerseTextCredit(textSlug)
  if (!credit) return null
  return (
    <p data-testid="verse-text-credit" className="px-4 sm:px-6 py-2 text-[10px] text-stone-500 dark:text-stone-400">
      <a href={credit.url} target="_blank" rel="noopener noreferrer" className="underline">{credit.text}</a>
      {', '}{credit.licenceText}
    </p>
  )
}
