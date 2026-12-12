# isha-sitarama-sastri-1898-en ingest report

Generated 2026-12-10T16:28:32Z by `scripts/sources/isha_sitarama_sastri_1898_en.py`.

## Counts per chapter

| chapter | expected | records |
|---|---|---|
| 1 (Isha, incl. verse 0 = shanti path) | 19 | 19 |

## Gaps

- none

## Verse-number mapping

Each record = Sitarama Sastri's English of Shankara's commentary on the mantra, i.e. the text from the 'Commentary.-' marker to the start of the next mantra's English rendering (mantra translations themselves are NOT ingested; they are the translator's rendering of the mula). Mantra boundaries were located by the first words of each mantra's English rendering (see ANCHORS in the parser). Verse 0 = Sri Sankara's Introduction plus the translated invocation ('The whole is all that is invisible ...' / 'Om Peace'). The translator's closing line ('Here ends the Commentary ... Peace') is excluded. Page headers, page numbers, the OCR of the Devanagari mantras and OCR line-break marks are removed; OCR errors in words are NOT corrected (e.g. 'Kama' for Karma, 'tho' for the). Where the OCR lost the 'Commentary' marker the record holds the mantra translation + commentary and the source_ref says so.

## Licence evidence

Published Madras 1898; translator S. Sitarama Sastri, B.A. (d. 1920s or earlier); work first published 1898 in India - public domain worldwide (more than 100 years after publication; archive.org scan from the Indian Government Archaeological Library digitisation).

## Self-checks

- verse_ids all in gold: True
- duplicate (verse_id, source_id): 0
- identical text shared by different verses: none
- spot-check: probes of 50 chars from each record compared with the djvu.txt (whitespace-normalised): most verbatim; the others differ only where line-break marks/hyphens, headers or the OCR-garbled Commentary marker were removed; verse boundaries read by eye against the OCR (line ranges in the alignment table).

## Alignment table (djvu.txt line ranges)

| verse | lines | extent | chars |
|---|---|---|---|
| isha-upanishad_1_0 | 167-231 | intro+invocation | 2175 |
| isha-upanishad_1_1 | 241-287 | commentary | 1970 |
| isha-upanishad_1_2 | 301-361 | commentary | 2577 |
| isha-upanishad_1_3 | 379-410 | commentary | 1149 |
| isha-upanishad_1_4 | 420-503 | commentary | 3061 |
| isha-upanishad_1_5 | 512-540 | commentary | 945 |
| isha-upanishad_1_6 | 547-573 | commentary | 988 |
| isha-upanishad_1_7 | 581-602 | commentary | 578 |
| isha-upanishad_1_8 | 614-647 | commentary | 1344 |
| isha-upanishad_1_9 | 657-759 | commentary | 3795 |
| isha-upanishad_1_10 | 767-787 | commentary | 539 |
| isha-upanishad_1_11 | 797-807 | commentary | 558 |
| isha-upanishad_1_12 | 825-836 | commentary | 609 |
| isha-upanishad_1_13 | 845-864 | commentary | 514 |
| isha-upanishad_1_14 | 875-898 | commentary | 817 |
| isha-upanishad_1_15 | 908-951 | commentary | 1782 |
| isha-upanishad_1_16 | 967-983 | commentary | 776 |
| isha-upanishad_1_17 | 998-1016 | commentary | 953 |
| isha-upanishad_1_18 | 1035-1123 | commentary | 3731 |

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref
---|---|---
isha-upanishad_1_17 | Now, os I am dying, let my Prana leave its confinement within this body and join the all-pervading godly form of Air, i.e., the Sutratman. The word * reach ’ should be supplied to complete the sentenc | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 998-1016 (commentary on mantra 17)
isha-upanishad_1_9 | The first purport of the Vedas, the acquisition of knowledge of the Brahman by renunciation of all desires has been explained in the first mantra Isavasyam, etc. The second alternative, i.e., the spen | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 657-759 (commentary on mantra 9)
isha-upanishad_1_15 | The highest result that could bo achieved, according to the Sustras, by wealth of men and the deities is absorption into Prakrit i. Up to this is rotation in Samsarn. Beyond this is the result of the  | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 908-951 (commentary on mantra 15)
isha-upanishad_1_16 | * Pushan,’ vocative case meaning * 0 Sun.’ The Sun is called Pushan because he feeds the world. ‘Kkarshi’ means ‘ono who travels alone.’ Tho Sun is called Yuma, because he controls all. Ho is called S | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 967-983 (commentary on mantra 16)
isha-upanishad_1_3 | This Mantra is begun for tho purpose of condemning those who have no knowledge of the Atman. Amryidt, ; even Devos, etc., are Asuras relatively to becoming one with tho Pnramatman. Asuryah because the | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 379-410 (commentary on mantra 3)
isha-upanishad_1_10 | ‘ Anyat' means ‘ something distinct.’ They say that by Vidya, some distinct result is produced according to the Srutis, “By knowledge is Devaloka attained” and “ By knowledge they climb up isjlvasy or | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 767-787 (commentary on mantra 10)
isha-upanishad_1_2 | Thus the drift of the Vedic text is that he who knows the Atnmn should renounce the three-fold desire of son, etc., and save his Atnmn by being centred in the knowledge of the Atman (Churns mtihihu).  | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 301-361 (commentary on mantra 2)
isha-upanishad_1_6 | Who, t.e., the Sanyatin, who wishes for emancipation. All Bhutos, i.c., from the Avyakta down to the immoveable creation. ‘ Seeing them all in his own Atman ’ means ‘ seeing that they are nob distinct | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 547-573 (commentary on mantra 6)
isha-upanishad_1_4 | As the ignorant by killing their Atman whirl in Snmsara, contrariwise, those who know the Atman, attain emancipation; and they arc not slayers of the Atman. Wliat then is the nature of the Atman will  | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 420-503 (commentary on mantra 4)
isha-upanishad_1_13 | Now the distinction in the fruits of the two individual worships is pointed out in view to their combination. They have said that, from tho worship of Sambhuti or Karya Brahman or Hiranyagarbha result | https://archive.org/details/in.gov.ignca.5463 ; 5463_djvu.txt lines 845-864 (commentary on mantra 13)
