# isha-shankara-bhashya-sa ingest report

Generated 2026-12-10T16:28:32Z by `scripts/sources/isha_shankara_bhashya_sa.py`.

## Counts per chapter

| chapter | expected | records |
|---|---|---|
| 1 (Isha, incl. verse 0 = shanti path) | 19 | 19 |

## Gaps

- none

## Verse-number mapping

Verse 0 = Shankara's introductory paragraph(s) that precede mantra 1 (the text begins 'isa vasyam ityadayo mantrah ...'); the file places them after the invocation. Verses 1-18 = the paragraphs after mantra N up to mantra N+1 (including any transitional lead-in line such as 'athedanim ...' that follows the //isupbhN// marker). The reference markers '//isupbh_N//' are removed. The closing colophon after IsUpBh_18 ('iti srimat-paramahamsa ... sampurnam') is excluded. Text is IAST as in the source (`script: iast`); source states the commentary text is not proofread.

## Licence evidence

GRETIL file header (Licence): "This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License." The work (Isha Upanishad and the bhashya ascribed to Shankara) is ancient and in the public domain; the digital edition carries CC BY-NC-SA 4.0 (attribution, NON-COMMERCIAL, share-alike). OWNER DECISION NEEDED if the app is or may become commercial. Attribution: Sansknet Project data entry, GRETIL (SUB Goettingen), file version 2020-07-31.

## Self-checks

- verse_ids all in gold: True
- duplicate (verse_id, source_id): 0
- identical text shared by different verses: none
- spot-check: every record: first-50-char and mid-25-char probes found verbatim in the bronze GRETIL file (0 failures of 38 probes); 5 records also read against the file by eye.

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref
---|---|---
isha-upanishad_1_17 | athedānīṃ mama mariṣyato vāyuḥ prāṇo 'dhyātmaparicchedaṃ hitvādhidaivatātmānaṃ sarvātmakamanilamamṛtaṃ sūtrātmānaṃ pratipadyatāmiti vākyaśeṣaḥ / liṅgaṃ cedaṃ jñānakarmasaṃskṛtamutkrāmatviti draṣṭavyam | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_17
isha-upanishad_1_9 | kathaṃ punarevamavagabhyate na tu sarveṣām iti / ucyate--akāminaḥ sādhyasādhanabhedopamardena 'yasmin sarvāṇi bhūtānyātmaivābhūddhijānataḥ / tatra ko mohaḥ kaḥ śoka ekatvamanupaśyataḥ ' iti yadātmaika | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_9
isha-upanishad_1_15 | hiraṇmayamiva hiraṇmayaṃ jyotirmayamityetat / tena pātreṇeva apidhānabhūtena satyasyaivādityamaṇḍalasthasya brāhmaṇo 'pihitam ācchāditaṃ mukhaṃ dvāram / tattvaṃ he pūṣannapāvṛṇvapasāraya satyasya upās | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_15
isha-upanishad_1_16 | he pūṣan! jagataḥ poṣaṇātpūṣā ravistathaika eva ṛṣati gacchati ityekarṣiḥ-- he ekarṣe! tathā sarvasya saṃyamanādyamaḥ-- he yama! tathā raśmīnāṃ prāṇānāṃ rasānāñca svīkaraṇāt sūryaḥ-- he sūrya! prajāpa | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_16
isha-upanishad_1_3 | asuryāḥ paramātmabhāvamadvayamapekṣya devādayo 'pyasurāsteṣāñca svabhūtā lokā asuryā nāma / nāmaśabdo 'narthako nipātaḥ / te lokāḥ karmaphalāni / lokyante dṛśyante bhujyanta iti janmāni / andhenādarśa | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_3
isha-upanishad_1_10 | anyatpṛthageva vidyayā kriyate phalamityāhurvadatti"vidyayā devalokaḥ"(bṛ.u.1 / 6 / 16) "karmaṇā kriyate karmaṇā pitṛlokaḥ"(bṛ.u.1 / 5 / 16) iti śruteḥ /  ityevaṃ śuśruma śrutavanto vayaṃ dhīrāṇāṃ dhī | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_10
isha-upanishad_1_2 | kurvanneva iha nivartayanneva karmāṇyagnihotrādīni jijīviṣejjīvitumicchecchataṃ śatasaṅkhyākāḥ samāḥ saṃvatsarān / tāvaddhi puruṣasya paramāyurnirūpitam / tathā ca prāptānuvādena yajjijīviṣecchataṃ va | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_2
isha-upanishad_1_6 | yaḥ parivrāḍ mumukṣuḥ sarvāṇi bhūtānyavyaktādīni sthāvarāntāni ātmanyevānupaśyatyātmavyatiriktāni na paśyatītyarthaḥ, sarvabhūteṣu ca teṣveva cātmānaṃ teṣām api bhūtānāṃ svamātmānamātmatvena yathāsya  | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_6
isha-upanishad_1_4 | anejat na ejat / ejṛ kampane, kampanaṃ calanaṃ svāvasthāpracyutistadvarjitaṃ sarvadaikarūpamityarthaḥ / taccaikaṃ sarvabhūteṣu manasaḥ saṅkalpādilakṣaṇād javīyo javavattaram /  kathaṃ viruddhamucyate  | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_4
isha-upanishad_1_13 | anyadeva pṛthagevāhuḥ phalaṃ sambhavātsambhūteḥ kāryabrahmopāsanādaṇimādyaiśvaryalakṣaṇaṃ vyākhyātavanta ityarthaḥ / tathā cānyadāhuḥ asambhavādasambhūtekhyākṛtād avyākṛtopāsanāt / yaduktamandhantamaḥ | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUpBh_13
