# gita-ramanuja-bhashya-sa

Source: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt (sha256 25d423bbe745a1236382547470b249923f08e4dabf5366299b4df39f4278da52, 464403 bytes, retrieved 2026-12-10T16:25:19Z)

Records: 607 (one per commentary unit; grouped units carry `covers`). Gold verse ids covered: 694 / 700.

Text is IAST (Roman) exactly as in the GRETIL file; only structural markers (verse/commentary reference tags, page tags, separator lines, speaker lines, chapter-title lines) were removed.

## Counts per chapter (gold ids covered / expected)

| ch | covered | expected |
|---|---|---|
| 1 | 47 | 47 |
| 2 | 72 | 72 |
| 3 | 43 | 43 |
| 4 | 42 | 42 |
| 5 | 29 | 29 |
| 6 | 46 | 47 |
| 7 | 30 | 30 |
| 8 | 28 | 28 |
| 9 | 34 | 34 |
| 10 | 42 | 42 |
| 11 | 55 | 55 |
| 12 | 20 | 20 |
| 13 | 33 | 34 |
| 14 | 26 | 27 |
| 15 | 20 | 20 |
| 16 | 24 | 24 |
| 17 | 28 | 28 |
| 18 | 75 | 78 |

## Gaps (gold ids with no commentary text in this source)

6_20-23, 13_1-2, 14_15, 18_36, 18_44, 18_47

## Verse-number mapping

- Gold chapter 13 uses the 35-verse numbering (13.1 = Arjuna question; gold id 13_2 = "idam sariram"). GRETIL uses 34-verse numbering, so source 13.n maps to gold 13_(n+1). Source 13.34 ("ksetraksetrajnayor evam") has no gold id (gold ends at 13_34) and is dropped. Gold 13_1-2 (question + first verse) gets no record; the commentary on "idam sariram" is attached to 13_2.
- Gold group ids (e.g. 1_16-18) replace the first verse of the group; a source commentary on verse n is attached to the gold id that starts at n.
- A commentary spanning several verses is attached to the first verse and lists all gold ids in `covers` (including the first).
- Verse markers BhG_c.vab / cd / * are treated as the same verse; (BhGR_..) tags removed; paragraphs tagged with a page tag that directly precede a verse are attached to that verse (heuristic). Gaps are verses with no marker in the file (6.20, 14.15, 18.36, 18.44, 18.47).

## Licence evidence

GRETIL file header (read 2026-12-10), Licence: 'This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management at gretil(at)sub(dot)uni-goettingen(dot)de. The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' The commentary is a pre-modern work (author d. before 1400 CE); the digital edition is CC BY-NC-SA 4.0 (NonCommercial, ShareAlike): OWNER DECISION needed if the app is or becomes commercial. gretil.sub.uni-goettingen.de/robots.txt returns 404 (no restrictions). Gita Supersite / Heritage IITK (HCAL-1.2 forbids systematic harvesting; robots.txt disallows ClaudeBot/anthropic-ai) and sanskritdocuments.org (robots.txt disallows ClaudeBot; volunteer-text terms) were NOT used.

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref

bhagavad-gita_18_32 | tāmasī tu buddhiḥ tamasāvṛtā satī sarvārthān viparītān manyate / adharmaṃ dharmaṃ, dharmaṃ cādharmaṃ, santaṃ cārtham asantam, asantam cārthaṃ santaṃ, paraṃ ca tattvam aparam, aparaṃ ca tattvaṃ param / | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 18.32
bhagavad-gita_9_34 | bhaktisvarūpam āha --  manmanā bhava mayi sarveśvareśvare, nikhilaheyapratyanīkakalyāṇaikatāne, sarvajñe, satyasaṅkalpe nikhilajagadekakāraṇe, parasmin brahmaṇi, puruṣottame, puṇḍarīkadalāmalāyatākṣe, | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 9.34
bhagavad-gita_16_8 | kiṃ ca --  asatyam jagad etat satyaśabdanirdiṣṭabrahmakāryatayā brahmātmakam iti nāhuḥ / apratiṣṭham tathā brahmaṇi pratiṣṭhitam iti na vadanti / brahmaṇānantena dhṛtā hi pṛthivī sarvān lokān bibharti | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 16.8
bhagavad-gita_15_12 | evaṃ ravicandrāgnīnām indriyasannikarṣavirodhisaṃtamasanirasanamukhenendriyānugrāhakatayā prakāśakānāṃ jyotiṣmatām api prakāśakajñānajyotir ātmā muktāvastho jīvāvasthaś ca bhagavadvibhūtir ity uktam,  | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 15.12
bhagavad-gita_8_4 | aiśvaryārthināṃ jñātavyatayā nirdiṣṭam adhibhūtaṃ kṣaro bhāvaḥ viyadādibhūteṣu vartamānaḥ tatpariṇāmaviśeṣaḥ kṣaraṇasvabhāvo vilakṣaṇaḥ śabdasparśādis sāsrayaḥ / vilakṣaṇāḥ sāśrayāś śabdasparśarūparas | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 8.4
bhagavad-gita_4_37 | samyakpravṛddho 'gnir indhanasañcayam iva, ātmayāthātmyajñānarūpo 'gnir jīvātmagatam anādikālapravṛttānantakarmasañcayaṃ bhasmīkaroti // | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 4.37
bhagavad-gita_13_16 | pṛthivyādīni bhūtāni parityajyāśarīro bahir vartate; teṣām antaś ca vartate, "jakṣat krīḍan ramamāṇaḥ strībhir vā yānair vā" ityādiśrutisiddhasvacchandavṛttiṣu / acaraṃ caram eva ca -- svabhāvato 'car | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 13.15
bhagavad-gita_10_8 | vibhūtijñānavipākarūpāṃ bhaktivṛddhiṃ darśayati --  ahaṃ, sarvasya vicitracidacitprapañcasya prabhavaḥ utpattikāraṇam, sarvaṃ matta eva pravartate itīdaṃ mama svābhāvikaṃ niraṃkuśāiśvaryaṃ, sauśīlyasa | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 10.8
bhagavad-gita_9_16 | tathā hi viśvaśarīro 'ham evāvasthita ity āha --  ahaṃ kratuḥ ahaṃ jyotiṣṭomādikaḥ kratuḥ; aham eva mahāyajñaḥ; aham eva pitṛgaṇapuṣṭidā svadhā; auṣadhaṃ haviś cāham eva; aham eva ca mantraḥ; aham eva | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 9.16
bhagavad-gita_3_39 | āvaraṇaprakāram āha --  asya jantoḥ jñāninaḥ jñānasvabhāvasyātmaviṣayaṃ jñānam etena -- kāmakāreṇa viṣayavyāmohajananena nityavairiṇā āvṛtam; duṣpūreṇa -- prāptyanarhaviṣayeṇa, analena ca -- paryāptir | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_rAmAnuja-bhagavadgItAbhASya.txt ; ref bhg 3.39
