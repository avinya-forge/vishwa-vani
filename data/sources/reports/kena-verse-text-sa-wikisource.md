# kena-verse-text-sa-wikisource (verse_text, sa)
Sanskrit Wikisource page केनोपनिषद् (redirect from केनोपनिषत्), revision 407400 of 2025-02-07T12:33:58Z, fetched through the MediaWiki API (bronze: `query.json`, `rights.json`, `revision.json`, `SOURCE_FILES.txt`). Parser: scripts/sources/kena_verse_text_sa_wikisource.py. Gold rebuild: scripts/sources/kena_rebuild_gold.py. This source replaces the not-ingested candidate in `kena-verse-text-sa.md` (owner decision in backlog `DATA-KENA-02`: accept CC BY-SA with attribution).

## Counts
| khanda | expected | records |
|---|---|---|
| 1 | 9 | 9 |
| 2 | 5 | 5 |
| 3 | 12 | 12 |
| 4 | 9 | 9 |
| total | 35 | 35 |
No gaps. Records are written for gold ids 1_1..1_35 and the gold `original` is this text.

## Verse-number mapping (DATA-KENA-02)
Traditional Kena = 4 khandas of 9+5+12+9 = 35 verses. Gold now holds 35 whole verses with sequential ids in khanda order: Kh1.1-9 -> kena-upanishad_1_1..1_9; Kh2.1-5 -> 1_10..1_14; Kh3.1-12 -> 1_15..1_26; Kh4.1-9 -> 1_27..1_35. Old ids are mapped in `data/quality/kena-id-remap.json`.

## Text handling
Each verse is the page's poem lines joined with one space; the trailing verse number is dropped (`॥ १ ॥` becomes `॥`). Dropped: the `{{Upanishad}}` template, the opening and closing shanti-path blocks, the colophon lines (`॥ इति केनोपनिषदि ... ॥`) and the `<ref>` footnote in Kh4.4. Kept as in the source, including the `ॐ` that starts Kh1.1, the ASCII `|` used as a danda in Kh1.2 and Kh3.10, and the elongated `आ३` in Kh4.4. No wording was corrected (the source has apparent typos, for example `तसै` in Kh4.8 and `निराकारोद...` in the closing shanti-path).

## Transliteration
Gold `transliteration` is a mechanical conversion with `indic_transliteration` 2.3.115 (`DEVANAGARI` to `IAST`; candrabindu written `m̐`). It is not a translation and not independently checked.

## Comparison with the old gold (before the rebuild)
Old whole verses 1_1..1_9 vs this text (spaces, punctuation, danda, digits removed): equal for 1_3, 1_4, 1_5, 1_6, 1_8, 1_9. Differences: 1_1 (old text lacked the leading `ॐ`), 1_2 (old `चक्षुरतिमुच्य` vs `चक्षुः अतिमुच्य`), 1_7 (`चक्षूंषि` vs `चक्षूँषि`). Old half-lines `kena_1_24..1_33` joined in pairs equal Kh2.2-5; Kh2.1 differs (old `दभ्रमेवापि ... मीमांस्यमेव` vs `दहरमेवापि ... मीमाँस्येमेव`). Old `kena_1_34` equals Kh3.1. Old `kena_1_10..1_23` repeated Kh1.3-9 as half-lines.

## Licence
CC BY-SA 4.0 (API rightsinfo). Attribution: Sanskrit Wikisource contributors, केनोपनिषद्, revision 407400, https://sa.wikisource.org/w/index.php?title=%E0%A4%95%E0%A5%87%E0%A4%A8%E0%A5%8B%E0%A4%AA%E0%A4%A8%E0%A4%BF%E0%A4%B7%E0%A4%A6%E0%A5%8D&oldid=407400. Share-alike applies to the verse-text layer. The validator needs `cc-by-sa-4.0` in its `LICENCES` list (see the hand-back note).

## 10 random records
verse_id | first 200 chars | source_ref
kena-upanishad_1_29 | तस्माद्वा इन्द्रोऽतितरामिवान्यान्देवान् सह्येनन्नेदिष्ठं पस्पर्श स ह्येनत्प्रथमो विदाञ्चकार ब्रह्मेति ॥ | Khanda 4, verse 3
kena-upanishad_1_30 | तस्यैष आदेशो यदेतद्विद्युतो व्यद्युतदा३इतीन् न्यमीमिषदा३ इत्यधिदैवतम् ॥ | Khanda 4, verse 4
kena-upanishad_1_35 | यो वा एतामेवं वेदापहत्य पाप्मानमनन्ते स्वर्गे लोके ज्येये प्रतितिष्ठति प्रतितिष्ठति ॥ | Khanda 4, verse 9
kena-upanishad_1_13 | प्रतिबोधविदितं मतममृतत्वं हि विन्दते । आत्मना विन्दते वीर्यं विद्यया विन्दतेऽमृतम् ॥ | Khanda 2, verse 4
kena-upanishad_1_6 | यन्मनसा न मनुते येनाहुर्मनो मतम् । तदेव ब्रह्म त्वं विद्धि नेदं यदिदमुपासते ॥ | Khanda 1, verse 6
kena-upanishad_1_26 | स तस्मिन्नेवाकाशे स्त्रियमाजगाम बहुशोभमानामुमाँ हैमवतीं ताँहोवाच किमेतद्यक्षमिति ॥ | Khanda 3, verse 12
kena-upanishad_1_17 | तेऽग्निमब्रुवन् जातवेद एतद्विजानीहि किमिदं यक्षमिति तथेति ॥ | Khanda 3, verse 3
kena-upanishad_1_16 | त ऐक्षन्तास्माकमेवायं विजयोऽस्माकमेवायं महिमेति । तद्धैषां विजज्ञौ तेभ्यो ह प्रादुर्बभूव तन्न व्यजानत किमिदं यक्षमिति ॥ | Khanda 3, verse 2
kena-upanishad_1_21 | अथ वायुमब्रुवन्वायवेतद्विजानीहि किमेतद्यक्षमिति तथेति ॥ | Khanda 3, verse 7
kena-upanishad_1_20 | तस्मै तृणं निदधावेतद्दहेति । तदुपप्रेयाय सर्वजवेन तन्न शशाक दग्धुं स तत एव निववृते नैतदशकं विज्ञातुं यदेतद्यक्षमिति ॥ | Khanda 3, verse 6
