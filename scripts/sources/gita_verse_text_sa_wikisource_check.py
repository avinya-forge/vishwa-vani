"""Compare gita-verse-text-sa-wikisource with gold `original`; write report + proposed fixes (gold is NOT edited).
Usage: python3 -I scripts/sources/gita_verse_text_sa_wikisource_check.py"""
import json, os, re, sys, unicodedata, random, collections, difflib
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *
SID = "gita-verse-text-sa-wikisource"
AVAGRAHA = "ऽ'’ʼ"

def norm(s):
    s = unicodedata.normalize("NFC", s).replace(":", "ः")
    return "".join(ch for ch in s if not (ch in "।॥|" + AVAGRAHA or ch.isspace() or ch.isdigit() or
                   unicodedata.category(ch).startswith("P") or ch in "‍‌" or "०" <= ch <= "९"))
def loose(s):
    return re.sub("[ङञणनम]्", "ं", norm(s))
def sm(s):  # anusvara-fold plus drop of avagraha already in norm
    return loose(s)

gold = {r[0]: r[3] for rows in gold_ids().values() for r in rows}
order = [r[0] for rows in gold_ids().values() for r in rows]
recs = {}
for l in open(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), encoding="utf8"):
    r = json.loads(l); recs[r["verse_id"]] = r
bad = [i for i in order if i in recs and norm(recs[i]["text"]) != norm(gold[i])]
badl = [i for i in bad if loose(recs[i]["text"]) != loose(gold[i])]
def nospk(s): return "\n".join(l for l in s.split("\n") if not re.search(r"वाच\s*[|।]?\s*$", l.strip()))
def category(i):
    w, g = recs[i]["text"], gold[i]
    ch, v = re.match(r"bhagavad-gita_(\d+)_(\d+)", i).groups()
    if loose(w) == loose(g): return "nasal"
    if loose(nospk(w)) == loose(nospk(g)): return "speaker"
    if ch == "1" and int(v) >= 19: return "ch1shift"
    return "wording"
def detail(i):
    a, b = loose(nospk(recs[i]["text"])), loose(nospk(gold[i]))
    ops = [(a[i1:i2], b[j1:j2]) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != "equal"]
    return "; ".join("W '%s' vs G '%s'" % (x[:25], y[:25]) for x, y in ops[:4])
short = lambda i: i.replace("bhagavad-gita_", "")
c = lambda s: s.replace("\n", " / ")[:120]
out = ["# gita-verse-text-sa-wikisource vs gold `original`", "",
       "Records: %d of 700 gold ids. Normalisation: NFC, remove spaces, punctuation, danda, digits, avagraha (ऽ, apostrophes), ZWJ/ZWNJ; ASCII colon = visarga." % len(recs),
       "- Exact match: **%d**, mismatch: **%d**" % (len(recs) - len(bad), len(bad)),
       "- After also folding anusvara vs homorganic nasal conjunct: exact **%d**, mismatch **%d**" % (len(recs) - len(badl), len(badl)),
       "- Mismatch ids: " + " ".join(short(i) for i in bad), "",
       "- By category: " + ", ".join("%s %d" % kv for kv in sorted(collections.Counter(category(i) for i in bad).items())) + " (nasal = spelling only; speaker = speaker line present in one side only; ch1shift = gold ch.1 vv.19-47 boundaries differ; wording = other differences)",
       "- Gap: 13_1-2 (Arjuna's question 13.1 is absent from Wikisource; chapter 13 has 34 verses there, gold 13_N = Wikisource 13.(N-1)); Wikisource 13.34 has no gold id.",
       "- Wikisource marker style `॥१-१॥` and `॥२- २॥` is kept as in the source; gold uses `॥ १ ॥`.", "",
       "## Mismatches (first 120 chars; W = Wikisource, G = gold)", ""]
