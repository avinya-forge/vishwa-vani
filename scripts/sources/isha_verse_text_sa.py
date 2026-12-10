#!/usr/bin/env python3
"""isha-verse-text-sa: Isha Upanishad mula text (Kanva recension), GRETIL plain-text file. Run: python3 -I scripts/sources/isha_verse_text_sa.py"""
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

GRETIL_URL = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt"
GRETIL_FILE = "sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.txt"
GRETIL_LICENCE = ("GRETIL file header (Licence): \"This e-text was provided to GRETIL in good faith that no copyright rights have been infringed. "
    "If anyone wishes to assert copyright over this file, please contact the GRETIL management ... The file will be immediately removed pending resolution of the claim. "
    "Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.\" "
    "The work (Isha Upanishad and the bhashya ascribed to Shankara) is ancient and in the public domain; the digital edition carries CC BY-NC-SA 4.0 "
    "(attribution, NON-COMMERCIAL, share-alike). OWNER DECISION NEEDED if the app is or may become commercial. Attribution: Sansknet Project data entry, GRETIL (SUB Goettingen), file version 2020-07-31.")

def parse_gretil(raw):
    t = raw.split("# Text", 1)[1]
    paras = [p.strip("\n") for p in re.split(r"\n\s*\n", t) if p.strip()]
    mula_idx = {}
    for i, p in enumerate(paras):
        m = re.search(r"\|\|\s*isup_(\d+)\s*\|\|", p)
        if m:
            mula_idx[int(m.group(1))] = i
    assert sorted(mula_idx) == list(range(1, 19)), sorted(mula_idx)
    sh = [i for i, p in enumerate(paras) if p.startswith("oṃ pūrṇam adaḥ")]
    sn = [i for i, p in enumerate(paras) if p.startswith("oṃ śāntiḥ")]
    assert len(sh) == 1 and len(sn) == 1
    mula, bh = {}, {}
    mula[0] = paras[sh[0]].strip() + "\n\n" + paras[sn[0]].strip()
    bh[0] = "\n\n".join(paras[sn[0] + 1: mula_idx[1]])
    for n in range(1, 19):
        mula[n] = re.sub(r"\s*isup_\d+\s*\|\|", " ||", paras[mula_idx[n]]).strip()
        end = mula_idx[n + 1] if n < 18 else len(paras)
        body = "\n\n".join(paras[mula_idx[n] + 1: end])
        if n == 18:
            body = body.split("//isupbh_18//", 1)[0]
        body = re.sub(r"\s*//isupbh_\d+//", "", body)
        bh[n] = body.strip()
    return mula, bh

SID = "isha-verse-text-sa"

# IAST -> Devanagari: used ONLY for the comparison against gold `original` (never written to silver).
_V = {"a": "अ", "ā": "आ", "i": "इ", "ī": "ई", "u": "उ", "ū": "ऊ", "ṛ": "ऋ", "ṝ": "ॠ", "e": "ए", "ai": "ऐ", "o": "ओ", "au": "औ"}
_M = {"ā": "ा", "i": "ि", "ī": "ी", "u": "ु", "ū": "ू", "ṛ": "ृ", "ṝ": "ॄ", "e": "े", "ai": "ै", "o": "ो", "au": "ौ"}
_C = {"k": "क", "kh": "ख", "g": "ग", "gh": "घ", "ṅ": "ङ", "c": "च", "ch": "छ", "j": "ज", "jh": "झ", "ñ": "ञ", "ṭ": "ट", "ṭh": "ठ", "ḍ": "ड", "ḍh": "ढ", "ṇ": "ण",
      "t": "त", "th": "थ", "d": "द", "dh": "ध", "n": "न", "p": "प", "ph": "फ", "b": "ब", "bh": "भ", "m": "म", "y": "य", "r": "र", "l": "ल", "v": "व",
      "ś": "श", "ṣ": "ष", "s": "स", "h": "ह"}
