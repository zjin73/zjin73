#!/usr/bin/env python3
"""Update the generated repository module in README.md.\n\nThe block is refreshed hourly by GitHub Actions.\n"""

from __future__ import annotations

import html
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "zjin73"
README = Path("README.md")
START = "<!-- AUTO-REPOSITORIES:START -->"
END = "<!-- AUTO-REPOSITORIES:END -->"
EXCLUDED = {OWNER.lower()}
COLORS = ["38bdf8", "34d399", "a78bfa", "fbbf24", "22d3ee", "f472b6"]


def shield_text(value: str) -> str:
    return value.replace("-", "--").replace("_", "__").replace(" ", "_")


def load_repositories() -> list[dict]:
    url = f"https://api.github.com/users/{OWNER}/repos?type=owner&sort=updated&per_page=100"
    request = urllib.request.Request(
        url,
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
        repo
        for repo in repos
        if not repo["private"]
        and not repo["archived"]
        and not repo["fork"]
        and repo["name"].lower() not in EXCLUDED
    ]


def repository_cell(repo: dict, index: int) -> str:
    name = repo["name"]
    language = repo.get("language") or "Repository"
    description = html.escape(repo.get("description") or "")
    url = repo["html_url"]
    stars = repo.get("stargazers_count", 0)
    updated = repo["updated_at"][:10]
    color = COLORS[index % len(COLORS)]
    badge = (
        "https://img.shields.io/badge/"
        f"{shield_text(name)}-{shield_text(language)}-{color}"
        "?style=for-the-badge&logo=github&logoColor=08111f&labelColor=e2e8f0"
    )

    lines = [
        '    <td width="50%" valign="top">',
        f'      <a href="{url}"><img src="{badge}" alt="{html.escape(name)}" /></a><br/><br/>',
    ]
    if description:
        lines.append(f"      {description}<br/>")
    lines.append(f"      <sub><code>UPDATED {updated}</code> · <code>★ {stars}</code></sub>")
    lines.append("    </td>")
    return "\n".join(lines)


def render(repos: list[dict]) -> str:
    rows = []
    for row_start in range(0, len(repos), 2):
        cells = [
            repository_cell(repo, row_start + offset)
            for offset, repo in enumerate(repos[row_start : row_start + 2])
        ]
        if len(cells) == 1:
            cells.append('    <td width="50%"></td>')
        rows.append("  <tr>\n" + "\n".join(cells) + "\n  </tr>")

    table = "<table>\n" + "\n".join(rows) + "\n</table>" if rows else "<p>No public repositories to display.</p>"
    return f"{START}\n{table}\n{END}"


def main() -> None:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise RuntimeError("README repository markers are missing.")

    before, remainder = text.split(START, 1)
    _, after = remainder.split(END, 1)
    README.write_text(before + render(load_repositories()) + after, encoding="utf-8")


if __name__ == "__main__":
    main()