for i in bad:
    out += ["### %s  [%s]" % (short(i), category(i)),
            "- W: %s" % c(recs[i]["text"]), "- G: %s" % c(gold[i]), ""]
os.makedirs("data/sources/reports", exist_ok=True)
open("data/sources/reports/%s-vs-gold.md" % SID, "w", encoding="utf8").write("\n".join(out))
print("records", len(recs), "exact", len(recs) - len(bad), "mismatch", len(bad), "| nasal-folded mismatch", len(badl))
print(" ".join(short(i) for i in bad))
# ch.1 shift check: does gold id 1_N hold the text of Wikisource verse N+k?
src = {i: norm(r["text"]) for i, r in recs.items()}
rev = collections.defaultdict(list)
for i, t in src.items(): rev[t].append(i)
shift = []
for i in bad:
    if i.startswith("bhagavad-gita_1_"):
        g = norm(gold[i]); hit = [j for j in rev.get(g, []) if j != i]
        shift.append((short(i), [short(j) for j in hit]))
print("ch1 gold text found under other wikisource id:", shift)

# fixes
REASON = {"nasal": "Spelling only: anusvara vs homorganic nasal conjunct (e.g. सञ्जय/संजय); same words as Wikisource",
          "speaker": "Speaker line (... उवाच) present in only one of gold and Wikisource; verse words equal",
          "ch1shift": "Gold ch.1 verse boundaries differ from Wikisource (half-verse offset in vv.21-38, full-verse shift in vv.39-46, duplicates 1_22/1_33/1_38/1_47)",
          "wording": "Wording/spelling differs"}
cats = collections.Counter(category(i) for i in bad)
print("categories", dict(cats))
fixes = [{"verse_id": i, "gold_original": gold[i], "proposed_original": recs[i]["text"],
          "reason": "Sanskrit Wikisource (%s) differs from gold after normalisation. %s%s%s" % (
              recs[i]["edition"].split(", ")[1] + " rev " + recs[i]["source_ref"].split("oldid=")[1].split(" ")[0], REASON[category(i)],
              "" if category(i) in ("nasal", "ch1shift") else ". Diff: " + detail(i),
              ". Note: gold 13_N = Wikisource 13.(N-1) (Wikisource lacks Arjuna's question 13.1)" if i.startswith("bhagavad-gita_13_") else "")}
         for i in bad]
