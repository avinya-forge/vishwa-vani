#!/usr/bin/env python3
"""isha-sitarama-sastri-1898-en: S. Sitarama Sastri, Isa Upanishad with Sri Sankara's commentary, English (1898), archive.org OCR.
Run: python3 -I scripts/sources/isha_sitarama_sastri_1898_en.py"""
# ---- common helpers (identical in every isha source script) ----
import hashlib, json, os, random, re, sys, time, unicodedata, urllib.request, datetime
UA = "vishwa-vani-ingest/0.1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BOOK = "isha-upanishad"
GOLD = os.path.join(ROOT, "data", "3-gold", BOOK, "isha-upanishad-chapter-1.json")
_last = [0.0]

def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def fetch(url, path):
    """Download once into bronze (>=1 s between requests). Returns retrieved_at (UTC)."""
    sf = os.path.join(os.path.dirname(path), "SOURCE_FILES.txt")
    if not os.path.exists(path):
        wait = 1.2 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        _last[0] = time.time()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "wb").write(data)
        return now()
    if os.path.exists(sf):  # re-run: keep the original retrieval time
        blocks = open(sf).read().split("\n\n")
        for b in blocks:
            if "url=" + url + "\n" in b + "\n":
                m = re.search(r"retrieved_at=(\S+)", b)
                if m:
                    return m.group(1)
    return now()

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def write_source_files(bdir, entries):
    with open(os.path.join(bdir, "SOURCE_FILES.txt"), "w") as f:
        for url, p, ts in entries:
            f.write(f"url={url}\nfile={os.path.basename(p)}\nretrieved_at={ts}\nsha256={sha(p)}\nbytes={os.path.getsize(p)}\n\n")

def gold_ids():
    return [x["id"] for x in json.load(open(GOLD, encoding="utf-8"))]

def gold_original():
    return {x["id"]: x["original"] for x in json.load(open(GOLD, encoding="utf-8"))}

def vid(n):
    return f"{BOOK}_1_{n}"

def nfc(s):
    return unicodedata.normalize("NFC", s)

