"""Shared helpers for the Bhagavad Gita sourced-data parsers (DATA-GITA-01)."""
import hashlib, html, json, os, re, time, unicodedata, urllib.request
from datetime import datetime, timezone

UA = "vishwa-vani-ingest/0.1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BOOK = "bhagavad-gita"
DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def fetch(url, dest, log):
    """Download url to dest (polite: >=1 s between calls), record in log."""
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    data = urllib.request.urlopen(req, timeout=60).read()
    open(dest, "wb").write(data)
    log.append({"url": url, "file": os.path.basename(dest),
                "retrieved_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
    time.sleep(1.2)


def write_source_files(bronze, log):
    with open(os.path.join(bronze, "SOURCE_FILES.txt"), "w") as f:
        for r in log:
            f.write("%s\turl=%s\tretrieved_at=%s\tsha256=%s\tbytes=%d\n" % (
                r["file"], r["url"], r["retrieved_at"], r["sha256"], r["bytes"]))


def gold_ids():
    """Return {chapter: [(id, first, last), ...]} from gold, in numeric verse order."""
    out = {}
    for c in range(1, 19):
        d = json.load(open(os.path.join(ROOT, "data/3-gold", BOOK, "%s-chapter-%d.json" % (BOOK, c)), encoding="utf8"))
        rows = []
        for x in d:
            m = re.match(r"%s_\d+_(\d+)(?:-(\d+))?$" % BOOK, x["id"])
            a = int(m[1]); b = int(m[2] or a)
            rows.append((x["id"], a, b, x["original"]))
        rows.sort(key=lambda r: (r[1], r[2]))
        out[c] = rows
    return out


def nfc(s):
    return unicodedata.normalize("NFC", s)


def write_jsonl(path, recs):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
