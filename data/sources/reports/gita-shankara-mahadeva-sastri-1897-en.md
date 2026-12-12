# gita-shankara-mahadeva-sastri-1897-en

Shankara's Gita-bhashya in English, translated by A. Mahadeva Sastri. Scan: archive.org `bhagavadgitawith00maharich` (2nd edition, Mysore 1901 = the 1897 translation, revised, with additional notes; the 1897 first edition was not found as a separate full-text scan). OCR text: `data/1-bronze/bhagavad-gita/gita-shankara-mahadeva-sastri-1897-en/bhagavadgitawith00maharich_djvu.txt` (sha256 `a14ec6e6af60a26d89d17590e4168ef53b75a883b7f76a37378993e56636b348`, 910147 bytes, retrieved 2026-12-10T16:35:00Z).

## What a record is
- One record per Sastri verse (or verse group) that has commentary, attached to the first verse of the group with `covers` for groups. Text = Sastri's printed commentary paragraphs after the verse, including his section headings and the bracketed notes quoting Anandagiri (A.), joined with blank lines. The English rendering of the verse itself, speaker lines, running heads, page numbers and footnote blocks are removed.
- Section headings and short lead-ins ('Moreover,', '... in the following words :') that sit immediately before a verse are attached to that verse's record, not the preceding one.
- 1.1-2.10: Shankara comments on these together (introduction + the passage after 2.10). One record at `bhagavad-gita_1_1` with `covers` = all 57 gold ids 1.1-2.10 (the Introduction up to the bracketed editor's note excluded, the 'twofold Vedic religion' ... 'Hence my attempt to explain it' + 'Self-knowledge alone eradicates misery' ... up to the lead-in for 2.11).

## Verse numbering
- Gold chapters match Sastri's verse counts (47,72,43,...,78) except **chapter 13**: gold uses the 35-verse numbering in which Arjuna's opening verse is 13.1 (`13_1-2`), so Sastri 13.n maps to gold 13.(n+1) for n = 1..33. Sastri 13.34 would be gold 13.35 which does not exist in gold -> gap, owner decision needed (gold ch. 13 lacks its last verse).
- Gold ids that are ranges (e.g. `13_6-7`, `2_42-43`) are looked up by their `verse` field. Sastri's own verse groups (e.g. 20-22) are attached to the first verse with `covers`.
- Gold `13_1-2` (Arjuna's question, not in Shankara's text) has no commentary: gap.

## Counts per chapter (Sastri verse numbering)

| ch | verses expected | verses covered by a record | records | records with non-ASCII | records with in-word junk | chars |
|---|---|---|---|---|---|---|
| 1 | 47 | 47 | 1 | 1 | 1 | 16716 |
| 2 | 72 | 72 | 60 | 11 | 23 | 58668 |
| 3 | 43 | 41 | 40 | 12 | 13 | 38615 |
| 4 | 42 | 41 | 41 | 6 | 17 | 43509 |
| 5 | 29 | 28 | 26 | 7 | 12 | 30059 |
| 6 | 47 | 44 | 44 | 6 | 17 | 26840 |
| 7 | 30 | 28 | 28 | 3 | 8 | 13284 |
| 8 | 28 | 26 | 24 | 2 | 6 | 14609 |
| 9 | 34 | 30 | 30 | 5 | 10 | 17105 |
| 10 | 42 | 33 | 31 | 4 | 13 | 10471 |
| 11 | 55 | 43 | 41 | 3 | 12 | 11599 |
| 12 | 20 | 17 | 14 | 4 | 6 | 12640 |
| 13 | 34 | 33 | 33 | 13 | 17 | 82127 |
| 14 | 27 | 24 | 24 | 14 | 16 | 16741 |
| 15 | 20 | 19 | 19 | 6 | 10 | 18982 |
| 16 | 24 | 21 | 21 | 0 | 4 | 10502 |
| 17 | 28 | 25 | 25 | 5 | 5 | 11198 |
| 18 | 78 | 71 | 71 | 15 | 27 | 104095 |
| total | 700 | 643 | 573 | 117 | 217 | |

## Gaps (gold id, reason)

- 3.22 (Sastri) bhagavad-gita_3_22: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 3.23 (Sastri) bhagavad-gita_3_23: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 4.22 (Sastri) bhagavad-gita_4_22: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 5.29 (Sastri) bhagavad-gita_5_29: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 6.24 (Sastri) bhagavad-gita_6_24: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 6.33 (Sastri) bhagavad-gita_6_33: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 6.34 (Sastri) bhagavad-gita_6_34: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 7.24 (Sastri) bhagavad-gita_7_24: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 7.30 (Sastri) bhagavad-gita_7_30: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 8.1 (Sastri) bhagavad-gita_8_1: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 8.2 (Sastri) bhagavad-gita_8_2: part of a Sastri verse group whose first verse has no usable commentary record
- 9.7 (Sastri) bhagavad-gita_9_7: OCR lost the number line of verse 8; its verse text and commentary are run together with this verse's commentary and cannot be split without hand repair
- 9.8 (Sastri) bhagavad-gita_9_8: number line lost in OCR (see previous verse)
- 9.26 (Sastri) bhagavad-gita_9_26: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 9.32 (Sastri) bhagavad-gita_9_32: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.14 (Sastri) bhagavad-gita_10_14: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.16 (Sastri) bhagavad-gita_10_16: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.17 (Sastri) bhagavad-gita_10_17: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.25 (Sastri) bhagavad-gita_10_25: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.32 (Sastri) bhagavad-gita_10_32: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.33 (Sastri) bhagavad-gita_10_33: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.38 (Sastri) bhagavad-gita_10_38: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 10.40 (Sastri) bhagavad-gita_10_40: OCR lost the number line of verse 41; its verse text and commentary are run together with this verse's commentary and cannot be split without hand repair
- 10.41 (Sastri) bhagavad-gita_10_41: number line lost in OCR (see previous verse)
- 11.10 (Sastri) bhagavad-gita_11_10-11: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.16 (Sastri) bhagavad-gita_11_16: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.17 (Sastri) bhagavad-gita_11_17: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.19 (Sastri) bhagavad-gita_11_19: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.20 (Sastri) bhagavad-gita_11_20: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.23 (Sastri) bhagavad-gita_11_23: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.28 (Sastri) bhagavad-gita_11_28: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.29 (Sastri) bhagavad-gita_11_29: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.30 (Sastri) bhagavad-gita_11_30: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.31 (Sastri) bhagavad-gita_11_31: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.50 (Sastri) bhagavad-gita_11_50: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 11.53 (Sastri) bhagavad-gita_11_53: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 12.2 (Sastri) bhagavad-gita_12_2: OCR unreadable (gibberish page); record withheld
- 12.18 (Sastri) bhagavad-gita_12_18-19: OCR lost the number line of verse 19; its verse text and commentary are run together with this verse's commentary and cannot be split without hand repair
- 12.19 (Sastri) bhagavad-gita_12_19: number line lost in OCR (see previous verse)
- 13.34 (Sastri) no gold id: verse has no gold id (gold chapter 13 stops at 34 in the 35-verse numbering)
- 14.17 (Sastri) bhagavad-gita_14_17: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 14.21 (Sastri) bhagavad-gita_14_21: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 14.23 (Sastri) bhagavad-gita_14_23: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 15.3 (Sastri) bhagavad-gita_15_3-4: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 16.3 (Sastri) bhagavad-gita_16_3: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 16.10 (Sastri) bhagavad-gita_16_10: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 16.15 (Sastri) bhagavad-gita_16_15: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 17.5 (Sastri) bhagavad-gita_17_5-6: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 17.12 (Sastri) bhagavad-gita_17_12: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 17.19 (Sastri) bhagavad-gita_17_19: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 18.17 (Sastri) bhagavad-gita_18_17: OCR unreadable (gibberish page); record withheld
- 18.26 (Sastri) bhagavad-gita_18_26: OCR lost the number line of verse 27; its verse text and commentary are run together with this verse's commentary and cannot be split without hand repair
- 18.27 (Sastri) bhagavad-gita_18_27: number line lost in OCR (see previous verse)
- 18.28 (Sastri) bhagavad-gita_18_28: OCR unreadable (gibberish page); record withheld
- 18.39 (Sastri) bhagavad-gita_18_39: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 18.44 (Sastri) bhagavad-gita_18_44: no commentary text in source between this verse and the next (only headings/lead-ins, if any)
- 18.74 (Sastri) bhagavad-gita_18_74: no commentary text in source between this verse and the next (only headings/lead-ins, if any)

## OCR quality

- Records with non-ASCII junk characters (excluding dashes/curly quotes): 117/573 = 20.4%.
- Records with in-word symbol junk (e.g. `Dhritarash/ra`, `Kshetraj;/a`, `Pra^kriti`): 217/573 = 37.9%.
- Records with >= 5% of tokens containing symbol/digit-in-word characters: 22/573 = 3.8%.
- The OCR renders Sanskrit diacritics as ASCII junk (`/`, `;`, `«`, `?`) and sometimes drops or garbles verse numbers; text was NOT corrected. Inline footnote-call marks made of `■`, `•`, `'` runs were deleted; stray letters used as marks (`f`, `t`, `I`) were left.
- Known leaks: a few footnote lines were not detected (e.g. 3_1 `Vide ii. 4y — (A)`, 9_23, 10_24, 13_3 `... devoid of attributes. — (A.)`); running-head fragments such as `KARMA-VOGA.` survive in a few records. Bracketed `[... — (A)]` notes in 13_3 are inline text of the translation, not footnotes. Some chapter-opening pages (ch. 13 first page) are garbled but kept.
- Records withheld as unreadable pages: 12.2, 18.17, 18.28

## Self-checks

- every verse_id/covers id exists in gold: PASS
- no duplicate (verse_id, source_id): PASS
- verses with identical text across different records: 0 groups []
- spot-check (manual, 10 Dec 2026): the archive.org PDF of the same scan was rendered to page images (`pdftoppm`) and read against 5 records: 1_1 (Introduction p. 1, opening verse + editor's bracketed note correctly excluded), 2_39 (p. 49, heading 'Yoga.' + intro paragraph), 8_26 (p. 213, incl. 'By the one : by the bright one.'; trailing heading 'Excellence of Yoga.' + lead-in stay at the end of this record rather than moving to 8_27 because the OCR lost the colon), 12_3-4 (p. 267), 18_47 (p. 430, lead-in 'Such being the case, therefore,' kept with v. 47). Text matched the page images apart from OCR noise.

## 10 random records (seed 1897)

verse_id | first 200 chars | source_ref

- bhagavad-gita_18_3 | Some philosophers, following the doctrine of the Sankhyas, etc., declare that all action should be given up as an evil, even by those who are fit for Karma- Yoga. As an evil : this may be interpreted  | ch. 18 v. 3 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_10_36 | (tafMhlin^: surli ;\s dice-play. 1 am ilu> victory of the victorious; I i\\\\ the clYort of tliosc who make an ctTort. | ch. 10 v. 36 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_7_11 | Passion (Kama) : thirst for objects not present to the senses. Attachment (raga) : love for those presented to the senses. I am that energy which is necessary for the bare sustenance of the body, cert | ch. 7 v. 11 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_4_15 | As the ancients performed action, do thou also perform action ; do not sit quiet, nor renounce action. If thou art ignorant, do thou perform action to purify the self. If thou art wise and knowest the | ch. 4 v. 15 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_18_23 | The threefold nature of action is next described : /  / Ordained : Obligatory (nitya). It is not an action done by one impelled by love or hatred. | ch. 18 v. 23 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_17_16 | Mental Austerity. /  / Good-heartedness : the state of mind which may be inferred from its effects, such as the, brightness of the face, &c. Silence : even silence in speech is necessarily preceded by a c | ch. 17 v. 16 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_10_24 | Byihaspati is the chief of priests, because he is the household priest of Indra. Skanda is the general of the Gods. Of /  / It exhibits itself in the aggregate tation of the Spirit or Consciousness body,  | ch. 10 v. 24 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_5_5 | How can a man obtain the results of both by the right observance of only one ? — The answer follows : /  / Sankhyas are those who are devoted to knowledge and have renounced the world. They reach the stat | ch. 5 v. 5 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_12_20 | They : the sa;/niyasiris. Immortal: as leading to immortality. Above: in the porlion'begannlng with xii. 13. Looking up to Me as the Supreme : whose highest Unsurpassed goal is Myself, the Imperishabl | ch. 12 v. 20 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
- bhagavad-gita_9_10 | Now, the statements ' 1 send forth this multitude of beings ' (ix. 7) and ' remaining like one unconcerned ' involve a self-contradiction. In explanation thereof, the Lord says : /  / By Me presiding : as | ch. 9 v. 10 / https://archive.org/details/bhagavadgitawith00maharich (djvu OCR text)
