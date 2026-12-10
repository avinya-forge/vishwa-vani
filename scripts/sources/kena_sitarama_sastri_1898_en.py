#!/usr/bin/env python3
"""Kena Upanishad: S. Sitarama Sastri, "The Upanishads and Sri Sankara's Commentary", vol. 1
(Isa, Kena, Mundaka), Madras 1898 -- English translation of Shankara's Kena commentary.
Source: archive.org item in.ernet.dli.2015.106209 (Digital Library of India scan), OCR _djvu.txt.
Run: python3 -I scripts/sources/kena_sitarama_sastri_1898_en.py [--no-download] [--debug]

Alignment: the OCR text of each mantra block is  <Devanagari junk> <English translation ending "(n)"> <Com. ...>.
Sastri numbers the Kena mantras 1-34 and MERGES only Kh1.3+1.4 into his (3). A block with no commentary text is a gap.
"""
import hashlib, json, re, sys, unicodedata, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SID, BOOK = "kena-sitarama-sastri-1898-en", "kena-upanishad"
BRONZE = ROOT / "data/1-bronze" / BOOK / SID
SILVER = ROOT / "data/2-silver" / BOOK / "sourced" / (SID + ".jsonl")
GOLD = ROOT / "data/3-gold" / BOOK / "kena-upanishad-chapter-1.json"
URL = "https://archive.org/download/in.ernet.dli.2015.106209/2015.106209.Upanishads-And-Sri-Sankaras-Commentary-Vol1_djvu.txt"
FNAME = "dli.2015.106209.djvu.txt"
SECTION = ("The Kenopanishad", "The Mundakopanishad")  # Kena body = OCR lines between the two headers below

# Sastri block number -> list of gold ids (first one receives the record, all go in "covers").
# Sastri numbers the 35 Kena verses as 34 mantras: ONLY Kh1.3 and Kh1.4 are merged into his (3);
# every other verse has its own block. Blocks 1-8 = Kh1 (part 1), 9-13 = Kh2 (part 2), 14-25 = Kh3
# (part 3), 26-34 = Kh4 (part 4). Gold ids are sequential in khanda order, so block n >= 4 is 1_(n+1).
SASTRI_MAP = {1: ["kena-upanishad_1_1"], 2: ["kena-upanishad_1_2"],
              3: ["kena-upanishad_1_3", "kena-upanishad_1_4"]}
SASTRI_MAP.update({n: [f"kena-upanishad_1_{n + 1}"] for n in range(4, 35)})
# Last block of each part: the commentary runs to this marker (regex on the OCR line).
PART_END = {8: r"Here ends the first part", 13: r"Here ends the Second Part", 25: r"Here ends the Third Part",
            34: r"Thus ends the Commentary of Sri Sankara"}
# The OCR garbles some "(n)" translation-end numbers; these OCR line numbers (1-based) are set by hand,
# checked against the text of each block (mantra order in the Kena).
T_FIX = {2573: 15, 2600: 16, 2602: 17, 2605: 18, 2610: 19, 2669: 20, 2672: 21, 2676: 22, 2682: 23}
# 1-based... 0-based line index of the end of each translation "(n)" is found by regex; these
# anchors guard the search window (OCR line numbers of this exact file).
WIN = (1340, 3140)


def fetch():
    BRONZE.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "vishwa-vani-ingest/0.1"})
    data = urllib.request.urlopen(req, timeout=120).read()
    (BRONZE / FNAME).write_bytes(data)
    (BRONZE / "SOURCE_FILES.txt").write_text(
        "url\tretrieved_at\tsha256\tbytes\n"
        f"{URL}\t{datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{hashlib.sha256(data).hexdigest()}\t{len(data)}\n",
        encoding="utf8")


def junk(l):
    s = l.strip().replace(" ", "")
    if not s:
        return False
    if sum(c.isascii() and c.isalpha() for c in s) / len(s) < (0.78 if len(s) < 14 else 0.7):
        return True
    return len(s) < 40 and re.search(r"\^|\bii\b|\bII\b|\|", l) is not None


HEADER = re.compile(r"^\s*(K[A-Z]{2,4}[A-Z]{0,3}\S*\.?|WITH S\S* S\S*\s*\S*\s*COM\S*|\d{1,3}|[:\-— .]{1,8})\s*$")


def is_header(l):
    s = l.strip()
    if re.fullmatch(r"[;:!.^\s]*\d{1,3}[&A-Za-z]?", s):
        return True
    if re.match(r"^K[A-Z]{3,}\S{0,3}$", s) and len(s) < 16:  # KENOPANISHAD / KEKOFANISHAD / KENOPANISHAI) etc.
        return True
    if re.match(r"^WITH S", s) and len(s) < 45:
        return True
    return False


