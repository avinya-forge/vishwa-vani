# gita-shankara-bhashya-sa

Source: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt (sha256 1432dafca3e88f5b19356835cf897ce940777a81d6331ec45a3df2888eddc6f8, 520003 bytes, retrieved 2026-12-10T16:25:16Z)

Records: 552 (one per commentary unit; grouped units carry `covers`). Gold verse ids covered: 621 / 700.

Text is IAST (Roman) exactly as in the GRETIL file; only structural markers (verse/commentary reference tags, page tags, separator lines, speaker lines, chapter-title lines) were removed.

## Counts per chapter (gold ids covered / expected)

| ch | covered | expected |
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
| 13 | 33 | 34 |
| 14 | 27 | 27 |
| 15 | 20 | 20 |
| 16 | 24 | 24 |
| 17 | 28 | 28 |
| 18 | 0 | 78 |

## Gaps (gold ids with no commentary text in this source)

13_1-2, 18_1, 18_2, 18_3, 18_4, 18_5, 18_6, 18_7, 18_8, 18_9, 18_10, 18_11, 18_12, 18_13, 18_14, 18_15, 18_16, 18_17, 18_18, 18_19, 18_20, 18_21, 18_22, 18_23, 18_24, 18_25, 18_26, 18_27, 18_28, 18_29, 18_30, 18_31, 18_32, 18_33, 18_34, 18_35, 18_36, 18_37, 18_38, 18_39, 18_40, 18_41, 18_42, 18_43, 18_44, 18_45, 18_46, 18_47, 18_48, 18_49, 18_50, 18_51-53, 18_52, 18_53, 18_54, 18_55, 18_56, 18_57, 18_58, 18_59, 18_60, 18_61, 18_62, 18_63, 18_64, 18_65, 18_66, 18_67, 18_68, 18_69, 18_70, 18_71, 18_72, 18_73, 18_74, 18_75, 18_76, 18_77, 18_78

## Verse-number mapping

- Gold chapter 13 uses the 35-verse numbering (13.1 = Arjuna question; gold id 13_2 = "idam sariram"). GRETIL uses 34-verse numbering, so source 13.n maps to gold 13_(n+1). Source 13.34 ("ksetraksetrajnayor evam") has no gold id (gold ends at 13_34) and is dropped. Gold 13_1-2 (question + first verse) gets no record; the commentary on "idam sariram" is attached to 13_2.
- Gold group ids (e.g. 1_16-18) replace the first verse of the group; a source commentary on verse n is attached to the gold id that starts at n.
- A commentary spanning several verses is attached to the first verse and lists all gold ids in `covers` (including the first).
- The GRETIL file covers Adhyayas 1-17 only (chapter 18 is absent in the source: gap).
- Shankara comments on 1.1-2.10 together (upodghata + introduction): one record on 1_1 with covers for 1_1 .. 2_10.
- The file numbers 13.34/13.35 where the standard numbering has 13.33/13.34 (no 13.33); the parser subtracts 1 for n>=34 in chapter 13.

## Licence evidence

GRETIL file header (read 2026-12-10), Licence: 'This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management at gretil(at)sub(dot)uni-goettingen(dot)de. The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' The commentary is a pre-modern work (author d. before 1400 CE); the digital edition is CC BY-NC-SA 4.0 (NonCommercial, ShareAlike): OWNER DECISION needed if the app is or becomes commercial. gretil.sub.uni-goettingen.de/robots.txt returns 404 (no restrictions). Gita Supersite / Heritage IITK (HCAL-1.2 forbids systematic harvesting; robots.txt disallows ClaudeBot/anthropic-ai) and sanskritdocuments.org (robots.txt disallows ClaudeBot; volunteer-text terms) were NOT used.

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref

