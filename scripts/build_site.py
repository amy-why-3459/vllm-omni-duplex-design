#!/usr/bin/env python3
"""Build all five self-contained HTML pages and embed compiled Mermaid diagrams.

Usage:
  python3 scripts/build_site.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from site_src.page_decision import build_decision_html
from site_src.page_index import build_index_html
from site_src.page_interfaces import build_interfaces_html
from site_src.page_models import build_models_html
from site_src.page_problems import build_problems_html

RUNTIME_RE = re.compile(
    r'<script id="diagram-runtime">([\s\S]*?)</script>'
)


def load_mermaid_runtime() -> str:
    vendor = ROOT / "scripts" / "site_src" / "mermaid.min.js"
    if vendor.exists():
        return vendor.read_text(encoding="utf-8")
    existing = ROOT / "index.html"
    if existing.exists():
        m = RUNTIME_RE.search(existing.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    raise SystemExit(
        "Missing Mermaid runtime: provide scripts/site_src/mermaid.min.js or an existing index.html."
    )


def main() -> int:
    mermaid_js = load_mermaid_runtime()
    pages = {
        "index.html": build_index_html(mermaid_js),
        "interfaces.html": build_interfaces_html(),
        "problems.html": build_problems_html(),
        "decision.html": build_decision_html(),
        "models.html": build_models_html(),
    }
    for name, html in pages.items():
        target = ROOT / name
        target.write_text(html, encoding="utf-8")
        print(f"Wrote {name} ({len(html):,} bytes)")

    # Refresh diagram JSON into index.html using the canonical atlas script.
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "refresh-design-atlas.py")],
        check=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
