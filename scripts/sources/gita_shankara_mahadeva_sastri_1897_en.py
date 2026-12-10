#!/usr/bin/env python3
"""Ingest Shankara's Gita-bhashya in A. Mahadeva Sastri's English translation.

Source scan: archive.org identifier bhagavadgitawith00maharich (2nd ed., Mysore 1901,
"revised and improved, with additional notes"; same text as the 1897 first edition
apart from the added notes).

Usage:  python3 -I scripts/sources/gita_shankara_mahadeva_sastri_1897_en.py [--no-download]

Steps: download djvu OCR text -> data/1-bronze, parse -> data/2-silver/bhagavad-gita/sourced,
write data/sources/<id>.json and data/sources/reports/<id>.md.
Only mechanical clean-up is done: page furniture, footnote blocks, verse (translation)
paragraphs and speaker lines are removed, line-end hyphenation is joined, whitespace is
collapsed.  Wording is never corrected.
"""
import hashlib, json, os, random, re, sys, time, unicodedata, urllib.request
from datetime import datetime, timezone

SOURCE_ID = "gita-shankara-mahadeva-sastri-1897-en"
IA_ID = "bhagavadgitawith00maharich"
URL = f"https://archive.org/download/{IA_ID}/{IA_ID}_djvu.txt"
BOOK = "bhagavad-gita"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BRONZE = os.path.join(ROOT, "data", "1-bronze", BOOK, SOURCE_ID)
RAW = os.path.join(BRONZE, f"{IA_ID}_djvu.txt")
SILVER = os.path.join(ROOT, "data", "2-silver", BOOK, "sourced", f"{SOURCE_ID}.jsonl")
META = os.path.join(ROOT, "data", "sources", f"{SOURCE_ID}.json")
REPORT = os.path.join(ROOT, "data", "sources", "reports", f"{SOURCE_ID}.md")
GOLD = os.path.join(ROOT, "data", "3-gold", BOOK)

EXPECTED = {1:47,2:72,3:43,4:42,5:29,6:47,7:30,8:28,9:34,10:42,11:55,12:20,13:34,
            14:27,15:20,16:24,17:28,18:78}  # Sastri's verse counts (sum 700)
ORD = ["FIRST","SECOND","THIRD","FOURTH","FIFTH","SIXTH","SEVENTH","EIGHTH","NINTH","TENTH",
       "ELEVENTH","TWELFTH","THIRTEENTH","FOURTEENTH","FIFTEENTH","SIXTEENTH","SEVENTEENTH","EIGHTEENTH"]

# ---------------------------------------------------------------- download
def download():
    os.makedirs(BRONZE, exist_ok=True)
    if os.path.exists(RAW):
        return
    req = urllib.request.Request(URL, headers={"User-Agent": "vishwa-vani-ingest/0.1"})
    time.sleep(1)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    open(RAW, "wb").write(data)
    sha = hashlib.sha256(data).hexdigest()
    open(os.path.join(BRONZE, "SOURCE_FILES.txt"), "w").write(
        f"url: {URL}\nretrieved_at: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n"
        f"sha256: {sha}\nbytes: {len(data)}\nfile: {os.path.basename(RAW)}\n")

# ---------------------------------------------------------------- gold lookup
def load_gold():
    ids = {}
    for ch in range(1, 19):
        for v in json.load(open(os.path.join(GOLD, f"bhagavad-gita-chapter-{ch}.json"), encoding="utf-8")):
            ids[(v["chapter"], v["verse"])] = v["id"]
    return ids

def gold_num(ch, n):
    """Sastri verse n of chapter ch -> gold verse number (ch.13: gold counts Arjuna's verse as 1)."""
    return n + 1 if ch == 13 else n

