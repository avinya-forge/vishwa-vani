#!/usr/bin/env python3 -I
"""ys-woods-1914-sutra-en: J. H. Woods, The Yoga-System of Patanjali (HOS 17, 1914), the section
'Translation of the Yoga-sutras without the comment' (archive.org OCR). Run: python3 -I scripts/sources/ys_woods_1914_sutra_en.py"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ys_common as C

SID = "ys-woods-1914-sutra-en"
BR = os.path.join(C.ROOT, "data/1-bronze", C.BOOK, SID)
FN = "yogasystemofpata00wooduoft_djvu.txt"


def main():
    raw, ts = C.fetch(C.WOODS_DJVU, os.path.join(BR, FN))
    C.write_source_files(BR, [(C.WOODS_DJVU, FN, ts)])
    full = raw.decode("utf-8")
    lines = full.split("\n")
    start = next(i for i, l in enumerate(lines) if re.search(r"TRANSLATION\s+OF\s+THE\s+YOGA-SUTBAS\s+WITHOUT", l))
    end = next(i for i in range(start, len(lines)) if re.match(r"^I\s+\[h\.o\.s\.\s+17\]", lines[i]))
    seg = "\n".join(lines[start:end])
    # page furniture: running heads of this section
    seg = re.sub(r"\n*[^\n]*(?:Translation[ \t]+of[ \t]+the[ \t]+Yoga-sutras[ \t]*\[?[xlvi]*|[xlvi]+\][ \t]+without[ \t]+the[ \t]+Comment[ \t]+or[ \t]+the[ \t]+Explanation|xxx[ivx]*\][ \t]+Translation)[^\n]*\n*", "\n", seg)
    seg = re.sub(r"[ \t]+", " ", seg)
    words = collections.Counter(re.findall(r"[A-Za-z]+", full.lower()))

    def dehyph(t):
        def rep(m):
            a, b = m.group(1), m.group(2)
            return a + b if words[(a + b).lower()] > 0 and words[(a + "-" + b).lower()] == 0 and words[a.lower() + "-" + b.lower()] == 0 and not re.match(r"stuff", b) else a + "-" + b
        return re.sub(r"([A-Za-z]+)-[ \t]*\n\s*([A-Za-z]+)", rep, t)

    pos, recs = 0, []
    gold = set(C.gold_ids()); gaps = []
    for b in range(1, 5):
        for n in range(1, C.PADA_SIZES[b] + 1):
            m = re.compile(r"(?<![\w\[])" + C.ROMAN[b] + r"\.\s+" + str(n) + r"(?!\d)\.?\s").search(seg, pos)
            if not m:
                gaps.append(f"{b}.{n}"); continue
            tstart = m.end()
            nxt = tstart
            # text runs to the next expected marker or the first blank line
            blank = seg.find("\n\n", tstart)
            nb, nn = (b, n + 1) if n < C.PADA_SIZES[b] else ((b + 1, 1) if b < 4 else (None, None))
            m2 = re.compile(r"(?<![\w\[])" + C.ROMAN.get(nb, "zz") + r"\.\s+" + str(nn) + r"(?!\d)\.?\s").search(seg, tstart) if nb else None
            cut = min([x for x in (blank if blank != -1 else None, m2.start() if m2 else None) if x is not None] or [len(seg)])
            txt = seg[tstart:cut]
            pos = tstart
            txt = re.sub(r"[,]\s*$", "", dehyph(txt).strip())  # trailing comma is the in-run separator
            txt = re.sub(r"\s*\n\s*", " ", txt).strip()
            v = C.vid(b, n)
            assert v in gold
            recs.append({"verse_id": v, "source_id": SID, "kind": "translation", "lang": "en", "author": "woods", "author_name": "James Haughton Woods",
                         "work": "The Yoga-System of Patanjali (Harvard Oriental Series 17), 'Translation of the Yoga-sutras without the comment' (sutra translation)",
                         "edition": "Harvard University Press, Cambridge, Mass., 1914", "year": 1914, "licence": "public-domain",
                         "source_ref": f"archive.org {C.WOODS_ID} djvu.txt, 'Translation of the Yoga-sutras', marker {C.ROMAN[b]}. {n}",
                         "text": C.nfc(txt), "review": "sampled"})
    out = os.path.join(C.ROOT, "data/2-silver", C.BOOK, "sourced", SID + ".jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    json.dump({"records": len(recs), "gaps": gaps}, open("/tmp/ys_woods_sutra_info.json", "w"))
    print(len(recs), "records; gaps", gaps)

main()
