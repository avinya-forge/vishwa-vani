"""Live HTTP audit for vishwa-vani (QA-LIVE-001).

Checks every sitemap URL plus a fixed list of key routes on the live site and
exits 1 when a rule breaks. Stdlib only; run with `python3 -I`.

    python3 -I scripts/qa/live_audit.py --base https://www.vishwa-vani.co.uk \
        --out $TMPDIR/live-audit.json

Rules (each a finding when it fails):
  sitemap-host     every sitemap <loc> is on the --base host (no bare domain)
  status           expected status for each route (see EXPECT_404, OPERATOR)
  nav-link         every internal link on the home page returns 200
  title            a non-empty <title> on every 200 HTML page
  title-shared     no more than MAX_SHARED_TITLE pages share one title
  lang             <html lang> is set; pages with Devanagari carry element lang
  gold-zero        no "0 Gold Verses" text in server HTML
  placeholder      no visible template text (placeholder, TBD, Lorem ipsum)
  empty-body       a 200 page has at least MIN_TEXT_LEN characters of text
  no-verses        a chapter page (not "Coming Soon") renders at least one verse block
  h1               exactly one <h1> on a 200 HTML page

This is a gate for the HTTP layer only. Browser checks (layout, JS-only content,
tap targets) are QA-001.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import html as htmlmod
import json
import re
import sys
import time
import urllib.error
import urllib.request

UA = "vishwa-vani-live-audit/1.0"
MAX_SHARED_TITLE = 5
MIN_TEXT_LEN = 800
EXPECT_404 = {
    "/no-such-book",
    "/bhagavad-gita/1/9999",
}
# Operator routes that must refuse anonymous callers (404 or 401/403).
OPERATOR = {"/api/engine/onboard", "/api/newsletter/export"}
KEY_ROUTES = [
    "/", "/library", "/essence", "/essence/bhagavad-gita", "/search", "/lab",
    "/roadmap", "/privacy", "/developer", "/knowledge", "/acknowledgments",
    "/bhagavad-gita/1", "/bhagavad-gita/2", "/bhagavad-gita/2/47",
    "/bhagavad-gita/18/78", "/bhagavad-gita/99", "/no-such-book",
    "/bhagavad-gita/1/9999", "/katha-upanishad/preface",
]
# Pages whose text is rendered by the client. Tracked, not hidden: remove when fixed.
KNOWN_THIN = {
    "/lab": "UX-310: content is client-rendered; only the h1 is server-rendered",
    "/search": "UX-310: results are client-rendered",
    "/saved": "UX-309: the list is read from the visitor's own browser storage, so the server cannot render it",
}
PLACEHOLDER = [
    r"\[PLACEHOLDER", r"TBD_CONTENT", r"TODO_LAYER", r"Lorem ipsum",
    r"Synthesis unavailable", r"Synthesis failed", r"\[object Object\]",
]
DEVANAGARI = re.compile(r"[ऀ-ॿ]")


def fetch(url: str) -> tuple[int, str, str, float]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read().decode("utf-8", "replace"), "", time.time() - t0
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace") if e.fp else ""
        return e.code, body, "", time.time() - t0
    except Exception as e:  # network or TLS failure
        return 0, "", f"{type(e).__name__}: {e}", time.time() - t0


def visible_text(s: str) -> str:
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    return htmlmod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def audit(url: str, path: str, base: str) -> dict:
    code, body, err, dt = fetch(url)
    row: dict = {"url": url, "path": path, "code": code, "ms": int(dt * 1000), "err": err, "findings": []}
    f = row["findings"]
    if path in OPERATOR and code not in (401, 403, 404):
        f.append(f"status: operator route {path} answers {code} to anonymous callers")
    if path in EXPECT_404 and code != 404:
        f.append(f"status: {path} must be 404, got {code}")
    if code == 0:
        f.append(f"fetch: {err}")
        return row
    if code != 200 or not body or path.startswith("/api/"):
        if code == 200 and path == "/" and not body:
            f.append("empty-body: home page is empty")
        return row
    m = re.search(r"<title>(.*?)</title>", body, re.S)
    row["title"] = htmlmod.unescape(m.group(1).strip()) if m else ""
    if not row["title"]:
        f.append("title: missing")
    m = re.search(r'<html[^>]*\blang="([^"]*)"', body)
    row["lang"] = m.group(1) if m else ""
    if not row["lang"]:
        f.append("lang: <html lang> missing")
    row["h1"] = len(re.findall(r"<h1[\s>]", body))
    if row["h1"] != 1:
        f.append(f"h1: {row['h1']} found, expected 1")
    text = visible_text(body)
    row["text_len"] = len(text)
    if len(text) < MIN_TEXT_LEN and path not in ("/api/health",) and path not in KNOWN_THIN:
        f.append(f"empty-body: {len(text)} characters of text")
    if re.fullmatch(r"/[a-z0-9-]+/\d+", path) and "Coming Soon" not in body and 'id="verse-' not in body:
        f.append("no-verses: chapter page has no verse blocks (BUG-090 class)")
    if "0 Gold Verses" in body:
        f.append("gold-zero: '0 Gold Verses' in server HTML")
    for p in PLACEHOLDER:
        if re.search(p, text):
            f.append(f"placeholder: {p}")
    if DEVANAGARI.search(text) and not re.search(r"<[a-z0-9]+[^>]*\blang=", body):
        f.append("lang: Devanagari text without element-level lang")
    return row


def sitemap_urls(base: str) -> list[str]:
    code, body, err, _ = fetch(base.rstrip("/") + "/sitemap.xml")
    if code != 200:
        raise SystemExit(f"sitemap fetch failed: {code} {err}")
    return re.findall(r"<loc>([^<]+)</loc>", body)


def nav_links(base: str) -> list[str]:
    """Internal links on the home page (header, footer, menus)."""
    _, body, _, _ = fetch(base + "/")
    links = {h.split("#")[0].split("?")[0] for h in re.findall(r'href="(/[^"]*)"', body)}
    pages = [l for l in links if not l.startswith(("//", "/_next", "/api/", "/favicon", "/manifest"))
             and not re.search(r"\.[a-z0-9]{2,5}$", l)]
    return sorted(l or "/" for l in pages)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://www.vishwa-vani.co.uk")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--expect-host", default="", help="host every sitemap <loc> must use (default: the --base host)")
    args = ap.parse_args()
    base = args.base.rstrip("/")
    host = args.expect_host or re.sub(r"^https?://", "", base)
    locs = sitemap_urls(base)
    nav = nav_links(base)
    findings_host = [u for u in locs if re.sub(r"^https?://", "", u).split("/")[0] != host]
    paths = sorted({re.sub(r"^https?://[^/]+", "", u) or "/" for u in locs} | set(KEY_ROUTES) | OPERATOR | set(nav))
    targets = [(base + p, p) for p in paths]
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        rows = list(ex.map(lambda t: audit(t[0], t[1], base), targets))
    nav_set = set(nav)
    for r in rows:
        if r["path"] in nav_set and r["code"] not in (200,):
            r["findings"].append(f"nav-link: linked from the home page, answers {r['code']}")
    titles = collections.Counter(r.get("title") for r in rows if r.get("title"))
    for r in rows:
        if r.get("title") and titles[r["title"]] > MAX_SHARED_TITLE:
            r["findings"].append(f"title-shared: shared by {titles[r['title']]} pages")
    failures = [r for r in rows if r["findings"]]
    report = {
        "base": base,
        "sitemap_urls": len(locs),
        "nav_links": nav,
        "sitemap_host_findings": findings_host,
        "pages": len(rows),
        "codes": dict(collections.Counter(r["code"] for r in rows)),
        "failing_pages": len(failures),
        "rows": rows,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)
    print(f"pages={len(rows)} sitemap={len(locs)} failing={len(failures)} "
          f"sitemap_bad_host={len(findings_host)} codes={report['codes']}")
    for r in failures[:50]:
        for msg in r["findings"]:
            print(f"  {r['path']}: {msg}")
    return 1 if (failures or findings_host) else 0


if __name__ == "__main__":
    sys.exit(main())
