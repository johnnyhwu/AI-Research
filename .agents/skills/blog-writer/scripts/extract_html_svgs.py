#!/usr/bin/env python3
"""Extract conceptual pure-vector <svg> diagrams from a visual HTML study note.

Usage:
  uv run python .agents/skills/blog-writer/scripts/extract_html_svgs.py <note.html> <out_dir>

Outputs clean standalone SVG files into <out_dir> (typically <TopicDir>/assets/diagrams/)
and prints a JSON manifest describing each extracted SVG (filename, variant, viewBox, aria_label).
Small UI icons (width/height < 80 or length < 800 bytes) are automatically skipped.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def parse_viewbox(attrs: str) -> tuple[float, float] | None:
    m = re.search(r'viewBox=["\']([^"\']+)["\']', attrs, re.I)
    if not m:
        return None
    parts = re.split(r"[\s,]+", m.group(1).strip())
    if len(parts) != 4:
        return None
    try:
        return float(parts[2]), float(parts[3])
    except ValueError:
        return None


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: extract_html_svgs.py <note.html> <out_dir>", file=sys.stderr)
        return 2

    html_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    if not html_path.exists():
        print(f"HTML not found: {html_path}", file=sys.stderr)
        return 1

    html = html_path.read_text(encoding="utf-8")
    out_dir.mkdir(parents=True, exist_ok=True)

    extracted = []
    pair_idx = 0
    standalone_idx = 0
    svgs = list(re.finditer(r"<svg\b([^>]*)>(.*?)</svg>", html, re.S | re.I))

    for m in svgs:
        full_svg = m.group(0)
        attrs = m.group(1)
        if len(full_svg) < 800:
            continue
        vb = parse_viewbox(attrs)
        if vb and (vb[0] < 120 and vb[1] < 120):
            continue

        cls_m = re.search(r'class=["\']([^"\']+)["\']', attrs, re.I)
        cls = cls_m.group(1) if cls_m else ""
        aria_m = re.search(r'aria-label=["\']([^"\']+)["\']', attrs, re.I)
        aria = aria_m.group(1) if aria_m else ""

        if "svg-desktop" in cls or (vb and vb[0] >= 650 and vb[0] > vb[1]):
            variant = "desktop"
            pair_idx += 1
            fname = f"diagram-{pair_idx:02d}-desktop.svg"
        elif "svg-mobile" in cls or (vb and vb[1] > vb[0] * 1.15):
            variant = "mobile"
            idx = pair_idx if pair_idx > 0 else 1
            fname = f"diagram-{idx:02d}-mobile.svg"
        else:
            variant = "single"
            standalone_idx += 1
            fname = f"diagram-single-{standalone_idx:02d}.svg"

        clean = re.sub(r'\s*class="[^"]*"', "", full_svg, count=1)
        if "xmlns=" not in clean[:120]:
            clean = clean.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        # Harmonize generic blue tones with DataSci Ocean brand deep teal
        clean = (
            clean.replace("#2563eb", "#076876")
            .replace("#eff6ff", "#eaf4f5")
            .replace("#bfdbfe", "#b6d8dc")
            .replace("#3b82f6", "#076876")
        )

        (out_dir / fname).write_text(clean + "\n", encoding="utf-8")
        extracted.append({
            "file": fname,
            "variant": variant,
            "viewBox": f"{int(vb[0])}x{int(vb[1])}" if vb else None,
            "aria_label": aria,
            "bytes": len(clean),
        })

    print(json.dumps({"count": len(extracted), "diagrams": extracted}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