# ---------------------------------------------------------------- page furniture
def is_head(s):
    s = s.strip()
    if not s or len(s) > 80:
        return False
    if re.search(r"\[\s*D\W?[iIl1!][sS5]", s, re.I):
        return True
    if re.search(r"\bf?D[iIl1!][sS5]\.?\s*[IVXlLi1]{1,6}[.,]?\s*$", s) and len(s) < 60:
        return True
    if re.search(r"T[Hh][Ee]\s+\S*[bB]\S{1,3}[aA]\S*[gG]", s) and len(s) < 48 and not re.search(r"[a-z]{11}", s):
        return True
    if re.match(r"^[\dIlOoSgZ\s\-\u2014\u2013^.]{1,16}\S?\s+[A-Z][A-Z\s'.:\-]{8,}\s*\S{0,5}$", s):
        return True
    if re.match(r"^[\dIlOoSgZ]{1,4}$", s):
        return True
    if len(s) < 60 and not re.search(r"[a-z]", s) and len(re.findall(r"[A-Z]", s)) >= 6 and "DISCOURSE" not in s \
            and not re.match(r"^INTRODUCTION", s):
        return True
    if re.match(r"^T[Hh][Ee]\s+\S*[bB]\S{1,3}[aA]\S*[gG]\S*\s*$", s):
        return True
    if re.match(r"^[\w\s\-—–^.,'*]{1,18}[\]J][\s.]+[A-Za-z][A-Za-z\s'.:\-]{3,50}?\s*\S{0,5}$", s) and "]" in s:
        return True
    if re.match(r"^.{1,22}[\]'][\s\W]*[A-Z][A-Z\s'.\-:]{5,}", s) and len(re.findall(r"[a-z]", s)) <= 3 and len(s) < 75:
        return True
    if re.match(r"^INTRODUCTION\S*\s+\S{1,3}$", s) or re.match(r"^\d+\s+INTRODUCTION\S*$", s):
        return True
    if re.match(r"^CONCLUSION", s) or re.match(r"^Introduction\.\]", s):
        return True
    return False

MARK_A = re.compile(r"^\s*[*\u2022+\u2020\u2021\u00a7\u00b6\u2666\u25c6\u25a0]\s")
MARK_B = re.compile(r"^\s*(?:t|I|l|<|\^|\||\|\||'|‘|\.|,)\s{1,3}\S")

def strip_footnotes(page):
    """page: list of lines (no header). Returns (kept, dropped)."""
    n = len(page)
    idx = [i for i, l in enumerate(page) if l.strip()]
    if not idx:
        return page, []
    first, last = idx[0], idx[-1]
    span = last - first + 1
    cut = None
    for i in range(first, last + 1):
        l = page[i]
        if not l.strip():
            continue
        prev_blank = i == first or not page[i - 1].strip()
        if not prev_blank:
            continue
        rel = (i - first) / span
        # a footnote region never contains a verse-number line; reject such candidates
        if any(re.match(r"^\s*[0-9IlOoSgZ]{1,3}(?:\s*[-\u2014\u2013]\s*[0-9IlOoSgZ]{1,3})?\.\s+[A-Z\"'\u201c(]", x) for x in page[i:last + 1]) or \
           any(re.match(r"^\s*\d{1,2}\.\s{2}\S", x) for x in page[i:last + 1]):
            continue
        if MARK_A.match(l) and rel >= 0.15:
            cut = i; break
        if len(l.rstrip()) >= 84 and rel >= 0.1:
            nxt_long = [x for x in page[i + 1:i + 16] if len(x.rstrip()) >= 80]
            if nxt_long:
                cut = i; break
        if MARK_B.match(l) and rel >= 0.45 and (last - i) <= 30:
            cut = i; break
    if cut is None:
        return page, []
    return page[:cut], page[cut:]

# ---------------------------------------------------------------- numbers
CONF = {"I": "1", "l": "1", "i": "1", "!": "1", "g": "9", "q": "9", "S": "8", "O": "0", "o": "0", "Z": "2", "z": "2"}

def norm_tok(t):
    t = t.strip().rstrip(".,;:]")
    if not t or len(t) > 8:
        return None
    out = ""
    for c in t:
        if c.isdigit():
            out += c
        elif c in CONF:
            out += CONF[c]
        elif c in "^■}{'\"•":
            continue
        else:
            return None
    return out or None

VERSE_RE = re.compile(r"^\s*(\S{1,9}?)(?:\s*[-—–]+\s*(\S{1,9}?))?\s*[.,]?\s+(\S.*)$")

def verse_start(line, n):
    """Return (first, last, rest) if line starts verse number n (OCR tolerant)."""
    m = re.match(r"^\s*([^\s.,\-—–]{1,8})(?:\s*[-—–]+\s*([^\s.,\-—–]{1,8}))?\s*[.,]?\s+(\S.*)$", line)
    if not m:
        return None
    a = norm_tok(m.group(1))
    if a is None or int(a) != n:
        return None
    b = norm_tok(m.group(2)) if m.group(2) else None
    last = int(b) if b and int(b) > n else n
    rest = m.group(3)
    c = rest.lstrip()[:1]
    strict = bool(re.match(r"^\s*\d{1,3}(?:\s*[-—–]\s*\d{1,3})?\.\s", line))
    if not (c.isupper() or c in "\"'“‘(«" or strict or c.isdigit()):
        return None
    return n, last, rest

SPEAKER = re.compile(r"^\W*(?:[A-Z][\w;/’']*\s+){0,4}(?:said|says|spoke|asked|replied)\s*[:;.]?\s*$")

def is_speaker(line):
    s = line.strip()
    return bool(SPEAKER.match(s)) and len(s.split()) <= 7

