# kena-sitarama-sastri-1898-en (commentary, en)
S. Sitarama Sastri (tr.), The Upanishads and Sri Sankara's Commentary vol. 1 (Isa, Kena, Mundaka), Madras 1898: English rendering of Shankara's Kena commentary. OCR text (archive.org item in.ernet.dli.2015.106209, DLI scan; Kena = book pp. 29-89). Parser: scripts/sources/kena_sitarama_sastri_1898_en.py.

## Method and alignment
Each mantra block in the OCR is: Devanagari OCR junk, English translation ending '(n)', then 'Com. ...'. The parser takes the text after the '(n)' line up to the junk preceding mantra n+1; removes running headers/page numbers and joins line-end hyphenation. No wording is corrected, so OCR errors remain ('tlie', 'Atmcm', ...). review = ocr-unreviewed.
Sastri numbers Kena mantras 1-34 and merges Kh1.3+1.4 into his (3) and Kh3.1+3.2 into his (14). Mapping used: Sastri (1)->1_1, (2)->1_2, (3)->1_3 with covers [1_3,1_4] (no record on 1_4), (4)->1_5, (5)->1_6, (6)->1_7, (7)->1_8, (8)->1_9. Not emitted: Sastri (9)-(13) (Kh2), (14)-(25) (Kh3), (26)-(34) (Kh4): no whole-verse gold ids in book format.

## Counts
| khanda | expected verses | records (verse ids covered) |
|---|---|---|
| 1 | 9 | 8 records covering 9 ids |
| 2 | 5 | 0 |
| 3 | 12 | 0 |
| 4 | 9 | 0 |

## Verse-number mapping (explicit khanda.verse -> gold id)
Traditional Kena = 4 khandas of 9+5+12+9 = 35 verses (verified against the Sanskrit and Muller: 9/5/12/9). Gold has 34 entries but they are NOT khanda.verse 1..34:
- gold kena-upanishad_1_1..1_9 = Kh1.1-9 (whole verses, correct id format). Matches Wikisource text exactly for Kh1.1,3,4,5,6,8,9; Kh1.2 differs only by sandhi (gold 'चक्षुरतिमुच्य' vs 'चक्षुः अतिमुच्य'), Kh1.7 only by anusvara/candrabindu (चक्षूंषि vs चक्षूँषि).
- gold ids kena_1_10..kena_1_23 (note prefix 'kena_', not 'kena-upanishad_') = half-lines duplicating Kh1.3-9 again.
- gold kena_1_24..1_33 = Kh2.1-5 as half-line pairs (concatenated pairs equal Kh2.2-5 exactly; Kh2.1 differs by variant reading दभ्र- vs दहर-).
- gold kena_1_34 = Kh3.1 (whole verse).
- NOT in gold at all: Kh3.2-12 (11 verses) and Kh4.1-9 (9 verses) = 20 verses.
Verdict: the backlog's "34 of 35" is a coincidence of counting. Only 9 gold ids are whole, correctly-formed verses (Kh1.1-9); 1 more (Kh3.1) exists under a malformed id; 14 are duplicate half-lines; 20 verses (Kh3.2-12, Kh4) are missing. No shanti path is missing (a separate invocation, not a verse; Isha-style 'verse 0' not used by gold). Recommended gold repair: 35 sequential ids kena-upanishad_1_1..1_35 in khanda order (1-9 Kh1, 10-14 Kh2, 15-26 Kh3, 27-35 Kh4); then extend MAP in the parsers and re-run (no other change needed).

## Known quality limits
The commentary text is raw OCR of a Google/DLI scan (Devanagari lemma lines dropped as junk). Boundaries between mantras were found heuristically and checked by eye for all 8 blocks (start and end printed with --debug); a verse's commentary may contain a few OCR garbage tokens. Sastri's per-mantra Sanskrit and English translation of the verse are in the same source but are not ingested here (a possible extra source id: translation).

## Licence
Published 1898; DLI/archive.org metadata dc.rights 'Out_of_copyright'; pre-1929 publication: public domain.

## All 8 records
verse_id | first 200 chars | source_ref
kena-upanishad_1_1 | G(m . — ‘ -Scwt,’ ‘ by what agent ‘ Ishitam, ’ ‘ desired or directed.’ ' Patati,’ ‘goes,’ i.e., ‘goes towards its objects.’ As the root Ish cannot be here taken in the sense of ‘ repeat ’ or ‘ go,’ it | Sastri Kena mantra (1) / OCR lines 1371-1446 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_5 | Gom. — When by the text It is something distinct from both the known and the unknown, ” the preceptor conveyed that the Atman is Brahman, the disciple doubted how the APman could be Brahmcm. The Atman | Sastri Kena mantra (4) / OCR lines 1773-1865 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_8 | : 'Ohm.— ‘ What cannot be heard with the ear’ means ‘which the world does not perceive as an object with the organ of hearing, presided over by DigdwqM, produced in Ahas and connected with, tliie anSt | Sastri Kena mantra (7) / OCR lines 1918-1931 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_6 | Gom, — Mmiah^ ‘mind.’ By the word ‘ J/a/naA’ hei’e, both mind and intelligence are meant. ‘ ineans ‘ that by which one thinks.’ The mind is equally connected with all the sensory organs, because its s | Sastri Kena mantra (5) / OCR lines 1870-1899 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_9 | Com , — ‘ What none breathes with the breath’ means .%hat none perceives, like odour, with the earthly breath tilling the nostrils and connected with the activity of the mind and life.’ ‘ But by which | Sastri Kena mantra (8) / OCR lines 1940-1948 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_7 | OoTTij — ‘See’ means ‘perceive as an object.’ By the light of the Atmcm, connected with the activities of the mind, man perceives the activity of the eye^ varying with the activity of the mind. | Sastri Kena mantra (6) / OCR lines 1905-1910 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_2 | Odm.-^To the worthy (disciple) who had thus questioned him, the preceiitor in reply says : Hear what you ask for — wliat intelligent Being directe the mind and the other senses towards their respect-i | Sastri Kena mantra (2) / OCR lines 1458-1634 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_3 | Oom.-^¥or the reason that the Brahman is the ear of the ear, i.e., the Atmcm of all, the eye cannot go to the Brhmcmi ; for it is not possible to. go to one’s own self, f^imilariy speech does not go t | Sastri Kena mantra (3) / OCR lines 1642-1767 / https://archive.org/details/in.ernet.dli.2015.106209
