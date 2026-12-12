#!/usr/bin/env python3
"""Validate sourced-data files (PIPE-001): data/sources/*.json and data/2-silver/*/sourced/*.jsonl.

Usage: python3 -I scripts/pipeline/validate_sourced.py [--book BOOK] [--root DIR]
Exit code 1 when any error is found. Warnings never fail the run.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

KINDS = ("verse_text", "translation", "commentary")
LANGS = ("sa", "en", "hi", "mr")
LICENCES = ("public-domain", "public-domain-work-digital-edition-terms-checked", "cc-by-sa-4.0", "cc-by-nc-sa-4.0", "not-allowed")  # cc-by-sa-4.0: LIC-001 default (Wikisource), attribution required
SOURCE_REQUIRED = {
    "source_id": str, "book": str, "kind": str, "lang": str, "author": str, "work": str,
    "edition": str, "translator_or_editor": str, "year": int, "licence": str,
    "licence_evidence": str, "urls": list, "retrieved_at": str, "parser": str, "coverage": dict,
}
RECORD_REQUIRED = {
    "verse_id": str, "source_id": str, "kind": str, "lang": str, "author": str, "author_name": str,
    "work": str, "edition": str, "year": int, "licence": str, "source_ref": str, "text": str,
    "review": str,
}
REVIEWS = ("sampled", "reviewed", "unreviewed")
MAX_LISTED = 10  # mismatches listed per source


@dataclass
class SourceStats:
    source_id: str
    book: str = "?"
    kind: str = "?"
    lang: str = "?"
    records: int = 0
    expected: int | None = None
    gaps: int = 0
    errors: int = 0
    warnings: int = 0
    verse_text_match: tuple[int, int] | None = None


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    stats: dict[str, SourceStats] = field(default_factory=dict)

    def stat(self, sid: str) -> SourceStats:
        return self.stats.setdefault(sid, SourceStats(sid))

    def error(self, sid: str, msg: str) -> None:
        self.errors.append(f"[{sid}] {msg}")
        self.stat(sid).errors += 1

    def warn(self, sid: str, msg: str) -> None:
        self.warnings.append(f"[{sid}] {msg}")
        self.stat(sid).warnings += 1


# ---------- gold access ----------

def load_gold_verses(root: Path, book: str) -> list[dict]:
    """Return every verse dict of data/3-gold/<book>/*.json (list shards or {"verses": [...]})."""
    out: list[dict] = []
    gdir = root / "data" / "3-gold" / book
    if not gdir.is_dir():
        return out
    for f in sorted(gdir.glob("*.json")):
        if f.name == "book.meta.json":
            continue
        data = json.loads(f.read_text(encoding="utf-8"))
        verses = data if isinstance(data, list) else (data.get("verses") if isinstance(data, dict) else None)
        for v in verses or []:
            if isinstance(v, dict) and (v.get("id") or v.get("verse_id")):
                out.append(v)
    return out


def verse_key(v: dict) -> str:
    return str(v.get("id") or v.get("verse_id"))


def chapter_of(v: dict) -> str:
    ch = v.get("chapter")
    if ch is None:
        parts = verse_key(v).rsplit("_", 2)
        ch = parts[-2] if len(parts) == 3 else "?"
    return str(ch)


def norm_devanagari(s: str) -> str:
    """NFC, keep Devanagari letters and signs only (drops spaces, punctuation, danda, digits, ZWJ)."""
    s = unicodedata.normalize("NFC", s)
    return "".join(c for c in s if "ऀ" <= c <= "ॿ" and c not in "।॥" and not ("०" <= c <= "९"))


# ---------- loading ----------

def books_with_silver(root: Path) -> list[str]:
    base = root / "data" / "2-silver"
    if not base.is_dir():
        return []
    return sorted(p.parent.parent.name for p in base.glob("*/sourced/*.jsonl"))


def check_types(obj: dict, spec: dict, sid: str, rep: Report, where: str) -> bool:
    ok = True
    for key, typ in spec.items():
        val = obj.get(key)
        if key not in obj or val is None:
            rep.error(sid, f"{where}: missing field '{key}'")
            ok = False
        elif not isinstance(val, typ) or (typ is int and isinstance(val, bool)):
            rep.error(sid, f"{where}: field '{key}' must be {typ.__name__}")
            ok = False
        elif typ is str and not val.strip():
            rep.error(sid, f"{where}: field '{key}' is empty")
            ok = False
    return ok


def load_sources(root: Path, rep: Report, book: str | None) -> dict[str, dict]:
    sources: dict[str, dict] = {}
    sdir = root / "data" / "sources"
    for f in sorted(sdir.glob("*.json")) if sdir.is_dir() else []:
        if f.name == "registry.json":
            continue
        sid = f.stem
        try:
            src = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            rep.error(sid, f"source file is not valid JSON: {e}")
            continue
        if not isinstance(src, dict):
            rep.error(sid, "source file must hold a JSON object")
            continue
        if book and src.get("book") != book:
            continue
        st = rep.stat(sid)
        st.book, st.kind, st.lang = str(src.get("book", "?")), str(src.get("kind", "?")), str(src.get("lang", "?"))
        if not check_types(src, SOURCE_REQUIRED, sid, rep, "source"):
            sources[sid] = src
            continue
        if src["source_id"] != sid:
            rep.error(sid, f"source_id '{src['source_id']}' does not match file name")
        if src["kind"] not in KINDS:
            rep.error(sid, f"kind '{src['kind']}' not in {KINDS}")
        if src["lang"] not in LANGS:
            rep.error(sid, f"lang '{src['lang']}' not in {LANGS}")
        if src["licence"] not in LICENCES:
            rep.error(sid, f"licence '{src['licence']}' not in {LICENCES}")
        elif src["licence"] == "not-allowed":
            rep.error(sid, "licence is 'not-allowed': this source must not be ingested")
        if not src["urls"] or not all(isinstance(u, str) and u for u in src["urls"]):
            rep.error(sid, "urls must be a non-empty list of strings")
        cov = src["coverage"]
        if not isinstance(cov.get("expected"), int) or not isinstance(cov.get("records"), int) or not isinstance(cov.get("gaps"), list):
            rep.error(sid, "coverage needs int expected, int records, list gaps")
        else:
            st.expected, st.gaps = cov["expected"], len(cov["gaps"])
        sources[sid] = src
    return sources


def load_records(root: Path, book: str, rep: Report) -> dict[str, list[tuple[int, dict]]]:
    """Return {source_id (file stem): [(line_no, record)]} for one book."""
    out: dict[str, list[tuple[int, dict]]] = {}
    for f in sorted((root / "data" / "2-silver" / book / "sourced").glob("*.jsonl")):
        sid = f.stem
        rep.stat(sid).book = book
        recs: list[tuple[int, dict]] = []
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError as e:
                rep.error(sid, f"line {n}: invalid JSON ({e.msg})")
                continue
            if not isinstance(r, dict):
                rep.error(sid, f"line {n}: record must be an object")
                continue
            recs.append((n, r))
        out[sid] = recs
    return out


# ---------- validation ----------

def validate(root: Path, book: str | None = None) -> Report:
    rep = Report()
    sources = load_sources(root, rep, book)
    books = [book] if book else sorted(set(books_with_silver(root)) | {s.get("book") for s in sources.values() if isinstance(s.get("book"), str)})
    for b in books:
        recs_by_src = load_records(root, b, rep) if (root / "data" / "2-silver" / b / "sourced").is_dir() else {}
        gold = load_gold_verses(root, b)
        gold_ids = {verse_key(v): v for v in gold}
        gold_chapters = Counter(chapter_of(v) for v in gold)
        if recs_by_src and not gold:
            for sid in recs_by_src:
                rep.error(sid, f"no gold verses found for book '{b}'")
        for sid, recs in recs_by_src.items():
            _validate_source_records(rep, sid, recs, sources.get(sid), b, gold_ids, gold_chapters)
        for sid, src in sources.items():
            if src.get("book") == b and sid not in recs_by_src:
                cov = src.get("coverage") if isinstance(src.get("coverage"), dict) else {}
                if cov.get("records", 0):
                    rep.error(sid, f"coverage.records={cov.get('records')} but no data/2-silver/{b}/sourced/{sid}.jsonl")
                else:
                    rep.warn(sid, "source file has no silver records yet")
    return rep


def _validate_source_records(rep: Report, sid: str, recs: list[tuple[int, dict]], src: dict | None,
                             book: str, gold_ids: dict, gold_chapters: Counter) -> None:
    st = rep.stat(sid)
    st.records = len(recs)
    if src is None:
        rep.error(sid, f"no data/sources/{sid}.json for this silver file")
    else:
        if src.get("book") != book:
            rep.error(sid, f"source book '{src.get('book')}' differs from directory '{book}'")
        st.kind, st.lang = str(src.get("kind")), str(src.get("lang"))
        cov = src.get("coverage") if isinstance(src.get("coverage"), dict) else {}
        if isinstance(cov.get("records"), int) and cov["records"] != len(recs):
            rep.error(sid, f"coverage.records={cov['records']} but file has {len(recs)} records")
    seen: set[tuple[str, str]] = set()
    text_owner: dict[str, str] = {}
    per_chapter: Counter = Counter()
    covered: set[str] = set()
    vt_total = vt_match = 0
    vt_mismatch: list[str] = []
    for n, r in recs:
        where = f"line {n}"
        if not check_types(r, RECORD_REQUIRED, sid, rep, where):
            continue
        vid = r["verse_id"]
        if r["source_id"] != sid:
            rep.error(sid, f"{where}: record source_id '{r['source_id']}' does not match file name")
        if src is not None:
            if r["kind"] != src.get("kind"):
                rep.error(sid, f"{where}: kind '{r['kind']}' differs from source '{src.get('kind')}'")
            if r["lang"] != src.get("lang"):
                rep.error(sid, f"{where}: lang '{r['lang']}' differs from source '{src.get('lang')}'")
            if r["licence"] != src.get("licence"):
                rep.error(sid, f"{where}: licence '{r['licence']}' differs from source '{src.get('licence')}'")
        if r["kind"] not in KINDS:
            rep.error(sid, f"{where}: kind '{r['kind']}' not in {KINDS}")
        if r["lang"] not in LANGS:
            rep.error(sid, f"{where}: lang '{r['lang']}' not in {LANGS}")
        if r["licence"] == "not-allowed":
            rep.error(sid, f"{where}: licence 'not-allowed'")
        if r["review"] not in REVIEWS:
            rep.error(sid, f"{where}: review '{r['review']}' not in {REVIEWS}")
        if unicodedata.normalize("NFC", r["text"]) != r["text"]:
            rep.error(sid, f"{where}: text is not NFC-normalised")
        if "covers" in r:
            cv = r["covers"]
            if not isinstance(cv, list) or not cv or cv[0] != vid or not all(isinstance(c, str) for c in cv):
                rep.error(sid, f"{where}: covers must be a list of ids starting with verse_id")
            else:
                for c in cv:
                    if c not in gold_ids:
                        rep.error(sid, f"{where}: covers id '{c}' not in gold")
                    covered.add(c)
        if vid not in gold_ids:
            rep.error(sid, f"{where}: verse_id '{vid}' not found in gold")
            continue
        if (vid, sid) in seen:
            rep.error(sid, f"{where}: duplicate (verse_id, source_id) for '{vid}'")
        seen.add((vid, sid))
        covered.add(vid)
        per_chapter[chapter_of(gold_ids[vid])] += 1
        if r["kind"] in ("translation", "commentary"):
            key = unicodedata.normalize("NFC", r["text"]).strip()
            if key in text_owner and text_owner[key] != vid:
                rep.error(sid, f"{where}: identical text on '{text_owner[key]}' and '{vid}'")
            text_owner.setdefault(key, vid)
        elif r["kind"] == "verse_text":
            vt_total += 1
            if norm_devanagari(r["text"]) == norm_devanagari(str(gold_ids[vid].get("original") or "")):
                vt_match += 1
            else:
                vt_mismatch.append(vid)
    if vt_total:
        st.verse_text_match = (vt_match, vt_total)
        if vt_mismatch:
            shown = ", ".join(vt_mismatch[:MAX_LISTED]) + (" ..." if len(vt_mismatch) > MAX_LISTED else "")
            rep.warn(sid, f"verse_text differs from gold original on {len(vt_mismatch)} of {vt_total}: {shown}")
    # per-chapter counts vs gold
    listed_gaps = set()
    if src and isinstance(src.get("coverage"), dict) and isinstance(src["coverage"].get("gaps"), list):
        listed_gaps = {str(g.get("verse_id")) if isinstance(g, dict) else str(g) for g in src["coverage"]["gaps"]}
    missing = [vid for vid in gold_ids if vid not in covered and vid not in listed_gaps]
    if missing:
        by_ch = Counter(chapter_of(gold_ids[v]) for v in missing)
        detail = ", ".join(f"ch{c}: {by_ch[c]}/{gold_chapters[c]}" for c in sorted(by_ch, key=lambda x: (len(x), x)))
        rep.warn(sid, f"{len(missing)} gold verses without a record or listed gap ({detail})")
    if src and isinstance(src.get("coverage"), dict) and isinstance(src["coverage"].get("expected"), int):
        if src["coverage"]["expected"] != len(gold_ids):
            rep.warn(sid, f"coverage.expected={src['coverage']['expected']} but gold has {len(gold_ids)} verses")


# ---------- output ----------

def print_report(rep: Report, out=None) -> None:
    out = out or sys.stdout
    for e in rep.errors:
        print("ERROR  " + e, file=out)
    for w in rep.warnings:
        print("WARN   " + w, file=out)
    if not rep.stats:
        print("No sourced files found (0 sources, 0 records): nothing to validate.", file=out)
    else:
        hdr = ("source_id", "book", "kind", "lang", "records", "expected", "gaps", "vtext=gold", "err", "warn")
        rows = [hdr]
        for s in sorted(rep.stats.values(), key=lambda s: (s.book, s.source_id)):
            vt = f"{s.verse_text_match[0]}/{s.verse_text_match[1]}" if s.verse_text_match else "-"
            rows.append((s.source_id, s.book, s.kind, s.lang, str(s.records), "-" if s.expected is None else str(s.expected),
                         str(s.gaps), vt, str(s.errors), str(s.warnings)))
        widths = [max(len(r[i]) for r in rows) for i in range(len(hdr))]
        for r in rows:
            print("  ".join(c.ljust(widths[i]) for i, c in enumerate(r)), file=out)
    print(f"{len(rep.errors)} error(s), {len(rep.warnings)} warning(s)", file=out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--book")
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    a = ap.parse_args(argv)
    rep = validate(a.root, a.book)
    print_report(rep)
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
