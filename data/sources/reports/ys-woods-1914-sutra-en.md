# ys-woods-1914-sutra-en

Book: yoga-sutras. Kind: translation. Lang: en. Parser: `scripts/sources/ys_woods_1914_sutra_en.py`.

## Counts per pada (expected vs records)
- Pada 1: 51 / 51
- Pada 2: 55 / 55
- Pada 3: 55 / 55
- Pada 4: 34 / 34
- Total: 195 / 195

## Gaps
none

## Verse-number mapping

## Verse-number mapping
Identity: Woods numbers the sutras 51/55/55/34 = 195, same as gold.

## Licence
Published 1914 in the USA (pre-1929, public domain in the US); Woods died 1935 (public domain in life+70 countries since 2006). archive.org item yogasystemofpata00wooduoft is the 1914 edition.

## Self-checks
- every verse_id in gold: True
- duplicate (verse_id, source_id) pairs: 0
- records per pada (expected 51/55/55/34): 1: 51/51, 2: 55/55, 3: 55/55, 4: 34/34
- identical text on different verses: 0
- spot-check (5 random records, programmatic substring search in the saved source file, whitespace/hyphen-insensitive): yoga-sutras_2_32: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_39: first 40 chars of the first line found in bronze file = True; yoga-sutras_2_51: first 40 chars of the first line found in bronze file = True; yoga-sutras_4_6: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_13: first 40 chars of the first line found in bronze file = True

## Notes
Source: the translation of the sutras 'in groups' (archive.org OCR djvu.txt). Group headings, group summaries and running heads are excluded; the comma that separates sutras inside the printed run is dropped from the end of each record; OCR spellings (for example 'Qruti', stray brackets, 'supernalJ') are kept unchanged. End-of-line hyphens are removed only when the unhyphenated word occurs elsewhere in the book.
Not ingested: Woods' translation of Vyasa's comment and of Vacaspati's gloss (see the task report: the OCR text does not separate comment, gloss and footnotes reliably).

## 10 random records (verse_id | first 200 chars | source_ref)
- yoga-sutras_3_10 | This [mind-stuff] flows peacefully by reason of the subliminal-impression. | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 10
- yoga-sutras_3_38 | As a result of slackening the causes of bondage and as a result of the knowledge of the procedure [of the mind-stuff], the mind-stuff penetrates into the body of another | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 38
- yoga-sutras_3_14 | A substance conforms itself to quiescent and uprisen and indeterminable external-aspects | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 14
- yoga-sutras_3_25 | As a result of casting the light of a sense-activity [there arises the intuitive] knowledge of the subtile and the concealed and the obscure | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 25
- yoga-sutras_3_45 | As a result of this, atomization and the other [perfections] come about, [there is] perfection of body ; and there is no obstruction by the properties of these [elements] | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 45
- yoga-sutras_1_49 | Has another object than the insight resulting from things heard or from inferences, inasmuch as its intended-object is a particular | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker i. 49
- yoga-sutras_1_48 | In this [concentrated mind-stuff] the insight is truth-bearing | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker i. 48
- yoga-sutras_3_26 | As a result of constraint upon the sun [there arises the intuitive] knowledge of the cosmic-spaces | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 26
- yoga-sutras_3_16 | As a result of constraint upon the three mutations [there follows] the knowledge of the past and the future | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iii. 16
- yoga-sutras_4_1 | Perfections proceed from birth or from drugs or from spells or from self-castigation or from concentration | archive.org yogasystemofpata00wooduoft djvu.txt, 'Translation of the Yoga-sutras', marker iv. 1
