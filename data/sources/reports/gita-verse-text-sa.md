# gita-verse-text-sa (DATA-GITA-01)

Source: https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (Devanagari e-text, verse marks like `१-१`). GRETIL was checked first: its Bhagavadgita files are IAST with four commentaries and CC BY-NC-SA 4.0, so a Devanagari conversion would not be source text. Parser: scripts/sources/gita_verse_text_sa.py

Source has 701 verses; gold has 700 ids. One record per gold id.

## Mapping
- Gold has range ids (e.g. `1_16-18`) AND single ids for later members (`1_17`, `1_18`); each gold id gets the source verses of its span (range id = verses joined by newline).
- Chapter 13: source has 35 verses (13.1 = Arjuna's question). Gold ch13 ids are `13_1-2`, `13_2` ... `13_34`, numbers equal to source numbers. Source 13.35 (last verse of the chapter) has NO gold id: listed as gap (not written).
- Speaker line (`... उवाच`) is kept at the start of the verse it precedes (same convention as gold `original`). Editorial variant remarks after the verse mark (e.g. `(सौमदत्तिर्जयद्रथः)`) are dropped.

## Counts per chapter (expected gold ids vs records)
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
| 13 | 34 | 34 |
| 14 | 27 | 27 |
| 15 | 20 | 20 |
| 16 | 24 | 24 |
| 17 | 28 | 28 |
| 18 | 78 | 78 |

Gaps: source verse 13.35 (no gold id). No gold id lacks a record.

## Compare with gold `original` (spaces, punctuation, danda, digits removed; gold ASCII ':' read as visarga)
```
records 700 exact 586 mismatch 114
after also folding nasal-conjunct vs anusvara: exact 621 mismatch 79
1_7 1_11 1_20 1_25 1_26 1_27 1_28 1_29 1_30 1_31 1_32-35 1_36 1_37-38 1_39 1_40 1_41 1_42 1_43 1_44 1_45 1_46 2_2 2_5 2_8 2_9 2_10 2_11 2_26 2_33 2_36 2_37 2_41 2_56 2_64 2_71 3_4 3_11 3_13 3_19 3_36 3_38 4_2 4_8 4_12 4_29 4_30 4_31 4_35 5_26 6_8 6_11-12 6_18 6_20-23 6_24 6_26 8_9 8_10 8_12 8_13 9_17 10_7 10_41 11_30 11_46 12_2 12_9 12_20 15_3-4 15_10 17_11 17_24 18_1 18_17 18_44 18_45 18_66 18_72 18_73 18_74
1_7 1_8 1_11 1_20 1_25 1_26 1_27 1_28 1_29 1_30 1_31 1_32-35 1_36 1_37-38 1_39 1_40 1_41 1_42 1_43 1_44 1_45 1_46 2_2 2_4 2_5 2_8 2_9 2_10 2_11 2_26 2_33 2_36 2_37 2_39 2_41 2_56 2_64 2_71 3_3 3_4 3_11 3_13 3_19 3_30 3_36 3_38 4_2 4_8 4_12 4_19 4_22 4_29 4_30 4_31 4_35 4_41 5_1 5_2 5_3 5_4 5_5 5_6 5_8-9 5_13 5_26 6_1 6_2 6_4 6_8 6_11-12 6_18 6_20-23 6_24 6_26 8_9 8_10 8_12 8_13 9_17 9_28 10_7 10_41 11_30 11_33 11_46 12_2 12_3-4 12_6-7 12_9 12_20 13_7 13_9 13_25 15_3-4 15_10 15_15 17_11 17_24 18_1 18_2 18_7 18_12 18_13 18_17 18_19 18_44 18_45 18_49 18_53 18_57 18_66 18_72 18_73 18_74
```
Mismatch causes seen: (a) gold shifts / loses lines in ch 1.20-1.46, 2.26, 2.33, 3.36, 4.29-4.31 (gold text belongs to another verse or lacks speaker line); (b) orthographic variants (anusvara vs ङ्/ञ्/न्/म् before consonants, ू/ु, etc.). Gold was not edited.

## Licence
Ancient text (public domain). Site header of bhagvadnew.itx: 'This text is prepared by volunteers and is to be used for personal study and research. The file is not to be copied or reposted for promotion of any website or individuals or for commercial purpose without permission.' robots.txt for '*': Allow /, 'Content-signal: search=yes, ai-train=no, use=reference'. OWNER DECISION NEEDED: the digital edition forbids commercial use without permission.

## 10 random records
```
bhagavad-gita_15_18 | यस्मात्क्षरमतीतोऽहमक्षरादपि चोत्तमः । / अतोऽस्मि लोके वेदे च प्रथितः पुरुषोत्तमः ॥ १५-१८॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 15.18)
bhagavad-gita_7_29 | जरामरणमोक्षाय मामाश्रित्य यतन्ति ये । / ते ब्रह्म तद्विदुः कृत्स्नमध्यात्मं कर्म चाखिलम् ॥ ७-२९॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 7.29)
bhagavad-gita_13_7 | इच्छा द्वेषः सुखं दुःखं सङ्घातश्चेतना धृतिः । / एतत्क्षेत्रं समासेन सविकारमुदाहृतम् ॥ १३-७॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 13.7)
bhagavad-gita_12_13-14 | अद्वेष्टा सर्वभूतानां मैत्रः करुण एव च । / निर्ममो निरहङ्कारः समदुःखसुखः क्षमी ॥ १२-१३॥ / सन्तुष्टः सततं योगी यतात्मा दृढनिश्चयः । / मय्यर्पितमनोबुद्धिर्यो मद्भक्तः स मे प्रियः ॥ १२-१४॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 12.13, 12.14)
bhagavad-gita_6_22 | यं लब्ध्वा चापरं लाभं मन्यते नाधिकं ततः । / यस्मिन्स्थितो न दुःखेन गुरुणापि विचाल्यते ॥ ६-२२॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 6.22)
bhagavad-gita_3_32 | ये त्वेतदभ्यसूयन्तो नानुतिष्ठन्ति मे मतम् । / सर्वज्ञानविमूढांस्तान्विद्धि नष्टानचेतसः ॥ ३-३२॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 3.32)
bhagavad-gita_11_13 | तत्रैकस्थं जगत्कृत्स्नं प्रविभक्तमनेकधा । / अपश्यद्देवदेवस्य शरीरे पाण्डवस्तदा ॥ ११-१३॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 11.13)
bhagavad-gita_8_7 | तस्मात्सर्वेषु कालेषु मामनुस्मर युध्य च । / मय्यर्पितमनोबुद्धिर्मामेवैष्यस्यसंशयः ॥ ८-७॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 8.7)
bhagavad-gita_7_12 | ये चैव सात्त्विका भावा राजसास्तामसाश्च ये । / मत्त एवेति तान्विद्धि न त्वहं तेषु ते मयि ॥ ७-१२॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 7.12)
bhagavad-gita_2_65 | प्रसादे सर्वदुःखानां हानिरस्योपजायते । / प्रसन्नचेतसो ह्याशु बुद्धिः पर्यवतिष्ठते ॥ २-६५॥ | https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (source verse 2.65)
```