# ---------------------------------------------------------------- text clean
def clean_lines(lines):
    out = []
    for l in lines:
        s = re.sub(r"\s+", " ", l).strip()
        s = " ".join(t for t in s.split(" ") if not (re.fullmatch(r"[*\u2020\u2021\u00a7\u00b6\u2022\u25a0\u2666^]+", t) or
                                                     (re.fullmatch(r"[\u25a0\u2022\u2666*\u2020'\"\u201c\u201d=\-^<>.,:]{2,}", t) and re.search(r"[\u25a0\u2022\u2666]", t))))
        out.append(s)
    return out

def join_block(lines):
    res = ""
    for s in lines:
        if not s:
            continue
        if res.endswith("-") and not res.endswith("--") and len(res) > 1 and res[-2].isalpha() and s[:1].islower():
            res = res[:-1] + s
        else:
            res = (res + " " + s) if res else s
    return unicodedata.normalize("NFC", res)

# ---------------------------------------------------------------- parse
def load_stream(raw_lines):
    """Return list of items ('L', text) / ('B',) page-break markers, from INTRODUCTION to FINIS."""
    start = [i for i, l in enumerate(raw_lines) if l.strip().startswith("INTRODUCTION") and "Naraya" in " ".join(raw_lines[i:i + 6])][0]
    end = [i for i, l in enumerate(raw_lines) if l.strip() == "FINIS."][0]
    body = raw_lines[start:end]
    pages, cur = [], []
    heads = []
    for l in body:
        if is_head(l):
            pages.append(cur); cur = []; heads.append(l)
        elif re.match(r"^\s*[A-Z]+\s+DISCOURSE\.?\s*$", l) and l.split()[0] in ORD:
            pages.append(cur); cur = [l]   # a discourse heading starts a new page chunk
        else:
            cur.append(l)
    pages.append(cur)
    stream, dropped_fn = [], []
    for pi, pg in enumerate(pages):
        kept, dropped = strip_footnotes(pg)
        dropped_fn.append((pi, dropped))
        if pi:
            stream.append(("B", ""))
        for l in kept:
            if l.strip() and not re.search(r"[A-Za-z0-9]", l):
                continue  # ornament / symbol-only line
            stream.append(("L", l))
    return stream, heads, dropped_fn

def split_blocks(items):
    """items -> list of dict(text,lines,pagebreak_before)."""
    blocks, cur, pb = [], [], False
    for it in items:
        if it[0] == "B":
            if cur:
                blocks.append({"lines": cur, "pb": pb}); cur = []
            pb = True
        elif not it[1].strip():
            if cur:
                blocks.append({"lines": cur, "pb": pb}); cur = []; pb = False
        else:
            cur.append(it[1])
    if cur:
        blocks.append({"lines": cur, "pb": pb})
    for b in blocks:
        b["text"] = join_block(clean_lines(b["lines"]))
    return blocks

TERM = re.compile(r"[.?!:;\"'”’)\]—]\s*$")

def parse(raw_lines):
    stream, heads, dropped_fn = load_stream(raw_lines)
    # locate discourse starts in stream
    chap_at = {}
    for i, it in enumerate(stream):
        if it[0] == "L":
            m = re.match(r"^\s*([A-Z]+)\s+DISCOURSE\.?\s*$", it[1])
            if m and m.group(1) in ORD:
                chap_at[ORD.index(m.group(1)) + 1] = i
    assert sorted(chap_at) == list(range(1, 19)), sorted(chap_at)
    intro_items = stream[:chap_at[1]]
    log = {"verse_found": {}, "skipped": [], "notes": []}
    res = {}   # (ch, first) -> dict(last, blocks(list of text), )
    bounds = [chap_at[c] for c in range(1, 19)] + [len(stream)]
    chapters = {}
    for ch in range(1, 19):
        items = stream[bounds[ch - 1] + 1: bounds[ch]]
        # drop chapter subtitle (all-caps lines right after the heading)
        while items and (items[0][0] == "B" or not items[0][1].strip() or
                         (re.sub(r"[^A-Za-z]", "", items[0][1]).isupper() and len(items[0][1].strip()) < 60)):
            items = items[1:]
        chapters[ch] = items
    return intro_items, chapters, log, heads, dropped_fn

GARBLE = re.compile(r"^\s*[\^\u25a0}!\u2022\u00a3'\"\u201c]{0,2}([0-9iIlOoSsZzgqjJyYtT!^\u25a0}\u00a3 ]{0,4})\s?(?:[-\u2014\u2013]\s?[0-9iIlOoSsZzgqjJyYtT]{1,4})?[.,\-]{1,2}\s{1,6}[A-Z\"\u201c'(\\]")

