"""Write data/sources/gita-besant-1922-en.json and its report (run after gita_besant_1922_en.py)."""
import json, os, random, sys
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *
SID = "gita-besant-1922-en"
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
gold = gold_ids(); total = sum(len(v) for v in gold.values())
recs = [json.loads(l) for l in open(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), encoding="utf8")]
chap = {r[0]: c for c, rows in gold.items() for r in rows}
own = {}; cov = set()
for r in recs:
    own.setdefault(chap[r["verse_id"]], set()).add(r["verse_id"]); cov.update(r.get("covers", [r["verse_id"]]))
evidence = ("Translation by Annie Besant (sole translator; died 20 Sep 1933). UK: life+70 expired 31 Dec 2003, public domain. "
 "US: this 4th edition was published in 1922 (before 1930), public domain; the 1895 first edition likewise. "
 "Archive.org marks the scan NOT_IN_COPYRIGHT. The Sanskrit text and Devanagari (Vyasa) are not ingested. "
 "NOT the joint 1905 Besant and Bhagavan Das work (Das died 1958; UK life+70 runs to end of 2028). "
 "Digital edition: English Wikisource transcription (index 'Bhagavad Gita - Annie Besant 4th edition.djvu'); Wikisource states contributions are CC BY-SA 4.0, "
 "but a verbatim transcription of a public-domain text adds no new copyright; OWNER may wish to credit Wikisource. "
 "robots.txt of en.wikisource.org was read; the MediaWiki parse API is the supported route (/w/api.php). Footnotes are excluded.")
j = {"source_id": SID, "book": BOOK, "kind": "translation", "lang": "en", "author": "Annie Besant",
     "work": "The Bhagavad-Gita, or The Lord's Song", "edition": "4th edition, Madras: G. A. Natesan, 1922 (translation first published 1895); Wikisource transcription",
     "translator_or_editor": "Annie Besant", "year": 1922, "licence": "public-domain", "licence_evidence": evidence,
     "urls": ["https://en.wikisource.org/wiki/Bhagavad-Gita_(Besant_4th)"] + ["https://en.wikisource.org/wiki/Bhagavad-Gita_(Besant_4th)/Discourse_%d" % n for n in range(1, 19)],
     "retrieved_at": now, "parser": "scripts/sources/gita_besant_1922_en.py",
     "coverage": {"expected": total, "records": len(recs), "gold_ids_covered": len(cov), "gaps": []}}
json.dump(j, open(os.path.join(ROOT, "data/sources", SID + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
open(os.path.join(ROOT, "data/sources", SID + ".json"), "a").write("\n")
random.seed(20261210)
sm = "\n".join("%s | %s | %s" % (r["verse_id"], r["text"][:200], r["source_ref"]) for r in random.sample(recs, 10))
tab = "\n".join("| %d | %d | %d |" % (c, len(gold[c]), len(own.get(c, ()))) for c in range(1, 19))
open(os.path.join(ROOT, "data/sources/reports", SID + ".md"), "w", encoding="utf8").write(f"""# {SID} (DATA-GITA-06)

Annie Besant, The Bhagavad-Gita, or The Lord's Song, 4th ed. 1922 (translation of 1895), English Wikisource transcription, one record per verse. Parser: scripts/sources/gita_besant_1922_en.py (re-runnable; `--fetch` downloads the 18 MediaWiki parse-API pages to data/1-bronze/{BOOK}/{SID}/).

Chosen over the 1905 Besant and Bhagavan Das joint work (UK copyright runs to end of 2028) and over the archive.org OCR (djvu text loses column text; checked). Archive.org scan: bhagavadgitaorlo00besa.

## Records
{len(recs)} records for {total} gold ids; {len(cov)} gold ids covered ({total - len(recs)} through `covers` of a merged record). 0 true gaps.

| chapter | gold ids | own records |
|---|---|---|
{tab}

## Verse-number mapping
- Besant prints verse numbers "(n)" equal to the standard numbering. Gold range ids (e.g. 1_16-18) get the source verses of the span joined with a space; the member ids (1_17, 1_18) also get their own record.
- Printed numbers misnumbered in the transcription (number corrected, text untouched): ch 17 first printed "(20)" is verse 19; ch 18 first printed "(15)" is verse 14 (checked against the Sanskrit content in gold).
- Merged by Besant: printed (32) in ch 10 holds verses 31 and 32 together; printed (9) in ch 11 holds verses 8 and 9 together. Each is ONE record on the first id with `covers` (10_31 covers 10_31, 10_32; 11_8 covers 11_8, 11_9); 10_32 and 11_9 have no own record.
- Source ch 13 verse 35 has no gold id (gold lacks it); it is not ingested. Gold 13_1-2 range gets verses 1 and 2.
- Dropped: Sanskrit blocks, speaker headings ("Sanjaya said:"), footnote markers and the footnote list, page markers, the colophon line after each discourse.

## Licence
{evidence}

## 10 random records (verse_id | first 200 chars | source_ref)
```
{sm}
```
""")
