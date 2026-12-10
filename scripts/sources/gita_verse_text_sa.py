"""gita-verse-text-sa: Devanagari verse text from sanskritdocuments.org (bhagvadnew.html).
Usage: python3 -I scripts/sources/gita_verse_text_sa.py [--fetch]
Mapping: source verse (ch, v) -> gold id.  Gold has range ids (e.g. 1_16-18 = verses 16..18)
AND single ids for the later members (1_17, 1_18).  One record per gold id whose text is the
source verses a..b of that id joined by newline.  Source 13.35 has no gold id (gap).
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *

URL = "https://sanskritdocuments.org/doc_giitaa/bhagvadnew.html"
SID = "gita-verse-text-sa"
BRONZE = os.path.join(ROOT, "data/1-bronze", BOOK, SID)
SPEAKER = re.compile(r"(उवाच|नुवाच)\s*।?\s*$")
TAG = re.compile(r"॥\s*([०-९]+)\s*[-–]\s*([०-९]+)\s*॥")


def parse_source():
    """Return {(ch,v): text_lines_str} with speaker line(s) preceding the verse included, + speaker info."""
    h = open(os.path.join(BRONZE, "bhagvadnew.html"), encoding="utf8").read()
    body = h[h.find("<PRE"):h.find("</PRE>")]
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    verses, speakers = {}, {}
    buf = []
    for line in body.split("\n"):
        s = line.strip()
        if not s:
            continue
        m = TAG.search(s)
        if m:
            ch, v = int(m[1].translate(DIGITS)), int(m[2].translate(DIGITS))
            # drop the editorial variant remark after the verse mark, keep text up to the closing danda pair+number
            s = s[:m.end()]
            buf.append(s)
            verses[(ch, v)] = nfc("\n".join(buf))
            buf = []
        elif SPEAKER.search(s):
            buf = [s]          # speaker line belongs to the next verse
            speakers[len(verses)] = s
        elif s.startswith(("॥", "अथ ")) or "अध्यायः" in s or "श्री परमात्मने" in s or s.startswith("वन्दे"):
            buf = []
        else:
            buf.append(s)
    return verses


def main():
    if "--fetch" in sys.argv:
        log = []
        fetch(URL, os.path.join(BRONZE, "bhagvadnew.html"), log)
        write_source_files(BRONZE, log)
    verses = parse_source()
    gold = gold_ids()
    recs, gaps = [], []
    used = set()
    for c, rows in gold.items():
        for gid, a, b, _ in rows:
            parts = []
            for v in range(a, b + 1):
                if (c, v) not in verses:
                    gaps.append(gid); break
                parts.append(verses[(c, v)]); used.add((c, v))
            else:
                recs.append({"verse_id": gid, "source_id": SID, "kind": "verse_text", "lang": "sa",
                    "author": "vyasa", "author_name": "Vyasa", "work": "Shrimad Bhagavadgita (Devanagari e-text)",
                    "edition": "sanskritdocuments.org bhagvadnew (volunteer e-text, latest update 15 May 2021)",
                    "year": None, "licence": "public-domain-work-digital-edition-terms-checked",
                    "source_ref": "%s (source verse %s)" % (URL, ", ".join("%d.%d" % (c, v) for v in range(a, b + 1))),
                    "text": "\n".join(parts), "review": "sampled"})
    unused = sorted(set(verses) - used)
    write_jsonl(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), recs)
    print("source verses", len(verses), "records", len(recs), "gaps", gaps, "source verses without gold id", unused)


if __name__ == "__main__":
    main()
