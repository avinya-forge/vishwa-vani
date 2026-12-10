> Superseded (10 Dec 2026, DATA-KENA-02): the Wikisource text is now ingested as `kena-verse-text-sa-wikisource` under an accepted CC BY-SA 4.0 policy. The mapping below describes the OLD gold (34 entries) and is kept as history.

# kena-verse-text-sa (verse_text, sa) - NOT INGESTED
Verdict: no source with an acceptable licence was found, so no records were written.

## Candidates and licence findings
- sanskritdocuments.org/doc_upanishhat/kena.html / kena.itx (Devanagari/ITRANS, 35 verses in 4 khandas, 9+5+12+9). Header: "This text is prepared by volunteers and is to be used for personal study and research. The file is not to be copied or reposted for promotion of any website or individuals or for commercial purpose without permission." Newer files on the same site add: "Automated scraping, bulk downloading, database extraction, or ingestion of these formatted files for external websites, applications, or AI models is strictly prohibited without prior written permission." robots.txt: `Content-signal: search=yes, ai-train=no, use=reference`. Not ingested. (Two files were fetched once during discovery to read the terms; the copies were deleted and nothing from them is in this branch.)
- sa.wikisource.org/wiki/केनोपनिषत् : Devanagari, 35 verses, 4 khandas; text under CC BY-SA 4.0 (share-alike; not one of the allowed licence values). Not ingested; owner decision: accept CC BY-SA attribution for this layer, or ask Wikisource editors / use a PD scan.
- GRETIL: no Kena file under the usual sa_*.htm names (checked 9 names, all 404); GRETIL terms are CC BY-NC-SA 4.0 anyway.
- archive.org DLI Sanskrit scans (e.g. dli.ernet.383397 Dashopanishat Bhashya vol.1, 1913): public domain but Devanagari OCR is unusable (no 'केनेषित' match).

## Comparison with gold (report only; Wikisource text read for comparison only, not stored)
Gold kena-upanishad_1_1..1_9 vs Wikisource Kh1.1-9 after removing spaces, punctuation, danda and digits: 7 of 9 exact (1,3,4,5,6,8,9). Mismatches: Kh1.2 (gold 'चक्षुरतिमुच्य' vs 'चक्षुः अतिमुच्य', sandhi); Kh1.7 (चक्षूंषि vs चक्षूँषि). Gold kena_1_24..1_33 pairs vs Kh2.2-5: exact; Kh2.1 differs by variant (दभ्र- vs दहर-). Gold kena_1_34 = Kh3.1 exact. Gold has no Kh3.2-12, Kh4.1-9.

## Verse-number mapping (explicit khanda.verse -> gold id)
Traditional Kena = 4 khandas of 9+5+12+9 = 35 verses (verified against the Sanskrit and Muller: 9/5/12/9). Gold has 34 entries but they are NOT khanda.verse 1..34:
- gold kena-upanishad_1_1..1_9 = Kh1.1-9 (whole verses, correct id format). Matches Wikisource text exactly for Kh1.1,3,4,5,6,8,9; Kh1.2 differs only by sandhi (gold 'चक्षुरतिमुच्य' vs 'चक्षुः अतिमुच्य'), Kh1.7 only by anusvara/candrabindu (चक्षूंषि vs चक्षूँषि).
- gold ids kena_1_10..kena_1_23 (note prefix 'kena_', not 'kena-upanishad_') = half-lines duplicating Kh1.3-9 again.
- gold kena_1_24..1_33 = Kh2.1-5 as half-line pairs (concatenated pairs equal Kh2.2-5 exactly; Kh2.1 differs by variant reading दभ्र- vs दहर-).
- gold kena_1_34 = Kh3.1 (whole verse).
- NOT in gold at all: Kh3.2-12 (11 verses) and Kh4.1-9 (9 verses) = 20 verses.
Verdict: the backlog's "34 of 35" is a coincidence of counting. Only 9 gold ids are whole, correctly-formed verses (Kh1.1-9); 1 more (Kh3.1) exists under a malformed id; 14 are duplicate half-lines; 20 verses (Kh3.2-12, Kh4) are missing. No shanti path is missing (a separate invocation, not a verse; Isha-style 'verse 0' not used by gold). Recommended gold repair: 35 sequential ids kena-upanishad_1_1..1_35 in khanda order (1-9 Kh1, 10-14 Kh2, 15-26 Kh3, 27-35 Kh4); then extend MAP in the parsers and re-run (no other change needed).

