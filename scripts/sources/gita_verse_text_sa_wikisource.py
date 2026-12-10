"""gita-verse-text-sa-wikisource: Devanagari verse text from Sanskrit Wikisource (CC BY-SA 4.0).
Usage: python3 -I scripts/sources/gita_verse_text_sa_wikisource.py [--fetch]
Fetch: MediaWiki API (action=query&prop=revisions) per chapter page -> bronze JSON (content + revid).
Parse: each chapter page has <poem> blocks, one per verse, ending with a marker like ॥१-१॥.
Chapter 13: Wikisource follows the 34-verse numbering (no Arjuna question), gold the 35-verse
numbering with ids 13_1-2, 13_2, 13_3 ... 13_34.  Gold 13_N (N>=2) = Wikisource 13.(N-1); gold 13_1-2
(Arjuna's question + 13.2) has no complete Wikisource equivalent -> gap; Wikisource 13.34 has no gold id.
Mapping: source verse (ch, v) -> gold id.  Gold has range ids (e.g. 1_16-18 = verses 16..18) AND
single ids for the later members (1_17, 1_18).  A record's text = the source verses a..b of that
gold id joined by newline.  Source verses with no gold id are listed as gaps.
"""
import os, re, sys, json, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *

SID = "gita-verse-text-sa-wikisource"
BRONZE = os.path.join(ROOT, "data/1-bronze", BOOK, SID)
API = "https://sa.wikisource.org/w/api.php"
PAGES = {1: "अर्जुनविषादयोगः", 2: "साङ्ख्ययोगः", 3: "कर्मयोगः", 4: "ज्ञानकर्मसंन्यासयोगः",
         5: "कर्मसंन्यासयोगः", 6: "आत्मसंयमयोगः", 7: "ज्ञानविज्ञानयोगः", 8: "अक्षरब्रह्मयोगः",
         9: "राजविद्याराजगुह्ययोगः", 10: "विभूतियोगः", 11: "विश्वरूपदर्शनयोगः", 12: "भक्तियोगः",
         13: "क्षेत्रक्षेत्रज्ञविभागयोगः", 14: "गुणत्रयविभागयोगः", 15: "पुरुषोत्तमयोगः",
         16: "दैवासुरसम्पद्विभागयोगः", 17: "श्रद्धात्रयविभागयोगः", 18: "मोक्षसंन्यासयोगः"}
TITLE = lambda c: "भगवद्गीता/" + PAGES[c]
APIURL = lambda c: API + "?" + urllib.parse.urlencode({
    "action": "query", "prop": "revisions", "rvprop": "ids|timestamp|content", "rvslots": "main",
    "titles": TITLE(c), "format": "json", "formatversion": "2"})
MARK = re.compile(r"॥\s*([०-९0-9]+)\s*[-–.]\s*([०-९0-9]+)\s*॥")
POEM = re.compile(r"<poem>(.*?)</poem>", re.S)
SPEAKER = re.compile(r"^'''.*वाच'''$")


def load(c):
    d = json.load(open(os.path.join(BRONZE, "ch%02d.json" % c), encoding="utf8"))
    p = d["query"]["pages"][0]
    r = p["revisions"][0]
    return p["title"], r["revid"], r["timestamp"], r["slots"]["main"]["content"]


def parse_source():
    """Return ({(ch,v): text}, {ch: (title, revid, timestamp)})."""
    verses, revs = {}, {}
    for c in PAGES:
        title, revid, ts, wt = load(c)
        revs[c] = (title, revid, ts)
        for blk in POEM.findall(wt):
            lines = [l.strip() for l in blk.split("\n") if l.strip()]
            keep, speaker = [], None
            for l in lines:
                if SPEAKER.match(l):
                    speaker = l.strip("'")
                    continue
                if l == "ॐ" or l.startswith(("श्रीपरमात्मने", "अथ श्रीमद्भगवद्गीता", "'''")):
                    continue
                keep.append(l)
            body = "\n".join(keep)
            m = MARK.search(body)
            if not m:
                continue
            cc, vv = int(m[1].translate(DIGITS)), int(m[2].translate(DIGITS))
            if cc != c:
                print("WARN chapter mismatch", c, cc, vv)
            body = re.sub(r"<[^>]+>", "", body[:m.end()])
            body = re.sub(r"[ \t]+", " ", body)
            if (c, vv) in verses:
                print("WARN duplicate source verse", c, vv)
            verses[(c, vv)] = nfc("\n".join(([speaker] if speaker else []) + [body]))
    return verses, revs


def main():
    if "--fetch" in sys.argv:
        log = []
        for c in PAGES:
            dest = os.path.join(BRONZE, "ch%02d.json" % c)
            if os.path.exists(dest) and "--refresh" not in sys.argv:   # resume after a 429
                data = open(dest, "rb").read()
                log.append({"url": APIURL(c), "file": os.path.basename(dest), "sha256": hashlib.sha256(data).hexdigest(),
                            "bytes": len(data), "retrieved_at": datetime.fromtimestamp(os.path.getmtime(dest), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
                continue
            for wait in (0, 30, 60, 120, 240):   # polite back-off on HTTP 429
                time.sleep(wait)
                try:
                    fetch(APIURL(c), dest, log); break
                except urllib.error.HTTPError as e:
                    if e.code != 429: raise
                    print("429, backing off", wait)
            time.sleep(4)
        write_source_files(BRONZE, log)
    verses, revs = parse_source()
    gold = gold_ids()
    recs, gaps, used = [], [], set()
    for c, rows in gold.items():
        for gid, a, b, _ in rows:
            parts = []
            off = 1 if c == 13 else 0          # explicit chapter-13 mapping (see docstring)
            if c == 13 and a == 1:
                gaps.append(gid + " (13.1 Arjuna question absent in source)"); continue
            for v in range(a - off, b - off + 1):
                if (c, v) not in verses:
                    gaps.append(gid); break
                parts.append(verses[(c, v)]); used.add((c, v))
            else:
                t, rev, ts = revs[c]
                url = "https://sa.wikisource.org/wiki/" + urllib.parse.quote(t.replace(" ", "_"))
                recs.append({"verse_id": gid, "source_id": SID, "kind": "verse_text", "lang": "sa",
                    "author": "vyasa", "author_name": "Vyasa", "work": "Bhagavadgita (Sanskrit Wikisource)",
                    "edition": "Sanskrit Wikisource, page %s, revision %d (%s)" % (t, rev, ts),
                    "year": int(ts[:4]), "licence": "cc-by-sa-4.0",
                    "source_ref": "%s?oldid=%d (source verse %s)" % (url, rev, ", ".join("%d.%d" % (c, v) for v in range(a - off, b - off + 1))),
                    "text": "\n".join(parts), "review": "sampled"})
    unused = sorted(set(verses) - used)
    write_jsonl(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), recs)
    print("source verses", len(verses), "records", len(recs), "gaps", gaps, "source verses without gold id", unused)


if __name__ == "__main__":
    main()
