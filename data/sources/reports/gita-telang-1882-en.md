# gita-telang-1882-en (DATA-GITA-01)

Source: K. T. Telang, The Bhagavadgita, Sacred Books of the East vol. 8 (1882), https://archive.sacred-texts.com/hin/sbe08/ (sbe0803.htm..sbe0820.htm = chapters I-XVIII; the www/bare sacred-texts.com host now serves a redesigned site, the legacy pages live on archive.sacred-texts.com). Parser: scripts/sources/gita_telang_1882_en.py

## KEY FINDING: Telang prints no verse numbers
The pages are continuous prose with page markers (`p. 37`) and centred speaker headings only ("Sanjaya said:", "The Deity said:", "Arguna said:"). No verse numbers, no verse breaks. Splitting into verses would be guessing, so the only boundaries used are the printed speaker headings. Each speaker section is ONE record on the first gold id of the section, with `covers` = all gold ids of the section. The verse range of a section comes from the speaker lines of the Sanskrit e-text (gita-verse-text-sa); a chapter is split only when the speaker sequence in Telang equals the Sanskrit one.
- Fallback (whole chapter = one record, `covers` = all ids): ch 1 (Telang headings Dh,Sa,Sa,Ar,Sa vs Sanskrit Dh,Sa,Ar,Sa,Ar,Sa) and ch 3 (Telang Ar,Deity,Ar vs Sanskrit Ar,Deity,Deity; the Sanskrit e-text lacks the speaker line before 3.36).
- Chapters IX, X(first section), XII/XVI print no heading for the first speaker; the Sanskrit speaker is used when the rest matches.
- Footnotes (after each page's `Footnotes` heading) and footnote markers are excluded. Page markers excluded.

## Chapter 13
Telang has 34 verses and omits Arjuna's question (source 13.1). His first section ("The Deity said") starts at source 13.2 -> gold `13_2`. Gold id `13_1-2` therefore has no Telang record (gap). Telang's last verse is source 13.35, which has no gold id; its text is inside the final 13_2 record (covers `13_2`..`13_34`).

## Counts
Records: 51. Gold ids with a record of their own (single-verse section, no `covers`): 12. Gold ids inside a `covers` group: 687 (in 39 groups). Gold ids with no Telang text: 1 (`bhagavad-gita_13_1-2`). Total gold ids 700.

| ch | gold ids | gold ids covered by records |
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

Records per chapter: 1:1, 2:7, 3:1, 4:3, 5:2, 6:5, 7:1, 8:2, 9:1, 10:3, 11:11, 12:2, 13:1, 14:3, 15:1, 16:1, 17:2, 18:4

## Licence
Published 1882; author died 1893; public domain worldwide. Transcription hosted at sacred-texts.com (archive.sacred-texts.com), robots.txt allows crawling (Disallow only /cgi-bin/ etc.).

## 10 random records
```
bhagavad-gita_11_51 | O Ganardana! seeing this mild, human form of yours, I am new in my right mind, and have come to my normal state. | https://archive.sacred-texts.com/hin/sbe08/sbe0813.htm pp. 99 / ch. 11, section "Arguna said" (source verses 51-51, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_7_1 | O son of Prithâ! now hear how you can without doubt know me fully, fixing your mind on me, and resting in me, and practising devotion. I will now tell you exhaustively about knowledge together with ex | https://archive.sacred-texts.com/hin/sbe08/sbe0809.htm pp. 73-77 / ch. 7, section "Deity said" (source verses 1-30, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_11_32 | I am death, the destroyer of the worlds, fully developed, and I am now active about the overthrow of the worlds. Even without you, the warriors standing in the adverse hosts, shall all cease to be. Th | https://archive.sacred-texts.com/hin/sbe08/sbe0813.htm pp. 95-96 / ch. 11, section "Deity said" (source verses 32-34, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_18_2 | By renunciation the sages understand the rejection of actions done with desires. The wise call the abandonment of the fruit of all actions (by the name) abandonment. Some wise men say, that action sho | https://archive.sacred-texts.com/hin/sbe08/sbe0820.htm pp. 121-130 / ch. 18, section "Deity said" (source verses 2-72, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_6_33 | I cannot see, O destroyer of Madhu! (how) the sustained existence (is to be secured) of this devotion by means of equanimity which you have declared-in consequence of fickleness. For, O Krishna! the m | https://archive.sacred-texts.com/hin/sbe08/sbe0808.htm pp. 71 / ch. 6, section "Arguna said" (source verses 33-34, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_15_1 | They say the inexhaustible Asvattha has (its) roots above, (its) branches below; the Khandas are its leaves. He who knows it knows the Vedas. Upwards and downwards extend its branches, which are enlar | https://archive.sacred-texts.com/hin/sbe08/sbe0817.htm pp. 111-114 / ch. 15, section "Deity said" (source verses 1-20, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_4_1 | This everlasting (system of) devotion I declared to the sun, the sun declared it to Manu, and Manu communicated it to Ikshvâku. Coming thus by steps, it became known to royal sages. But, O terror of ( | https://archive.sacred-texts.com/hin/sbe08/sbe0806.htm pp. 58 / ch. 4, section "Deity said" (source verses 1-3, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_11_1 | In consequence of the excellent and mysterious words concerning the relation of the supreme and individual soul,, which you have spoken for my welfare, this delusion of mine is gone away. O you whose  | https://archive.sacred-texts.com/hin/sbe08/sbe0813.htm pp. 92 / ch. 11, section "Arguna said" (source verses 1-4, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_18_73 | Destroyed is my delusion; by your favour, O undegraded one! I (now) recollect myself. I stand freed from doubts. I will do your bidding. | https://archive.sacred-texts.com/hin/sbe08/sbe0820.htm pp. 130 / ch. 18, section "Arguna said" (source verses 73-73, bounded by speaker headings; Telang prints no verse numbers)
bhagavad-gita_6_40 | O son of Prithâ! neither in this world nor the next, is ruin for him; for, O dear friend! none who performs good (deeds) comes to an evil end. He who is fallen from devotion attains the worlds of thos | https://archive.sacred-texts.com/hin/sbe08/sbe0808.htm pp. 72-73 / ch. 6, section "Deity said" (source verses 40-47, bounded by speaker headings; Telang prints no verse numbers)
```
