# gita-verse-text-sa-wikisource

Sanskrit Wikisource, page `भगवद्गीता/<yoga name>` per chapter, fetched with the MediaWiki API (`action=query&prop=revisions`). Licence CC BY-SA 4.0: attribution required (credit Sanskrit Wikisource contributors, link the page and revision, state changes, share alike).
Parser: `scripts/sources/gita_verse_text_sa_wikisource.py`; comparison: `scripts/sources/gita_verse_text_sa_wikisource_check.py`; full diff list: `gita-verse-text-sa-wikisource-vs-gold.md`; proposed gold fixes: `data/quality/gita-verse-text-fixes.json`.

## Pages and revisions

| ch | page | revid | timestamp |
|---|---|---|---|
| 1 | भगवद्गीता/अर्जुनविषादयोगः | 343151 | 2022-08-10T14:13:52Z |
| 2 | भगवद्गीता/साङ्ख्ययोगः | 408369 | 2025-04-24T23:57:44Z |
| 3 | भगवद्गीता/कर्मयोगः | 216838 | 2019-11-18T03:16:38Z |
| 4 | भगवद्गीता/ज्ञानकर्मसंन्यासयोगः | 335464 | 2022-04-08T20:26:29Z |
| 5 | भगवद्गीता/कर्मसंन्यासयोगः | 413698 | 2026-01-08T00:48:54Z |
| 6 | भगवद्गीता/आत्मसंयमयोगः | 216842 | 2019-11-18T03:20:58Z |
| 7 | भगवद्गीता/ज्ञानविज्ञानयोगः | 416795 | 2026-06-15T23:04:55Z |
| 8 | भगवद्गीता/अक्षरब्रह्मयोगः | 417779 | 2026-07-08T00:27:36Z |
| 9 | भगवद्गीता/राजविद्याराजगुह्ययोगः | 334069 | 2022-03-23T08:46:40Z |
| 10 | भगवद्गीता/विभूतियोगः | 333448 | 2022-03-08T02:18:56Z |
| 11 | भगवद्गीता/विश्वरूपदर्शनयोगः | 333355 | 2022-03-05T05:12:06Z |
| 12 | भगवद्गीता/भक्तियोगः | 333675 | 2022-03-15T03:56:17Z |
| 13 | भगवद्गीता/क्षेत्रक्षेत्रज्ञविभागयोगः | 216831 | 2019-11-17T13:52:45Z |
| 14 | भगवद्गीता/गुणत्रयविभागयोगः | 333879 | 2022-03-18T22:26:47Z |
| 15 | भगवद्गीता/पुरुषोत्तमयोगः | 371660 | 2023-05-09T07:49:35Z |
| 16 | भगवद्गीता/दैवासुरसम्पद्विभागयोगः | 216848 | 2019-11-18T03:24:56Z |
| 17 | भगवद्गीता/श्रद्धात्रयविभागयोगः | 216849 | 2019-11-18T03:25:25Z |
| 18 | भगवद्गीता/मोक्षसंन्यासयोगः | 216850 | 2019-11-18T03:25:59Z |

## Counts per chapter (gold ids vs records)

| ch | expected | records |
|---|---|---|
| 1 | 47 | 47 |
| 2 | 72 | 72 |
| 3 | 43 | 43 |
| 4 | 42 | 42 |
| 5 | 29 | 29 |
| 6 | 47 | 47 |
| 7 | 30 | 30 |
| 8 | 28 | 28 |
| 9 | 34 | 34 |
| 10 | 42 | 42 |
| 11 | 55 | 55 |
| 12 | 20 | 20 |
| 13 | 34 | 33 |
| 14 | 27 | 27 |
| 15 | 20 | 20 |
| 16 | 24 | 24 |
| 17 | 28 | 28 |
| 18 | 78 | 78 |