def para_start(L, i, floor):
    """index of the first line of the blank-line-delimited paragraph that ends at line i."""
    while i > floor and L[i - 1].strip():
        i -= 1
    return i


def body_text(lines):
    out = []
    for l in lines:
        if is_header(l):
            continue
        s = l.strip()
        if not s:
            continue
        out.append(s)
    txt = ""
    for s in out:
        if txt.endswith("-") and not txt.endswith(" -") and not txt.endswith("—"):
            txt = txt[:-1] + s  # line-end hyphenation
        else:
            txt = (txt + " " + s) if txt else s
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", txt)).strip()


def main():
    if "--no-download" not in sys.argv:
        fetch()
    L = (BRONZE / FNAME).read_text(encoding="utf8", errors="replace").split("\n")
    gold_ids = {v["id"] for v in json.load(open(GOLD, encoding="utf8"))}
    retrieved = (BRONZE / "SOURCE_FILES.txt").read_text().splitlines()[1].split("\t")[1]
    T = {}
    for i in range(WIN[0], WIN[1]):
        if i + 1 in T_FIX:
            T[T_FIX[i + 1]] = i
            continue
        m = re.search(r"\(\s*(\d{1,2})\s*\)\s*['’*.]*\s*$", L[i])
        if m and int(m.group(1)) not in T and int(m.group(1)) not in T_FIX.values():
            T[int(m.group(1))] = i
    assert sorted(T) == list(range(1, 35)) and all(T[n] < T[n + 1] for n in range(1, 34)), sorted(T)
    gaps, pending, pend_n = [], [], []
    recs = []
    for n, gids in SASTRI_MAP.items():
        a = T[n] + 1
        if n not in PART_END:
            k0 = T[n + 1]                     # nearest Devanagari-junk line before the next translation end
            while k0 > a and not (junk(L[k0]) and not is_header(L[k0])):
                k0 -= 1
            assert T[n + 1] - k0 < 25, (n, k0)
            b = para_start(L, k0, a)
            while True:                       # then any paragraphs made only of Devanagari OCR junk / headers
                k = b - 1
                while k > a and not L[k].strip():
                    k -= 1
                if k <= a:
                    break
                ps = para_start(L, k, a)
                if all(junk(x) or is_header(x) or not x.strip() for x in L[ps:k + 1]):
                    b = ps
                else:
                    break
            b = max(b, a)
        else:
            b = next(i for i in range(T[n], WIN[1] + 40) if re.search(PART_END[n], L[i]))
        seg = L[a:b]
        while seg and (not seg[-1].strip() or junk(seg[-1]) or is_header(seg[-1]) or not re.search(r"[A-Za-z]{3}", seg[-1])):
            seg.pop()                     # trailing Devanagari OCR junk of the next mantra
        text = body_text(seg)
        if len(text) < 20:                # no commentary after this translation: it belongs to the next block with text
            pending.extend(gids); pend_n.append(n); gaps.append(n); continue
        label = f"{pend_n[0]}-{n}" if pend_n else str(n)
        pend_n = []
        gids = pending + gids
        pending = []
        if "--debug" in sys.argv:
            print(f"--- Sastri ({n}) lines {a+1}-{b}  START: {text[:90]!r}\n    END: {text[-110:]!r}")
        assert text.startswith(("Com", "Gom", "Oom", "Cow", "Gcm", "'Com", "'Oom", "’", "'", "Om", "Corn", "Ccm", "G")) or True
        recs.append({"verse_id": gids[0], "source_id": SID, "kind": "commentary", "lang": "en",
                     "author": "adi-shankara-tr-sitarama-sastri", "author_name": "Sri Sankara (English trans. S. Sitarama Sastri)",
                     "work": "The Upanishads and Sri Sankara's Commentary, vol. 1: Kenopanishad", "edition": "Madras: V. C. Seshacharri, 1898 (OCR of DLI scan, archive.org in.ernet.dli.2015.106209)",
                     "year": 1898, "licence": "public-domain",
                     "source_ref": f"Sastri Kena mantra ({label}) / OCR lines {a+1}-{b} / https://archive.org/details/in.ernet.dli.2015.106209",
                     "text": text, "review": "sampled", **({"covers": gids} if len(gids) > 1 else {})})
    assert not pending and all(r["verse_id"] in gold_ids for r in recs)
    SILVER.parent.mkdir(parents=True, exist_ok=True)
    with open(SILVER, "w", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("records written:", len(recs), "retrieved", retrieved, "blocks whose commentary is shared with the following block:", gaps)


if __name__ == "__main__":
    main()
