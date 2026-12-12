"""Report (and optionally list) the commentary layers and Gita word-meanings the site hides.

CONT-006 / CONT-007. Reads data/3-gold only; never changes source data.
Run:  python3 -I scripts/report_templated_layers.py [--write-blocklist]

Rule (must match lib/commentary-guard.ts): key = author | language | first 50 characters of the
content with digits and dots masked as '#'. A layer is templated when 5 or more layers (verses
de-duplicated by id) share its key, or when its text holds placeholder text.
--write-blocklist writes the templated keys to data/quality/templated-layer-keys.json.
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD = ROOT / "data" / "3-gold"
BLOCKLIST = ROOT / "data" / "quality" / "templated-layer-keys.json"
THRESHOLD = 5
PLACEHOLDER = re.compile(
    r"translation text from public domain source|\[PLACEHOLDER_|TBD_CONTENT|TODO_LAYER|lorem ipsum"
    r"|generic placeholder|inserted to satisfy the minimum length", re.I)
FILLER = "the spiritual principle or aspect"


def normalize_layers(raw):
    if isinstance(raw, list):
        return [x for x in raw if isinstance(x, dict)]
    out = []
    if isinstance(raw, dict):
        for author, by_lang in raw.items():
            if not isinstance(by_lang, dict):
                continue
            for lang, value in by_lang.items():
                if isinstance(value, str) and value.strip():
                    m = re.match(r"^\[([^\]]+)\]\s*", value)
                    out.append({"author": author, "lang": lang,
                                "content": value[m.end():] if m else value})
    return out


def key_of(layer):
    masked = re.sub(r"[\d.]", "#", str(layer.get("content") or ""))
    return f"{layer.get('author') or ''}|{layer.get('lang') or ''}|{masked[:50]}"


def main():
    seen, layers, meanings = set(), [], []
    for book_dir in sorted(p for p in GOLD.iterdir() if p.is_dir()):
        for f in sorted(book_dir.rglob("*.json")):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                continue
            verses = data if isinstance(data, list) else data.get("verses") if isinstance(data, dict) else None
            if not isinstance(verses, list):
                continue
            for v in verses:
                if not isinstance(v, dict):
                    continue
                vid = v.get("id") or v.get("verse_id")
                if vid in seen:
                    continue
                seen.add(vid)
                ls = normalize_layers(v.get("layers")) or normalize_layers(v.get("commentaries"))
                for l in ls:
                    layers.append((book_dir.name, l))
                if book_dir.name == "bhagavad-gita" and v.get("meaning"):
                    meanings.append(str(v["meaning"]))

    counts = collections.Counter(key_of(l) for _, l in layers if l.get("author"))
    templated_keys = {k for k, n in counts.items() if n >= THRESHOLD}
    hidden = collections.Counter()
    n_template = n_placeholder = n_hidden = 0
    for book, l in layers:
        is_t = bool(l.get("author")) and key_of(l) in templated_keys
        is_p = bool(PLACEHOLDER.search(str(l.get("content") or "")))
        n_template += is_t
        n_placeholder += is_p
        if is_t or is_p:
            n_hidden += 1
            hidden[book] += 1
    filler = sum(1 for m in meanings if FILLER in m)

    print(f"verses read (de-duplicated by id): {len(seen)}")
    print(f"commentary/translation layers: {len(layers)}")
    print(f"hidden layers (templated or placeholder): {n_hidden} of {len(layers)}")
    print(f"  templated (>= {THRESHOLD} share a key): {n_template}; distinct keys: {len(templated_keys)}")
    print(f"  placeholder text: {n_placeholder}")
    for book, n in hidden.most_common():
        print(f"  {book}: {n}")
    print(f"Gita word-meanings hidden as filler: {filler} of {len(meanings)}")

    if "--write-blocklist" in sys.argv:
        BLOCKLIST.parent.mkdir(parents=True, exist_ok=True)
        BLOCKLIST.write_text(json.dumps({"keys": sorted(templated_keys)}, ensure_ascii=False, indent=1) + "\n",
                             encoding="utf-8")
        print(f"wrote {len(templated_keys)} keys to {BLOCKLIST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
