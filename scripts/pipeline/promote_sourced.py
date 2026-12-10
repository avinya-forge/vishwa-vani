#!/usr/bin/env python3
"""Promote sourced records (silver) into gold for one book (PIPE-001).

Usage: python3 -I scripts/pipeline/promote_sourced.py --book BOOK [--dry-run] [--force] [--root DIR]

Every gold verse of the book gets `layers` = sourced translation/commentary layers only;
every unsourced layer is dropped. Idempotent: the result depends only on silver + sources.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_sourced as vs  # noqa: E402

FILLER = "the spiritual principle or aspect"
KIND_ORDER = {"translation": 0, "commentary": 1}
LANG_ORDER = {"en": 0, "sa": 1, "hi": 2, "mr": 3}


def load_records(root: Path, book: str) -> list[dict]:
    """All sourced records of the book, in deterministic order (file order inside a source)."""
    rep = vs.Report()
    by_src = vs.load_records(root, book, rep)
    out = []
    for sid in sorted(by_src):
        for n, r in by_src[sid]:
            out.append(r)
    return out


def load_source_meta(root: Path) -> dict[str, dict]:
    out = {}
    for f in sorted((root / "data" / "sources").glob("*.json")):
        if f.name != "registry.json":
            out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
    return out


def make_layer(rec: dict, src: dict) -> dict:
    layer = {
        "author": rec["author"],
        "author_name": rec["author_name"],
        "author_label": rec["work"],
        "lang": rec["lang"],
        "type": rec["kind"],
        "content": rec["text"],
        "source": {
            "source_id": rec["source_id"],
            "work": rec["work"],
            "edition": rec["edition"],
            "translator_or_editor": src["translator_or_editor"],
            "year": rec["year"],
            "licence": rec["licence"],
            "source_ref": rec["source_ref"],
        },
        "review": rec["review"],
    }
    if rec.get("covers"):
        layer["covers"] = rec["covers"]
    return layer


def sourced_layers_by_verse(records: list[dict], sources: dict[str, dict]) -> dict[str, list[dict]]:
    layers: dict[str, list[dict]] = {}
    for rec in records:
        if rec["kind"] not in KIND_ORDER:
            continue
        layers.setdefault(rec["verse_id"], []).append(make_layer(rec, sources[rec["source_id"]]))
    for vid, ls in layers.items():  # stable sort: ties keep file order
        ls.sort(key=lambda l: (KIND_ORDER[l["type"]], LANG_ORDER.get(l["lang"], 9), l["source"]["source_id"]))
    return layers


def first_content(layers: list[dict], lang: str) -> str:
    for l in layers:
        if l["type"] == "translation" and l["lang"] == lang:
            return l["content"]
    return ""


def promote_verse(v: dict, layers: list[dict]) -> dict:
    """Return a new verse dict with sourced layers only (key order preserved)."""
    out = dict(v)
    out["layers"] = layers
    out["translation"] = first_content(layers, "en")
    for key, lang in (("translation_hi", "hi"), ("translation_mr", "mr")):
        if key in out:
            out[key] = first_content(layers, lang)
    # Owner decision 10 Dec 2026: nothing unsourced is served in a promoted book.
    # No word-meaning source exists yet, so every meaning field is cleared.
    for key in ("meaning", "meaning_hi", "meaning_mr"):
        if isinstance(out.get(key), str):
            out[key] = ""
    out.pop("commentaries", None)  # lib/data-service.ts falls back to `commentaries` when `layers` is empty
    meta = out.get("ai_metadata")
    if isinstance(meta, dict) and isinstance(meta.get("stats"), dict) and "layers_count" in meta["stats"]:
        meta["stats"] = {**meta["stats"], "layers_count": len(layers)}
    return out


def counts(verses: list[dict]) -> dict[str, int]:
    def nlayers(v):
        ls = v.get("layers")
        return len(ls) if isinstance(ls, list) else sum(len(x) for x in ls.values() if isinstance(x, dict)) if isinstance(ls, dict) else 0
    return {
        "verses": len(verses),
        "layers": sum(nlayers(v) for v in verses),
        "sourced_layers": sum(1 for v in verses if isinstance(v.get("layers"), list) for l in v["layers"] if isinstance(l, dict) and "source" in l),
        "verses_with_translation": sum(1 for v in verses if str(v.get("translation") or "").strip()),
        "filler_meanings": sum(1 for v in verses for k in ("meaning", "meaning_hi", "meaning_mr") if FILLER in str(v.get(k) or "")),
        "commentaries_keys": sum(1 for v in verses if v.get("commentaries")),
        "unsourced_meanings": sum(1 for v in verses for k in ("meaning", "meaning_hi", "meaning_mr") if str(v.get(k) or "").strip()),
    }


def promote(root: Path, book: str, dry_run: bool = False, force: bool = False, out=None) -> int:
    out = out or sys.stdout
    records = load_records(root, book)
    sourced_kinds = [r for r in records if r.get("kind") in KIND_ORDER]
    if not sourced_kinds:
        print(f"{book}: no sourced translation/commentary records in data/2-silver/{book}/sourced/: nothing to promote (no-op).", file=out)
        return 0
    rep = vs.validate(root, book)
    if rep.errors and not force:
        vs.print_report(rep, out)
        print(f"{book}: validation failed: refusing to promote (use --force to override).", file=out)
        return 1
    sources = load_source_meta(root)
    layers_by_verse = sourced_layers_by_verse(sourced_kinds, sources)
    gdir = root / "data" / "3-gold" / book
    before_all: list[dict] = []
    after_all: list[dict] = []
    writes: list[tuple[Path, str]] = []
    for f in sorted(gdir.glob("*.json")):
        if f.name == "book.meta.json":
            continue
        raw = f.read_text(encoding="utf-8")
        data = json.loads(raw)
        is_list = isinstance(data, list)
        verses = data if is_list else data.get("verses") if isinstance(data, dict) else None
        if not isinstance(verses, list):
            continue
        new_verses = []
        for v in verses:
            if isinstance(v, dict) and (v.get("id") or v.get("verse_id")):
                before_all.append(v)
                nv = promote_verse(v, layers_by_verse.get(vs.verse_key(v), []))
                after_all.append(nv)
                new_verses.append(nv)
            else:
                new_verses.append(v)
        new_data = new_verses if is_list else {**data, "verses": new_verses}
        text = json.dumps(new_data, ensure_ascii=False, indent=2) + ("\n" if raw.endswith("\n") else "")
        if text != raw:
            writes.append((f, text))
    b, a = counts(before_all), counts(after_all)
    print(f"{book}: {'DRY RUN, ' if dry_run else ''}{len(writes)} shard file(s) change", file=out)
    for k in b:
        print(f"  {k:26s} before {b[k]:6d}  after {a[k]:6d}", file=out)
    # verse_text sources only produce a report
    for sid, st in sorted(rep.stats.items()):
        if st.verse_text_match:
            print(f"  verse_text {sid}: {st.verse_text_match[0]}/{st.verse_text_match[1]} equal gold original (gold unchanged)", file=out)
    for w in rep.warnings:
        print("  WARN " + w, file=out)
    if not dry_run:
        for f, text in writes:
            f.write_text(text, encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--book", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="promote even if validation reports errors")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    a = ap.parse_args(argv)
    return promote(a.root, a.book, a.dry_run, a.force)


if __name__ == "__main__":
    sys.exit(main())
