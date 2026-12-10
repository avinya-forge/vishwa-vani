/**
 * Commentary guard (CONT-006, CONT-007; owner decision 10 Dec 2026).
 *
 * Only original sources and original commentaries are shown. A layer that is templated or
 * generated must never render under a scholar's name. Three checks, all pure:
 *  1. placeholder text inside the layer;
 *  2. the layer's key (author + language + first 50 characters, digits and dots masked) is in
 *     `data/quality/templated-layer-keys.json`, the corpus-wide list written by
 *     `scripts/report_templated_layers.py --write-blocklist`;
 *  3. 5 or more layers loaded together (one chapter) share the same key, so data that
 *     regresses after the list was written is still caught.
 * Source data files are never changed; layers are filtered when they are read.
 */
import type { NVFLayer } from '../types/nvf';
import blocklistFile from '../data/quality/templated-layer-keys.json';

export const TEMPLATE_THRESHOLD = 5;
const KEY_LENGTH = 50;

const PLACEHOLDER_PATTERNS: RegExp[] = [
  /translation text from public domain source/i,
  /\[PLACEHOLDER_/i,
  /\bTBD_CONTENT\b/i,
  /\bTODO_LAYER\b/i,
  /lorem ipsum/i,
  /generic placeholder/i,
  /inserted to satisfy the minimum length/i,
];

const FILLER_MEANING = /the spiritual principle or aspect/i;

const BLOCKED_KEYS: ReadonlySet<string> = new Set(
  (blocklistFile as { keys: string[] }).keys,
);

export function isPlaceholderText(text: unknown): boolean {
  return typeof text === 'string' && PLACEHOLDER_PATTERNS.some((p) => p.test(text));
}

/** CONT-007: a word-meanings field that holds the "the spiritual principle or aspect" filler. */
export function isFillerMeaning(text: unknown): boolean {
  return typeof text === 'string' && FILLER_MEANING.test(text);
}

/** `meaning` field, or undefined when it is filler. */
export function cleanMeaning<T>(meaning: T): T | undefined {
  return isFillerMeaning(meaning) ? undefined : meaning;
}

export function layerKey(layer: Pick<NVFLayer, 'author' | 'lang' | 'content'>): string {
  const masked = String(layer.content ?? '').replace(/[\d.]/g, '#');
  const head = Array.from(masked).slice(0, KEY_LENGTH).join('');
  return `${layer.author ?? ''}|${layer.lang ?? ''}|${head}`;
}

export function countLayerKeys(layerLists: NVFLayer[][]): Map<string, number> {
  const counts = new Map<string, number>();
  for (const layers of layerLists) {
    for (const l of layers) {
      if (!l.author) continue;
      const k = layerKey(l);
      counts.set(k, (counts.get(k) ?? 0) + 1);
    }
  }
  return counts;
}

export function isTemplatedLayer(layer: NVFLayer, counts: Map<string, number>): boolean {
  // A layer with provenance came from a named edition through the PIPE-001 pipeline; never hide it.
  if (layer.source) return false;
  if (isPlaceholderText(layer.content)) return true;
  if (!layer.author) return false;
  const k = layerKey(layer);
  return BLOCKED_KEYS.has(k) || (counts.get(k) ?? 0) >= TEMPLATE_THRESHOLD;
}

/** Drops templated and placeholder layers from each verse's list; list order is kept. */
export function filterOriginalLayers(layerLists: NVFLayer[][]): NVFLayer[][] {
  const counts = countLayerKeys(layerLists);
  return layerLists.map((layers) => layers.filter((l) => !isTemplatedLayer(l, counts)));
}
