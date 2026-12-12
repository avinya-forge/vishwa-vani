"""Write data/sources/<id>.json and data/sources/reports/<id>.md for the two Gita sources (run after the parsers)."""
import json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *
from datetime import datetime, timezone
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
gold = gold_ids(); total = sum(len(v) for v in gold.values())
def load(sid): return [json.loads(l) for l in open(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", sid + ".jsonl"), encoding="utf8")]
chap = {r[0]: c for c, rows in gold.items() for r in rows}
def per_chapter(recs, covers=False):
    out = {}
    for r in recs:
        ids = r.get("covers", [r["verse_id"]]) if covers else [r["verse_id"]]
        for i in ids: out.setdefault(chap[i], set()).add(i)
    return out
def sample(recs):
    random.seed(20261210)
    return "\n".join("%s | %s | %s" % (r["verse_id"], r["text"][:200].replace("\n", " / "), r["source_ref"]) for r in random.sample(recs, 10))
def table(pc):
    return "\n".join("| %d | %d | %d |" % (c, len(gold[c]), len(pc.get(c, ()))) for c in range(1, 19))

sa = load("gita-verse-text-sa"); te = load("gita-telang-1882-en")
cmp_out = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(__file__), "gita_verse_text_sa_check.py")], capture_output=True, text=True).stdout
own = sum(1 for r in te if "covers" not in r); grp = sum(len(r["covers"]) for r in te if "covers" in r)
meta = {
 "gita-verse-text-sa": dict(kind="verse_text", lang="sa", author="Vyasa (e-text by volunteers)", work="Shrimad Bhagavadgita (Devanagari e-text, bhagvadnew)", edition="sanskritdocuments.org doc_giitaa/bhagvadnew, latest update 15 May 2021", translator_or_editor="Sanskrit Documents volunteers (proofread: NA, SH, Suryansu Ray, Sowmya Krishnapur)", year=None,
   licence="public-domain-work-digital-edition-terms-checked",
   licence_evidence="Ancient text (public domain). Site header of bhagvadnew.itx: 'This text is prepared by volunteers and is to be used for personal study and research. The file is not to be copied or reposted for promotion of any website or individuals or for commercial purpose without permission.' robots.txt for '*': Allow /, 'Content-signal: search=yes, ai-train=no, use=reference'. OWNER DECISION NEEDED: the digital edition forbids commercial use without permission.",
   urls=["https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html"], parser="scripts/sources/gita_verse_text_sa.py", recs=sa, gaps=[]),
 "gita-telang-1882-en": dict(kind="translation", lang="en", author="Kashinath Trimbak Telang", work="The Bhagavadgita (translation)", edition="Sacred Books of the East vol. 8, Oxford 1882", translator_or_editor="K. T. Telang", year=1882, licence="public-domain",
   licence_evidence="Published 1882; author died 1893; public domain worldwide. Transcription hosted at sacred-texts.com (archive.sacred-texts.com), robots.txt allows crawling (Disallow only /cgi-bin/ etc.).",
   urls=["https://archive.sacred-texts.com/hin/sbe08/index.htm"] + ["https://archive.sacred-texts.com/hin/sbe08/sbe08%02d.htm" % n for n in range(3, 21)], parser="scripts/sources/gita_telang_1882_en.py", recs=te,
   gaps=["bhagavad-gita_13_1-2 (Telang omits Arjuna's opening question, source 13.1)"]),
}
ev = {k: v["licence_evidence"] for k, v in meta.items()}
for sid, m in meta.items():
    recs = m.pop("recs"); cov = len(set(i for r in recs for i in r.get("covers", [r["verse_id"]])))
    j = {"source_id": sid, "book": BOOK, **{k: v for k, v in m.items() if k != "gaps"}, "retrieved_at": now,
         "coverage": {"expected": total, "records": len(recs), "gold_ids_covered": cov, "gaps": m["gaps"]}}
    json.dump(j, open(os.path.join(ROOT, "data/sources", sid + ".json"), "w", encoding="utf8"), ensure_ascii=False, indent=2); open(os.path.join(ROOT, "data/sources", sid + ".json"), "a").write("\n")

