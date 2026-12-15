#!/usr/bin/env python3
"""Checks for the static site (index.html).

- Syntax-checks the inline <script> blocks with `node --check` (skipped if
  node isn't installed).
- With --sri, downloads every <script src=...> that has an integrity
  attribute and checks that the hash matches the file the CDN serves.

Exit code 0 when every check passes, 1 otherwise.
"""
import argparse
import base64
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INLINE_RE = re.compile(r"<script>(.*?)</script>", re.S)
EXTERNAL_RE = re.compile(r"<script\b([^>]*\bsrc=[^>]*)>", re.S)
ATTR_RE = re.compile(r'(\w+)="([^"]*)"')


def check_inline_js(html: str) -> bool:
    blocks = INLINE_RE.findall(html)
    if not blocks:
        print("FAIL no inline <script> blocks found")
        return False
    node = shutil.which("node")
    if not node:
        print("SKIP node not found; inline JS syntax not checked")
        return True
    with tempfile.TemporaryDirectory() as tmp:
        js = Path(tmp) / "inline.js"
        js.write_text("\n".join(blocks), encoding="utf-8")
        res = subprocess.run([node, "--check", str(js)], capture_output=True, text=True)
    if res.returncode != 0:
        print("FAIL inline JS syntax:\n" + res.stderr)
        return False
    print(f"ok   inline JS syntax ({len(blocks)} block(s))")
    return True


def check_sri(html: str) -> bool:
    ok = True
    for attrs in EXTERNAL_RE.findall(html):
        a = dict(ATTR_RE.findall(attrs))
        src, integrity = a.get("src"), a.get("integrity")
        if not src or not integrity:
            continue
        algo, _, expected = integrity.partition("-")
        req = urllib.request.Request(src, headers={"User-Agent": "check_site"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
        actual = base64.b64encode(hashlib.new(algo, body).digest()).decode()
        if actual != expected:
            print(f"FAIL SRI mismatch for {src}\n  page: {algo}-{expected}\n  file: {algo}-{actual}")
            ok = False
        else:
            print(f"ok   SRI {src}")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sri", action="store_true", help="also verify SRI hashes against the CDN (needs network)")
    args = ap.parse_args()
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    ok = check_inline_js(html)
    if args.sri:
        ok = check_sri(html) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