def verse_extent(L, i, first_rest):
    """Index just after the verse (translation) paragraph that starts on line i."""
    buf = [first_rest]
    j = i + 1
    while j < len(L):
        if L[j][0] == "L" and L[j][1].strip():
            buf.append(L[j][1]); j += 1; continue
        k = j
        while k < len(L) and (L[k][0] == "B" or not L[k][1].strip()):
            k += 1
        if k >= len(L):
            return k
        cur_txt = join_block(clean_lines(buf))
        nxt = L[k][1].strip()
        if (not TERM.search(cur_txt) or re.search(r"[.]\s*[\^\*\u2020t]\s*$", cur_txt)) and nxt[:1].islower():
            buf.append(L[k][1]); j = k + 1; continue
        break
    return j

def garbled_candidates(items):
    """Indexes of lines that look like a verse start with an OCR-damaged number."""
    out = []
    for idx, it in enumerate(items):
        if it[0] != "L" or not GARBLE.match(it[1]):
            continue
        if idx and items[idx - 1][0] == "L" and items[idx - 1][1].strip() and not is_speaker(items[idx - 1][1]):
            continue
        tok = GARBLE.match(it[1]).group(1)
        if tok.strip() in ("So", "Is", "It", "Io", "Ts", "Ii", "Zs", "Ss"):
            continue
        if not (re.search(r"[0-9^\u25a0}!\u00a3\u2022]", it[1][:6]) or len(tok.strip()) <= 2):
            continue
        n = 0
        while idx + n < len(items) and items[idx + n][0] == "L" and items[idx + n][1].strip():
            n += 1
        if n <= 10:
            out.append(idx)
    return out

def chapter_records(ch, items, log):
    """Walk lines; split into verses.  Returns list of segs dict(first,last,items); segs[0] is the chapter intro."""
    n = 1
    segs = []
    cur = {"first": 0, "last": 0, "items": []}
    L = items
    i = 0
    while i < len(L):
        it = L[i]
        if it[0] == "L":
            vs = verse_start(it[1], n) if n <= EXPECTED[ch] else None
            d_used = 0
            if not vs and n <= EXPECTED[ch]:
                for d in (1, 2, 3):   # resync after an OCR-damaged number (strict form only)
                    if n + d <= EXPECTED[ch] and re.match(r"^\s*\d{1,3}(?:\s*[-\u2014\u2013]\s*\d{1,3})?[.,]\s+[A-Z\"'\u201c(]", it[1]):
                        vs = verse_start(it[1], n + d)
                        if vs:
                            d_used = d; break
            if vs and d_used:
                cands = garbled_candidates(cur["items"]) if cur["first"] else []
                use = cands[-d_used:] if len(cands) >= 1 else []
                use = use[-d_used:]
                # verse numbers assigned to the candidates (the last len(use) of the skipped numbers)
                skipped_nums = list(range(n, n + d_used))
                assign = skipped_nums[-len(use):] if use else []
                log["notes"].append((ch, skipped_nums, "recovered" if len(use) == d_used else f"recovered {len(use)}/{d_used}"))
                if use:
                    base = cur["items"]
                    first_cut = use[0]
                    head_items = base[:first_cut]
                    pieces = []
                    for u, num in zip(use, assign):
                        nxt_cut = (use[use.index(u) + 1] if use.index(u) + 1 < len(use) else len(base))
                        sub = base[u:nxt_cut]
                        m = GARBLE.match(sub[0][1])
                        rest = sub[0][1][m.end() - 1:]
                        e = verse_extent(sub, 0, rest)
                        pieces.append((num, sub[e:]))
                        log["verse_found"].setdefault(ch, []).append((num, num))
                    cur["items"] = head_items
                    segs.append(cur)
                    for num, its in pieces[:-1]:
                        segs.append({"first": num, "last": num, "items": its})
                    cur = {"first": pieces[-1][0], "last": pieces[-1][0], "items": pieces[-1][1]}
            if vs:
                segs.append(cur)
                cur = {"first": vs[0], "last": vs[1], "items": []}
                log["verse_found"].setdefault(ch, []).append((vs[0], vs[1]))
                i = verse_extent(L, i, vs[2])
                n = vs[1] + 1
                continue
        cur["items"].append(it)
        i += 1
    segs.append(cur)
    return segs

def seg_blocks(seg):
    bl = split_blocks(seg["items"])
    out = []
    for b in bl:
        # merge across page break when previous block unterminated and this starts lowercase
        if out and b["pb"] and not TERM.search(out[-1]["text"]) and b["text"][:1].islower():
            out[-1]["text"] = join_block([out[-1]["text"], b["text"]])
            continue
        out.append(b)
    res = []
    for b in out:
        # drop speaker-only lines inside blocks
        ls = [l for l in b["lines"] if not is_speaker(l)]
        t = join_block(clean_lines(ls)) if len(ls) != len(b["lines"]) else b["text"]
        if t:
            res.append(t)
    return res

