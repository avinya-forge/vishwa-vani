# kena-muller-1879-en (translation, en)
Max Muller, SBE vol. 1 (1879), Talavakara or Kena-Upanishad, via https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm .. 01179.htm (index https://sacred-texts.com/hin/sbe01/index.htm).
Parser: scripts/sources/kena_muller_1879_en.py. Footnote markers stripped, footnote text excluded, page markers dropped, verses split across a page break rejoined. Text otherwise verbatim (including the source's single quotes).

## Counts (expected = traditional khanda verse count; parsed = verses found in source; records = written to silver)
| khanda | expected | parsed | records |
|---|---|---|---|
| 1 | 9 | 9 | 9 |
| 2 | 5 | 5 | 0 |
| 3 | 12 | 12 | 0 |
| 4 | 9 | 9 | 0 |
| total | 35 | 35 | 9 |

## Gaps
Kh2.1-5, Kh3.1-12, Kh4.1-9 (26 verses) are in the bronze HTML and parse correctly but are not emitted because gold has no whole-verse id in book format for them (see mapping).

## Verse-number mapping (explicit khanda.verse -> gold id)
Traditional Kena = 4 khandas of 9+5+12+9 = 35 verses (verified against the Sanskrit and Muller: 9/5/12/9). Gold has 34 entries but they are NOT khanda.verse 1..34:
- gold kena-upanishad_1_1..1_9 = Kh1.1-9 (whole verses, correct id format). Matches Wikisource text exactly for Kh1.1,3,4,5,6,8,9; Kh1.2 differs only by sandhi (gold 'चक्षुरतिमुच्य' vs 'चक्षुः अतिमुच्य'), Kh1.7 only by anusvara/candrabindu (चक्षूंषि vs चक्षूँषि).
- gold ids kena_1_10..kena_1_23 (note prefix 'kena_', not 'kena-upanishad_') = half-lines duplicating Kh1.3-9 again.
- gold kena_1_24..1_33 = Kh2.1-5 as half-line pairs (concatenated pairs equal Kh2.2-5 exactly; Kh2.1 differs by variant reading दभ्र- vs दहर-).
- gold kena_1_34 = Kh3.1 (whole verse).
- NOT in gold at all: Kh3.2-12 (11 verses) and Kh4.1-9 (9 verses) = 20 verses.
Verdict: the backlog's "34 of 35" is a coincidence of counting. Only 9 gold ids are whole, correctly-formed verses (Kh1.1-9); 1 more (Kh3.1) exists under a malformed id; 14 are duplicate half-lines; 20 verses (Kh3.2-12, Kh4) are missing. No shanti path is missing (a separate invocation, not a verse; Isha-style 'verse 0' not used by gold). Recommended gold repair: 35 sequential ids kena-upanishad_1_1..1_35 in khanda order (1-9 Kh1, 10-14 Kh2, 15-26 Kh3, 27-35 Kh4); then extend MAP in the parsers and re-run (no other change needed).

## Licence
Published 1879, Muller d. 1900: public domain. sacred-texts.com page meta: copyright 'Public Domain and Creative Commons'; robots.txt `User-agent: *  Allow: /`.

## 10 random records (all 9 exist)
verse_id | first 200 chars | source_ref
kena-upanishad_1_1 | THE Pupil asks: 'At whose wish does the mind sent forth proceed on its errand? At whose command does the first breath go forth? At whose wish do we utter this speech? What god directs the eye, or the  | Kh. 1.1 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_7 | 'That which does not see by the eye, and by which one sees (the work of) the eyes, that alone know as Brahman, not that which people here adore. | Kh. 1.7 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_4 | 'It is different from the known, it is also above the unknown, thus we have heard from those of old, who taught us this. | Kh. 1.4 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_5 | 'That which is not expressed by speech and by which speech is expressed, that alone know as Brahman, not that which people here adore. | Kh. 1.5 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_9 | 'That which does not breathe by breath, and by which breath is drawn, that alone know as Brahman, not that which people here adore.' | Kh. 1.9 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_2 | The Teacher replies: 'It is the ear of the ear, the mind of the mind, the speech of speech, the breath of breath, and the eye of the eye. When freed (from the senses) the wise, on departing from this  | Kh. 1.2 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_8 | 'That which does not hear by the ear, and by which the ear is heard, that alone know as Brahman, not that which people here adore. | Kh. 1.8 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_3 | 'The eye does not go thither, nor speech, nor mind. We do not know, we do not understand, how any one can teach it. | Kh. 1.3 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
kena-upanishad_1_6 | 'That which does not think by mind, and by which, they say, mind is thought, that alone know as Brahman, not that which people here adore. | Kh. 1.6 / https://archive.sacred-texts.com/hin/sbe01/sbe01176.htm
