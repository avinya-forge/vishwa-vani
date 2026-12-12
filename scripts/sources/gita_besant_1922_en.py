"""gita-besant-1922-en: Annie Besant, The Bhagavad-Gita or The Lord's Song, 4th ed., Madras: G. A. Natesan, 1922
(translation first published 1895), as transcribed and proofread on English Wikisource ("Bhagavad-Gita (Besant 4th)").
Usage: python3 -I scripts/sources/gita_besant_1922_en.py [--fetch]

Source numbering: Besant numbers every verse "(n)" at the end of its English text; verse numbers equal the
standard 1..N numbering used by the gold ids. Footnotes (<sup class="reference"> and the references list),
Devanagari blocks (wst-lang), speaker headings, page markers and chapter headings are dropped.
Mapping to gold: a gold range id (e.g. 1_16-18) gets the source verses of its span joined by a space and
carries covers=[range id, member ids]; each later member id that exists as its own gold id gets its own record
containing just that source verse. If Besant merges verses (a single printed number such as "(16-18)" or a
missing number), the record is attached to the first gold id of the merged group with covers.
"""
import os, re, sys, json, html
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *

SID = "gita-besant-1922-en"
BRONZE = os.path.join(ROOT, "data/1-bronze", BOOK, SID)
API = "https://en.wikisource.org/w/api.php?action=parse&page=Bhagavad-Gita_(Besant_4th)/Discourse_%d&prop=text&format=json&formatversion=2"
PAGEURL = "https://en.wikisource.org/wiki/Bhagavad-Gita_(Besant_4th)/Discourse_%d"
VOID = {"br", "link", "meta", "img", "hr", "input"}