R = os.path.join(ROOT, "data/sources/reports")
open(os.path.join(R, "gita-verse-text-sa.md"), "w", encoding="utf8").write(f"""# gita-verse-text-sa (DATA-GITA-01)

Source: https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html (Devanagari e-text, verse marks like `१-१`). GRETIL was checked first: its Bhagavadgita files are IAST with four commentaries and CC BY-NC-SA 4.0, so a Devanagari conversion would not be source text. Parser: scripts/sources/gita_verse_text_sa.py

Source has 701 verses; gold has {total} ids. One record per gold id.

## Mapping
- Gold has range ids (e.g. `1_16-18`) AND single ids for later members (`1_17`, `1_18`); each gold id gets the source verses of its span (range id = verses joined by newline).
- Chapter 13: source has 35 verses (13.1 = Arjuna's question). Gold ch13 ids are `13_1-2`, `13_2` ... `13_34`, numbers equal to source numbers. Source 13.35 (last verse of the chapter) has NO gold id: listed as gap (not written).
- Speaker line (`... उवाच`) is kept at the start of the verse it precedes (same convention as gold `original`). Editorial variant remarks after the verse mark (e.g. `(सौमदत्तिर्जयद्रथः)`) are dropped.

## Counts per chapter (expected gold ids vs records)
| ch | expected | records |
|---|---|---|
{table(per_chapter(sa))}

Gaps: source verse 13.35 (no gold id). No gold id lacks a record.

## Compare with gold `original` (spaces, punctuation, danda, digits removed; gold ASCII ':' read as visarga)
```
{cmp_out.strip()}
```
Mismatch causes seen: (a) gold shifts / loses lines in ch 1.20-1.46, 2.26, 2.33, 3.36, 4.29-4.31 (gold text belongs to another verse or lacks speaker line); (b) orthographic variants (anusvara vs ङ्/ञ्/न्/म् before consonants, ू/ु, etc.). Gold was not edited.

## Licence
{ev['gita-verse-text-sa']}

## 10 random records
```
{sample(sa)}
```
""")

open(os.path.join(R, "gita-telang-1882-en.md"), "w", encoding="utf8").write(f"""# gita-telang-1882-en (DATA-GITA-01)

Source: K. T. Telang, The Bhagavadgita, Sacred Books of the East vol. 8 (1882), https://archive.sacred-texts.com/hin/sbe08/ (sbe0803.htm..sbe0820.htm = chapters I-XVIII; the www/bare sacred-texts.com host now serves a redesigned site, the legacy pages live on archive.sacred-texts.com). Parser: scripts/sources/gita_telang_1882_en.py

## KEY FINDING: Telang prints no verse numbers
The pages are continuous prose with page markers (`p. 37`) and centred speaker headings only ("Sanjaya said:", "The Deity said:", "Arguna said:"). No verse numbers, no verse breaks. Splitting into verses would be guessing, so the only boundaries used are the printed speaker headings. Each speaker section is ONE record on the first gold id of the section, with `covers` = all gold ids of the section. The verse range of a section comes from the speaker lines of the Sanskrit e-text (gita-verse-text-sa); a chapter is split only when the speaker sequence in Telang equals the Sanskrit one.
- Fallback (whole chapter = one record, `covers` = all ids): ch 1 (Telang headings Dh,Sa,Sa,Ar,Sa vs Sanskrit Dh,Sa,Ar,Sa,Ar,Sa) and ch 3 (Telang Ar,Deity,Ar vs Sanskrit Ar,Deity,Deity; the Sanskrit e-text lacks the speaker line before 3.36).
- Chapters IX, X(first section), XII/XVI print no heading for the first speaker; the Sanskrit speaker is used when the rest matches.
- Footnotes (after each page's `Footnotes` heading) and footnote markers are excluded. Page markers excluded.

## Chapter 13
Telang has 34 verses and omits Arjuna's question (source 13.1). His first section ("The Deity said") starts at source 13.2 -> gold `13_2`. Gold id `13_1-2` therefore has no Telang record (gap). Telang's last verse is source 13.35, which has no gold id; its text is inside the final 13_2 record (covers `13_2`..`13_34`).

## Counts
Records: {len(te)}. Gold ids with a record of their own (single-verse section, no `covers`): {own}. Gold ids inside a `covers` group: {grp} (in {len(te) - own} groups). Gold ids with no Telang text: 1 (`bhagavad-gita_13_1-2`). Total gold ids {total}.

| ch | gold ids | gold ids covered by records |
|---|---|---|
{"".join("| %d | %d | %d |\n" % (c, len(gold[c]), len(per_chapter(te, True).get(c, ()))) for c in range(1, 19))}
Records per chapter: {", ".join("%d:%d" % (c, sum(1 for r in te if chap[r["verse_id"]] == c)) for c in range(1, 19))}

## Licence
{ev['gita-telang-1882-en']}

## 10 random records
```
{sample(te)}
```
""")
