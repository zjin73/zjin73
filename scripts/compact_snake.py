#!/usr/bin/env python3
"""Compact generated contribution-snake SVGs and add subtle pixel effects."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT_OPEN = re.compile(
    r'<svg viewBox="[^"]+" width="[^"]+" height="[^"]+"',
    re.I,
)

EXTRA_STYLE = """
<style>
  @keyframes pixel-scan {
    0% { transform: translateX(-120px); opacity: 0; }
    12% { opacity: .10; }
    88% { opacity: .10; }
    100% { transform: translateX(1000px); opacity: 0; }
  }
  @keyframes pixel-pulse {
    0%, 100% { opacity: .25; }
    50% { opacity: .9; }
  }
  .profile-scan { animation: pixel-scan 8s linear infinite; }
  .profile-pulse-a { animation: pixel-pulse 2.8s steps(4, end) infinite; }
  .profile-pulse-b { animation: pixel-pulse 2.8s steps(4, end) .7s infinite; }
  @media (prefers-reduced-motion: reduce) {
    .profile-scan, .profile-pulse-a, .profile-pulse-b { animation: none; }
    .profile-scan { display: none; }
  }
</style>
<defs>
  <linearGradient id="profile-scan-gradient" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#38bdf8" stop-opacity="0"/>
    <stop offset=".5" stop-color="#38bdf8" stop-opacity=".9"/>
    <stop offset="1" stop-color="#34d399" stop-opacity="0"/>
  </linearGradient>
</defs>
"""

OVERLAY = """
</g>
<g aria-hidden="true">
  <rect class="profile-scan" x="-120" y="-24" width="90" height="140"
        fill="url(#profile-scan-gradient)" opacity=".08"/>
  <rect class="profile-pulse-a" x="842" y="-18" width="7" height="7"
        fill="#38bdf8" shape-rendering="crispEdges"/>
  <rect class="profile-pulse-b" x="854" y="-18" width="7" height="7"
        fill="#34d399" shape-rendering="crispEdges"/>
</g>
</svg>
"""


def compact(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    text, count = ROOT_OPEN.subn(
        '<svg viewBox="-16 -24 880 140" width="880" height="140"',
        text,
        count=1,
    )
    if count != 1 or "</style>" not in text or not text.endswith("</svg>"):
        raise RuntimeError(f"Unexpected SVG structure: {path}")

    text = text.replace(
        "</style>",
        "</style>" + EXTRA_STYLE + '<g transform="translate(0,-4) scale(1,0.72)">',
        1,
    )
    text = text[:-6] + OVERLAY
    path.write_text(text, encoding="utf-8")


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: compact_snake.py SVG [SVG ...]")
    for filename in sys.argv[1:]:
        compact(Path(filename))


if __name__ == "__main__":
    main()
