#!/usr/bin/env python3
"""Kena Upanishad: Max Mueller, SBE vol. 1 (1879), via sacred-texts.com.
Run: python3 -I scripts/sources/kena_muller_1879_en.py [--no-download]
download -> data/1-bronze/kena-upanishad/kena-muller-1879-en/ ; parse -> data/2-silver/kena-upanishad/sourced/
"""
import hashlib, html, json, re, sys, time, unicodedata, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SID, BOOK = "kena-muller-1879-en", "kena-upanishad"
BRONZE = ROOT / "data/1-bronze" / BOOK / SID
SILVER = ROOT / "data/2-silver" / BOOK / "sourced" / (SID + ".jsonl")
GOLD = ROOT / "data/3-gold" / BOOK / "kena-upanishad-chapter-1.json"
BASE = "https://archive.sacred-texts.com/hin/sbe01/"
PAGES = {1: "sbe01176.htm", 2: "sbe01177.htm", 3: "sbe01178.htm", 4: "sbe01179.htm"}
EXPECTED = {1: 9, 2: 5, 3: 12, 4: 9}

# Explicit khanda.verse -> gold id mapping. Gold (data/3-gold/kena-upanishad) holds only
# Kh1.1-9 as whole verses with proper ids kena-upanishad_1_1.._1_9. Gold entries 1_10..1_34
# carry the id prefix "kena_" (not "kena-upanishad_"): half-lines duplicating Kh1.3-9 (1_10-1_23),
# halves of Kh2.1-5 (1_24-1_33) and Kh3.1 (1_34). They are NOT mapped (ids not in book format;
# duplicates). Everything not listed here is reported as a gap. After a gold repair to
# sequential ids (1_10-14 = Kh2, 1_15-26 = Kh3, 1_27-35 = Kh4) extend MAP and re-run.
MAP = {(1, v): f"kena-upanishad_1_{v}" for v in range(1, 10)}


def fetch():
    BRONZE.mkdir(parents=True, exist_ok=True)
    rows = []
    for k, name in PAGES.items():
        url = BASE + name
        req = urllib.request.Request(url, headers={"User-Agent": "vishwa-vani-ingest/0.1"})
        data = urllib.request.urlopen(req, timeout=60).read()
        (BRONZE / name).write_bytes(data)
        rows.append(f"{url}\t{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{hashlib.sha256(data).hexdigest()}\t{len(data)}")
        time.sleep(1.5)
    (BRONZE / "SOURCE_FILES.txt").write_text("url\tretrieved_at\tsha256\tbytes\n" + "\n".join(rows) + "\n", encoding="utf8")


def clean(s):
    s = re.sub(r'(?:&nbsp;)?<A NAME="fr_\d+"></A><A HREF="#fn_\d+"><FONT SIZE="1">\d+</FONT></A>', "", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def parse_page(k):
    t = (BRONZE / PAGES[k]).read_text(encoding="utf8", errors="replace")
    t = t[t.find("<BODY>"):]
    t = t[: t.find('<H3 ALIGN="CENTER">Footnotes')]
    out, cur = {}, None
    for m in re.finditer(r"<p[^>]*>(.*?)</p>", t, re.S | re.I):
        raw = m.group(1)
        if 'name="page_' in raw.lower() and clean(raw).startswith("p."):
            continue
        txt = clean(raw)
        if not txt or txt.upper() in ("TALAVAKARA", "TALAVAKÂRA", "OR", "KENA-UPANISHAD.") or "at sacred-texts.com" in txt:
            continue
        mm = re.match(r"^(\d+)\.\s+(.*)$", txt)
        if mm:
            cur = int(mm.group(1))
            out[cur] = mm.group(2)
        elif cur is not None:
            out[cur] += " " + txt
    return out


def main():
    if "--no-download" not in sys.argv:
        fetch()
    gold_ids = {v["id"] for v in json.load(open(GOLD, encoding="utf8"))}
    src_files = (BRONZE / "SOURCE_FILES.txt").read_text().splitlines()[1:]
    retrieved = src_files[0].split("\t")[1]
    recs, counts = [], {}
    for k in PAGES:
        verses = parse_page(k)
        counts[k] = sorted(verses)
        for v, text in verses.items():
            gid = MAP.get((k, v))
            if gid and gid in gold_ids:
                recs.append({"verse_id": gid, "source_id": SID, "kind": "translation", "lang": "en",
                             "author": "max_muller", "author_name": "F. Max Müller",
                             "work": "The Upanishads, Part 1: Talavakâra or Kena-Upanishad (translation)",
                             "edition": "Sacred Books of the East vol. 1, Oxford 1879", "year": 1879,
                             "licence": "public-domain",
                             "source_ref": f"Kh. {k}.{v} / {BASE}{PAGES[k]}",
                             "text": text, "review": "sampled"})
    SILVER.parent.mkdir(parents=True, exist_ok=True)
    with open(SILVER, "w", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    for k, vs in counts.items():
        print(f"khanda {k}: parsed {len(vs)} (expected {EXPECTED[k]}) numbers={vs[0]}..{vs[-1]}")
    print("records written:", len(recs))


if __name__ == "__main__":
    main()
