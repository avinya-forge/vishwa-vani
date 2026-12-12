"""Shared helpers for the yoga-sutras sourced-data parsers (stdlib only)."""
import hashlib, json, os, re, time, unicodedata, urllib.request
from datetime import datetime, timezone

UA = "vishwa-vani-ingest/0.1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BOOK = "yoga-sutras"
PADA_SIZES = {1: 51, 2: 55, 3: 55, 4: 34}


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def fetch(url, dest):
    """Download url to dest (skip if present). Returns (bytes, retrieved_at)."""
    if os.path.exists(dest):
        return open(dest, "rb").read(), None
    time.sleep(1.2)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "wb").write(data)
    return data, now_utc()


def write_source_files(bronze_dir, entries):
    """entries: list of (url, filename, retrieved_at_or_None)."""
    lines = []
    old = {}
    prev = os.path.join(bronze_dir, "SOURCE_FILES.txt")
    if os.path.exists(prev):
        for l in open(prev).read().splitlines():
            m = re.search(r"retrieved_at=(\S+)", l)
            if m: old[l.split("\t")[0]] = m.group(1)
    for url, fn, ts in entries:
        ts = ts or old.get(fn)
        b = open(os.path.join(bronze_dir, fn), "rb").read()
        lines.append(f"{fn}\turl={url}\tretrieved_at={ts or 'see-earlier-run'}\tsha256={sha256(b)}\tbytes={len(b)}")
    open(os.path.join(bronze_dir, "SOURCE_FILES.txt"), "w").write("\n".join(lines) + "\n")


def gold_ids():
    ids = []
    for c in range(1, 5):
        d = json.load(open(os.path.join(ROOT, "data/3-gold", BOOK, f"{BOOK}-chapter-{c}.json"), encoding="utf-8"))
        ids += [x["id"] for x in d]
    return ids


def gold_originals():
    out = {}
    for c in range(1, 5):
        for x in json.load(open(os.path.join(ROOT, "data/3-gold", BOOK, f"{BOOK}-chapter-{c}.json"), encoding="utf-8")):
            out[x["id"]] = x["original"]
    return out


def vid(p, s):
    return f"{BOOK}_{p}_{s}"


def nfc(s):
    return unicodedata.normalize("NFC", s)

GRETIL_URL_BHASYA = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pataJjali-yogasUtra-with-bhASya.txt"
GRETIL_URL_SUTRA = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pataJjali-yogasUtra.txt"
GRETIL_LICENCE = ("GRETIL file header (sa_pataJjali-yogasUtra-with-bhASya.txt, version 2020-07-31, input by Philipp A. Maas): "
    "'This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. If anyone wishes to assert copyright over this file, "
    "please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. "
    "Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.' "
    "Underlying work: Patanjali and Vyasa (ancient, public domain) in the 1904 Anandashrama Sanskrit Series 47 edition (Kashinatha Shastri Agashe; public domain). "
    "OWNER DECISION NEEDED: the digital edition is offered under CC BY-NC-SA 4.0 (NonCommercial, ShareAlike).")

MARK = re.compile(r"\|\|\s*ys_(\d+)\.(\d+)\s*\|\|")


def parse_gretil(txt):
    """Return dict (pada,sutra) -> {'sutra':str,'intro':str,'body':str}, plus preamble."""
    body = txt.split("\n# Text\n", 1)[1]
    parts = MARK.split(body)
    # parts: [chunk0, p, s, chunk1, p, s, chunk2 ...]
    chunks = [parts[0]] + [parts[i] for i in range(3, len(parts), 3)]
    ids = [(int(parts[i]), int(parts[i + 1])) for i in range(1, len(parts), 3)]
    res = {}
    pre = None
    for k, key in enumerate(ids):
        c = chunks[k]  # text before marker k = (body of previous) + intro + sutra line
        lines = c.split("\n")
        sline = lines[-1].strip()
        rest = "\n".join(lines[:-1])
        # a few lines carry the previous body's tail plus its verse-number marker (e.g. '... 1.47ṛtaṃbharā tatra prajñā')
        tails = list(re.finditer(r"(?<=\s)\d+\.\d+(?=\s|[^\W\d_]|$)", sline))
        if tails:
            m = tails[-1]
            rest = (rest + "\n" + sline[:m.end()]).strip("\n")
            sline = sline[m.end():].strip()
        sline = re.sub(r"^iti\s+śrī\S*\s.*?\s\d\.\s+", "", sline)  # pada colophon sharing the sutra line
        intro = ""
        rl = rest.rstrip().split("\n")
        if rest.strip() and rl[-1].rstrip().endswith("---"):
            intro = rl[-1].strip()
            rest = "\n".join(rl[:-1])
        if " --- " in sline:
            i2, sline = sline.rsplit(" --- ", 1)
            intro = (intro + "\n" if intro else "") + i2.strip() + " ---"
        if k == 0:
            pre = rest
            prev_body = ""
        else:
            prev_body = rest
            res[ids[k - 1]]["body_raw"] = prev_body
        res[key] = {"sutra": sline.strip(), "intro_inline": intro, "body_raw": ""}
    res[ids[-1]]["body_raw"] = chunks_tail(parts)
    return res, ids, pre


