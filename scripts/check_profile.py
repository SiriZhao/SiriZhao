"""Lightweight profile checks (stdlib only).

Run:  python scripts/check_profile.py            # local checks
      python scripts/check_profile.py --network  # also check external URLs

Checks:
  1. Every local asset / relative link referenced by the READMEs exists.
  2. Every referenced SVG parses as XML and contains no script/external refs.
  3. Internal #anchors resolve to GitHub-style heading slugs in the same file.
  4. English and Chinese pages use matching links and illustrations for each locale.
  5. No obvious secrets or private-machine paths in committed text files.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import re
import time
import sys
import urllib.request
from urllib.parse import urldefrag
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGLISH = "README.md"
CHINESE = "README.zh-CN.md"
LEGACY = "README.en.md"
READMES = [ENGLISH, CHINESE, LEGACY]
PROJECTS = ["PestMotion", "CleanText Studio", "Alpha Mosaic", "CodeTrail", "RecallForge Skill"]
SECTIONS = [
    ("About me", "关于我"), ("Featured projects", "代表项目"),
    ("Technical toolkit", "技术与工具"), ("Areas of interest", "探索方向"),
    ("How I work", "我怎么做项目"),
    ("Other projects", "其他项目"), ("Open source contributions", "开源贡献"),
    ("GitHub contributions", "GitHub 贡献"), ("Get in touch", "交流与合作"),
]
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
tool_rows: list[list[list[str]]] = []


def check_page(text: str, lang: int) -> list[str]:
    name = READMES[lang]
    heads = re.findall(r"^## (.+)$", text, re.M)
    projects = re.findall(r"^### (.+)$", text, re.M)
    expected = [f"{i:02} · {project}" for i, project in enumerate(PROJECTS, 1)]
    overview = re.findall(r"^(\d\d) \[\*\*(.+?)\*\*\]\(#(.*?)\)", text, re.M)
    if heads != [pair[lang] for pair in SECTIONS]:
        failures.append(f"{name}: section order or title changed: {heads}")
    prefix = "user-content-" if name == ENGLISH else ""
    if projects != expected or overview != [(h[:2], p, prefix + slug(h)) for p, h in zip(PROJECTS, expected)]:
        failures.append(f"{name}: project order/index mismatch: {projects}, {overview}")
    sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.M | re.S))
    toolkit = sections.get(SECTIONS[2][lang], "").strip().splitlines()
    rows = [re.findall(r"`([^`]+)`", row.partition("<br>")[0]) for row in toolkit[2:]]
    tool_rows.append(rows)
    if (len(toolkit) != 13 or toolkit[1] != "| --- | --- |" or not all(rows)
            or any(line.count("|") != 3 or not line.startswith("| **") or "<br>" not in line
                   for line in toolkit[2:])):
        failures.append(f"{name}: expected a two-column toolkit with eleven areas")
    contributions = sections.get(SECTIONS[6][lang], "")
    if not re.search(r"https://github\.com/[\w.-]+/[\w.-]+/pull/\d+", contributions):
        failures.append(f"{name}: missing contribution PR")
    interests = sections.get(SECTIONS[3][lang], "")
    if len(re.findall(r"^- \*\*.+?\*\*", interests, re.M)) != 9:
        failures.append(f"{name}: expected nine areas of interest")
    research = text.partition("### " + expected[0])[2].partition("### " + expected[1])[0]
    tracks = re.findall(r"^#### (\w+) · ", research, re.M)
    if tracks != (["Algorithm", "Vision", "Robotics"], ["算法", "视觉", "机器人"])[lang]:
        failures.append(f"{name}: check PestMotion research sections: {tracks}")
    field_work = (("RoboMaster infantry robot", "soybean", "autonomous", "laser"),
                  ("RoboMaster 步兵战车", "智能大豆除虫机器人", "自动巡检", "激光杀虫"))[lang]
    for term in ("Jetson Orin NX", "Gazebo", "YOLO", "Nav2", *field_work):
        if term not in research:
            failures.append(f"{name}: missing {term} in the robotics section")
    contact = sections.get(SECTIONS[-1][lang], "")
    areas = (("embodied AI", "autonomous driving", "AI agent"), ("具身智能", "智能驾驶", "AI Agent"))
    if not all(term in contact for term in areas[lang]):
        failures.append(f"{name}: collaboration interests are incomplete")
    if READMES[1 - lang] not in all_local[name]:
        failures.append(f"{name}: missing language switch")
    pictures = re.findall(r"<picture>(.*?)</picture>", text, re.S)
    home = ("https://sirizhao.github.io/", "https://sirizhao.github.io/zh/")[lang]
    for view in ("research", "identity", "route", "jump"):
        if f"]({home}#{view})" not in research:
            failures.append(f"{name}: missing localized demonstration link for {view}")
    # Use a block wrapper so GFM keeps the multiline picture inside its link.
    if (not pictures or f'<div>\n<a href="{home}"><picture>{pictures[0]}</picture></a>\n</div>' not in text
            or ("Robotics / AI Agents / Software", "机器人 / AI 智能体 / 软件开发")[lang] not in pictures[0]):
        failures.append(f"{name}: expected a linked, localized portfolio banner with the current keywords")
    if not pictures or len(pictures) != text.count("<img "):
        failures.append(f"{name}: expected paired pictures")
    for block in pictures:
        dark = re.search(r'media="\(prefers-color-scheme: dark\)" srcset="([^"]+)"', block)
        light = re.search(r'<img src="([^"]+)" alt="[^"]+" width="100%">', block)
        if not dark or not light or "-light." not in light[1] or dark[1] != light[1].replace("-light.", "-dark."):
            failures.append(f"{name}: check picture pair, width and alt text: {block}")
        if light and not light[1].startswith("assets/generated/"):
            if ("-zh-" in light[1]) != bool(lang):
                failures.append(f"{name}: wrong locale for {light[1]}")
            if light[1].endswith(".svg") and "max-width:" not in block:
                failures.append(f"{name}: missing narrow drawing for {light[1]}")
        if "max-width:" in block and light:
            mobile = re.findall(r'media="\(max-width: 620px\)[^"]*" srcset="([^"]+)"', block)
            expected_mobile = [light[1].replace("-light.", f"-mobile-{m}.") for m in ("dark", "light")]
            if mobile != expected_mobile or "(max-width: 620px) and (prefers-color-scheme: dark)" not in block:
                failures.append(f"{name}: check mobile picture pair: {block}")
    if text.count("<details>") != text.count("</details>") or text.count("<details>") != text.count("<summary>"):
        failures.append(f"{name}: unbalanced disclosures")
    return re.findall(r'(?:src|srcset)="([^"]+)"', text)


images = []
versions = []
for name in READMES + ["docs/MAINTENANCE.md"]:
    path = ROOT / name
    text = path.read_text(encoding="utf-8")
    local, external, anchors = refs(text)
    all_local[name] = local
    all_ext[name] = external

    if name in READMES[:2]:
        images.append(check_page(text, READMES.index(name)))
        versions.append(re.findall(r"\bv\d+\.\d+\.\d+(?:-rc\d+)?", text))
    headings = [slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*)$", text, re.M)]
    for a in sorted(anchors):
        # The profile overview relies on the browser resolving GitHub's actual DOM IDs.
        if name == ENGLISH and not a.startswith("user-content-"):
            failures.append(f"{name}: use the full rendered id for #{a}")
        if a.removeprefix("user-content-") not in headings:
            failures.append(f"{name}: anchor #{a} has no matching heading")

    for u in sorted(local):
        target = (path.parent / u).resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            failures.append(f"{name}: missing local asset {u}")
            continue
        if target.suffix == ".svg":
            try:
                raw = target.read_text(encoding="utf-8")
                root = ET.fromstring(raw)
                ns = "{http://www.w3.org/2000/svg}"
                if root.tag != ns+"svg" or not root.get("viewBox") or not root.findtext(ns+"title") or not root.findtext(ns+"desc"):
                    failures.append(f"{u}: missing SVG structure or description")
                if re.search(r"<script|<foreignObject|\bhref\s*=|\bon\w+\s*=|url\((?!#)|@import", raw, re.I):
                    failures.append(f"{name}: SVG {u} contains script or external reference")
                if "-zh-" in u and not re.search(r"[\u4e00-\u9fff]", "".join(root.itertext())):
                    failures.append(f"{u}: Chinese illustration has no Chinese labels")
                if u.startswith("assets/generated/activity-") and not all(
                    key in raw for key in ("@keyframes", 'class="s ', "prefers-reduced-motion")
                ):
                    failures.append(f"{u}: expected a contribution snake with a reduced-motion view")
            except ET.ParseError as e:
                failures.append(f"{name}: SVG {u} invalid XML: {e}")

# language parity (ignore the language-switch links themselves)
switch = set(READMES)
if not {ENGLISH, CHINESE} <= all_local[LEGACY]:
    failures.append(f"{LEGACY}: link to both profile pages")


def localized_links(name):
    language = "en" if name == ENGLISH else "zh"
    return {u.replace("teaching-evaluation.zh-CN.md", "teaching-evaluation.md")
             .replace("https://sirizhao.github.io/zh/", "https://sirizhao.github.io/")
             .replace("/code-trail/guides/en/", "/code-trail/guides/")
             .replace("/alpha-mosaic/zh/", "/alpha-mosaic/")
             .replace(f"/subjects-{language}.md", "/subjects.md")
             .replace(f"/worksheets/{language}.pdf", "/worksheets/workbook.pdf")
             .replace(".zh-CN.md", ".en.md")
             .replace(f"/code-trail/?lang={language}", "/code-trail/") for u in all_ext[name]}


def localized_asset(path, language):
    return re.sub(rf"-{language}(?=-|\.)", "", path)


diff = localized_links(READMES[0]) ^ localized_links(READMES[1])
if diff:
    failures.append(f"zh/en external link mismatch: {sorted(diff)}")
if versions[0] != versions[1]:
    failures.append("zh/en version labels or versioned links differ")
if tool_rows[0] != tool_rows[1]:
    failures.append("zh/en toolkit names or row order differ")
if [localized_asset(p, "en") for p in images[0]] != [localized_asset(p, "zh") for p in images[1]]:
    failures.append("zh/en images differ in order or paths")
zh_loc = all_local[CHINESE] - switch
en_loc = all_local[ENGLISH] - switch
if {localized_asset(p, "zh") for p in zh_loc} != {localized_asset(p, "en") for p in en_loc}:
    failures.append(f"zh/en asset mismatch: only-zh={sorted(zh_loc - en_loc)} only-en={sorted(en_loc - zh_loc)}")

assets = {p.relative_to(ROOT).as_posix() for p in (ROOT / "assets").rglob("*") if p.is_file()}
referenced = zh_loc | en_loc
if assets != referenced:
    failures.append(f"Check unused assets and exact path case: {sorted(assets ^ referenced)}")

# secret / private-path scan over committed text files
secret_pat = re.compile(r"(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
private_pat = re.compile(r"[A-Za-z]:\\Users\\|E:\\CSDIY|/Users/[a-z]+/|developer-portfolio|personal-alpha-terminal")
for p in ROOT.rglob("*"):
    if not p.is_file() or {".git", ".serena", ".preview"}.intersection(p.parts):
        continue
    if p.suffix not in {".md", ".svg", ".py", ".yml", ".yaml", ".json", ".txt"}:
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    if secret_pat.search(t):
        failures.append(f"possible secret in {p.relative_to(ROOT)}")
    if private_pat.search(t) and p.name != "check_profile.py":
        failures.append(f"private path / private repo name in {p.relative_to(ROOT)}")

def check_url(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "SiriZhao-profile-check"})
            with urllib.request.urlopen(req, timeout=20) as response:
                return f"HTTP {response.status}: {url}"
        except OSError as exc:
            if attempt == 2:
                return f"network error {url}: {exc}"
            time.sleep(2 ** attempt)


if NETWORK:
    urls = sorted({urldefrag(u).url for group in all_ext.values() for u in group})
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(check_url, urls):
            (notes if result.startswith("HTTP 200") else failures).append(result)

print(f"Checked {len(READMES)} READMEs and maintenance docs, {len(PROJECTS)} featured projects, "
      f"{len(assets)} assets, {len(images[0]) // 2} theme pairs per page")
for n in notes:
    print(" ", n)
if failures:
    print("\nFAILURES:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("All checks passed.")
