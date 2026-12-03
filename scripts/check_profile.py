"""Lightweight profile checks (stdlib only).

Run:  python scripts/check_profile.py            # local checks
      python scripts/check_profile.py --network  # also check external URLs

Checks:
  1. Every local asset / relative link referenced by the READMEs exists.
  2. Every referenced SVG parses as XML and contains no script/external refs.
  3. Internal #anchors resolve to GitHub-style heading slugs in the same file.
  4. zh / en READMEs reference the same external URLs and local assets.
  5. No obvious secrets or private-machine paths in committed text files.
"""

from __future__ import annotations

import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READMES = ["README.md", "README.en.md", "README.zh-CN.md"]
NETWORK = "--network" in sys.argv

failures: list[str] = []
notes: list[str] = []


def slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s\u4e00-\u9fff-]", "", s)
    return re.sub(r"\s", "-", s)


def refs(text: str) -> tuple[set[str], set[str], set[str]]:
    local: set[str] = set()
    external: set[str] = set()
    anchors: set[str] = set()
    for m in re.finditer(r'(?:src|srcset|href)="([^"]+)"', text):
        u = m.group(1).split()[0] if " " in m.group(1) else m.group(1)
        if u.startswith("#"):
            anchors.add(u[1:])
        elif u.startswith("http://") or u.startswith("https://"):
            external.add(u)
        elif not u.startswith("mailto:"):
            local.add(u)
    for m in re.finditer(r"\]\(([^)]+)\)", text):
        u = m.group(1)
        if u.startswith("#"):
            anchors.add(u[1:])
        elif u.startswith("http"):
            external.add(u)
        elif not u.startswith("mailto:"):
            local.add(u)
    return local, external, anchors


all_local: dict[str, set[str]] = {}
all_ext: dict[str, set[str]] = {}

for name in READMES:
    path = ROOT / name
    text = path.read_text(encoding="utf-8")
    local, external, anchors = refs(text)
    all_local[name] = local
    all_ext[name] = external

    headings = [slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*)$", text, re.M)]
    for a in sorted(anchors):
        if a not in headings:
            failures.append(f"{name}: anchor #{a} has no matching heading")

    for u in sorted(local):
        target = (ROOT / u).resolve()
        if not target.exists():
            failures.append(f"{name}: missing local asset {u}")
            continue
        if target.suffix == ".svg":
            try:
                raw = target.read_text(encoding="utf-8")
                ET.fromstring(raw)
                if re.search(r"<script|href=\"http|url\(http", raw):
                    failures.append(f"{name}: SVG {u} contains script or external reference")
            except ET.ParseError as e:
                failures.append(f"{name}: SVG {u} invalid XML: {e}")

# language parity (ignore the language-switch links themselves)
switch = {"README.md", "README.en.md", "README.zh-CN.md"}
zh_ext = {u for u in all_ext["README.md"] if not u.endswith(tuple(switch))}
en_ext = {u for u in all_ext["README.en.md"] if not u.endswith(tuple(switch))}
if zh_ext != en_ext:
    failures.append(f"zh/en external link mismatch: only-zh={sorted(zh_ext - en_ext)} only-en={sorted(en_ext - zh_ext)}")
zh_loc = all_local["README.md"] - switch
en_loc = all_local["README.en.md"] - switch
if zh_loc != en_loc:
    failures.append(f"zh/en asset mismatch: only-zh={sorted(zh_loc - en_loc)} only-en={sorted(en_loc - zh_loc)}")

# secret / private-path scan over committed text files
secret_pat = re.compile(r"(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
private_pat = re.compile(r"[A-Za-z]:\\Users\\|E:\\CSDIY|/Users/[a-z]+/|developer-portfolio|personal-alpha-terminal")
for p in ROOT.rglob("*"):
    if not p.is_file() or ".git" in p.parts:
        continue
    if p.suffix not in {".md", ".svg", ".py", ".yml", ".yaml", ".json", ".txt"}:
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    if secret_pat.search(t):
        failures.append(f"possible secret in {p.relative_to(ROOT)}")
    if private_pat.search(t) and p.name != "check_profile.py":
        failures.append(f"private path / private repo name in {p.relative_to(ROOT)}")

if NETWORK:
    urls = sorted(all_ext["README.md"] | all_ext["README.en.md"])
    for u in urls:
        try:
            req = urllib.request.Request(u, method="GET", headers={"User-Agent": "profile-check"})
            with urllib.request.urlopen(req, timeout=20) as r:
                code = r.status
            if code >= 400:
                failures.append(f"HTTP {code}: {u}")
            else:
                notes.append(f"HTTP {code}: {u}")
        except Exception as e:  # noqa: BLE001
            failures.append(f"network error {u}: {e}")

print(f"checked {len(READMES)} READMEs; "
      f"{len(all_local['README.md'])} local refs, {len(all_ext['README.md'])} external refs (zh)")
for n in notes:
    print(" ", n)
if failures:
    print("\nFAILURES:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("All checks passed.")