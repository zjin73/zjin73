#!/usr/bin/env python3
"""Generate pixel repository cards and update their README module."""

from __future__ import annotations

import html
import json
import os
import re
import textwrap
import urllib.request
from pathlib import Path

OWNER = "zjin73"
README = Path("README.md")
CARD_DIR = Path("assets/repositories")
START = "<!-- AUTO-REPOSITORIES:START -->"
END = "<!-- AUTO-REPOSITORIES:END -->"
MODE_PATTERN = re.compile(r"<!--\\s*REPOSITORY-MODE:\\s*(AUTO|LATEST_4|FEATURED)\\s*-->", re.I)
FEATURED_PATTERN = re.compile(
    r"<!--\\s*FEATURED-REPOSITORIES:START\\s*(.*?)\\s*FEATURED-REPOSITORIES:END\\s*-->",
    re.I | re.S,
)
EXCLUDED = {OWNER.lower()}
COLORS = ["#38bdf8", "#34d399", "#a78bfa", "#fbbf24", "#22d3ee", "#f472b6"]


def load_repositories() -> list[dict]:
    request = urllib.request.Request(
        f"https://api.github.com/users/{OWNER}/repos?type=owner&sort=updated&per_page=100",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": f"{OWNER}-profile-readme",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        repos = json.load(response)
    return [
        repo for repo in repos
        if not repo["private"]
        and not repo["archived"]
        and not repo["fork"]
        and repo["name"].lower() not in EXCLUDED
    ]


def select_repositories(text: str, repositories: list[dict]) -> list[dict]:
    """Select and order repositories using settings stored in README.md."""
    mode_match = MODE_PATTERN.search(text)
    mode = mode_match.group(1).upper() if mode_match else "AUTO"

    if mode == "AUTO":
        return repositories
    if mode == "LATEST_4":
        return repositories[:4]

    featured_match = FEATURED_PATTERN.search(text)
    if not featured_match:
        raise RuntimeError("FEATURED mode requires a FEATURED-REPOSITORIES block.")

    names = [
        line.strip()
        for line in featured_match.group(1).splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    by_name = {repo["name"].lower(): repo for repo in repositories}
    selected = [by_name[name.lower()] for name in names if name.lower() in by_name]
    missing = [name for name in names if name.lower() not in by_name]
    if missing:
        print("Skipped unavailable repositories: " + ", ".join(missing))
    return selected


def slug(name: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return value or "repository"


def card_svg(repo: dict, index: int) -> str:
    color = COLORS[index % len(COLORS)]
    name = html.escape(repo["name"])
    language = html.escape(repo.get("language") or "FILES")
    updated = repo["updated_at"][:10]
    stars = repo.get("stargazers_count", 0)
    description = repo.get("description") or " "
    lines = textwrap.wrap(description, width=48)[:2] or [" "]
    desc_1 = html.escape(lines[0])
    desc_2 = html.escape(lines[1] if len(lines) > 1 else " ")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 150" width="430" height="150" role="img" aria-label="{name}">
  <style>
    .mono{{font-family:ui-monospace,'SFMono-Regular','Cascadia Code','Fira Code',Menlo,Monaco,Consolas,monospace}}
    @keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:.25}}}}
    .blink{{animation:blink 1.7s steps(1,end) infinite}}
    @media (prefers-reduced-motion:reduce){{.blink{{animation:none}}}}
  </style>
  <rect width="430" height="150" rx="3" fill="#080e1e"/>
  <rect x="2" y="2" width="426" height="146" fill="none" stroke="#1e293b" stroke-width="2" shape-rendering="crispEdges"/>
  <rect x="14" y="14" width="8" height="8" fill="{color}" shape-rendering="crispEdges"/>
  <text x="30" y="23" fill="#64748b" font-size="10" letter-spacing=".8" class="mono">PUBLIC REPOSITORY</text>
  <rect x="396" y="13" width="8" height="12" fill="{color}" class="blink" shape-rendering="crispEdges"/>
  <text x="16" y="52" fill="#f8fafc" font-size="17" font-weight="800" class="mono">{name}</text>
  <rect x="16" y="61" width="398" height="2" fill="{color}" opacity=".7" shape-rendering="crispEdges"/>
  <text x="16" y="84" fill="#cbd5e1" font-size="11.5" class="mono">{desc_1}</text>
  <text x="16" y="101" fill="#cbd5e1" font-size="11.5" class="mono">{desc_2}</text>
  <text x="16" y="132" fill="{color}" font-size="10.5" class="mono">{language}</text>
  <text x="118" y="132" fill="#64748b" font-size="10.5" class="mono">UPDATED {updated}</text>
  <text x="356" y="132" fill="#fbbf24" font-size="10.5" class="mono">STAR {stars}</text>
</svg>
"""


def write_cards(repos: list[dict]) -> list[tuple[dict, str]]:
    CARD_DIR.mkdir(parents=True, exist_ok=True)
    expected = set()
    cards = []
    for index, repo in enumerate(repos):
        filename = f"{slug(repo['name'])}.svg"
        expected.add(filename)
        (CARD_DIR / filename).write_text(card_svg(repo, index), encoding="utf-8")
        cards.append((repo, filename))
    for existing in CARD_DIR.glob("*.svg"):
        if existing.name not in expected:
            existing.unlink()
    return cards


def render(cards: list[tuple[dict, str]]) -> str:
    rows = []
    for row_start in range(0, len(cards), 2):
        items = []
        for repo, filename in cards[row_start : row_start + 2]:
            items.append(
                f'  <a href="{repo["html_url"]}"><img src="./assets/repositories/{filename}" '
                f'width="405" alt="{html.escape(repo["name"])}" /></a>'
            )
        rows.append('<p align="center">\n' + "\n".join(items) + "\n</p>")
    body = "\n".join(rows) if rows else "<p>No public repositories to display.</p>"
    return f"{START}\n{body}\n{END}"


def main() -> None:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise RuntimeError("README repository markers are missing.")
    before, remainder = text.split(START, 1)
    _, after = remainder.split(END, 1)
    repositories = select_repositories(text, load_repositories())
    README.write_text(before + render(write_cards(repositories)) + after, encoding="utf-8")


if __name__ == "__main__":
    main()
