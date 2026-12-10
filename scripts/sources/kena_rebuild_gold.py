#!/usr/bin/env python3
"""DATA-KENA-02: rebuild data/3-gold/kena-upanishad/kena-upanishad-chapter-1.json as 35 whole verses
(ids kena-upanishad_1_1..1_35, khanda order) from the silver verse_text records of Sanskrit Wikisource,
and write data/quality/kena-id-remap.json (old gold id -> new id, null for duplicate half-lines).
Run: uv run --with indic-transliteration python3 -I scripts/sources/kena_rebuild_gold.py
The IAST `transliteration` is a mechanical conversion (indic_transliteration, DEVANAGARI -> IAST), not a translation.
Sourced layers (translation, commentary) are added later by scripts/pipeline/promote_sourced.py.
"""
import json, re
from pathlib import Path
from indic_transliteration import sanscript

ROOT = Path(__file__).resolve().parents[2]
SILVER = ROOT / "data/2-silver/kena-upanishad/sourced/kena-verse-text-sa-wikisource.jsonl"
GOLD = ROOT / "data/3-gold/kena-upanishad/kena-upanishad-chapter-1.json"
REMAP = ROOT / "data/quality/kena-id-remap.json"
MANIFEST = ROOT / "data/manifest.json"
SIZES = (9, 5, 12, 9)


def new_id(k, v):
    return f"kena-upanishad_1_{sum(SIZES[:k - 1]) + v}"


def remap(old_ids):
    """Old gold id -> (new id | None, relation). Derived from the verse-by-verse comparison in
    data/sources/reports/kena-verse-text-sa-wikisource.md."""
    m = {}
    for i in range(1, 10):
        m[f"kena-upanishad_1_{i}"] = (new_id(1, i), "same verse (whole)")
    # kena_1_10..1_23: half-line pairs repeating Kh1.3-9 (a second copy of verses already present)
    for j, i in enumerate(range(10, 24, 2)):
        kv = 3 + j
        for h, oid in enumerate((f"kena_1_{i}", f"kena_1_{i + 1}")):
            m[oid] = (None, f"duplicate half-line {h + 1}/2 of Kh1.{kv} ({new_id(1, kv)})")
    # kena_1_24..1_33: first and only copy of Kh2.1-5, split into two half-lines each
    for j, i in enumerate(range(24, 34, 2)):
        for h, oid in enumerate((f"kena_1_{i}", f"kena_1_{i + 1}")):
            m[oid] = (new_id(2, j + 1), f"half-line {h + 1}/2 of Kh2.{j + 1}")
    m["kena_1_34"] = (new_id(3, 1), "same verse (Kh3.1, malformed id prefix)")
    assert set(m) == set(old_ids), set(old_ids) ^ set(m)
    return m


def main():
    old = json.loads(GOLD.read_text(encoding="utf8"))
    rm = remap([v["id"] for v in old])
    recs = [json.loads(l) for l in SILVER.read_text(encoding="utf8").splitlines() if l.strip()]
    assert len(recs) == 35
    verses = []
    for n, r in enumerate(recs, 1):
        assert r["verse_id"] == f"kena-upanishad_1_{n}"
        k, v = map(int, re.fullmatch(r"Khanda (\d+), verse (\d+)", r["source_ref"]).groups())
        orig = r["text"]
        fp = f"fp_kena_1_{n}"
        stats = {"words": len(orig.split()), "chars": len(orig)}
        verses.append({
            "id": r["verse_id"], "text_slug": "kena-upanishad", "chapter": 1, "verse": n,
            "khanda": k, "khanda_verse": v,
            "original": orig,
            "transliteration": sanscript.transliterate(orig, sanscript.DEVANAGARI, sanscript.IAST).replace("~", "m\u0310"),  # library writes candrabindu as "~"
            "layers": [],
            "ai_metadata": {"topics": [], "fingerprint": fp, "stats": stats},
            "fingerprint": fp, "stats": stats,
            "translation": "", "meaning": "", "translation_hi": "", "meaning_hi": "", "translation_mr": "", "meaning_mr": "",
        })
    GOLD.write_text(json.dumps(verses, ensure_ascii=False, indent=2), encoding="utf8")
    REMAP.parent.mkdir(parents=True, exist_ok=True)
    REMAP.write_text(json.dumps({
        "book": "kena-upanishad", "rebuilt_by": "DATA-KENA-02",
        "note": "Old gold id -> new gold id. null = duplicate half-line of a verse that already has its own new id. "
                "Half-lines of Kh2.1-5 (old kena_1_24..1_33) map to the whole verse they belonged to.",
        "map": {k: v[0] for k, v in rm.items()},
        "relation": {k: v[1] for k, v in rm.items()},
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    man = json.loads(MANIFEST.read_text(encoding="utf8"))
    for b in man["books"] if isinstance(man, dict) and "books" in man else man:
        if b.get("book_id") == "kena-upanishad":
            b["total_verses"] = 35
            for c in b["chapters"]:
                c["verse_count"] = 35
    MANIFEST.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf8")
    print("gold verses:", len(verses))


if __name__ == "__main__":
    main()
