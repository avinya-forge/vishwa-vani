"""ENG-S3 Acquire: polite download of a config's [[files]] into bronze, with SOURCE_FILES.txt (sha256).

Never overwrites an existing bronze file (re-runs are reproducible). Only allow-listed hosts.
"""
from __future__ import annotations

import hashlib
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from .structure import ROOT

UA = "vishwa-vani-ingest/0.1 (non-commercial scripture corpus)"
ALLOWED_HOSTS = {
    "archive.sacred-texts.com", "sacred-texts.com", "www.sacred-texts.com",
    "archive.org", "ia800000.us.archive.org",
    "en.wikisource.org", "sa.wikisource.org", "hi.wikisource.org", "mr.wikisource.org",
    "gretil.sub.uni-goettingen.de", "www.gutenberg.org",
}
BLOCKED_HOSTS = {"sanskritdocuments.org", "www.sanskritdocuments.org", "www.gitasupersite.iitk.ac.in", "heritage.iitk.ac.in"}
MAX_BYTES = 5 * 1024 * 1024


class AcquireError(RuntimeError):
    pass


def host_allowed(url: str) -> bool:
    h = urlparse(url).hostname or ""
    if h in BLOCKED_HOSTS:
        return False
    return h in ALLOWED_HOSTS or h.endswith(".us.archive.org")


def fetch_mediawiki_parse(url: str, dest: Path, delay: float = 3.0) -> tuple[bytes, str]:
    """`url` is an api.php?action=parse&...&format=json URL; saves parse.text (HTML) to dest; returns (html, revid)."""
    import json as _json

    tmp = dest.with_suffix(".api.json")
    data = fetch(url, tmp, delay)
    d = _json.loads(data)["parse"]
    html_bytes = d["text"]["*"].encode() if isinstance(d["text"], dict) else d["text"].encode()
    dest.write_bytes(html_bytes)
    tmp.unlink()
    return html_bytes, str(d.get("revid", ""))


def fetch(url: str, dest: Path, delay: float = 3.0, tries: int = 4) -> bytes:
    if not host_allowed(url):
        raise AcquireError(f"host not on the allow-list: {url}")
    wait = delay
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read(MAX_BYTES + 1)
            time.sleep(delay)
            break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < tries - 1:
                time.sleep(wait)
                wait *= 2
                continue
            raise
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def acquire(cfg: dict, root: Path = ROOT, delay: float = 3.0) -> list[str]:
    """Download missing files; (re)write SOURCE_FILES.txt. Returns the log lines."""
    log, rows = [], []
    for f in cfg["files"]:
        dest = root / f["path"]
        if not dest.exists():
            if not f.get("url"):
                raise AcquireError(f"{f['path']} missing and no url given")
            if f.get("fetch") == "mediawiki-parse":
                data, revid = fetch_mediawiki_parse(f["url"], dest, delay)
                f["revid"] = revid
                log.append(f"fetched {f['url']} revid {revid} ({len(data)} bytes html)")
            else:
                data = fetch(f["url"], dest, delay)
                log.append(f"fetched {f['url']} ({len(data)} bytes)")
        data = dest.read_bytes()
        if len(data) > MAX_BYTES:
            raise AcquireError(f"{f['path']} is over 5 MB; do not commit it")
        ts = datetime.fromtimestamp(dest.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        rows.append(f"{f.get('url', '')}\t{ts}\t{hashlib.sha256(data).hexdigest()}\t{len(data)}" + (f"\trevid={f['revid']}" if f.get("revid") else ""))
    sf = (root / cfg["files"][0]["path"]).parent / "SOURCE_FILES.txt"
    if not sf.exists():
        sf.write_text("url\tretrieved_at\tsha256\tbytes\n" + "\n".join(rows) + "\n", encoding="utf8")
        log.append(f"wrote {sf.relative_to(root)}")
    return log


def inspect(path: Path, block_regex: str = r"<p[^>]*>(.*?)</p>", limit: int = 40) -> str:
    """Numbered sample of cleaned blocks, for a model or a person writing the config."""
    import re

    from .structure import clean_block

    text = path.read_text(encoding="utf8", errors="replace")
    blocks = [m.group(1) for m in re.finditer(block_regex, text, re.S | re.I)]
    lines = [f"{len(blocks)} blocks with {block_regex!r}"]
    for i, raw in enumerate(blocks[:limit]):
        lines.append(f"[{i}] {clean_block(raw, {})[:160]}")
    return "\n".join(lines)