class P(HTMLParser):
    """Collects (text, marker) items; text of <p> outside wst-lang/sup-reference/style; marker = floatright number."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []; self.items = []; self.cur = None; self.num = None; self.numbuf = None
    def skip(self):
        return any(s[1] for s in self.stack)
    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br" and self.cur is not None and not self.skip(): self.cur.append(" ")
            return
        a = dict(attrs); cls = a.get("class", "") or ""
        sk = tag == "style" or (tag in ("div", "span") and "wst-lang" in cls.split()) or (tag == "sup" and "reference" in cls.split()) \
             or ("wst-dhr" in cls) or "display:none" in (a.get("style", "") or "").replace(" ", "") or ("ws-pagenum" in cls) or ("ws-noexport" in cls) or tag in ("script",) \
             or (tag == "ol" and "references" in cls) or ("mw-references-wrap" in cls) or ("wst-center" in cls.split())
        fr = tag == "span" and "wst-floatright" in cls
        self.stack.append((tag, sk, fr))
        if tag == "p" and not self.skip(): self.cur = []
        if fr and not any(s[1] for s in self.stack[:-1]): self.numbuf = []
    def handle_endtag(self, tag):
        if tag in VOID or not self.stack: return
        while self.stack and self.stack[-1][0] != tag: self.stack.pop()
        t, sk, fr = self.stack.pop()
        if fr and self.numbuf is not None:
            self.num = "".join(self.numbuf).strip(); self.numbuf = None
        if tag == "p" and self.cur is not None:
            txt = re.sub(r"\s+", " ", "".join(self.cur)).strip()
            self.items.append((txt, self.num)); self.num = None; self.cur = None
    def handle_data(self, d):
        if self.skip(): return
        if self.numbuf is not None: self.numbuf.append(d)
        elif self.cur is not None: self.cur.append(d)


def parse_chapter(ch):
    j = json.load(open(os.path.join(BRONZE, "discourse%02d.json" % ch), encoding="utf8"))
    p = P(); p.feed(j["parse"]["text"])
    out = []; buf = []
    for txt, num in p.items:
        if txt: buf.append(txt)
        if num:
            m = re.fullmatch(r"\(?\s*(\d+(?:\s*[-–,]\s*\d+)*)\s*\)?", num.strip())   # tolerant: one page lacks the closing ")"
            if not m: raise ValueError("odd number %r in ch %d" % (num, ch))
            out.append((m[1], nfc(" ".join(buf).strip()))); buf = []
    leftover = " ".join(buf).strip()
    return out, leftover


# Misnumbered / merged verses in the Wikisource transcription of the 1922 print, identified by comparing the
# English with the Sanskrit verse content (gold `original`):
#  - ch 17: the first printed "(20)" is verse 19 (austerity "under a deluded understanding"); ch 18: the first
#    printed "(15)" is verse 14 ("The body, the actor ..."). Only the number is corrected, never the text.
#  - ch 10: printed "(32)" holds verses 31 and 32 together (printed 31 is absent); ch 11: printed "(9)" holds
#    verses 8 and 9 together (printed 8 is absent). One record is attached to the first gold id with `covers`.
NUMFIX = {(17, "20"): 19, (18, "15"): 14}
MERGED = {(10, 32): (31, 32), (11, 9): (8, 9)}


def main():
    log = []
    if "--fetch" in sys.argv:
        for c in range(1, 19):
            for attempt in range(6):   # Wikimedia rate-limits (429): back off politely and retry
                try:
                    fetch(API % c, os.path.join(BRONZE, "discourse%02d.json" % c), log); break
                except urllib.error.HTTPError as e:
                    if e.code != 429: raise
                    time.sleep(20 * (attempt + 1))
            else:
                raise SystemExit("429 persisted for discourse %d" % c)
            time.sleep(3)
        # fetch() records the API URL; keep a human URL note too
        write_source_files(BRONZE, log)
    gold = gold_ids(); recs = []; notes = []
    for ch in range(1, 19):
        items, left = parse_chapter(ch)
        if left: notes.append("ch %d: unnumbered trailing text dropped: %r" % (ch, left[:80]))
        src = {}; seen = set()
        for n, t in items:
            if (ch, n) in NUMFIX and (ch, n) not in seen:
                seen.add((ch, n)); notes.append("ch %d: first printed (%s) corrected to %d" % (ch, n, NUMFIX[(ch, n)])); n = str(NUMFIX[(ch, n)])
            else:
                seen.add((ch, n))
            nums = [int(x) for x in re.findall(r"\d+", n)]
            if len(nums) > 1 or "-" in n or "–" in n:
                lo, hi = nums[0], nums[-1]
                notes.append("ch %d: printed number %r spans %d-%d" % (ch, n, lo, hi)); key = (lo, hi)
            else:
                key = (nums[0], nums[0])
            if key in src: notes.append("ch %d: duplicate source number %r" % (ch, n))
            src[key] = t
        singles = {k[0]: v for k, v in src.items() if k[0] == k[1]}
        multi = {k: v for k, v in src.items() if k[0] != k[1]}
        mer = {k[1]: v for k, v in MERGED.items() if k[0] == ch}   # printed number -> (first, last)
        for k in [k for k in MERGED if k[0] == ch]:
            singles.pop(k[1], None)
        covered_by_merge = {i for lo, hi in mer.values() for i in range(lo + 1, hi + 1)}
        for gid, a, b, _ in gold[ch]:
            covers = None
            if a in covered_by_merge:
                notes.append("%s has no own record: its text is inside the merged record of the previous verse" % gid); continue
            if a == b and a in [lo for lo, hi in mer.values()]:
                pn = [pn for pn, (lo, hi) in mer.items() if lo == a][0]
                text = src[(pn, pn)]
                covers = ["%s_%d_%d" % (BOOK, ch, i) for i in range(a, mer[pn][1] + 1)]
            elif a == b and a in singles:
                text = singles[a]
            elif a != b and all(i in singles for i in range(a, b + 1)):
                text = " ".join(singles[i] for i in range(a, b + 1))
            else:
                hit = [(k, v) for k, v in multi.items() if k[0] <= a and b <= k[1]]
                if hit: text = hit[0][1]
                else:
                    notes.append("GAP %s: source has no text for verses %d-%d" % (gid, a, b)); continue
            r = {"verse_id": gid, "source_id": SID, "kind": "translation", "lang": "en", "author": "besant",
                 "author_name": "Annie Besant", "work": "The Bhagavad-Gita, or The Lord's Song",
                 "edition": "4th edition, Madras: G. A. Natesan, 1922 (translation first published 1895); Wikisource transcription",
                 "year": 1922, "licence": "public-domain",
                 "source_ref": "Discourse %d, verse%s %s / %s" % (ch, "s" if a != b else "", ("%d-%d" % (a, b)) if a != b else a, PAGEURL % ch),
                 "text": text, "review": "sampled"}
            if covers: r["covers"] = covers
            recs.append(r)
        extra = sorted(set(singles) - set(i for _, a, b, _ in gold[ch] for i in range(a, b + 1)))
        if extra: notes.append("ch %d: source verses with no gold id: %s" % (ch, extra))
    write_jsonl(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), recs)
    json.dump(notes, open("/tmp/besant_notes.json", "w"), indent=1)
    print(len(recs), "records"); print("\n".join(notes))


main()
