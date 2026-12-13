import React from 'react';
import RatingTelemetry from './rating-telemetry';
import { CoversNote, ProvenanceLine } from './provenance';

interface VerseCommentarySectionProps {
  commentaries: unknown[];
  languageSelection: string;
  scholarSelection: string[];
  getScholarMeta: (authorKey: string) => { name: string; bio: string; label: string; icon: string };
  normalizeScholarKey: (author: string) => string;
  getLanguageLabel: (lang: string) => string;
  cleanText: (txt: string) => string;
  verseId: string;
  /** False when the verse has no sourced commentary layer at all (all hidden or none exist). */
  hasAnyCommentary?: boolean;
}

export default function VerseCommentarySection({
  commentaries,
  languageSelection,
  scholarSelection,
  getScholarMeta,
  normalizeScholarKey,
  getLanguageLabel,
  cleanText,
  verseId,
  hasAnyCommentary = true
}: VerseCommentarySectionProps) {

  if (!hasAnyCommentary) {
    return (
      <div className="px-4 sm:px-6 py-4 bg-stone-50/50 dark:bg-stone-800/20">
        <p data-testid="no-sourced-commentary" className="text-[10px] text-stone-400 dark:text-stone-500 font-bold italic tracking-wide">
          No sourced commentary yet.
        </p>
      </div>
    );
  }

  if (!commentaries || !Array.isArray(commentaries) || commentaries.length === 0) {
    if (scholarSelection.length > 0 && !scholarSelection.includes('none')) {
      return (
        <div className="px-4 sm:px-6 py-4 bg-stone-50/50 dark:bg-stone-800/20">
          <p className="text-[10px] text-stone-400 dark:text-stone-500 font-bold italic tracking-wide">
            Commentary unavailable for selected scholar(s) in {getLanguageLabel(languageSelection).toLowerCase()}.
            Try switching to 'All' languages or selecting a different scholar.
          </p>
        </div>
      );
    }
    return null;
  }

  return (
    <div className="px-4 sm:px-6 py-4 sm:py-5 bg-orange-50/30 dark:bg-orange-950/20">
      {commentaries.map((c: unknown, ci: number) => {
        const comment = c as Record<string, unknown>
        const meta = getScholarMeta(normalizeScholarKey(comment.author as string))
        return (
          <div key={ci} className={ci > 0 ? 'mt-4 sm:mt-5 pt-4 sm:pt-5 border-t border-orange-100 dark:border-orange-500/10' : ''}>
            <div className="flex items-center gap-2 mb-2 flex-wrap">
              <span className="text-sm">{meta.icon}</span>
              <span data-testid="commentary-author" className="text-[11px] font-black tracking-wide text-orange-700 dark:text-orange-500 break-words">{meta.name || meta.label}</span>
            </div>
            <CoversNote layer={comment} />
            {comment._pointer ? (
              <p data-testid="covers-pointer" className="text-[12px] text-stone-500 dark:text-stone-400">
                Commentary shown under verse {String(comment.inherited_from).split('_').slice(1).join('.')}.
              </p>
            ) : (
            <>
            <p lang={comment.script === 'iast' ? 'sa-Latn' : ((comment.lang as string) || 'en')} className={`text-stone-700 dark:text-stone-300 leading-[1.8] text-[15px] sm:text-[17px] ${comment.script === 'iast' ? 'font-sans' : 'font-serif'} whitespace-pre-line break-words overflow-wrap-anywhere text-pretty`}>
              {cleanText(comment.content as string)}
            </p>
            </>
            )}
            <ProvenanceLine layer={comment} />
            <div className="mt-3">
              <RatingTelemetry verseId={verseId} scholarId={comment.author as string} language={(comment.lang as string) || 'en'} />
            </div>
          </div>
        )
      })}
    </div>
  );
}

