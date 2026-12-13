export type NVFLayerType = 'commentary' | 'translation' | 'meaning' | 'transliteration' | 'notes' | 'summary';

export type NVFLang = 'en' | 'hi' | 'mr' | 'sa' | 'san';

export interface NVFSource {
  source_id: string;
  work?: string;
  edition?: string;
  translator_or_editor?: string;
  year?: number | string;
  licence?: string;
  /** Page, section or URL inside the edition. */
  source_ref?: string;
}

export interface NVFLayer {
  author: string;
  type: NVFLayerType;
  content: string;
  lang?: NVFLang | string;
  author_name?: string;
  author_bio?: string;
  author_label?: string;
  author_icon?: string;
  /** Provenance of a sourced layer (docs/PROVENANCE_AND_COPYRIGHT.md). */
  source?: NVFSource;
  review?: string;
  /** Verse ids a passage applies to; stored once, on the first verse. */
  covers?: string[];
  /** Set by the data service on a verse that shows a layer stored on another verse; holds that verse id. */
  inherited_from?: string;
  /** Script of the content, e.g. "iast" (Roman letters, display as is). */
  script?: string;
}

export interface NVFVerse {
  id: string;
  text_slug: string;
  chapter: number;
  verse: number | string;
  original: string;
  transliteration?: string;
  translation?: string;
  meaning?: string;
  layers: NVFLayer[];
  ai_metadata?: {
    themes?: string[];
    philosophicalDepth?: number;
    crossReferences?: string[];
    difficulty?: 'beginner' | 'intermediate' | 'advanced';
    emotionalTone?: string;
  };
}
