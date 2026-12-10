#!/usr/bin/env python3 -I
"""ys-vyasa-bhashya-sa: Vyasa's Yogabhashya, Sanskrit (GRETIL, IAST). Run: python3 -I scripts/sources/ys_vyasa_bhashya_sa.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ys_common as C

SID = "ys-vyasa-bhashya-sa"
BR = os.path.join(C.ROOT, "data/1-bronze", C.BOOK, SID)


def main():
    d1, t1 = C.fetch(C.GRETIL_URL_BHASYA, os.path.join(BR, "sa_pataJjali-yogasUtra-with-bhASya.txt"))
    C.write_source_files(BR, [(C.GRETIL_URL_BHASYA, "sa_pataJjali-yogasUtra-with-bhASya.txt", t1)])
    res, ids, pre = C.parse_gretil(d1.decode("utf-8"))
    gold = set(C.gold_ids())
    recs, gaps = [], []
    for (p, s) in ids:
        v = C.vid(p, s)
        assert v in gold, v
        r = res[(p, s)]
        body = C.clean_body(r["body_raw"])
        text = (r["intro_inline"] + "\n" if r["intro_inline"] else "") + body
        text = C.nfc(text.strip())
        if not body:
            gaps.append(f"{p}.{s}" + (" (source has only an introductory phrase)" if r["intro_inline"] else ""))
        if not text:
            continue
        recs.append({"verse_id": v, "source_id": SID, "kind": "commentary", "lang": "sa", "author": "vyasa", "author_name": "Vyāsa",
                     "work": "Yogabhāṣya / Pātañjalayogaśāstra (Vyāsa's bhāṣya on the Yogasūtra) - GRETIL, IAST transliteration",
                     "edition": "Kāśinātha Śāstrī Āgāśe, Ānandāśrama Sanskrit Series 47, Pune 1904; GRETIL e-text input by Philipp A. Maas (2020-07-31)",
                     "year": 1904, "licence": "public-domain-work-digital-edition-terms-checked",
                     "source_ref": f"GRETIL sa_pataJjali-yogasUtra-with-bhASya.txt, text between ys_{p}.{s} and the next sutra marker (leading introductory phrase before the sutra, if any, included)",
                     "text": text, "review": "sampled"})
    out = os.path.join(C.ROOT, "data/2-silver", C.BOOK, "sourced", SID + ".jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    json.dump({"records": len(recs), "gaps": gaps, "preamble_omitted": pre.strip()}, open("/tmp/ys_vyasa_sa_info.json", "w"), ensure_ascii=False, indent=1)
    print(len(recs), "records; gaps", gaps)

main()