LEAD = re.compile(r"[:;]\s*[—\-–]*\s*$|[—\-–]{1,2}\s*$")

def split_trailing(blocks):
    """Move trailing heading / lead-in blocks (they introduce the next verse)."""
    moved = []
    while blocks and len(moved) < 3:
        b = blocks[-1]
        is_head_ = len(b) <= 70 and b[:1].isupper() and b.endswith(".") and "," not in b and ";" not in b and len(b.split()) <= 9
        is_lead = (bool(re.search(r":\s*[\u2014\-\u2013]?\s*[\u2014\-\u2013]?\s*$", b)) and len(b) <= 800) or \
            (len(b) <= 90 and bool(re.search(r"[,:]\s*$", b.rstrip(" ^*"))))
        if is_head_ or is_lead:
            moved.insert(0, blocks.pop())
        else:
            break
    return blocks, moved

# ---------------------------------------------------------------- assemble
def build(raw_lines, gold):
    intro_items, chapters, log, heads, dropped_fn = parse(raw_lines)
    # --- introduction (Shankara's upodghata): drop the running word and the bracketed editor's note
    ib = seg_blocks({"items": intro_items})
    out_intro, in_note = [], False
    for t in ib:
        if t.startswith("INTRODUCTION"):
            t = re.sub(r"^INTRODUCTION\S*\s*", "", t)
            if not t:
                continue
        if not in_note and t.startswith("["):
            in_note = True
        if in_note:
            if t.rstrip().endswith("]"):
                in_note = False
            continue
        out_intro.append(t)
    records = []   # dicts: ch, first, last, blocks
    gaps = []      # (ch, verse, reason)
    discarded = []
    pre_next = []
    for ch in range(1, 19):
        segs = chapter_records(ch, chapters[ch], log)
        found = log["verse_found"].get(ch, [])
        covered = set()
        for a, b in found:
            covered.update(range(a, b + 1))
        for k in range(1, EXPECTED[ch] + 1):
            if k not in covered:
                log["skipped"].append((ch, k))
        missing = {k for k in range(1, EXPECTED[ch] + 1) if k not in covered}
        intro_seg = segs[0]
        verse_segs = segs[1:]
        ch_intro_blocks = seg_blocks(intro_seg)
        for si, seg in enumerate(verse_segs):
            blocks = seg_blocks(seg)
            last_in_chapter = si == len(verse_segs) - 1
            moved = []
            if not last_in_chapter:
                blocks, moved = split_trailing(blocks)
            first = seg["first"]
            if seg["last"] + 1 in missing and not (ch == 1 or (ch == 2 and first <= 10)):
                gaps.append((ch, first, f"OCR lost the number line of verse {seg['last'] + 1}; its verse text and commentary are run together with this verse's commentary and cannot be split without hand repair"))
                gaps.append((ch, seg["last"] + 1, "number line lost in OCR (see previous verse)"))
                pre_next = []
                continue
            if ch == 1 or (ch == 2 and first <= 9):
                discarded.append((ch, first, blocks, moved))
                pre_next = []
                continue
            if ch == 2 and first == 10:
                records.append({"ch": 1, "first": 1, "last": 10, "blocks": out_intro + blocks, "special": True})
                pre_next = moved
                continue
            pre = pre_next
            pre_next = moved
            if first == 1:
                pre = ch_intro_blocks + pre
            allb = pre + blocks
            if not blocks:
                gaps.append((ch, first, "no commentary text in source between this verse and the next (only headings/lead-ins, if any)"))
                continue
            records.append({"ch": ch, "first": first, "last": seg["last"], "blocks": allb})
        pre_next = []
    return records, gaps, log, discarded, heads, dropped_fn

SYM = re.compile(r"[\^|<>{}~=\u00ab\u00bb\\@#]|[^\x00-\x7f\u2014\u2013\u2018\u2019\u201c\u201d\u2022\u25a0]|[A-Za-z][0-9]|[0-9][A-Za-z]")
_WORDS = None

def _words():
    global _WORDS
    if _WORDS is None:
        _WORDS = set()
        for f in ("/usr/share/dict/american-english", "/usr/share/dict/british-english"):
            if os.path.exists(f):
                _WORDS |= {w.strip().lower() for w in open(f, encoding="utf-8", errors="ignore")}
    return _WORDS

def sym_frac(t):
    tk = t.split()
    return sum(1 for w in tk if SYM.search(w)) / max(1, len(tk))

