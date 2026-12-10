#!/usr/bin/env python3 -I
"""Write data/sources/<id>.json, reports and run self-checks for the three yoga-sutras sources. Run after the three parsers."""
import json, os, random, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ys_common as C

ROOT = C.ROOT
GOLD = C.gold_ids()
SRC = {
 "ys-sutra-text-sa": dict(kind="verse_text", lang="sa", author="Patañjali", work="Yogasūtra (sūtra text, IAST) from GRETIL's Yogasūtra with Bhāṣya e-text",
   edition="Kāśinātha Śāstrī Āgāśe, Ānandāśrama Sanskrit Series 47, Pune 1904; GRETIL e-text input by Philipp A. Maas, 2020-07-31", ed="Philipp A. Maas (e-text); K. S. Agashe (edition)", year=1904,
   licence="public-domain-work-digital-edition-terms-checked", ev=C.GRETIL_LICENCE, urls=[C.GRETIL_URL_BHASYA, C.GRETIL_URL_SUTRA],
   parser="scripts/sources/ys_sutra_text_sa.py", bronze=["sa_pataJjali-yogasUtra-with-bhASya.txt", "sa_pataJjali-yogasUtra.txt"]),
 "ys-vyasa-bhashya-sa": dict(kind="commentary", lang="sa", author="Vyāsa", work="Yogabhāṣya (Pātañjalayogaśāstra), IAST, from GRETIL",
   edition="Kāśinātha Śāstrī Āgāśe, Ānandāśrama Sanskrit Series 47, Pune 1904; GRETIL e-text input by Philipp A. Maas, 2020-07-31", ed="Philipp A. Maas (e-text); K. S. Agashe (edition)", year=1904,
   licence="public-domain-work-digital-edition-terms-checked", ev=C.GRETIL_LICENCE, urls=[C.GRETIL_URL_BHASYA],
   parser="scripts/sources/ys_vyasa_bhashya_sa.py", bronze=["sa_pataJjali-yogasUtra-with-bhASya.txt"]),
 "ys-woods-1914-sutra-en": dict(kind="translation", lang="en", author="James Haughton Woods", work="The Yoga-System of Patanjali (Harvard Oriental Series 17), sutra translation",
   edition="Harvard University Press, Cambridge, Mass., 1914; OCR text from archive.org item yogasystemofpata00wooduoft", ed="J. H. Woods", year=1914, licence="public-domain",
   ev="Published 1914 in the USA (pre-1929, public domain in the US); Woods died 1935 (public domain in life+70 countries since 2006). archive.org item yogasystemofpata00wooduoft is the 1914 edition.",
   urls=[C.WOODS_DJVU], parser="scripts/sources/ys_woods_1914_sutra_en.py", bronze=["yogasystemofpata00wooduoft_djvu.txt"]),
}

def load(sid):
    return [json.loads(l) for l in open(os.path.join(ROOT, "data/2-silver", C.BOOK, "sourced", sid + ".jsonl"), encoding="utf-8")]

def norm(s):
    return re.sub(r"\s+", "", s)

