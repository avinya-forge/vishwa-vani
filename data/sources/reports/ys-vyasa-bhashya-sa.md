# ys-vyasa-bhashya-sa

Book: yoga-sutras. Kind: commentary. Lang: sa. Parser: `scripts/sources/ys_vyasa_bhashya_sa.py`.

## Counts per pada (expected vs records)
- Pada 1: 50 / 51
- Pada 2: 55 / 55
- Pada 3: 55 / 55
- Pada 4: 34 / 34
- Total: 194 / 195

## Gaps
1.6

1.6: the GRETIL e-text prints the sutra with no bhashya text (Vyasa has no comment on this sutra in this edition), so no record is written. The invocatory verse (mangala, 'yas tyaktva rupam adyam...') before 1.1 and the pada-end colophons ('iti sripatanjale ...') are not attached to any sutra and are omitted.

## Verse-number mapping
Gold has 195 sutras (51/55/55/34). The GRETIL and Woods numbering has the same 195 sutras (51/55/55/34), so the mapping is identity (pada.sutra -> yoga-sutras_<pada>_<sutra>). No edition with 196 sutras was used; in 195-sutra editions the questionable sutra is 3.22 (kept as one sutra here, as in gold).

## Licence
GRETIL file header (sa_pataJjali-yogasUtra-with-bhASya.txt, version 2020-07-31, input by Philipp A. Maas): 'This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' Underlying work: Patanjali and Vyasa (ancient, public domain) in the 1904 Anandashrama Sanskrit Series 47 edition (Kashinatha Shastri Agashe; public domain). OWNER DECISION NEEDED: the digital edition is offered under CC BY-NC-SA 4.0 (NonCommercial, ShareAlike).

## Self-checks
- every verse_id in gold: True
- duplicate (verse_id, source_id) pairs: 0
- records per pada (expected 51/55/55/34): 1: 50/51, 2: 55/55, 3: 55/55, 4: 34/34
- identical text on different verses: 0
- spot-check (5 random records, programmatic substring search in the saved source file, whitespace/hyphen-insensitive): yoga-sutras_2_33: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_40: first 40 chars of the first line found in bronze file = True; yoga-sutras_2_52: first 40 chars of the first line found in bronze file = True; yoga-sutras_4_7: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_14: first 40 chars of the first line found in bronze file = True

## 10 random records (verse_id | first 200 chars | source_ref)
- yoga-sutras_3_11 | sarvārthatā cittadharmaḥ. ekāgratāpi cittadharmaḥ. sarvārthatāyāḥ kṣayas tirobhāva ity arthaḥ. ekāgratāyā udaya āvirbhāva ity arthaḥ. tayor dharmitvenānugataṃ cittaṃ, tad idaṃ cittam apāyopajanayoḥ sv | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.11 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_39 | samastendriyavṛttiḥ prāṇādilakṣaṇā jīvanaṃ, tasya kriyā pañcatayī prāṇo mukhanāsikāgatir āhṛdayavṛttiḥ. samaṃ nayanāt samānaś cānābhivṛttiḥ. apanayanād apāna āpādatalavṛttiḥ unnayanād udāna āśirovṛtti | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.39 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_15 | ekasya dharmiṇa eka eva pariṇāma iti prasakte kramānyatvaṃ pariṇāmānyatve hetur bhavatīti. tadyathā cūrṇamṛtpiṇḍamṛdghaṭamṛtkapālamṛtkaṇamṛd iti ca kramaḥ. yo yasya dharmasya samanantaro dharmaḥ sa ta | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.15 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_26 | tatprastāraḥ sapta lokāḥ. tatrāvīceḥ prabhṛti merupṛṣṭhaṃ yāvad ity evaṃ bhūrlokaḥ. merupṛṣṭhād ārabhya --- ādhruvād grahanakṣatratārāvicitro 'ntarikṣalokaḥ. tataḥ paraḥ svarlokaḥ pañcavidho māhendras | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.26 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_46 | darśanīyaḥ kāntimān atiśayabalo vajrasaṃhananaś ceti. | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.46 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_1_50 | samādhiprajñāpratilambhe yoginaḥ prajñākṛtaḥ saṃskāro navo navo jāyate --- samādhiprajñāprabhavaḥ saṃskāro vyutthānasaṃskārāśayaṃ bādhate. vyutthānasaṃskārābhibhavāt tatprabhavāḥ pratyayā na bhavanti. | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_1.50 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_1_49 | sā punaḥ --- śrutam āgamavijñānaṃ tat sāmānyaviṣayam. na hy āgamena śakyo viśeṣo 'bhidhātum, kasmāt, na hi viśeṣeṇa kṛtasaṃketaḥ śabda iti. tathānumānaṃ sāmānyaviṣayam eva. yatra prāptis tatra gatir y | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_1.49 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_27 | candre saṃyamaṃ kṛtvā tārāṇāṃ vyūhaṃ vijānīyāt. | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.27 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_3_17 | tatra vāgvarṇeṣv evārthavatī. śrotraṃ ca dhvanipariṇāmamātraviṣayam. padaṃ punar nādānusaṃhārabuddhinirgrāhyam iti. varṇā ekasamayāsaṃbhavitvāt parasparaniranugrahātmānas te padam asaṃspṛśyānupasthāpy | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_3.17 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
- yoga-sutras_4_2 | tatra kāyendriyāṇām anyajātīyapariṇatānām --- pūrvapariṇāmāpāya uttarapariṇāmopajanas teṣām apūrvāvayavānupraveśād bhavati. kāyendriyaprakṛtayaś ca svaṃ svaṃ vikāram anugṛhṇanty āpūreṇa dharmādinimitt | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_4.2 and the next sutra marker (leading introductory phrase before the sutra, if any, included)