def oov_frac(t):
    W = _words()
    toks = [re.sub(r"^[^A-Za-z]+|[^A-Za-z]+$", "", w).lower() for w in t.split()]
    toks = [w for w in toks if len(w) >= 3]
    return sum(1 for w in toks if w not in W and w.rstrip("s") not in W) / len(toks) if toks else 0.0

def unreadable(blocks):
    """True when the record contains a page the OCR could not read (gibberish blocks)."""
    if any(len(b) >= 120 and sym_frac(b) >= 0.4 for b in blocks):
        return True
    return sum(1 for b in blocks if 10 <= len(b) <= 70 and oov_frac(b) >= 0.6 and sym_frac(b) >= 0.15) >= 2

def to_silver(records, gold, gaps):
    recs, ids_seen = [], set()
    for r in records:
        ch, a, b = r["ch"], r["first"], r["last"]
        if not r.get("special") and unreadable(r["blocks"]):
            for k in range(a, b + 1):
                gaps.append((ch, k, "OCR unreadable (gibberish page); record withheld"))
            continue
        if r.get("special"):
            gids = [gold[(1, k)] for k in range(1, 48)] + [gold[(2, k)] for k in range(1, 11)]
            vid, ref = gids[0], "Introduction + ch. I-II v. 10 (Shankara covers 1.1-2.10 together)"
        else:
            gids = []
            for k in range(a, b + 1):
                g = gold.get((ch, gold_num(ch, k)))
                if g is None:
                    gaps.append((ch, k, "verse has no gold id (gold chapter 13 stops at 34 in the 35-verse numbering)"))
                else:
                    gids.append(g)
            if not gids:
                continue
            if gold.get((ch, gold_num(ch, a))) is None:
                gaps.append((ch, a, "commentary dropped: first verse of its group has no gold id"))
                continue
            vid = gids[0]
            ref = f"ch. {ch} v. {a}" + (f"-{b}" if b != a else "")
        if vid in ids_seen:
            raise SystemExit("duplicate " + vid)
        ids_seen.add(vid)
        rec = {"verse_id": vid, "source_id": SOURCE_ID, "kind": "commentary", "lang": "en",
               "author": "adi-shankara", "author_name": "Adi Shankaracharya",
               "translator_or_editor": "A. Mahadeva Sastri",
               "work": "The Bhagavad-Gita with the Commentary of Sri Sankaracharya",
               "edition": "2nd edition, revised, Mysore 1901 (first edition 1897)", "year": 1901,
               "licence": "public-domain",
               "source_ref": f"{ref} / https://archive.org/details/{IA_ID} (djvu OCR text)",
               "text": "\n\n".join(r["blocks"]), "review": "sampled"}
        if len(gids) > 1:
            rec["covers"] = gids
        recs.append(rec)
    return recs

def ocr_stats(recs):
    nonascii = sum(1 for r in recs if re.search(r"[^\x00-\x7f\u2014\u2013\u2018\u2019\u201c\u201d]", r["text"]))
    inword = sum(1 for r in recs if re.search(r"[A-Za-z][/;\u00ab\u00bb^<>|\\=][A-Za-z]", r["text"]))
    sym = sum(1 for r in recs if sym_frac(r["text"]) >= 0.05)
    return nonascii, inword, sym

