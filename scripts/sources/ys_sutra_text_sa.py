#!/usr/bin/env python3 -I
"""ys-sutra-text-sa: Patanjali Yogasutra, Sanskrit (GRETIL, IAST). Run: python3 -I scripts/sources/ys_sutra_text_sa.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ys_common as C

SID = "ys-sutra-text-sa"
BR = os.path.join(C.ROOT, "data/1-bronze", C.BOOK, SID)


def main():
    ts = []
    d1, t1 = C.fetch(C.GRETIL_URL_BHASYA, os.path.join(BR, "sa_pataJjali-yogasUtra-with-bhASya.txt"))
    d2, t2 = C.fetch(C.GRETIL_URL_SUTRA, os.path.join(BR, "sa_pataJjali-yogasUtra.txt"))
    C.write_source_files(BR, [(C.GRETIL_URL_BHASYA, "sa_pataJjali-yogasUtra-with-bhASya.txt", t1), (C.GRETIL_URL_SUTRA, "sa_pataJjali-yogasUtra.txt", t2)])
    res, ids, _ = C.parse_gretil(d1.decode("utf-8"))
    gold = C.gold_ids(); orig = C.gold_originals()
    recs = []
    for (p, s) in ids:
        v = C.vid(p, s)
        if v not in gold:
            print("NOT IN GOLD", v); continue
        recs.append({"verse_id": v, "source_id": SID, "kind": "verse_text", "lang": "sa", "author": "patanjali", "author_name": "Patañjali",
                     "work": "Yogasūtra (Pātañjalayogaśāstra, sūtra text) - GRETIL, IAST transliteration",
                     "edition": "Kāśinātha Śāstrī Āgāśe, Ānandāśrama Sanskrit Series 47, Pune 1904; GRETIL e-text input by Philipp A. Maas (2020-07-31)",
                     "year": 1904, "licence": "public-domain-work-digital-edition-terms-checked",
                     "source_ref": f"GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt marker ys_{p}.{s}", "text": C.nfc(res[(p, s)]["sutra"]), "review": "sampled"})
    out = os.path.join(C.ROOT, "data/2-silver", C.BOOK, "sourced", SID + ".jsonl")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # cross-check against GRETIL sutra-only file
    solo = {}
    import re
    for line in d2.decode("utf-8").split("\n"):
        m = C.MARK.search(line)
        if m: solo[(int(m.group(1)), int(m.group(2)))] = line.split("||")[0].strip()
    diff = [k for k in solo if k in res and solo[k] != res[k]["sutra"]]
    # compare with gold (report only)
    match, mism = 0, []
    for r in recs:
        g = C.deva_skeleton(orig[r["verse_id"]]); m = C.deva_skeleton(C.iast_to_deva(r["text"]))
        if g == m: match += 1
        else: mism.append((r["verse_id"], r["text"], orig[r["verse_id"]]))
    json.dump({"records": len(recs), "sutra_only_file_differs": [f"{a}.{b}" for a, b in diff], "gold_exact": match,
               "gold_mismatch": mism}, open(os.path.join("/tmp", "ys_sutra_cmp.json"), "w"), ensure_ascii=False, indent=1)
    print(len(recs), "records; gold exact", match, "mismatch", len(mism), "; differs from sutra-only file:", len(diff))

main()