def write_outputs(meta, recs, expected_ids, extra_report=""):
    sid = meta["source_id"]
    ids = set(gold_ids())
    out = []
    for vi, text, ref, covers in recs:
        assert vi in ids, vi
        r = {"verse_id": vi, "source_id": sid, "kind": meta["kind"], "lang": meta["lang"],
             "author": meta["author_key"], "author_name": meta["author"], "work": meta["work"],
             "edition": meta["edition"], "year": meta["year"], "licence": meta["licence"],
             "source_ref": ref, "text": nfc(text), "review": "sampled"}
        if meta.get("script"):
            r["script"] = meta["script"]
        if covers:
            r["covers"] = covers
        out.append(r)
    sd = os.path.join(ROOT, "data", "2-silver", BOOK, "sourced")
    os.makedirs(sd, exist_ok=True)
    with open(os.path.join(sd, sid + ".jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    got = [r["verse_id"] for r in out]
    gaps = [{"verse_id": v, "reason": meta["gap_reasons"].get(v, "not present in source")} for v in expected_ids if v not in got]
    src = {"source_id": sid, "book": BOOK, "kind": meta["kind"], "lang": meta["lang"], "author": meta["author"],
           "work": meta["work"], "edition": meta["edition"], "translator_or_editor": meta["editor"], "year": meta["year"],
           "licence": meta["licence"], "licence_evidence": meta["licence_evidence"], "urls": meta["urls"],
           "retrieved_at": meta["retrieved_at"], "parser": f"scripts/sources/{sid.replace('-', '_')}.py",
           "coverage": {"expected": len(expected_ids), "records": len(out), "gaps": gaps}}
    os.makedirs(os.path.join(ROOT, "data", "sources", "reports"), exist_ok=True)
    json.dump(src, open(os.path.join(ROOT, "data", "sources", sid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    # self-checks
    chk = []
    chk.append(f"verse_ids all in gold: {all(g in ids for g in got)}")
    chk.append(f"duplicate (verse_id, source_id): {len(got) - len(set(got))}")
    texts = {}
    for r in out:
        texts.setdefault(r["text"], []).append(r["verse_id"])
    dups = [v for v in texts.values() if len(v) > 1]
    chk.append(f"identical text shared by different verses: {dups if dups else 'none'}")
    rnd = random.Random(20261210)
    sample = rnd.sample(out, min(10, len(out)))
    lines = [f"# {sid} ingest report", "", f"Generated {now()} by `{src['parser']}`.", "",
             "## Counts per chapter", "", f"| chapter | expected | records |", "|---|---|---|",
             f"| 1 (Isha, incl. verse 0 = shanti path) | {len(expected_ids)} | {len(out)} |", "",
             "## Gaps", ""]
    lines += [f"- {g['verse_id']}: {g['reason']}" for g in gaps] or ["- none"]
    lines += ["", "## Verse-number mapping", "", meta["mapping_note"], "", "## Licence evidence", "", meta["licence_evidence"], "",
              "## Self-checks", ""] + [f"- {c}" for c in chk] + ["- spot-check: " + meta["spotcheck"]]
    if extra_report:
        lines += ["", extra_report]
    lines += ["", "## 10 random records (seed 20261210)", "", "verse_id | first 200 chars | source_ref", "---|---|---"]
    for r in sample:
        t = r["text"][:200].replace("\n", " ").replace("|", "/")
        lines.append(f"{r['verse_id']} | {t} | {r['source_ref']}")
    open(os.path.join(ROOT, "data", "sources", "reports", sid + ".md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(chk)); print(f"records {len(out)}/{len(expected_ids)}; gaps {[g['verse_id'] for g in gaps]}")
    return out
# ---- end common ----

SID = "isha-sitarama-sastri-1898-en"
IA_ID = "in.gov.ignca.5463"
URL = "https://archive.org/download/in.gov.ignca.5463/5463_djvu.txt"
FILE = "5463_djvu.txt"
DETAILS = "https://archive.org/details/in.gov.ignca.5463"

# First words of Sitarama Sastri's English rendering of each mantra, exactly as the OCR has them (used only to LOCATE verse boundaries;
# the stored text is the commentary that follows).
ANCHORS = {
    1: "bo covered by the Lord", 2: "Should one wish to live a hundred", 3: "hoso births partako", 4: "It is motionless, one, faster",
    5: "It moves, it is motionless", 6: "Who sees everything in his Atman", 7: "When to the knower all Bhutas",
    8: "He pervaded all, resplendent", 9: "They who worship Avidya alone", 10: "One result is predicated of Vidya",
    11: "He who simultaneously knows both", 12: "They fall into blind darkness who worship the un",
    13: "They say one thing results from the worship", 14: "Those who worship the unmnnifesLcd", 15: "The entrance of the True is covered",
    16: "O Sun, solo traveller", 17: "(Let my) Prana melt", 18: "0 Agni, lead us by the good path"}
GARBLE = re.compile(r"[\^*<>|\\~«{}?%&=]|\bII\b|\b11\b\s*$")
MARK = re.compile(r"^\s*[CG]o?m[\w/]*(\s[\w/]+)?\s*[.,]?\s*[-—–]{1,2}")

def is_header(l):
    s = l.strip()
    if not s: return True
    if re.fullmatch(r"\d{1,3}", s): return True
    if "—" not in s and len(s) < 60 and re.search(r"(?i)commentar|comkentar|commkntar", s) and re.search(r"(?i)sa[nm]?\s?k|sri|ski|sni|shi|hill|wit?h|wrm|wren|wrrn", s): return True
    letters = [c for c in s if c.isalpha()]
    if len(s) < 45 and len(letters) >= 5 and sum(c.isupper() for c in letters) / len(letters) >= 0.6 and "—" not in s and "Peace" not in s: return True
    return False

def clean(lines):
    lines = [l for l in lines if not is_header(l)]
    txt = "\n".join(l.rstrip() for l in lines)
    txt = re.sub(r"¬\s*\n\s*", "", txt)             # OCR line-break hyphen mark
    txt = re.sub(r"(?<=\w)-\n(?=[a-z])", "", txt)         # hyphenated line break
    txt = re.sub(r"[ \t]*\n[ \t]*", " ", txt)
    return re.sub(r"\s+", " ", txt).strip()

def pop_tail(lines):
    """drop trailing OCR of the Devanagari mantra (garbled), headers and blanks that sit just before the next verse"""
    lines = list(lines)
    while lines and (is_header(lines[-1]) or GARBLE.search(lines[-1]) or (len(lines[-1].strip()) <= 6 and not lines[-1].rstrip().endswith("."))):
        lines.pop()
    return lines

def parse(raw):
    L = raw.split("\n")
    intro = next(i for i, l in enumerate(L) if re.search(r"Sri Sankara.s Introduction", l))
    endi = next(i for i, l in enumerate(L) if i > intro and re.match(r"^\s*H\w+ e\w+ the Commentary", l))
    pos, prev = {}, intro
    for n in range(1, 19):
        pos[n] = next(i for i in range(prev, endi) if ANCHORS[n] in L[i])
        prev = pos[n] + 1
    # verse 1's English begins on the line before the anchor ('All this-whatsoever ... should')
    pos[1] -= 1
    assert "whatsoever" in L[pos[1]], L[pos[1]]
    out = {}
    blocks = {0: (intro + 1, pos[1])}
    for n in range(1, 19):
        blocks[n] = (pos[n], pos[n + 1] if n < 18 else endi)
    for n, (a, b) in blocks.items():
        seg = pop_tail(L[a:b])
        if n == 0:
            out[n] = (clean(seg), a + 1, a + len(seg), "intro+invocation")
            continue
        mk = next((i for i, l in enumerate(seg) if MARK.match(l)), None)
        if mk is None:
            out[n] = (clean(seg), a + 1, a + len(seg), "unsplit")  # translation + commentary, no marker found
        else:
            seg2 = seg[mk:]
            seg2[0] = MARK.sub("", seg2[0], count=1)
            out[n] = (clean(seg2), a + mk + 1, a + len(seg), "commentary")
    return out

def main():
    bdir = os.path.join(ROOT, "data", "1-bronze", BOOK, SID)
    p = os.path.join(bdir, FILE)
    ts = fetch(URL, p)
    write_source_files(bdir, [(URL, p, ts)])
    res = parse(open(p, encoding="utf-8", errors="replace").read())
    recs = []
    notes = []
    for n in range(0, 19):
        t, la, lb, how = res[n]
        what = {"intro+invocation": "Sri Sankara's Introduction and the invocation as translated (before mantra 1)", "commentary": f"commentary on mantra {n}", "unsplit": f"mantra {n} translation + commentary (no 'Commentary' marker found in OCR)"}[how]
        recs.append((vid(n), t, f"{DETAILS} ; {FILE} lines {la}-{lb} ({what})", None))
        notes.append(f"| {vid(n)} | {la}-{lb} | {how} | {len(t)} |")
    meta = {"source_id": SID, "kind": "commentary", "lang": "en", "author_key": "sitarama-sastri", "author": "S. Sitarama Sastri (translator of Sri Sankara's commentary)",
            "work": "The Upanishads and Sri Sankara's Commentary, Vol. 1: Isa, Kena and Mundaka - Isavasyopanishad (English translation of Shankara's bhashya)",
            "edition": "Madras: V. C. Seshacharri / G. A. Natesan & Co., 1898 (archive.org in.gov.ignca.5463, OCR djvu.txt, uncorrected)",
            "editor": "S. Sitarama Sastri", "year": 1898, "licence": "public-domain",
            "licence_evidence": "Published Madras 1898; translator S. Sitarama Sastri, B.A. (d. 1920s or earlier); work first published 1898 in India - public domain worldwide (more than 100 years after publication; archive.org scan from the Indian Government Archaeological Library digitisation).",
            "spotcheck": 'probes of 50 chars from each record compared with the djvu.txt (whitespace-normalised): most verbatim; the others differ only where line-break marks/hyphens, headers or the OCR-garbled Commentary marker were removed; verse boundaries read by eye against the OCR (line ranges in the alignment table).', "urls": [URL, DETAILS], "retrieved_at": ts, "gap_reasons": {},
            "mapping_note": "Each record = Sitarama Sastri's English of Shankara's commentary on the mantra, i.e. the text from the 'Commentary.-' marker to the start of the next mantra's English rendering (mantra translations themselves are NOT ingested; they are the translator's rendering of the mula). Mantra boundaries were located by the first words of each mantra's English rendering (see ANCHORS in the parser). Verse 0 = Sri Sankara's Introduction plus the translated invocation ('The whole is all that is invisible ...' / 'Om Peace'). The translator's closing line ('Here ends the Commentary ... Peace') is excluded. Page headers, page numbers, the OCR of the Devanagari mantras and OCR line-break marks are removed; OCR errors in words are NOT corrected (e.g. 'Kama' for Karma, 'tho' for the). Where the OCR lost the 'Commentary' marker the record holds the mantra translation + commentary and the source_ref says so."}
    table = ["## Alignment table (djvu.txt line ranges)", "", "| verse | lines | extent | chars |", "|---|---|---|---|"] + notes
    write_outputs(meta, recs, gold_ids(), "\n".join(table))

if __name__ == "__main__":
    main()
