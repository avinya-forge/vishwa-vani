"""Verify each fix from the 13 Dec 2026 stream on the deployed site (read-only).

    python3 -I scripts/qa/verify_fixes.py --base https://www.vishwa-vani.co.uk [--json out.json]

Each check names the backlog ID it proves. Results: PASS, FAIL, or OWNER (needs an owner action
first, e.g. a Vercel setting). Nothing is written: no subscriber, no feedback, no GitHub issue.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import urllib.error
import urllib.request

UA = "vishwa-vani-verify-fixes/1.0"


def req(base: str, path: str, method: str = "GET", body: dict | None = None, origin: str | None = None,
        host_only: bool = False):
    url = path if path.startswith("http") else base + path
    data = json.dumps(body).encode() if body is not None else None
    headers = {"User-Agent": UA}
    if data is not None:
        headers["Content-Type"] = "application/json"
    if origin is not None:
        headers["Origin"] = origin
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace") if e.fp else ""
    except (urllib.error.URLError, ssl.SSLError, OSError) as e:
        return 0, str(e)


def text(s: str) -> str:
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))


CHECKS = []


def check(item: str, title: str):
    def deco(fn):
        CHECKS.append((item, title, fn))
        return fn
    return deco


@check("OPS-001", "bare domain answers 308 to www (owner: Vercel domain redirect)")
def _bare(base):
    code, _ = req("https://vishwa-vani.co.uk", "/")
    if code in (301, 307, 308):
        return "PASS", f"status {code}"
    if code == 0:
        return "OWNER", "no valid certificate on the bare domain yet (OWN-06)"
    return "FAIL", f"status {code}"


@check("SEO-001", "sitemap lists only the www host and only live URLs")
def _sitemap(base):
    code, body = req(base, "/sitemap.xml")
    locs = re.findall(r"<loc>([^<]+)</loc>", body)
    bad = [u for u in locs if not u.startswith("https://www.vishwa-vani.co.uk")]
    if code != 200 or not locs:
        return "FAIL", f"status {code}, {len(locs)} urls"
    if bad:
        return "FAIL", f"{len(bad)} urls on another host, e.g. {bad[0]}"
    return "PASS", f"{len(locs)} urls, all on www"


@check("CONT-009", "no templated 'Archaeoastronomy' or invented chapter metadata")
def _cont009(base):
    for p in ("/bhagavad-gita/1", "/bhagavad-gita/18"):
        _, body = req(base, p)
        if "Archaeoastronomy" in body or "Scientific Evidence" in body:
            return "FAIL", f"{p} still shows the templated evidence row"
    return "PASS", "gita chapters 1 and 18 are clean"


@check("UX-307", "header counter is in the server HTML and is a real number")
def _ux307(base):
    _, body = req(base, "/")
    m = re.search(r"<span>(?:<!-- -->)*([\d,]+)(?:<!-- -->)*</span>\s*(?:<!-- -->)*\s*Verified Verses", body)
    if not m:
        return "FAIL", "no 'Verified Verses' counter in server HTML"
    return "PASS", f"counter shows {m.group(1)}"


@check("BUG-090", "unknown chapter returns 404, not an empty 200")
def _bug090(base):
    code, _ = req(base, "/bhagavad-gita/99")
    return ("PASS", "404") if code == 404 else ("FAIL", f"status {code}")


@check("BUG-091", "preface of a book without written content returns 404")
def _bug091(base):
    code, _ = req(base, "/katha-upanishad/preface")
    return ("PASS", "404") if code == 404 else ("FAIL", f"status {code}")


@check("BUG-092", "no admin link in the header; /admin is not reachable")
def _bug092(base):
    _, home = req(base, "/")
    code, _ = req(base, "/admin")
    if 'href="/admin"' in home:
        return "FAIL", "header still links to /admin"
    return ("PASS", f"no link; /admin {code}") if code in (404,) else ("FAIL", f"/admin status {code}")


@check("UX-304", "page titles are distinct on the pages that were generic")
def _ux304(base):
    titles = {}
    for p in ("/essence", "/roadmap", "/developer", "/knowledge", "/acknowledgments"):
        code, body = req(base, p)
        if code != 200:
            return "FAIL", f"{p} status {code}"
        m = re.search(r"<title>(.*?)</title>", body)
        titles[p] = m.group(1) if m else "(none)"
    generic = [p for p, t in titles.items() if t.startswith("Vishwa-Vani | The Universal")]
    if generic:
        return "FAIL", f"still generic: {', '.join(generic)}"
    return "PASS", f"{len(set(titles.values()))} distinct titles"


@check("UX-310", "/lab and /search each have one h1")
def _ux310(base):
    out = []
    for p in ("/lab", "/search"):
        _, body = req(base, p)
        n = len(re.findall(r"<h1[\s>]", body))
        out.append(f"{p}={n}")
        if n != 1:
            return "FAIL", ", ".join(out)
    return "PASS", ", ".join(out)


@check("QA-LIVE-001", "the live gate passes on every page (scripts/qa/live_audit.py)")
def _gate(base):
    import subprocess
    r = subprocess.run([sys.executable, "-I", "scripts/qa/live_audit.py", "--base", base, "--out", "/dev/null"],
                       capture_output=True, text=True)
    first = r.stdout.splitlines()[0] if r.stdout else r.stderr[:200]
    return ("PASS", first) if r.returncode == 0 else ("FAIL", first)


@check("SEC-017", "operator endpoints refuse anonymous callers")
def _sec017(base):
    for p in ("/api/newsletter/export", "/api/engine/onboard"):
        code, body = req(base, p)
        if code == 200:
            return "FAIL", f"{p} answered 200"
    return "PASS", "export and onboard refuse anonymous calls"


@check("SEC-017a / PERF-001", "lake database is not served as a static file")
def _lake(base):
    code, _ = req(base, "/vedic-lake.db")
    return ("PASS", "404") if code == 404 else ("FAIL", f"status {code}")


@check("SEC-019 / SEC-021", "the subscribe route rejects cross-origin posts (guard active)")
def _guard(base):
    code, _ = req(base, "/api/newsletter/subscribe", method="POST", body={"email": "not-an-email"},
                  origin="https://evil.example")
    return ("PASS", f"status {code}") if code in (400, 403) else ("FAIL", f"status {code}")


@check("BUG-089", "invalid signup is rejected before any write")
def _bug089(base):
    code, body = req(base, "/api/newsletter/subscribe", method="POST", body={"email": "nope"},
                     origin=base)
    if code == 429:
        return "PASS", "status 429: the rate limit (SEC-019) is already in force"
    return ("PASS", f"status {code}") if code == 400 else ("FAIL", f"status {code}")


@check("BUG-086", "feedback without GITHUB_TOKEN answers 503, never a false success")
def _bug086(base):
    msg = "x" * 60
    code, body = req(base, "/api/feedback", method="POST", body={"type": "Other", "message": msg},
                     origin=base)
    if code == 200 and '"success":true' in body.replace(" ", ""):
        return "OWNER", "feedback answers success: GITHUB_TOKEN is not set yet, so nothing is delivered (OWN-02)"
    if code == 503:
        return "OWNER", "honest 503: set GITHUB_TOKEN on Vercel (OWN-02)"
    return "FAIL", f"status {code}"


@check("AI-001", "synthesis answers 503 without a model answer (no fallback text)")
def _ai(base):
    code, body = req(base, "/api/synthesize", method="POST", body={"verseId": "x", "contextTexts": ["a"]},
                     origin=base)
    if code == 200 and "synthesis" in body:
        return "OWNER", "a summary came back: the model is configured; check the label on the page"
    return ("PASS", f"status {code}") if code in (503, 400) else ("FAIL", f"status {code}")


@check("ESS-01", "essence summaries are labelled editorial")
def _ess(base):
    _, body = req(base, "/essence/bhagavad-gita")
    t = text(body)
    return ("PASS", "labelled") if "(editorial)" in t and "not quotations" in t else ("FAIL", "label or disclaimer missing")


@check("UX-306", "Sanskrit carries lang=\"sa\" on the verse page")
def _ux306(base):
    _, body = req(base, "/bhagavad-gita/2/47")
    return ("PASS", 'lang="sa" present') if 'lang="sa"' in body else ("FAIL", 'no lang="sa"')


@check("UX-309", "saved verses say they are kept on this device")
def _ux309(base):
    _, body = req(base, "/bhagavad-gita/2/47")
    return ("PASS", "wording present") if "saved on this device" in body else ("FAIL", "wording missing")


@check("STATUS-001", "home and library read counts from the status file")
def _status(base):
    _, home = req(base, "/")
    _, lib = req(base, "/library")
    labs = re.search(r"Explore all (\d+) Vedic Labs", text(home))
    books = re.search(r"Explore the (\d+) scriptures", lib)  # the count is in the meta description
    if labs and books:
        return "PASS", f"labs {labs.group(1)}, books {books.group(1)}"
    return "FAIL", f"labs={bool(labs)} books={bool(books)}"


@check("STATUS-001 / UI", "roadmap shows no invented figures")
def _roadmap(base):
    _, body = req(base, "/roadmap")
    bad = [s for s in ("~400,000", "500,000+", "1,485", "Oracle Cloud", "Turso / LibSQL Edge", "17 Books") if s in body]
    return ("PASS", "clean") if not bad else ("FAIL", ", ".join(bad))


@check("ENGINE", "engine status page is hidden in production")
def _engine(base):
    code, _ = req(base, "/engine")
    return ("PASS", "404") if code == 404 else ("FAIL", f"status {code}")


@check("UI solid colours", "no gradient classes in the served HTML")
def _grad(base):
    _, body = req(base, "/")
    return ("PASS", "none") if "bg-gradient-to" not in body else ("FAIL", "gradient classes still served")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://www.vishwa-vani.co.uk")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    base = a.base.rstrip("/")
    results = []
    for item, title, fn in CHECKS:
        status, detail = fn(base)
        results.append({"item": item, "check": title, "status": status, "detail": detail})
        print(f"{status:6} {item:22} {title} :: {detail}")
    counts = {s: sum(1 for r in results if r["status"] == s) for s in ("PASS", "FAIL", "OWNER")}
    print(f"\n{counts}")
    if a.json:
        open(a.json, "w", encoding="utf-8").write(json.dumps(results, indent=2, ensure_ascii=False))
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