def main():
    orig = C.gold_originals()
    cmp_ = json.load(open("/tmp/ys_sutra_cmp.json"))
    for sid, m in SRC.items():
        recs = load(sid)
        per = collections.Counter(int(r["verse_id"].split("_")[1]) for r in recs)
        gaps = [v.split("_", 1)[1].replace("_", ".") for v in GOLD if v not in {r["verse_id"] for r in recs}]
        keys = [(r["verse_id"], r["source_id"]) for r in recs]
        chk = []
        chk.append(f"every verse_id in gold: {all(r['verse_id'] in set(GOLD) for r in recs)}")
        chk.append(f"duplicate (verse_id, source_id) pairs: {len(keys) - len(set(keys))}")
        chk.append("records per pada (expected 51/55/55/34): " + ", ".join(f"{p}: {per[p]}/{C.PADA_SIZES[p]}" for p in range(1, 5)))
        dup = [t for t, c in collections.Counter(r["text"] for r in recs).items() if c > 1]
        if m["kind"] != "verse_text":
            chk.append(f"identical text on different verses: {len(dup)}")
        if m["kind"] == "verse_text":
            chk.append(f"gold 'original' vs source (IAST converted to Devanagari for comparison only; spaces/punctuation/danda/digits removed): exact {cmp_['gold_exact']}/{len(recs)}; mismatches {len(cmp_['gold_mismatch'])}")
        # spot check: 5 random records located in the bronze file
        rnd = random.Random(7)
        raw = open(os.path.join(ROOT, "data/1-bronze", C.BOOK, sid, m["bronze"][0]), encoding="utf-8").read()
        rawn = norm(raw).replace("-", "")
        samp = rnd.sample(recs, 5); res = []
        for r in samp:
            t = norm(r["text"].split("\n")[0]).replace("-", "")
            probe = t[:40]
            res.append(f"{r['verse_id']}: first 40 chars of the first line found in bronze file = {probe in rawn}")
        chk.append("spot-check (5 random records, programmatic substring search in the saved source file, whitespace/hyphen-insensitive): " + "; ".join(res))
        cov = {"expected": 195, "records": len(recs), "gaps": gaps}
        meta = {"source_id": sid, "book": C.BOOK, "kind": m["kind"], "lang": m["lang"], "author": m["author"], "work": m["work"], "edition": m["edition"],
                "translator_or_editor": m["ed"], "year": m["year"], "licence": m["licence"], "licence_evidence": m["ev"], "urls": m["urls"],
                "retrieved_at": "2026-12-10T00:00:00Z", "parser": m["parser"], "coverage": cov}
        ts = open(os.path.join(ROOT, "data/1-bronze", C.BOOK, sid, "SOURCE_FILES.txt")).read().split("retrieved_at=")[1].split("\t")[0]
        meta["retrieved_at"] = ts if ts[:2] == "20" else meta["retrieved_at"]
        json.dump(meta, open(os.path.join(ROOT, "data/sources", sid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        rr = random.Random(11).sample(recs, 10)
        md = [f"# {sid}", "", f"Book: {C.BOOK}. Kind: {m['kind']}. Lang: {m['lang']}. Parser: `{m['parser']}`.", "",
              "## Counts per pada (expected vs records)"] + [f"- Pada {p}: {per[p]} / {C.PADA_SIZES[p]}" for p in range(1, 5)] + [f"- Total: {len(recs)} / 195", "",
              "## Gaps", (", ".join(gaps) if gaps else "none")]
        if sid == "ys-vyasa-bhashya-sa":
            md.append("\n1.6: the GRETIL e-text prints the sutra with no bhashya text (Vyasa has no comment on this sutra in this edition), so no record is written. The invocatory verse (mangala, 'yas tyaktva rupam adyam...') before 1.1 and the pada-end colophons ('iti sripatanjale ...') are not attached to any sutra and are omitted.")
        md += ["", "## Verse-number mapping", "Gold has 195 sutras (51/55/55/34). The GRETIL and Woods numbering has the same 195 sutras (51/55/55/34), so the mapping is identity (pada.sutra -> yoga-sutras_<pada>_<sutra>). No edition with 196 sutras was used; in 195-sutra editions the questionable sutra is 3.22 (kept as one sutra here, as in gold)." if sid != "ys-woods-1914-sutra-en" else "\n## Verse-number mapping\nIdentity: Woods numbers the sutras 51/55/55/34 = 195, same as gold.",
              "", "## Licence", m["ev"], "", "## Self-checks"] + [f"- {c}" for c in chk]
        if m["kind"] == "verse_text":
            md += ["", "## Mismatches against gold (report only; gold not edited)", "Some are real wording variants between editions (for example 1.10 gold adds 'tamo-'; 1.20 / 2.54 / 3.12 / 3.17 wording), some are converter limits (anusvara versus nasal, avagraha at word start); gold 3.49 contains a corrupted token ('Synchronicity') in the Devanagari.", ""]
            md += [f"- {a} | source: {b} | gold: {c}" for a, b, c in cmp_["gold_mismatch"]]
        if sid == "ys-woods-1914-sutra-en":
            md += ["", "## Notes", "Source: the translation of the sutras 'in groups' (archive.org OCR djvu.txt). Group headings, group summaries and running heads are excluded; the comma that separates sutras inside the printed run is dropped from the end of each record; OCR spellings (for example 'Qruti', stray brackets, 'supernalJ') are kept unchanged. End-of-line hyphens are removed only when the unhyphenated word occurs elsewhere in the book.",
                   "Not ingested: Woods' translation of Vyasa's comment and of Vacaspati's gloss (see the task report: the OCR text does not separate comment, gloss and footnotes reliably)."]
        md += ["", "## 10 random records (verse_id | first 200 chars | source_ref)"]
        md += [f"- {r['verse_id']} | {r['text'][:200].replace(chr(10), ' ')} | {r['source_ref']}" for r in rr]
        open(os.path.join(ROOT, "data/sources/reports", sid + ".md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
        print(sid, *chk, sep="\n  ")

main()
