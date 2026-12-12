"""Compare sourced Devanagari with gold original (spaces, punctuation, danda, digits removed)."""
import json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *

def norm(s):
    s = unicodedata.normalize("NFC", s).replace(":", "ः")  # gold uses ASCII colon for visarga
    out = []
    for ch in s:
        cat = unicodedata.category(ch)
        if ch in "।॥|" or ch.isspace() or ch.isdigit() or cat.startswith("P") or ch == "‍" or ch == "‌":
            continue
        if "०" <= ch <= "९": continue
        out.append(ch)
    return "".join(out)

gold = {r[0]: r[3] for rows in gold_ids().values() for r in rows}
recs = [json.loads(l) for l in open(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", "gita-verse-text-sa.jsonl"), encoding="utf8")]
def loose(s):  # anusvara vs homorganic nasal conjunct (ङ्/ञ्/ण्/न्/म् + consonant -> ं)
    return re.sub("[ङञणनम]्", "ं", norm(s))
bad = [r["verse_id"] for r in recs if norm(r["text"]) != norm(gold[r["verse_id"]])]
print("records", len(recs), "exact", len(recs) - len(bad), "mismatch", len(bad))
badl = [r["verse_id"] for r in recs if loose(r["text"]) != loose(gold[r["verse_id"]])]
print("after also folding nasal-conjunct vs anusvara: exact", len(recs) - len(badl), "mismatch", len(badl))
print(" ".join(i.replace("bhagavad-gita_", "") for i in badl))
print(" ".join(i.replace("bhagavad-gita_", "") for i in bad))
if "-v" in sys.argv:
    import difflib
    for r in recs:
        if r["verse_id"] in bad[:int(sys.argv[sys.argv.index("-v")+1])]:
            a, b = norm(r["text"]), norm(gold[r["verse_id"]])
            sm = difflib.SequenceMatcher(None, a, b)
            print(r["verse_id"], [(t, a[i1:i2], b[j1:j2]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"][:4])
