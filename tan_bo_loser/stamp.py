#!/usr/bin/env python3
"""Write the page's version code into index.html.

The code is the first 7 hex digits of SHA-256 over index.html (with the code itself blanked to
'dev'), mix-core.js and grid.json. It appears at the bottom right of the page and is appended to the
mix-core.js and grid.json URLs, so a browser can never run a new page with an old cached script.

Run after every change:  python3 stamp.py
"""
import hashlib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
PATTERNS = [
    (re.compile(r"const BUILD = '[0-9a-z]+';"), "const BUILD = '{}';"),
    (re.compile(r'<script src="mix-core\.js\?v=[0-9a-z]+"></script>'), '<script src="mix-core.js?v={}"></script>'),
]


def with_code(html: str, code: str) -> str:
    for pattern, template in PATTERNS:
        html, n = pattern.subn(template.format(code), html)
        if n != 1:
            raise SystemExit(f"stamp.py: expected one match for {pattern.pattern}, found {n}")
    return html


def main() -> None:
    index = HERE / "index.html"
    html = index.read_text(encoding="utf-8")
    digest = hashlib.sha256()
    digest.update(with_code(html, "dev").encode("utf-8"))
    digest.update((HERE / "mix-core.js").read_bytes())
    digest.update((HERE / "grid.json").read_bytes())
    code = digest.hexdigest()[:7]
    index.write_text(with_code(html, code), encoding="utf-8")
    print(f"version {code}")


if __name__ == "__main__":
    main()