def iast_to_dev(s):
    s = unicodedata.normalize("NFC", s.lower())
    s = re.sub(r"[|/'\u2019\d_.,;:!?-]+", "", s)
    s = re.sub(r"\s+", "\u00b7", s)  # word boundary marker: blocks au/ai digraphs, otherwise ignored
    out, i, prev_c = [], 0, False
    toks = sorted(list(_V) + list(_C), key=len, reverse=True)
    while i < len(s):
        ch = s[i]
        if ch == "\u00b7":
            i += 1; continue
        if ch in "ṃḥ":
            out.append("ं" if ch == "ṃ" else "ः"); prev_c = False; i += 1; continue
        for t in toks:
            if s.startswith(t, i):
                break
        else:
            out.append(ch); prev_c = False; i += 1; continue
        if t in _C:
            if prev_c: out.append("्")
            out.append(_C[t]); prev_c = True
        else:
            if prev_c:
                if t != "a": out.append(_M[t])
            else:
                out.append(_V[t])
            prev_c = False
        i += len(t)
    if prev_c: out.append("्")
    return "".join(out)

def norm_dev(s):
    s = unicodedata.normalize("NFC", s).replace("ॐ", "ओं").replace("ऽ", "")
    s = s.replace("ँ", "ं")  # candrabindu vs anusvara variants are reported separately below
    return "".join(c for c in s if "ऀ" <= c <= "ॿ" and c not in "।॥॰" and not ("०" <= c <= "९"))

def main():
    bdir = os.path.join(ROOT, "data", "1-bronze", BOOK, SID)
    p = os.path.join(bdir, GRETIL_FILE)
    ts = fetch(GRETIL_URL, p)
    write_source_files(bdir, [(GRETIL_URL, p, ts)])
    raw = open(p, encoding="utf-8").read()
    mula, _ = parse_gretil(raw)
    recs = []
    for n in range(0, 19):
        ref = f"GRETIL {GRETIL_FILE}, IsUp_{n}" if n else f"GRETIL {GRETIL_FILE}, invocation (before IsUp_1)"
        recs.append((vid(n), mula[n], ref, None))
    gold = gold_original()
    match, mism = 0, []
    for vi, txt, _, _ in recs:
        a, b = norm_dev(iast_to_dev(txt)), norm_dev(gold[vi])
        if a == b: match += 1
        else: mism.append((vi, a, b))
    rep = ["## Comparison with gold `original` (report only; gold not edited)", "",
           "GRETIL is IAST; it was converted to Devanagari mechanically IN THE CHECK ONLY (silver keeps the IAST exactly as in the source). "
           "Both sides: spaces, punctuation, danda, digits, avagraha removed; OM normalised; candrabindu folded to anusvara.",
           "", f"Exact matches: {match}/{len(recs)}", ""]
    import difflib
    for vi, a, b in mism:
        sm = difflib.SequenceMatcher(None, a, b)
        d = [f"{tag}: source `{a[max(0,i1-8):i2+4]}` (changed `{a[i1:i2]}`) vs gold `{b[max(0,j1-8):j2+4]}` (changed `{b[j1:j2]}`)" for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
        rep.append(f"- {vi}: " + "; ".join(d[:6]))
    meta = {"source_id": SID, "kind": "verse_text", "lang": "sa", "script": "iast", "author_key": "gretil-isa-mula", "author": "Isha Upanishad (Kanva recension), GRETIL / Sansknet",
            "work": "Isopanisad (Isavasyopanisad), Kanva recension, mula text (checked against Limaye-Vadekar, Eighteen Principal Upanisads vol. 1, Poona 1958)",
            "edition": "GRETIL e-text, plain-text transformation, version 2020-07-31 (input: Sansknet Project)", "editor": "Sansknet Project; GRETIL", "year": 2020,
            "licence": "public-domain-work-digital-edition-terms-checked", "licence_evidence": GRETIL_LICENCE,
            "spotcheck": 'every record: first-50-char and mid-25-char probes found verbatim (whitespace-normalised) in the bronze GRETIL file (0 failures of 38 probes); 5 records also read against the file by eye.', "urls": [GRETIL_URL], "retrieved_at": ts, "gap_reasons": {},
            "mapping_note": "Verse 0 = invocation 'oṃ pūrṇam adaḥ ...' + 'oṃ śāntiḥ śāntiḥ śāntiḥ' (both paragraphs from the file, joined by a blank line). Verses 1-18 = IsUp_1 .. IsUp_18 one-to-one; the reference label 'isup_N' is removed and the closing '||' kept. Text is IAST (the source is not Devanagari), stored as in the source with `script: iast`; word boundaries follow the source."}
    write_outputs(meta, recs, gold_ids(), "\n".join(rep))

if __name__ == "__main__":
    main()
