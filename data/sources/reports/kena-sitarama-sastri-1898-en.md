# kena-sitarama-sastri-1898-en (commentary, en)
S. Sitarama Sastri (tr.), The Upanishads and Sri Sankara's Commentary vol. 1 (Isa, Kena, Mundaka), Madras 1898: English rendering of Shankara's Kena commentary. OCR text of archive.org item in.ernet.dli.2015.106209 (DLI scan). Parser: scripts/sources/kena_sitarama_sastri_1898_en.py.

## Method and alignment
Each mantra block in the OCR is: Devanagari OCR junk, English translation ending '(n)', then 'Com. ...'. The parser takes the text after the '(n)' line up to the Devanagari junk before the next mantra (or, for the last block of each of Sastri's four parts, up to the 'Here ends the ... Part' line; block 34 up to 'Thus ends the Commentary'). Running headers and page numbers are removed and line-end hyphenation is joined. OCR errors are not corrected.
The OCR garbles the numbers of blocks 15 and 17-23 (for example `(I8|`, `(fO)`, `(^l)`); `T_FIX` in the parser sets them by OCR line number, checked against the text of each block.

## Mapping
Sastri has 34 mantras for the 35 verses: only Kh1.3 and Kh1.4 are merged, into his (3); his (14) is Kh3.1 alone (the earlier note that (14) merges Kh3.1+3.2 was wrong). Blocks 1-8 = Kh1, 9-13 = Kh2, 14-25 = Kh3, 26-34 = Kh4. Block n maps to kena-upanishad_1_(n+1) for n >= 4; (1)->1_1, (2)->1_2, (3)->1_3 with covers [1_3,1_4].
Sastri prints no commentary after the translations (16), (17), (18), (20), (21), (22) and (24). One commentary follows each run of translations: (16)-(19) -> record on 1_17 covers 1_17..1_20; (20)-(23) -> 1_21 covers 1_21..1_24; (24)-(25) -> 1_25 covers 1_25..1_26. This grouping is read from the OCR layout and should be checked on the scan. Result: 27 records cover all 35 verses.

## Counts (records start on the verse id in the first column)
| khanda | expected verses | records | verses covered |
|---|---|---|---|
| 1 | 9 | 8 | 9 |
| 2 | 5 | 5 | 5 |
| 3 | 12 | 5 | 12 |
| 4 | 9 | 9 | 9 |
| total | 35 | 27 | 35 |

## Verse-number mapping (DATA-KENA-02)
Traditional Kena = 4 khandas of 9+5+12+9 = 35 verses. Gold now holds 35 whole verses with sequential ids in khanda order: Kh1.1-9 -> kena-upanishad_1_1..1_9; Kh2.1-5 -> 1_10..1_14; Kh3.1-12 -> 1_15..1_26; Kh4.1-9 -> 1_27..1_35. Old ids are mapped in `data/quality/kena-id-remap.json`.

## Known quality limits
The commentary text is raw OCR (Devanagari lemma lines dropped as junk). Block boundaries were found by heuristics and checked by eye for all 34 blocks (start and end printed with `--debug`); a record may still hold a few OCR fragments, and some begin mid-sentence (block 25 starts with 'Atha, etc., has already been explained').

## Licence
Published 1898; DLI/archive.org metadata dc.rights 'Out_of_copyright'; pre-1929 publication: public domain.

## 10 random records
verse_id | first 200 chars | source_ref
kena-upanishad_1_16 | The Brahman evidently knew tliis false notion of theirs. Brahmmi being omniscient and director of the senses of all living beings knew of the false idea of the and in order that the JD&vas might notte | Sastri Kena mantra (15) / OCR lines 2574-2592 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_25 | — Aiha, etc., h?is already been explained. Imfra^ lord of the Devas, Maghavan^ (being the most powerful of them) said yes, and ran to That. But That vanished from Ms sight, wiien he wa.s near the Brah | Sastri Kena mantra (24-25) / OCR lines 2714-2741 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_33 | Gom . — When the disciple said 0 holy one ! Teach me the secret tliat should be thought of,” the preceptor replied the Upanishctd lias been taught thee.” What is that Upanishad ?” The preceptor replie | Sastri Kena mantra (32) / OCR lines 2935-3044 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_35 | (7om. — ‘ This’ means ^ the knowledge of Brahma/ii as exjdained in * keneshitccm^ #tc., and highly eulogisied in the text ^ Bfahmaha JDevebhyo^''^ etc., and the source of all knowledge. Although it ha | Sastri Kena mantra (34) / OCR lines 3136-3157 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_32 | Com . — Taf means ^ Brahman\ ^ Hal means ^ as is 5vell-known^ ^ Tadvcmamr ’ is a compound of tat and vmiam» It means ^ which deserves to be worshipped as the one Atman of all living things’. The Brahm | Sastri Kena mantra (31) / OCR lines 2906-2920 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_21 | Gom, — They next addressed Vay%ii\\m : ‘know this, * The rest bears the same meaning as in the last passage. Vciyii [_Air] is so named from the root which means ‘ to go ^or ‘ to smel].’ Vayiv is also  | Sastri Kena mantra (20-23) / OCR lines 2683-2701 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_27 | Gom. — Tlie particle ‘ Ha ’ means ‘ verily.’ (xlory in the victory of the onmi 2 )Otent Lord (for the Asnras were defeated only by Brahman), Mat modifies the predicate. Your notion that the victory an | Sastri Kena mantra (26) / OCR lines 2762-2774 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_8 | : 'Ohm.— ‘ What cannot be heard with the ear’ means ‘which the world does not perceive as an object with the organ of hearing, presided over by DigdwqM, produced in Ahas and connected with, tliie anSt | Sastri Kena mantra (7) / OCR lines 1918-1931 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_7 | OoTTij — ‘See’ means ‘perceive as an object.’ By the light of the Atmcm, connected with the activities of the mind, man perceives the activity of the eye^ varying with the activity of the mind. | Sastri Kena mantra (6) / OCR lines 1905-1910 / https://archive.org/details/in.ernet.dli.2015.106209
kena-upanishad_1_30 | Com , — Of the Brahman tlie subject discussed, this is the Admt, Aclmi is instruction by means of illustrations. The illustration by which the Brahman^ the like of which does not exist, is explained i | Sastri Kena mantra (29) / OCR lines 2827-2861 / https://archive.org/details/in.ernet.dli.2015.106209
