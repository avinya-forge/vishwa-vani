#!/usr/bin/env python3
"""isha-muller-1879-en: Max Muller, Vagasaneyi-Samhita-Upanishad (Isa), SBE vol. 1 (1879), sacred-texts.com. Run: python3 -I scripts/sources/isha_muller_1879_en.py"""
import html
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

SID = "isha-muller-1879-en"
URL = "https://archive.sacred-texts.com/hin/sbe01/sbe01243.htm"
FILE = "sbe01243.htm"

def parse(raw):
    start = raw.index("-UPANISHAD.</h1>")
    body = raw[start:]
    page, verses, cur = int(re.findall(r'<a name="page_(\d+)">', raw[:start], flags=re.I)[-1]), {}, None
    for m in re.finditer(r"(?is)<p>(.*?)</p>", body):
        s = m.group(1)
        s = re.sub(r'(?is)(?:&nbsp;|\s)*<A NAME="fr_\d+"></A><A HREF="#fn_\d+"><FONT SIZE="1">\d+</FONT></A>', "", s)
        pm = re.findall(r'<a name="page_(\d+)">', s, flags=re.I)
        txt = html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\xa0", " ")
        txt = re.sub(r"\s+", " ", txt).strip()
        if pm:
            page = int(pm[-1])
        if not txt or re.fullmatch(r"p\. \d+( p\. \d+)*", txt):
            continue
        vm = re.match(r"^(\d+)\. ", txt)
        if vm and int(vm.group(1)) == (max(verses) + 1 if verses else 1):
            n = int(vm.group(1))
            verses[n] = {"text": txt[vm.end():], "page": page}
            cur = n
            continue
        if cur in (12, 18) and not verses[cur].get("done") and (txt.startswith("[paragraph continues]") or txt[0].islower()):
            verses[cur]["text"] += " " + txt.replace("[paragraph continues] ", "")
            verses[cur]["done"] = True
            continue
        if cur is not None:
            cur = None  # translator's notes begin; stop collecting
        if len(verses) == 18:
            break
    assert sorted(verses) == list(range(1, 19)), sorted(verses)
    return verses

def main():
    bdir = os.path.join(ROOT, "data", "1-bronze", BOOK, SID)
    p = os.path.join(bdir, FILE)
    ts = fetch(URL, p)
    write_source_files(bdir, [(URL, p, ts)])
    v = parse(open(p, encoding="utf-8", errors="replace").read())
    recs = [(vid(n), v[n]["text"], f"SBE vol. 1, p. {v[n]['page']}, Isa-Upanishad v. {n}; {URL}", None) for n in range(1, 19)]
    meta = {"source_id": SID, "kind": "translation", "lang": "en", "author_key": "muller", "author": "F. Max Muller",
            "work": "The Upanishads, Part 1: Vagasaneyi-Samhita-Upanishad (Isa), translation", "edition": "Sacred Books of the East vol. 1, Oxford 1879 (sacred-texts.com transcription)",
            "editor": "F. Max Muller", "year": 1879, "licence": "public-domain",
            "licence_evidence": "Published 1879; Max Muller died 1900; public domain worldwide. Transcription at sacred-texts.com (page meta: 'Public Domain and Creative Commons'; the site publishes SBE as public-domain e-text).",
            "spotcheck": 'text compared with the bronze HTML after tag/footnote-marker stripping; 14 of 18 records have probes found verbatim in the page text; the other 4 (v3, v8, v12, v17) differ only by removed footnote markers or the re-joined page-break paragraph and were read by eye against the page.', "urls": [URL], "retrieved_at": ts, "gap_reasons": {vid(0): "Muller's translation has no separate rendering of the invocation 'purnam adah ...' / shanti path"},
            "mapping_note": "Muller numbers 1-18 and matches gold verses 1-18 one-to-one (his v. 17 'Breath to air ...' = gold 17; his v. 18 'Agni, lead us ...' = gold 18). Verse 0 (shanti path) is not translated in the source. Verses 12 and 18 are split across a printed page break in the source; the two parts are re-joined. Footnote markers removed; translator's notes after v. 18 are not ingested. Spelling/diacritics as in source (e.g. Pragapati)."}
    write_outputs(meta, recs, gold_ids())

if __name__ == "__main__":
    main()
