#!/usr/bin/env python3
"""Compile sources/**/*.mmd diagrams into index.html and validate metadata.

Usage:
  python3 scripts/refresh-design-atlas.py          # Update index.html from sources/
  python3 scripts/refresh-design-atlas.py --check  # Fail if index.html is out of sync
  python3 scripts/refresh-design-atlas.py --verify-git /path/to/vllm-omni
"""

from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE_PATH = ROOT / "index.html"
BASELINE = "7b750f2e1a152a780f96cd788508a14fd1b29965"
SECTIONS = ("overall", "interfaces", "modules", "components", "views")
MERMAID_EXTS = {".mmd", ".mermaid"}
IMAGE_TYPES = {
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
}
DATA_PATTERN = re.compile(
    r'(<script id="chart-data" type="application/json">)[\s\S]*?(</script>)'
)
SOURCE_PATH_RE = re.compile(
    r"^(docs|vllm_omni|tests|benchmarks|examples)/[A-Za-z0-9_./-]+(?:#L(\d+)(?:-L(\d+))?)?$"
)
LINK_RE = re.compile(
    r"^%%[ \t]*link:[ \t]*(node|edge)[ \t]+([^\r\n]+?)[ \t]+->[ \t]+(\S+)[ \t]*$",
    re.MULTILINE,
)


def metadata(data: str, key: str) -> str | None:
    m = re.search(rf"^%%[ \t]*{re.escape(key)}[ \t]*:[ \t]*(.+)$", data, re.MULTILINE)
    return m.group(1).strip() if m else None


def read_chart(section: str, path: Path) -> dict:
    rel = f"sources/{section}/{path.name}"
    stem = path.stem
    ext = path.suffix.lower()
    chart_id = f"{section}-{stem}"
    fallback_title = re.sub(r"[-_]+", " ", re.sub(r"^\d+[_. -]+", "", stem))

    if ext in IMAGE_TYPES:
        raw = path.read_bytes()
        return {
            "id": chart_id,
            "section": section,
            "file": rel,
            "title": fallback_title,
            "kind": "image",
            "data": f"data:{IMAGE_TYPES[ext]};base64,{base64.b64encode(raw).decode('ascii')}",
        }

    data = path.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
    title = metadata(data, "title") or fallback_title
    revision = metadata(data, "revision") or BASELINE
    evidence = [
        v.strip()
        for v in (metadata(data, "source") or "").split(",")
        if v.strip()
    ]
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError(f"Invalid vllm-omni revision in {rel}: {revision}")
    for src in evidence:
        if not SOURCE_PATH_RE.fullmatch(src) or ".." in src:
            raise ValueError(f"Invalid evidence path in {rel} · {src}")

    links = []
    for kind, names, target in LINK_RE.findall(data):
        for name in names.strip().split():
            links.append({"kind": kind, "name": name, "target": target})

    return {
        "id": chart_id,
        "section": section,
        "file": rel,
        "title": title,
        "revision": revision,
        "evidence": evidence,
        "kind": "mermaid",
        "data": data,
        "links": links,
    }


def load_charts() -> list[dict]:
    charts: list[dict] = []
    for section in SECTIONS:
        folder = ROOT / "sources" / section
        if not folder.is_dir():
            continue
        files = sorted(
            p
            for p in folder.iterdir()
            if p.is_file()
            and not p.name.startswith(".")
            and (p.suffix.lower() in MERMAID_EXTS or p.suffix.lower() in IMAGE_TYPES)
        )
        for path in files:
            charts.append(read_chart(section, path))

    ids = {c["id"] for c in charts}
    if len(ids) != len(charts):
        raise ValueError("Duplicate diagram ID detected across sources/.")
    for chart in charts:
        for link in chart.get("links") or []:
            if link["target"] not in ids:
                raise ValueError(
                    f"Unknown diagram target in {chart['file']} · {link['target']}"
                )
    return charts


def verify_against_git(charts: list[dict], repo_dir: str) -> None:
    cache: dict[tuple[str, str], int] = {}
    errors: list[str] = []
    for chart in charts:
        rev = chart.get("revision")
        for src in chart.get("evidence") or []:
            m = SOURCE_PATH_RE.fullmatch(src)
            assert m is not None
            path_only = src.split("#", 1)[0]
            start_l = int(m.group(2)) if m.group(2) else None
            end_l = int(m.group(3)) if m.group(3) else start_l
            key = (rev, path_only)
            if key not in cache:
                proc = subprocess.run(
                    ["git", "-C", repo_dir, "show", f"{rev}:{path_only}"],
                    capture_output=True,
                )
                if proc.returncode != 0:
                    errors.append(f"{chart['file']}: missing {rev[:8]}:{path_only}")
                    cache[key] = -1
                    continue
                cache[key] = proc.stdout.count(b"\n") + (
                    0 if proc.stdout.endswith(b"\n") or not proc.stdout else 1
                )
            total_lines = cache[key]
            if total_lines >= 0 and end_l is not None and end_l > total_lines:
                errors.append(
                    f"{chart['file']}: {src} exceeds line count ({total_lines})"
                )
    if errors:
        raise SystemExit("Git verification failed:\n  " + "\n  ".join(errors))
    print(f"Verified {len(cache)} unique source files across {len(charts)} diagrams against {repo_dir}.")


def main(argv: list[str]) -> int:
    charts = load_charts()

    if "--verify-git" in argv:
        idx = argv.index("--verify-git")
        if idx + 1 >= len(argv):
            raise SystemExit("--verify-git requires a repository path")
        verify_against_git(charts, argv[idx + 1])
        if "--check" not in argv and "--write" not in argv:
            return 0

    if not PAGE_PATH.exists():
        raise SystemExit(f"Missing {PAGE_PATH}")

    page = PAGE_PATH.read_text(encoding="utf-8")
    if not DATA_PATTERN.search(page):
        raise SystemExit("Missing diagram data block in index.html.")

    data_json = json.dumps(charts, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    next_page = DATA_PATTERN.sub(
        lambda m: f"{m.group(1)}{data_json}{m.group(2)}", page, count=1
    )

    if "--check" in argv:
        if next_page != page:
            raise SystemExit(
                "index.html is out of sync. Run python3 scripts/refresh-design-atlas.py and commit index.html."
            )
        print(f"Verified {len(charts)} diagram sources.")
        return 0

    if next_page != page:
        tmp = PAGE_PATH.with_suffix(f".{os.getpid()}.tmp")
        try:
            tmp.write_text(next_page, encoding="utf-8")
            os.replace(tmp, PAGE_PATH)
        finally:
            if tmp.exists():
                tmp.unlink()
    print(f"Refreshed {len(charts)} diagrams in {PAGE_PATH.name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