Total: 699 of 700. Gap: `13_1-2` (Arjuna's question is absent from Wikisource, chapter 13 has 34 verses there).

## Mapping notes
- 18 chapter pages, 700 verses found (one `<poem>` block each, mark `॥c-v॥`).
- Gold has range ids (`1_16-18`) and single ids for later members: each gold id gets source verses a..b joined by newline (same convention as the previous agent).
- Chapter 13: gold 13_N (N>=2) = Wikisource 13.(N-1). Wikisource 13.34 has no gold id.
- Speaker lines (`'''... उवाच'''`) are kept at the start of the verse they precede. Wikitext markup is stripped; Wikisource verse marks are kept.
- robots.txt of sa.wikisource.org lists `Disallow: /w/` for generic agents (this covers api.php). The lead's brief asked for the MediaWiki API; it was used per Wikimedia API etiquette (descriptive User-Agent, serial requests, 4 s apart, 19 requests in total, one 429 handled with back-off). Owner may veto.
- Wikisource is a volunteer edition: some differences from gold are Wikisource typos (for example `निरिक्षे` in 1.22). The fixes file is a proposal for owner review.

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref

bhagavad-gita_6_16 | नात्यश्नतस्तु योगोऽस्ति न चैकान्तमनश्नतः । / न चाति स्वप्नशीलस्य जाग्रतो नैव चार्जुन ॥६- १६॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%86%E0%A4%A4%E0%A5%8D%E0%A4%AE%E0%A4%B8%E0%A4%82%E0%A4%AF%E0%A4%AE%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216842 (source verse 6.16)
bhagavad-gita_18_63 | इति ते ज्ञानमाख्यातं गुह्याद्‌गुह्यतरं मया । / विमृश्यैतदशेषेण यथेच्छसि तथा कुरु ॥१८- ६३॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%AE%E0%A5%8B%E0%A4%95%E0%A5%8D%E0%A4%B7%E0%A4%B8%E0%A4%82%E0%A4%A8%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B8%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216850 (source verse 18.63)
bhagavad-gita_4_15 | एवं ज्ञात्वा कृतं कर्म पूर्वैरपि मुमुक्षुभिः । / कुरु कर्मैव तस्मात्त्वं पूर्वैः पूर्वतरं कृतम् ॥४-१५॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%9C%E0%A5%8D%E0%A4%9E%E0%A4%BE%E0%A4%A8%E0%A4%95%E0%A4%B0%E0%A5%8D%E0%A4%AE%E0%A4%B8%E0%A4%82%E0%A4%A8%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B8%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=335464 (source verse 4.15)
bhagavad-gita_3_41 | तस्मात्त्वमिन्द्रियाण्यादौ नियम्य भरतर्षभ । / पाप्मानं प्रजहि ह्येनं ज्ञानविज्ञाननाशनम् ॥३- ४१॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%95%E0%A4%B0%E0%A5%8D%E0%A4%AE%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216838 (source verse 3.41)
bhagavad-gita_18_14 | अधिष्ठानं तथा कर्ता करणं च पृथग्विधम् । / विविधाश्च पृथक्चेष्टा दैवं चैवात्र पञ्चमम् ॥१८- १४॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%AE%E0%A5%8B%E0%A4%95%E0%A5%8D%E0%A4%B7%E0%A4%B8%E0%A4%82%E0%A4%A8%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B8%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216850 (source verse 18.14)
bhagavad-gita_14_1 | श्रीभगवानुवाच / परं भूयः प्रवक्ष्यामि ज्ञानानां ज्ञानमुत्तमम् । / यज्ज्ञात्वा मुनयः सर्वे परां सिद्धिमितो गताः ॥१४- १॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%97%E0%A5%81%E0%A4%A3%E0%A4%A4%E0%A5%8D%E0%A4%B0%E0%A4%AF%E0%A4%B5%E0%A4%BF%E0%A4%AD%E0%A4%BE%E0%A4%97%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=333879 (source verse 14.1)
bhagavad-gita_2_57 | यः सर्वत्रानभिस्नेहस्तत्तत्प्राप्य शुभाशुभम् । / नाभिनन्दति न द्वेष्टि तस्य प्रज्ञा प्रतिष्ठिता ॥२- ५७॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%B8%E0%A4%BE%E0%A4%99%E0%A5%8D%E0%A4%96%E0%A5%8D%E0%A4%AF%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=408369 (source verse 2.57)
bhagavad-gita_18_70 | अध्येष्यते च य इमं धर्म्यं संवादमावयोः । / ज्ञानयज्ञेन तेनाहमिष्टः स्यामिति मे मतिः ॥१८- ७०॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%AE%E0%A5%8B%E0%A4%95%E0%A5%8D%E0%A4%B7%E0%A4%B8%E0%A4%82%E0%A4%A8%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B8%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216850 (source verse 18.70)
bhagavad-gita_18_48 | सहजं कर्म कौन्तेय सदोषमपि न त्यजेत् । / सर्वारम्भा हि दोषेण धूमेनाग्निरिवावृताः ॥१८- ४८॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%AE%E0%A5%8B%E0%A4%95%E0%A5%8D%E0%A4%B7%E0%A4%B8%E0%A4%82%E0%A4%A8%E0%A5%8D%E0%A4%AF%E0%A4%BE%E0%A4%B8%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=216850 (source verse 18.48)
bhagavad-gita_12_4 | संनियम्येन्द्रियग्रामं सर्वत्र समबुद्धयः । / ते प्राप्नुवन्ति मामेव सर्वभूतहिते रताः ॥१२- ४॥ | https://sa.wikisource.org/wiki/%E0%A4%AD%E0%A4%97%E0%A4%B5%E0%A4%A6%E0%A5%8D%E0%A4%97%E0%A5%80%E0%A4%A4%E0%A4%BE/%E0%A4%AD%E0%A4%95%E0%A5%8D%E0%A4%A4%E0%A4%BF%E0%A4%AF%E0%A5%8B%E0%A4%97%E0%A4%83?oldid=333675 (source verse 12.4)