bhagavad-gita_10_5 | ahiṃsāpīḍā prāṇinām | samatā sama-cittatā | tuṣṭiḥ saṃtoṣaḥ paryāpta-buddhir lābheṣu | tapa indriya-saṃyama-pūrvakaṃ śarīra-pīḍānam | dānaṃ yathā-śakti saṃvibhāgaḥ | yaśo dharma-nimittā kīrtiḥ | ayaśa | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 10.5
bhagavad-gita_15_16 | bhagavata īśvarasya nārāyaṇākhyasya vibhūti-saṃkṣepa ukto viśiṣṭopādhi-kṛto yad āditya-gataṃ tejaḥ [gītā 15.12] ity ādinā | athādhunā tasyaiva kṣarākṣaropādhi-pravibhaktatayā nirupādhikasya kevalasya  | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 15.16
bhagavad-gita_15_2 | tasyaitasya saṃsāra-vṛkṣasyāparāvayava-kalpanocyate -  adho manuṣyādibhyo yāvat sthāvaram, ata ūrdhvaṃ ca yāvad brahmaṇo viśva-sṛjo dhāma ity etad-antaṃ yathā-karma yathā-śrutaṃ jñāna-karma-phalāni, t | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 15.2
bhagavad-gita_8_11 | [yoga-mārgānugamanenaiva brahma-vidyām antareṇāpi brahma prāpyata ity evaṃ prāptam idam ucyate ] punar api vakṣyamāṇenopāyena pratipitsitasya brahmaṇo veda-vidvad-anādi-viśeṣaṇa-viśeṣyasyābhidhānaṃ ka | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 8.11
bhagavad-gita_5_5 | - o)o(o -  ekasyāpi samyag anuṣṭhānāt katham ubhayoḥ phalaṃ vindate ? ity ucyate -  yat sāṃkhyair jñāna-niṣṭhaiḥ saṃnyāsibhiḥ prāpyate sthānaṃ mokṣākhyam tad yogair api jñāna-prāpty-upāyatveneśvare sa | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 5.5
bhagavad-gita_13_8-12 | yasya kṣetra-bheda-jātasya saṃhatiḥ idaṃ śarīraṃ kṣetram [gītā 13.2] ity uktam | tat kṣetraṃ vyākhyātaṃ mahā-bhūtādi-bheda-bhinnaṃ dhṛty-antam | kṣetrajño vakṣyamāṇa-viśeṣaṇaḥ - yasya sa-prabhāvasya k | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 13.7
bhagavad-gita_10_13 | īdṛśam -  āhuḥ kathayanti tvām ṛṣayo vasiṣṭhādayaḥ sarve devarṣir nāradas tathā | asito devalo 'pi evam evāha, vyāsaś ca, svayaṃ caiva tvaṃ ca bravīṣi me | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 10.13
bhagavad-gita_9_22 | ye punar niṣkāmāḥ samyag-darśinaḥ -  ananyā apṛthag-bhūtāḥ paraṃ devaṃ nārāyaṇam ātmatvena gatāḥ santaś cintayanto māṃ ye janāḥ saṃnyāsinaḥ paryupāsate, teṣāṃ paramārtha-darśināṃ nityābhiyuktānāṃ sata | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 9.22
bhagavad-gita_4_8 | kim-artham ?  paritrāṇāya parirakṣaṇāya sādhūnāṃ san-mārga-sthānām | vināśāya ca duṣkṛtāṃ pāpa-kāriṇām | kiṃ ca dharma-saṃsthāpanārthāya dharmasya samyak-sthāpanaṃ tad-arthaṃ sambhavāmi | yuge yuge pr | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 4.8
bhagavad-gita_11_26-27 | yebhyo mama parājayāśaṅkā yāsīt sā cāpagatā | yataḥ -  amī ca tvāṃ dhṛtarāṣṭrasya putrāḥ duryodhana-prabhṛtayaḥ - tvaramāṇāḥ viśantīti vyavahitena saṃbandhaḥ - sarve sahaiva sahitāḥ avani-pāla-saṃghai | https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_bhagavadgItA-comm.txt ; ref bhg 11.26