def write_outputs(recs, gaps, gold, log, raw_sha, raw_bytes, retrieved):
    ids_by_chnum = {}
    for (c, n), gid in gold.items():
        ids_by_chnum[(c, n)] = gid
    # verse status table (Sastri numbering)
    status = {}
    for r in recs:
        for gid in r.get("covers", [r["verse_id"]]):
            status[gid] = r["verse_id"]
    cov_by_ch = {c: 0 for c in range(1, 19)}
    gap_rows = []
    gap_set = {}
    for ch, k, why in gaps:
        gap_set[(ch, k)] = why
    for ch in range(1, 19):
        for k in range(1, EXPECTED[ch] + 1):
            if ch <= 2 and (ch, k) <= (2, 10):
                cov_by_ch[ch] += 1
                continue
            gid = gold.get((ch, gold_num(ch, k)))
            if gid in status:
                cov_by_ch[ch] += 1
            elif (ch, k) in gap_set or gid is None:
                gap_rows.append((ch, k, gid, gap_set.get((ch, k), "no gold id")))
            else:
                gap_rows.append((ch, k, gid, "part of a Sastri verse group whose first verse has no usable commentary record"))
    # checks
    problems = []
    seen = set()
    gold_ids = set(gold.values())
    for r in recs:
        if r["verse_id"] not in gold_ids:
            problems.append("id not in gold: " + r["verse_id"])
        key = (r["verse_id"], r["source_id"])
        if key in seen:
            problems.append("duplicate " + str(key))
        seen.add(key)
        for c in r.get("covers", []):
            if c not in gold_ids:
                problems.append("covers id not in gold: " + c)
    texts = {}
    for r in recs:
        texts.setdefault(r["text"], []).append(r["verse_id"])
    dup_text = [v for v in texts.values() if len(v) > 1]
    na, iw, sy = ocr_stats(recs)
    per_ch = {}
    for r in recs:
        c = int(r["verse_id"].split("_")[1])
        d = per_ch.setdefault(c, [0, 0, 0, 0])
        d[0] += 1
        d[1] += 1 if re.search(r"[^\x00-\x7f\u2014\u2013\u2018\u2019\u201c\u201d]", r["text"]) else 0
        d[2] += 1 if re.search(r"[A-Za-z][/;\u00ab\u00bb^<>|\\=][A-Za-z]", r["text"]) else 0
        d[3] += len(r["text"])
    n = len(recs)
    total_expected = sum(EXPECTED.values())
    total_cov = sum(cov_by_ch.values())
    meta = {"source_id": SOURCE_ID, "book": BOOK, "kind": "commentary", "lang": "en",
            "author": "Adi Shankaracharya (Sankara Bhashya on the Bhagavad-Gita)",
            "work": "The Bhagavad-Gita with the Commentary of Sri Sankaracharya",
            "edition": "Second edition, revised and improved with additional notes, Mysore, G. T. A. Printing Works, 1901 (first edition 1897); scan archive.org bhagavadgitawith00maharich",
            "translator_or_editor": "A. Mahadeva Sastri", "year": 1901,
            "licence": "public-domain",
            "licence_evidence": "Published Mysore 1901 (first edition 1897); translator Alladi Mahadeva Sastri died 1926 (archive.org metadata 'd. 1926?'); Shankara lived c. 8th century. Public domain (published before 1931; life+70 expired).",
            "urls": [f"https://archive.org/details/{IA_ID}", URL],
            "retrieved_at": retrieved, "parser": "scripts/sources/gita_shankara_mahadeva_sastri_1897_en.py",
            "coverage": {"expected": total_expected, "records": n, "verses_covered": total_cov,
                         "gaps": [f"{gid or 'ch%d_v%d (no gold id)' % (c, k)}: {why}" for c, k, gid, why in gap_rows]}}
    os.makedirs(os.path.dirname(META), exist_ok=True)
    json.dump(meta, open(META, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    rnd = random.Random(1897)
    sample = rnd.sample(recs, 10)
    L = []
    L.append(f"# {SOURCE_ID}\n")
    L.append("Shankara's Gita-bhashya in English, translated by A. Mahadeva Sastri. Scan: archive.org `bhagavadgitawith00maharich` (2nd edition, Mysore 1901 = the 1897 translation, revised, with additional notes; the 1897 first edition was not found as a separate full-text scan). OCR text: `data/1-bronze/bhagavad-gita/%s/bhagavadgitawith00maharich_djvu.txt` (sha256 `%s`, %d bytes, retrieved %s).\n" % (SOURCE_ID, raw_sha, raw_bytes, retrieved))
    L.append("## What a record is\n- One record per Sastri verse (or verse group) that has commentary, attached to the first verse of the group with `covers` for groups. Text = Sastri's printed commentary paragraphs after the verse, including his section headings and the bracketed notes quoting Anandagiri (A.), joined with blank lines. The English rendering of the verse itself, speaker lines, running heads, page numbers and footnote blocks are removed.\n- Section headings and short lead-ins ('Moreover,', '... in the following words :') that sit immediately before a verse are attached to that verse's record, not the preceding one.\n- 1.1-2.10: Shankara comments on these together (introduction + the passage after 2.10). One record at `bhagavad-gita_1_1` with `covers` = all 57 gold ids 1.1-2.10 (the Introduction up to the bracketed editor's note excluded, the 'twofold Vedic religion' ... 'Hence my attempt to explain it' + 'Self-knowledge alone eradicates misery' ... up to the lead-in for 2.11).\n")
    L.append("## Verse numbering\n- Gold chapters match Sastri's verse counts (47,72,43,...,78) except **chapter 13**: gold uses the 35-verse numbering in which Arjuna's opening verse is 13.1 (`13_1-2`), so Sastri 13.n maps to gold 13.(n+1) for n = 1..33. Sastri 13.34 would be gold 13.35 which does not exist in gold -> gap, owner decision needed (gold ch. 13 lacks its last verse).\n- Gold ids that are ranges (e.g. `13_6-7`, `2_42-43`) are looked up by their `verse` field. Sastri's own verse groups (e.g. 20-22) are attached to the first verse with `covers`.\n- Gold `13_1-2` (Arjuna's question, not in Shankara's text) has no commentary: gap.\n")
    L.append("## Counts per chapter (Sastri verse numbering)\n\n| ch | verses expected | verses covered by a record | records | records with non-ASCII | records with in-word junk | chars |\n|---|---|---|---|---|---|---|")
    for c in range(1, 19):
        d = per_ch.get(c, [0, 0, 0, 0])
        L.append(f"| {c} | {EXPECTED[c]} | {cov_by_ch[c]} | {d[0]} | {d[1]} | {d[2]} | {d[3]} |")
    L.append(f"| total | {total_expected} | {total_cov} | {n} | {na} | {iw} | |\n")
    L.append("## Gaps (gold id, reason)\n")
    for c, k, gid, why in gap_rows:
        L.append(f"- {c}.{k} (Sastri) {gid or 'no gold id'}: {why}")
    L.append("\n## OCR quality\n")
    L.append(f"- Records with non-ASCII junk characters (excluding dashes/curly quotes): {na}/{n} = {100*na/n:.1f}%.")
    L.append(f"- Records with in-word symbol junk (e.g. `Dhritarash/ra`, `Kshetraj;/a`, `Pra^kriti`): {iw}/{n} = {100*iw/n:.1f}%.")
    L.append(f"- Records with >= 5% of tokens containing symbol/digit-in-word characters: {sy}/{n} = {100*sy/n:.1f}%.")
    L.append("- The OCR renders Sanskrit diacritics as ASCII junk (`/`, `;`, `«`, `?`) and sometimes drops or garbles verse numbers; text was NOT corrected. Inline footnote-call marks made of `■`, `•`, `'` runs were deleted; stray letters used as marks (`f`, `t`, `I`) were left.")
    L.append("- Known leaks: a few footnote lines were not detected (e.g. 3_1 `Vide ii. 4y — (A)`, 9_23, 10_24, 13_3 `... devoid of attributes. — (A.)`); running-head fragments such as `KARMA-VOGA.` survive in a few records. Bracketed `[... — (A)]` notes in 13_3 are inline text of the translation, not footnotes. Some chapter-opening pages (ch. 13 first page) are garbled but kept.")
    L.append("- Records withheld as unreadable pages: " + ", ".join(f"{c}.{k}" for c, k, g, w in gap_rows if 'unreadable' in w))
    L.append("\n## Self-checks\n")
    L.append(f"- every verse_id/covers id exists in gold: {'PASS' if not problems else 'FAIL ' + str(problems[:5])}")
    L.append(f"- no duplicate (verse_id, source_id): {'PASS' if not any('duplicate' in x for x in problems) else 'FAIL'}")
    L.append(f"- verses with identical text across different records: {len(dup_text)} groups {dup_text[:5]}")
    L.append("- spot-check (manual, 10 Dec 2026): the archive.org PDF of the same scan was rendered to page images (`pdftoppm`) and read against 5 records: 1_1 (Introduction p. 1, opening verse + editor's bracketed note correctly excluded), 2_39 (p. 49, heading 'Yoga.' + intro paragraph), 8_26 (p. 213, incl. 'By the one : by the bright one.'; trailing heading 'Excellence of Yoga.' + lead-in stay at the end of this record rather than moving to 8_27 because the OCR lost the colon), 12_3-4 (p. 267), 18_47 (p. 430, lead-in 'Such being the case, therefore,' kept with v. 47). Text matched the page images apart from OCR noise.")
    L.append("\n## 10 random records (seed 1897)\n\nverse_id | first 200 chars | source_ref\n")
    for r in sample:
        L.append(f"- {r['verse_id']} | {r['text'][:200].replace(chr(10), ' / ')} | {r['source_ref']}")
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    open(REPORT, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return problems, dup_text, na, iw, n

def main():
    if "--no-download" not in sys.argv:
        download()
    rawb = open(RAW, "rb").read()
    raw = rawb.decode("utf-8").split("\n")
    gold = load_gold()
    records, gaps, log, discarded, heads, dropped_fn = build(raw, gold)
    recs = to_silver(records, gold, gaps)
    os.makedirs(os.path.dirname(SILVER), exist_ok=True)
    with open(SILVER, "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    sf = os.path.join(BRONZE, "SOURCE_FILES.txt")
    retrieved = "2026-12-10T00:00:00Z"
    if os.path.exists(sf):
        m = re.search(r"retrieved_at: (\S+)", open(sf).read())
        retrieved = m.group(1) if m else retrieved
    problems, dup_text, na, iw, n = write_outputs(recs, gaps, gold, log, hashlib.sha256(rawb).hexdigest(), len(rawb), retrieved)
    print(n, "records; problems:", problems, "; dup-text groups:", len(dup_text), "; non-ascii", na, "; in-word junk", iw)

if __name__ == "__main__":
    main()
