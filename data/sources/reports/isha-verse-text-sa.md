# isha-verse-text-sa ingest report

Generated 2026-12-10T16:28:32Z by `scripts/sources/isha_verse_text_sa.py`.

## Counts per chapter

| chapter | expected | records |
|---|---|---|
| 1 (Isha, incl. verse 0 = shanti path) | 19 | 19 |

## Gaps

- none

## Verse-number mapping

Verse 0 = invocation 'oṃ pūrṇam adaḥ ...' + 'oṃ śāntiḥ śāntiḥ śāntiḥ' (both paragraphs from the file, joined by a blank line). Verses 1-18 = IsUp_1 .. IsUp_18 one-to-one; the reference label 'isup_N' is removed and the closing '||' kept. Text is IAST (the source is not Devanagari), stored as in the source with `script: iast`; word boundaries follow the source.

## Licence evidence

GRETIL file header (Licence): "This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License." The work (Isha Upanishad and the bhashya ascribed to Shankara) is ancient and in the public domain; the digital edition carries CC BY-NC-SA 4.0 (attribution, NON-COMMERCIAL, share-alike). OWNER DECISION NEEDED if the app is or may become commercial. Attribution: Sansknet Project data entry, GRETIL (SUB Goettingen), file version 2020-07-31.

## Self-checks

- verse_ids all in gold: True
- duplicate (verse_id, source_id): 0
- identical text shared by different verses: none
- spot-check: every record: first-50-char and mid-25-char probes found verbatim (whitespace-normalised) in the bronze GRETIL file (0 failures of 38 probes); 5 records also read against the file by eye.

## Comparison with gold `original` (report only; gold not edited)

GRETIL is IAST; it was converted to Devanagari mechanically IN THE CHECK ONLY (silver keeps the IAST exactly as in the source). Both sides: spaces, punctuation, danda, digits, avagraha removed; OM normalised; candrabindu folded to anusvara.

Exact matches: 13/19

- isha-upanishad_1_1: delete: source `ओंईशाव` (changed `ओं`) vs gold `ईशाव` (changed ``)
- isha-upanishad_1_13: replace: source `देवाहुःसंभवाद` (changed `ं`) vs gold `देवाहुःसम्भवाद` (changed `म्`); replace: source `्यदाहुरसंभवात` (changed `ं`) vs gold `्यदाहुरसम्भवात` (changed `म्`); replace: source `ुरसंभवातितिशु` (changed `ि`) vs gold `रसम्भवात्इतिशु` (changed `्इ`)
- isha-upanishad_1_14: replace: source `संभूति` (changed `ं`) vs gold `सम्भूति` (changed `म्`); replace: source `ीर्त्वासंभूत्` (changed `ं`) vs gold `ीर्त्वासम्भूत्` (changed `म्`)
- isha-upanishad_1_16: replace: source `्समूहतेजःयत्त` (changed `ः`) vs gold `्समूहतेजोयत्त` (changed `ो`)
- isha-upanishad_1_17: replace: source `्तंशरीरमोंक्र` (changed `ो`) vs gold `्तंशरीरम्ओंक्र` (changed `्ओ`)
- isha-upanishad_1_18: replace: source `्ठांतेनमउक्ति` (changed `उ`) vs gold `्ठांतेनमौक्ति` (changed `ौ`)

## 10 random records (seed 20261210)

verse_id | first 200 chars | source_ref
---|---|---
isha-upanishad_1_17 | vāyur anilam amṛtam athedaṃ bhasmāntaṃ śarīram / oṃ krato smara kṛtaṃ smara krato smara kṛtaṃ smara // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_17
isha-upanishad_1_9 | andhaṃ tamaḥ praviśanti ye 'vidyām upāsate / tato bhūya iva te tamo ya uvidyāyāṃ ratāḥ // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_9
isha-upanishad_1_15 | hiraṇmayena pātreṇa satyasyāpihitaṃ mukham / tat tvaṃ pūṣann apāvṛṇu satyadharmāya dṛṣṭaye // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_15
isha-upanishad_1_16 | pūṣann ekarṣe yama sūrya prājāpatya vyūha raśmīn samūha tejaḥ / yat te rūpaṃ kalyāṇatamaṃ tat te paśyāmi yo 'sāv asau puruṣaḥ so 'ham asmi // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_16
isha-upanishad_1_3 | asuryā nāma te lokā andhena tamasāvṛtāḥ / tāṃste pretyābhigacchanti ye ke cātmahano janāḥ // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_3
isha-upanishad_1_10 | anyad evāhur vidyayān yad āhur avidyayā / iti śuśruma dhīrāṇāṃ ye nas tad vicacakṣire // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_10
isha-upanishad_1_2 | kurvann eveha karmāṇi jijīviṣecchataṃ samāḥ / evaṃ tvayi nānyatheto 'sti na karma lipyate nare // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_2
isha-upanishad_1_6 | yas tu sarvāṇi bhūtāny ātmany evānupaśyati / sarvabhūteṣu cātmānaṃ tato na vijugupsate // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_6
isha-upanishad_1_4 | anejad ekaṃ manaso javīyo nainaddevā āpnuvanpūrvamarṣat / taddhāvato 'nyānatyeti tiṣṭhat tasminn apo mātariśvā dadhāti // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_4
isha-upanishad_1_13 | anyad evāhuḥ saṃbhavād anyad āhur asaṃbhavāt / iti śuśruma dhīrāṇāṃ ye nas tad vicacakṣire // // | GRETIL sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt, IsUp_13