def chunks_tail(parts):
    return parts[-1]


def clean_body(raw):
    """Drop pada colophon lines and trailing verse-number marker (e.g. ' 1.2'); keep Sanskrit untouched."""
    ls = [l.rstrip() for l in raw.split("\n")]
    ls = [l for l in ls if not re.match(r"^\s*iti\s+śrī.*\d+\.\s*$", l)]
    t = "\n".join(ls).strip()
    t = re.sub(r"\s*\d+\.\d+\s*$", "", t)
    return t.strip()


# ---- IAST -> Devanagari (used ONLY to compare GRETIL with gold; never written to silver) ----
_V = {"a": "अ", "ā": "आ", "i": "इ", "ī": "ई", "u": "उ", "ū": "ऊ", "ṛ": "ऋ", "ṝ": "ॠ", "ḷ": "ऌ", "e": "ए", "ai": "ऐ", "o": "ओ", "au": "औ"}
_M = {"a": "", "ā": "ा", "i": "ि", "ī": "ी", "u": "ु", "ū": "ू", "ṛ": "ृ", "ṝ": "ॄ", "ḷ": "ॢ", "e": "े", "ai": "ै", "o": "ो", "au": "ौ"}
_C = {"k": "क", "kh": "ख", "g": "ग", "gh": "घ", "ṅ": "ङ", "c": "च", "ch": "छ", "j": "ज", "jh": "झ", "ñ": "ञ", "ṭ": "ट", "ṭh": "ठ", "ḍ": "ड", "ḍh": "ढ",
      "ṇ": "ण", "t": "त", "th": "थ", "d": "द", "dh": "ध", "n": "न", "p": "प", "ph": "फ", "b": "ब", "bh": "भ", "m": "म", "y": "य", "r": "र", "l": "ल",
      "v": "व", "ś": "श", "ṣ": "ष", "s": "स", "h": "ह"}
_X = {"ṃ": "ं", "ḥ": "ः", "'": "ऽ", "’": "ऽ", "ṁ": "ं"}


def iast_to_deva(s):
    s = unicodedata.normalize("NFC", s.lower())
    s = re.sub(r"[\s.,;:\"'’‘]+(?=[^\W\d_])", lambda m: "'" if m.group(0) == "'" else "", s) if False else s
    s = re.sub(r"(?<![\w'])'", "\u0001", s)  # avagraha at word start
    s = s.replace("\u0001", "'")
    s = re.sub(r"[ \t\n.,;:\"/|\-]+", "", s)  # sandhi-transparent: drop spaces/punct before converting
    out, i, prev_c = [], 0, False
    while i < len(s):
        two, one = s[i:i + 2], s[i]
        if two in _C and two not in ("",) and (two in ("kh", "gh", "ch", "jh", "ṭh", "ḍh", "th", "dh", "ph", "bh")):
            tok = two; i += 2
        elif two in ("ai", "au"):
            tok = two; i += 2
        else:
            tok = one; i += 1
        if tok in _C:
            if prev_c: out.append("्")
            out.append(_C[tok]); prev_c = True
        elif tok in _M and tok in _V:
            out.append(_M[tok] if prev_c else _V[tok]); prev_c = False
        elif tok in _X:
            out.append(_X[tok]); prev_c = False
        else:
            if prev_c: out.append("्")
            prev_c = False
            out.append(tok)
    if prev_c: out.append("्")
    return "".join(out)


def deva_skeleton(s):
    s = unicodedata.normalize("NFC", s)
    return "".join(ch for ch in s if "ऀ" <= ch <= "ॿ" and ch not in "।॥" and not ("०" <= ch <= "९"))


# ---- Woods 1914 (archive.org ABBYY) ----
WOODS_ID = "yogasystemofpata00wooduoft"
WOODS_DJVU = f"https://archive.org/download/{WOODS_ID}/{WOODS_ID}_djvu.txt"
WOODS_ABBYY = f"https://archive.org/download/{WOODS_ID}/{WOODS_ID}_abbyy.gz"
ROMAN = {1: "i", 2: "ii", 3: "iii", 4: "iv"}


def abbyy_pages(path):
    """Yield (page_no, [ {baseline,l,r,text} ]) with superscript characters (footnote markers) removed."""
    import gzip
    import xml.etree.ElementTree as ET
    pn = 0
    for _ev, el in ET.iterparse(gzip.open(path, "rb"), events=("end",)):
        if el.tag.split("}")[-1] != "page":
            continue
        pn += 1
        lines = []
        for ln in el.iter():
            if ln.tag.split("}")[-1] != "line":
                continue
            txt = []
            for f in ln.iter():
                if f.tag.split("}")[-1] == "formatting":
                    if f.get("superscript") == "true":
                        continue
                    for cp in f.iter():
                        if cp.tag.split("}")[-1] == "charParams":
                            txt.append(cp.text or "")
            lines.append({"bl": int(ln.get("baseline")), "l": int(ln.get("l")), "r": int(ln.get("r")),
                          "text": re.sub(r"\s+", " ", "".join(txt)).strip()})
        lines.sort(key=lambda x: (x["bl"], x["l"]))
        yield pn, lines
        el.clear()
