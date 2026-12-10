# ys-sutra-text-sa

Book: yoga-sutras. Kind: verse_text. Lang: sa. Parser: `scripts/sources/ys_sutra_text_sa.py`.

## Counts per pada (expected vs records)
- Pada 1: 51 / 51
- Pada 2: 55 / 55
- Pada 3: 55 / 55
- Pada 4: 34 / 34
- Total: 195 / 195

## Gaps
none

## Verse-number mapping
Gold has 195 sutras (51/55/55/34). The GRETIL and Woods numbering has the same 195 sutras (51/55/55/34), so the mapping is identity (pada.sutra -> yoga-sutras_<pada>_<sutra>). No edition with 196 sutras was used; in 195-sutra editions the questionable sutra is 3.22 (kept as one sutra here, as in gold).

## Licence
GRETIL file header (sa_pataJjali-yogasUtra-with-bhASya.txt, version 2020-07-31, input by Philipp A. Maas): 'This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' Underlying work: Patanjali and Vyasa (ancient, public domain) in the 1904 Anandashrama Sanskrit Series 47 edition (Kashinatha Shastri Agashe; public domain). OWNER DECISION NEEDED: the digital edition is offered under CC BY-NC-SA 4.0 (NonCommercial, ShareAlike).

## Self-checks
- every verse_id in gold: True
- duplicate (verse_id, source_id) pairs: 0
- records per pada (expected 51/55/55/34): 1: 51/51, 2: 55/55, 3: 55/55, 4: 34/34
- gold 'original' vs source (IAST converted to Devanagari for comparison only; spaces/punctuation/danda/digits removed): exact 178/195; mismatches 17
- spot-check (5 random records, programmatic substring search in the saved source file, whitespace/hyphen-insensitive): yoga-sutras_2_32: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_39: first 40 chars of the first line found in bronze file = True; yoga-sutras_2_51: first 40 chars of the first line found in bronze file = True; yoga-sutras_4_6: first 40 chars of the first line found in bronze file = True; yoga-sutras_1_13: first 40 chars of the first line found in bronze file = True

## Mismatches against gold (report only; gold not edited)
Some are real wording variants between editions (for example 1.10 gold adds 'tamo-'; 1.20 / 2.54 / 3.12 / 3.17 wording), some are converter limits (anusvara versus nasal, avagraha at word start); gold 3.49 contains a corrupted token ('Synchronicity') in the Devanagari.

