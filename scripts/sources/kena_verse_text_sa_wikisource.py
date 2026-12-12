#!/usr/bin/env python3
"""Kena Upanishad Devanagari verse text from Sanskrit Wikisource (CC BY-SA 4.0), via the MediaWiki API.
Run: python3 -I scripts/sources/kena_verse_text_sa_wikisource.py [--no-download]
download -> data/1-bronze/kena-upanishad/kena-verse-text-sa-wikisource/ ; parse -> data/2-silver/kena-upanishad/sourced/

Verse numbering: the page numbers verses inside each of the 4 khandas (9+5+12+9 = 35). Gold ids are
sequential in khanda order: Kh1.1-9 -> 1_1..1_9, Kh2.1-5 -> 1_10..1_14, Kh3.1-12 -> 1_15..1_26,
Kh4.1-9 -> 1_27..1_35. Only the whole-verse text is taken; the opening/closing shanti path, the
colophon lines, the `{{Upanishad}}` template and the `<ref>` footnote in Kh4.4 are not verses and are dropped.
"""
import hashlib, json, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SID, BOOK = "kena-verse-text-sa-wikisource", "kena-upanishad"
BRONZE = ROOT / "data/1-bronze" / BOOK / SID
SILVER = ROOT / "data/2-silver" / BOOK / "sourced" / (SID + ".jsonl")
API = "https://sa.wikisource.org/w/api.php"
TITLE = "केनोपनिषत्"  # redirects to केनोपनिषद्
EXPECTED = {1: 9, 2: 5, 3: 12, 4: 9}
UA = "vishwa-vani-ingest/0.1 (generic data ingest)"
KHANDA_HEAD = {"==प्रथमः खण्डः==": 1, "==द्वितीयः खण्डः==": 2, "==तृतीयः खण्डः==": 3, "==चतुर्थः खण्डः==": 4}
DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def gold_id(k, v):
    """(khanda, verse-in-khanda) -> sequential gold id."""
    n = sum(EXPECTED[i] for i in range(1, k)) + v
    return f"kena-upanishad_1_{n}"


def get(params, name):
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(6):
        time.sleep(1.5)
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(int(e.headers.get("Retry-After", "15")) + 5 * attempt)
                continue
            raise
        (BRONZE / name).write_bytes(data)
        return url, data
    raise SystemExit("rate limited")


def fetch():
    BRONZE.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, params in (
        ("query.json", {"action": "query", "prop": "revisions", "titles": TITLE, "redirects": 1,
                        "rvprop": "ids|timestamp|content", "rvslots": "main", "format": "json", "formatversion": 2}),
        ("rights.json", {"action": "query", "meta": "siteinfo", "siprop": "rightsinfo", "format": "json"}),
    ):
        url, data = get(params, name)
        rows.append(f"{url}\t{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{hashlib.sha256(data).hexdigest()}\t{len(data)}")
    (BRONZE / "SOURCE_FILES.txt").write_text("url\tretrieved_at\tsha256\tbytes\n" + "\n".join(rows) + "\n", encoding="utf8")


def clean(lines):
    s = " ".join(l.strip() for l in lines if l.strip())
    s = re.sub(r"॥\s*[०-९]+\s*॥\s*$", "॥", s)  # drop the verse number, keep the closing double danda
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def parse(wikitext):
    wikitext = re.sub(r"<ref>.*?</ref>", "", wikitext, flags=re.S)
    k, buf, out = None, [], {}
    for line in wikitext.split("\n"):
        h = line.strip()
        if h in KHANDA_HEAD:
            k, buf = KHANDA_HEAD[h], []
            continue
        if k is None or h in ("<poem>", "</poem>") or h.startswith(("॥ इति", "ॐ आप्यायन्तु")):
            if h.startswith("॥ इति"):
                buf = []
            continue
        if not h:
            if buf and not re.search(r"॥\s*[०-९]+\s*॥\s*$", buf[-1]):
                continue
            continue
        buf.append(line)
        m = re.search(r"॥\s*([०-९]+)\s*॥\s*$", line)
        if m:
            v = int(m.group(1).translate(DIGITS))
            assert v not in out.setdefault(k, {}), (k, v)
            out[k][v] = clean(buf)
            buf = []
    return out


def main():
    if "--no-download" not in sys.argv:
        fetch()
    q = json.loads((BRONZE / "query.json").read_text(encoding="utf8"))
    page = q["query"]["pages"][0]
    rev = page["revisions"][0]
    pageurl = "https://sa.wikisource.org/wiki/" + urllib.parse.quote(page["title"].replace(" ", "_"))
    oldid = f"https://sa.wikisource.org/w/index.php?title={urllib.parse.quote(page['title'].replace(' ', '_'))}&oldid={rev['revid']}"
    verses = parse(rev["slots"]["main"]["content"])
    for k, n in EXPECTED.items():
        assert sorted(verses.get(k, {})) == list(range(1, n + 1)), (k, sorted(verses.get(k, {})))
    retrieved = (BRONZE / "SOURCE_FILES.txt").read_text().splitlines()[1].split("\t")[1]
    recs = []
    for k in sorted(EXPECTED):
        for v in range(1, EXPECTED[k] + 1):
            recs.append({"verse_id": gold_id(k, v), "source_id": SID, "kind": "verse_text", "lang": "sa",
                         "author": "upanishad-text", "author_name": "Kena Upanishad (Sanskrit text, Sanskrit Wikisource contributors)",
                         "work": "केनोपनिषद् (Kena Upanishad), Sanskrit Wikisource",
                         "edition": f"Sanskrit Wikisource, page {page['title']}, revision {rev['revid']} ({rev['timestamp']})",
                         "year": int(rev["timestamp"][:4]), "licence": "cc-by-sa-4.0",
                         "source_ref": f"Khanda {k}, verse {v}", "text": verses[k][v], "review": "sampled"})
    SILVER.parent.mkdir(parents=True, exist_ok=True)
    with open(SILVER, "w", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    meta = {"page_url": pageurl, "oldid_url": oldid, "revid": rev["revid"], "timestamp": rev["timestamp"],
            "retrieved_at": retrieved, "pageid": page["pageid"], "title": page["title"]}
    (BRONZE / "revision.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    print("records written:", len(recs), meta)


if __name__ == "__main__":
    main()
