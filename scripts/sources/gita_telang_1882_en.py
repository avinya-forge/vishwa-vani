"""gita-telang-1882-en: K. T. Telang, SBE vol. 8 (1882), from sacred-texts archive pages sbe0803..sbe0820.
Usage: python3 -I scripts/sources/gita_telang_1882_en.py [--fetch]

FINDING: Telang's text on these pages carries NO verse numbers (continuous prose; only page markers
and centred speaker headings such as "Sanjaya said:").  Per-verse splitting would be guesswork, so the
only boundaries used are the printed speaker headings.  Each speaker section becomes ONE record
attached to the first gold id of the section, with `covers` listing every gold id of the section.
The verse range of a section is taken from the speaker lines (...उवाच) of the Sanskrit e-text
(gita-verse-text-sa); sections are accepted only when the sequence of speakers in Telang equals the
sequence in the Sanskrit.  Otherwise the whole chapter becomes one group (fallback, reported).

Chapter XIII: Telang (34 verses) omits Arjuna's opening question (source 13.1); his first section
("The Deity said") begins at source 13.2.  Gold ch13 ids are 13_1-2, 13_2, 13_3 ... 13_34 and equal
source verse numbers (gold lacks source 13.35, the last verse), so Telang's final section ends at
source 13.35 which has no gold id: the section covers gold 13_2..13_34 only and the 13.35 part
of the text is stored inside that record (listed in the report).
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from gita_common import *
import gita_verse_text_sa as SA

SID = "gita-telang-1882-en"
BRONZE = os.path.join(ROOT, "data/1-bronze", BOOK, SID)
BASE = "https://archive.sacred-texts.com/hin/sbe08/"
PAGES = {c: "sbe08%02d.htm" % (c + 2) for c in range(1, 19)}


def spk_name(s):
    for k, n in (("धृतराष्ट्र", "Dhritarashtra"), ("सञ्जय", "Sanjaya"), ("संजय", "Sanjaya"),
                 ("अर्जुन", "Arguna"), ("भगवान", "Deity")):
        if k in s:
            return n
    raise ValueError("unknown speaker " + s)


def tel_name(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s)).lower()
    if "dhri" in s or "dhritar" in s or "tarâsh" in s: return "Dhritarashtra"
    if "sa" in s and "gaya" in s: return "Sanjaya"
    if "ar" in s and "guna" in s: return "Arguna"
    if "deity" in s: return "Deity"
    raise ValueError("unknown heading " + s)


def clean(frag):
    frag = re.sub(r'(?:&nbsp;)?<A NAME="fr_\d+"></A><A HREF="#fn_\d+"><FONT SIZE="1">\d+</FONT></A>', "", frag)
    frag = re.sub(r"<[^>]+>", "", frag)
    frag = html.unescape(frag).replace("\xa0", " ")
    return nfc(re.sub(r"\s+", " ", frag).strip())


def parse_page(ch):
    t = open(os.path.join(BRONZE, PAGES[ch]), encoding="utf8").read()
    t = t[t.find("<BODY>"):]
    t = t[:t.find('<H3 ALIGN="CENTER">Footnotes')]
    first = re.search(r'NAME="page_(\d+)"', t)
    first_h = t.find("CHAPTER")
    # text starts on the page before the first page marker unless the marker precedes the heading (ch I)
    page = int(first[1]) if first and first.start() < first_h else (int(first[1]) - 1 if first else None)
    secs = []
    for m in re.finditer(r'<P(?: ALIGN="CENTER")?>(.*?)</P>', t, flags=re.S):
        raw, centred = m.group(1), m.group(0).startswith('<P ALIGN="CENTER">')
        pm = re.search(r'NAME="page_(\d+)"', raw)
        if pm:
            page = int(pm[1]); continue
        txt = clean(raw)
        if not txt:
            continue
        if centred and txt.lower().rstrip(":").endswith("said"):
            secs.append({"speaker": tel_name(raw), "text": [], "pages": [page]})
        else:
            if not secs:   # chapter printed without any speaker heading (ch IX, XVI)
                secs.append({"speaker": "?", "text": [], "pages": [page]})
            secs[-1]["text"].append(txt)
            if page not in secs[-1]["pages"]: secs[-1]["pages"].append(page)
    for s in secs:
        s["text"] = " ".join(s["text"])
    return secs


def sa_sections(ch, verses, rows):
    """Speaker sections of the Sanskrit chapter: [(speaker, first_v, last_v)]"""
    secs = []
    last = max(v for (c, v) in verses if c == ch)
    for v in range(1, last + 1):
        first = verses[(ch, v)].split("\n")[0]
        if SA.SPEAKER.search(first):
            secs.append([spk_name(first), v, v])
        elif secs:
            secs[-1][2] = v
        # verses before the first speaker line cannot occur (ch starts with a speaker line)
    for i in range(len(secs) - 1):
        secs[i][2] = secs[i + 1][1] - 1
    if secs: secs[-1][2] = last
    return secs


def main():
    if "--fetch" in sys.argv:
        log = []
        for c in range(1, 19):
            fetch(BASE + PAGES[c], os.path.join(BRONZE, PAGES[c]), log)
        write_source_files(BRONZE, log)
    verses = SA.parse_source()
    gold = gold_ids()
    recs, notes = [], []
    for ch in range(1, 19):
        tel = parse_page(ch)
        sa = sa_sections(ch, verses, gold[ch])
        tn = [s["speaker"] for s in tel]
        sn = [s[0] for s in sa]
        mode = "speaker-sections"
        if ch == 13 and sn[:1] == ["Arguna"] and tn == sn[1:]:
            sa = sa[1:]; sn = sn[1:]; notes.append("ch13: Telang has no Arjuna question; section 1 starts at source 13.2")
        if tn and tn[0] == "?" and sn and tn[1:] == sn[1:]:   # first section printed without heading (ch IX, X, XVI)
            tel[0]["speaker"] = sn[0]
            tn = [s["speaker"] for s in tel]
        if tn != sn:
            # no printed headings (or mismatch): single Telang block -> whole chapter
            if tn != sn:
                mode = "whole-chapter-fallback"
                notes.append("ch%d: speaker sequence differs Telang=%s Sanskrit=%s" % (ch, tn, sn))
        if mode == "whole-chapter-fallback":
            if not tel:
                raise SystemExit("ch %d: no Telang text" % ch)
            groups = [(" ".join(s["text"] for s in tel), 1, gold[ch][-1][2],
                       sorted({p for s in tel for p in s["pages"] if p}), "whole chapter")]
        else:
            groups = [(s["text"], a[1], a[2], [p for p in s["pages"] if p], s["speaker"] + " said")
                      for s, a in zip(tel, sa)]
        for text, a, b, pages, label in groups:
            ids = [r[0] for r in gold[ch] if r[1] >= a and r[2] <= b]
            if not ids:
                notes.append("ch%d %d-%d: no gold id" % (ch, a, b)); continue
            rec = {"verse_id": ids[0], "source_id": SID, "kind": "translation", "lang": "en",
                   "author": "telang", "author_name": "K. T. Telang",
                   "work": "The Bhagavadgita (translation)",
                   "edition": "Sacred Books of the East vol. 8, Oxford 1882", "year": 1882,
                   "licence": "public-domain",
                   "source_ref": "%s%s pp. %s / ch. %d, section \"%s\" (source verses %d-%d, bounded by speaker headings; Telang prints no verse numbers)" % (
                       BASE, PAGES[ch], "-".join(map(str, sorted({pages[0], pages[-1]}))) if pages else "?", ch, label, a, b),
                   "text": text, "review": "sampled"}
            if len(ids) > 1:
                rec["covers"] = ids
            recs.append(rec)
    write_jsonl(os.path.join(ROOT, "data/2-silver", BOOK, "sourced", SID + ".jsonl"), recs)
    nc = sum(len(r.get("covers", [r["verse_id"]])) for r in recs)
    print("records", len(recs), "gold ids covered", nc)
    print("\n".join(notes))


if __name__ == "__main__":
    main()