- yoga-sutras_1_5 | source: vṛttayaḥ pañcatayyaḥ kliṣṭākliṣṭāḥ | gold: वृत्तयः पञ्चतय्यः क्लिष्टाऽक्लिष्टाः
- yoga-sutras_1_10 | source: abhāvapratyayālambanā vṛttir nidrā | gold: अभावप्रत्ययालम्बना तमोवृत्तिर्निद्रा
- yoga-sutras_1_20 | source: śraddhāvīryasmṛtisamādhiprajñāpūrvaka itareṣām | gold: श्रद्धावीर्यस्मृतिसमाधिप्रज्ञापूर्वक इतरेषाम्
- yoga-sutras_1_30 | source: vyādhistyānasaṃśayapramādālasyāviratibhrāntidarśanālabdhabhūmikatvānavasthitatvāni cittavikṣepās te 'ntarāyāḥ | gold: व्याधिस्त्यानसंशयप्रमादालस्यविरतिभ्रान्तिदर्शनालब्धभूमिकत्वानवस्थितत्वानि चित्तविक्षेपास्तेऽन्तरायाः
- yoga-sutras_1_35 | source: viṣayavatī vā pravṛttir utpannā manasaḥ sthitinibandhanī | gold: विषयवती वा प्रवृत्तिरुत्पन्ना मनसः स्थितिस्निबन्धनी
- yoga-sutras_1_48 | source: ṛtaṃbharā tatra prajñā | gold: ऋतम्भरा तत्र प्रज्ञा
- yoga-sutras_2_54 | source: svaviṣayāsaṃprayoge cittasvarūpānukāra ivendriyāṇāṃ pratyāhāraḥ | gold: स्वविषयासंप्रयोगे चित्तस्य स्वरूपानुकार इवेन्द्रियाणां प्रत्याहारः
- yoga-sutras_3_12 | source: tataḥ punaḥ śāntoditau tulyapratyayau cittasyaikāgratāpariṇāmaḥ | gold: शान्तोदितौ तुल्यप्रत्ययौ चित्तस्यैकाग्रतापरिणामः
- yoga-sutras_3_17 | source: śabdārthapratyayānām itaretarādhyāsāt saṃkaras tatpravibhāgasaṃyamāt sarvabhūtarutajñānam | gold: शब्दार्थप्रत्ययानामितरेतराध्यासात्संकरस्तत्प्रविभागसंयमात्सर्वभूतस्तज्ञानम्
- yoga-sutras_3_31 | source: kūrmanāḍyāṃ sthairyam | gold: कूर्माड्यां स्थैर्यम्
- yoga-sutras_3_35 | source: sattvapuruṣayor atyantāsaṃkīrṇayoḥ pratyayāviśeṣo bhogaḥ parārthāt svārthasaṃyamāt puruṣajñānam | gold: सत्त्वपुरुषयोरत्यन्तासंकीर्णयोः प्रत्ययाविशेषो भोगः परार्थत्वात्स्वार्थसंयमात्पुरुषज्ञानम्
- yoga-sutras_3_39 | source: udānajayāj jalapaṅkakaṇṭakādiṣv asaṅga utkrāntiś ca | gold: उदानजयाज्जलपङ्ककण्टकादिष्वसङ्ग उत्क्रान्तिश्च
- yoga-sutras_3_41 | source: śrotrākāśayoḥ saṃbandhasaṃyamād divyaṃ śrotram | gold: श्रोत्राकाशयोः संबंधसंयमाद्दिव्यं श्रोत्रम्
- yoga-sutras_3_42 | source: kāyākāśayoḥ saṃbandhasaṃyamāl laghutūlasamāpatteś cākāśagamanam | gold: कायाकाशयोः संबंधसंयमाल्लघुतूलसमापत्तेश्चाकाशगमनम्
- yoga-sutras_3_49 | source: sattvapuruṣānyatākhyātimātrasya sarvabhāvādhiṣṭhātṛtvaṃ sarvajñātṛtvaṃ ca | gold: सत्त्वपुरुषSynchronicityख्यातिमात्रस्य सर्वभावाधिष्ठातृत्वं सर्वज्ञातृत्वं च
- yoga-sutras_3_51 | source: sthānyupanimantraṇe saṅgasmayākaraṇaṃ punar aniṣṭaprasaṅgāt | gold: स्थान्युपनिमन्त्रणे संगस्मयाकरणं पुनरनिष्टप्रसङ्गात्
- yoga-sutras_4_25 | source: viśeṣadarśina ātmabhāvabhāvanānivṛttiḥ | gold: विशेषदर्शिन आत्मभावभावनाविनिवृत्तिः

## 10 random records (verse_id | first 200 chars | source_ref)
- yoga-sutras_3_10 | tasya praśāntavāhitā saṃskārāt | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.10
- yoga-sutras_3_38 | bandhakāraṇaśaithilyāt pracārasaṃvedanāc ca cittasya paraśarīrāveśaḥ | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.38
- yoga-sutras_3_14 | śāntoditāvyapadeśyadharmānupātī dharmī | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.14
- yoga-sutras_3_25 | pravṛttyālokanyāsāt sūkṣmavyavahitaviprakṛṣṭajñānam | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.25
- yoga-sutras_3_45 | tato 'ṇimādiprādurbhāvaḥ kāyasaṃpat taddharmānabhighātaś ca | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.45
- yoga-sutras_1_49 | śrutānumānaprajñābhyām anyaviṣayā viśeṣārthatvāt | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_1.49
- yoga-sutras_1_48 | ṛtaṃbharā tatra prajñā | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_1.48
- yoga-sutras_3_26 | bhuvanajñānaṃ sūrye saṃyamāt | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.26
- yoga-sutras_3_16 | pariṇāmatrayasaṃyamād atītānāgatajñānam | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_3.16
- yoga-sutras_4_1 | janmauṣadhimantratapaḥsamādhijāḥ siddhayaḥ | GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_4.1
