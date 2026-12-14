"""Render a small public-repository snapshot for the profile README.

Uses only GitHub's public repositories endpoint. A request failure exits before
replacing the existing image, so the README keeps its last valid asset.
"""

from __future__ import annotations

import json
import os
from make_project_art import THEMES, dot, label, path, svg, MONO
from pathlib import Path
from urllib.request import Request, urlopen


OWNER = "SiriZhao"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "assets/generated"


def fetch_repositories() -> list[dict]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "SiriZhao-profile"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    repositories: list[dict] = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{OWNER}/repos?per_page=100&page={page}&type=public"
        with urlopen(Request(url, headers=headers), timeout=20) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("GitHub did not return a repository list")
        repositories.extend(
            repo
            for repo in batch
            if repo.get("visibility") == "public"
            and not repo.get("archived")
            and repo.get("pushed_at")
            and not repo.get("fork")
            and not repo.get("private")
            and repo.get("name") != OWNER
        )
        if len(batch) < 100:
            break
        page += 1
    return repositories


def render(repositories: list[dict], mode: str) -> str:
    if not repositories:
        raise ValueError("No public activity returned by GitHub")
    p = THEMES[mode]
    latest = sorted(repositories, key=lambda r: (r["pushed_at"], r["name"]), reverse=True)[:3]
    body = [label(32, 42, "RECENT PUSHES", p["teal"], 19, 650, track=1.8),
            label(800, 42, "UTC", p["soft"], 18, 600, "end", MONO),
            path(f"M42 86v{(len(latest) - 1) * 52}", p["line"], 3)]
    desc = []
    for i, repo in enumerate(latest):
        y = 94 + 52 * i
        name, date = repo["name"], repo["pushed_at"][:10]
        desc.append(f"{name} on {date}")
        if len(name) > 28:
            name = name[:27] + "…"
        body.extend([dot(42, y - 8, 7, p["leaf"], p["bg"], 2),
                     label(68, y, name, p["ink"], 25, 600, font=MONO),
                     label(800, y, date, p["soft"], 24, 500, "end", MONO)])
    return svg("Recent pushes to public repositories", ". ".join(desc), 840,
               76 + len(latest) * 52, body, p)


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    repositories = fetch_repositories()
    for mode in ("light", "dark"):
        output = OUTPUT_DIR / f"activity-{mode}.svg"
        content = render(repositories, mode)
        # Preserve the timestamp and avoid a commit when the data did not change.
        if not output.exists() or output.read_text(encoding="utf-8") != content:
            output.write_text(content, encoding="utf-8", newline="\n")
        print(f"Rendered {output.name}")