os.makedirs("data/quality", exist_ok=True)
json.dump(fixes, open("data/quality/gita-verse-text-fixes.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)

# ---- source report + source json + self-checks
import hashlib
files = open(os.path.join(ROOT, "data/1-bronze", BOOK, SID, "SOURCE_FILES.txt"), encoding="utf8").read().splitlines()
revs = {}
for line in files:
    f = line.split("\t")[0]
    d = json.load(open(os.path.join(ROOT, "data/1-bronze", BOOK, SID, f), encoding="utf8"))["query"]["pages"][0]
    revs[f] = (d["title"], d["revisions"][0]["revid"], d["revisions"][0]["timestamp"])
rows = gold_ids()
per = {c: (len(rows[c]), sum(1 for r in rows[c] if r[0] in recs)) for c in rows}
assert len(recs) == len(set(recs)) and all(i in gold for i in recs)
random.seed(20261210)
sample = random.sample(sorted(recs), 10)
rep = ["# gita-verse-text-sa-wikisource", "",
       "Sanskrit Wikisource, page `भगवद्गीता/<yoga name>` per chapter, fetched with the MediaWiki API (`action=query&prop=revisions`). Licence CC BY-SA 4.0: attribution required (credit Sanskrit Wikisource contributors, link the page and revision, state changes, share alike).",
       "Parser: `scripts/sources/gita_verse_text_sa_wikisource.py`; comparison: `scripts/sources/gita_verse_text_sa_wikisource_check.py`; full diff list: `gita-verse-text-sa-wikisource-vs-gold.md`; proposed gold fixes: `data/quality/gita-verse-text-fixes.json`.", "",
       "## Pages and revisions", "", "| ch | page | revid | timestamp |", "|---|---|---|---|"]
for n, (f, (t, rid, ts)) in enumerate(sorted(revs.items()), 1):
    rep.append("| %d | %s | %d | %s |" % (n, t, rid, ts))
rep += ["", "## Counts per chapter (gold ids vs records)", "", "| ch | expected | records |", "|---|---|---|"]
rep += ["| %d | %d | %d |" % (c, e, r) for c, (e, r) in per.items()]
rep += ["", "Total: %d of %d. Gap: `13_1-2` (Arjuna's question is absent from Wikisource, chapter 13 has 34 verses there)." % (len(recs), sum(e for e, _ in per.values())), "",
        "## Mapping notes",
        "- 18 chapter pages, 700 verses found (one `<poem>` block each, mark `॥c-v॥`).",
        "- Gold has range ids (`1_16-18`) and single ids for later members: each gold id gets source verses a..b joined by newline (same convention as the previous agent).",
        "- Chapter 13: gold 13_N (N>=2) = Wikisource 13.(N-1). Wikisource 13.34 has no gold id.",
        "- Speaker lines (`'''... उवाच'''`) are kept at the start of the verse they precede. Wikitext markup is stripped; Wikisource verse marks are kept.",
        "- robots.txt of sa.wikisource.org lists `Disallow: /w/` for generic agents (this covers api.php). The lead's brief asked for the MediaWiki API; it was used per Wikimedia API etiquette (descriptive User-Agent, serial requests, 4 s apart, 19 requests in total, one 429 handled with back-off). Owner may veto.",
        "- Wikisource is a volunteer edition: some differences from gold are Wikisource typos (for example `निरिक्षे` in 1.22). The fixes file is a proposal for owner review.", "",
        "## 10 random records (seed 20261210)", "", "verse_id | first 200 chars | source_ref", ""]
rep += ["%s | %s | %s" % (i, recs[i]["text"].replace("\n", " / ")[:200], recs[i]["source_ref"]) for i in sample]
open("data/sources/reports/%s.md" % SID, "w", encoding="utf8").write("\n".join(rep) + "\n")
urls = [l.split("\t")[1][4:] for l in files]
json.dump({"source_id": SID, "book": BOOK, "kind": "verse_text", "lang": "sa", "author": "Vyasa", "work": "Bhagavadgita (Sanskrit Wikisource)",
           "edition": "Sanskrit Wikisource, भगवद्गीता/<chapter> pages (18), revisions listed in data/sources/reports/%s.md" % SID,
           "translator_or_editor": "Sanskrit Wikisource contributors (year = year of latest page revision)", "year": max(int(v[2][:4]) for v in revs.values()), "licence": "cc-by-sa-4.0",
           "licence_evidence": "Sanskrit Wikisource text is available under CC BY-SA 4.0 (footer of each page: https://sa.wikisource.org/wiki/Wikisource:Copyrights; terms https://creativecommons.org/licenses/by-sa/4.0/). Attribution required: credit Sanskrit Wikisource contributors, link the page and revision (history pages list authors), indicate changes, share alike. Revision ids: " +
           "; ".join("ch%d=%d" % (n, v[1]) for n, (f, v) in enumerate(sorted(revs.items()), 1)) + ".",
           "urls": urls, "retrieved_at": max(l.split("\t")[2][len("retrieved_at="):] for l in files),
           "parser": "scripts/sources/gita_verse_text_sa_wikisource.py",
           "coverage": {"expected": 700, "records": len(recs), "gaps": ["bhagavad-gita_13_1-2"], "gap_notes": "Arjuna question 13.1 absent in Wikisource (34-verse numbering)"}},
          open("data/sources/%s.json" % SID, "w", encoding="utf8"), ensure_ascii=False, indent=2)
print("per chapter", per); print("sample", sample)
