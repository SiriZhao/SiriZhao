"""Regenerate the paired light/dark profile and project diagrams (stdlib only).

Run:  python scripts/make_project_art.py

Design system: neutral slate base + one restrained accent per project.
Solid strokes = implemented with evidence; dashed strokes = research,
planned, unavailable, or team-owned boundaries. All text is embedded;
no scripts, external fonts, or tracking resources are used.

Hand-designed diagrams generated here:
  assets/profile/hero-{mode}.svg
  assets/profile/pestmotion-architecture-{mode}.svg
  assets/profile/ai-engineering-{mode}.svg
  assets/projects/alpha-architecture-{mode}.svg
  assets/projects/cleantext-architecture-{mode}.svg
  assets/projects/cleantext-ecosystem-{mode}.svg
  assets/projects/recallforge-loop-{mode}.svg
  assets/projects/meridian-{mode}.svg          (decision-stage card)
  assets/projects/meridian-mobile-{mode}.svg

Binary assets (real screenshots, brand banner) are NOT generated here;
see docs/MAINTENANCE.md for their provenance and replacement rules.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "assets/profile"
PROJECTS = ROOT / "assets/projects"
PROFILE.mkdir(parents=True, exist_ok=True)
PROJECTS.mkdir(parents=True, exist_ok=True)

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans','Microsoft YaHei','PingFang SC',Arial,sans-serif"

PALETTES = {
    "light": {
        "paper": "#f8fafc", "panel": "#ffffff", "ink": "#0f172a", "sub": "#334155",
        "muted": "#5b6b7c", "line": "#d8e0e8", "grid": "#e6ecf2",
        "ct": "#1d6fb8", "ct_fill": "#e8f2fb",
        "pm": "#1a7f5a", "pm_fill": "#e7f4ee",
        "pm2": "#0f766e", "pm2_fill": "#e6f2f1",
        "am": "#5b5bd6", "am_fill": "#ecebfa",
        "rf": "#c2570f", "rf_fill": "#fdf0e4",
        "neutral": "#47617a", "neutral_fill": "#edf1f5",
    },
    "dark": {
        "paper": "#0d1117", "panel": "#161b22", "ink": "#e6edf3", "sub": "#c3ced9",
        "muted": "#93a1b0", "line": "#30363d", "grid": "#161d27",
        "ct": "#58a6e0", "ct_fill": "#122334",
        "pm": "#4cc38a", "pm_fill": "#12261d",
        "pm2": "#39b8a8", "pm2_fill": "#0f2422",
        "am": "#9d9df0", "am_fill": "#1c1c33",
        "rf": "#fb923c", "rf_fill": "#2a1c0f",
        "neutral": "#8ba3ba", "neutral_fill": "#1a222c",
    },
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w: int, h: int, title: str, desc: str, body: str, p: dict) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{esc(title)}</title><desc id="desc">{esc(desc)}</desc>\n'
        f'<rect width="{w}" height="{h}" rx="16" fill="{p["paper"]}"/>\n'
        f'{body}\n</svg>\n'
    )


def text(x, y, s, color, size=13, weight=400, spacing=0, anchor="start"):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}"{ls}{a}>{esc(s)}</text>')


def box(x, y, w, h, title, lines, p, accent, fill=None, dashed=False, tsize=14):
    stroke = p["muted"] if dashed else p[accent]
    bg = fill if fill else (p["panel"] if dashed else p[accent + "_fill"])
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{bg}" '
           f'stroke="{stroke}" stroke-width="1.6"{dash}/>']
    out.append(text(x + 14, y + 26, title, p["ink"], tsize, 650))
    for i, ln in enumerate(lines):
        out.append(text(x + 14, y + 48 + i * 18, ln, p["muted"], 11.5))
    return "\n".join(out)


def harrow(x1, x2, y, color, dashed=False):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return (f'<path d="M{x1} {y}H{x2 - 7}m0 0-6-4.5m6 4.5-6 4.5" fill="none" '
            f'stroke="{color}" stroke-width="1.8" stroke-linecap="round"{dash}/>')


def elbow(x1, y1, x2, y2, color, dashed=False, mid=None):
    """Vertical-horizontal-vertical connector with an arrowhead at the end."""
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    my = mid if mid is not None else (y1 + y2) / 2
    d = f"M{x1} {y1}V{my}H{x2}V{y2 - 7}m0 0-4.5-6m4.5 6 4.5-6"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round"{dash}/>'


def bar(x, y, w, h, label, p, accent, sub=None):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{p[accent + "_fill"]}" '
           f'stroke="{p[accent]}" stroke-width="1.6"/>']
    if sub:
        out.append(text(x + w / 2, y + h / 2 - 4, label, p["ink"], 14, 650, anchor="middle"))
        out.append(text(x + w / 2, y + h / 2 + 16, sub, p["muted"], 11.5, anchor="middle"))
    else:
        out.append(text(x + w / 2, y + h / 2 + 5, label, p["ink"], 14, 650, anchor="middle"))
    return "\n".join(out)


def eyebrow(x, y, s, color):
    return text(x, y, s, color, 13, 700, 2.2)


def legend(x, y, p, solid_label, dashed_label):
    return "\n".join([
        f'<path d="M{x} {y - 4}h34" stroke="{p["neutral"]}" stroke-width="1.8"/>',
        text(x + 42, y, solid_label, p["muted"], 11.5),
        f'<path d="M{x + 330} {y - 4}h34" stroke="{p["muted"]}" stroke-width="1.8" stroke-dasharray="6 4"/>',
        text(x + 372, y, dashed_label, p["muted"], 11.5),
    ])


# ---------------------------------------------------------------- hero
def hero(p):
    pgrid = (
        f'<defs><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M32 0H0V32" fill="none" stroke="{p["grid"]}" stroke-width="1"/></pattern></defs>'
        f'<rect width="1200" height="300" rx="16" fill="url(#grid)" opacity="0.6"/>'
    )
    b = [
        pgrid,
        f'<rect x="0" y="0" width="6" height="300" fill="{p["ct"]}"/>',
        eyebrow(64, 66, "SOFTWARE ENGINEERING · ARTIFICIAL INTELLIGENCE · INTELLIGENT SYSTEMS", p["ct"]),
        text(64, 138, "Siri Zhao", p["ink"], 58, 750),
        text(64, 182, "本科生 · 持续学习者 · 开源贡献者", p["sub"], 22, 600),
        text(64, 212, "Undergraduate Student · Lifelong Learner · Open-source Contributor", p["muted"], 15.5),
        text(64, 260, "Turning real study, research and engineering problems into usable, verifiable software.", p["muted"], 13.5),
        # layered stack motif: software / AI / systems on a shared bus
        f'<path d="M1120 90V230" stroke="{p["line"]}" stroke-width="2"/>',
    ]
    layers = [
        (840, 64, 240, "Software Engineering", "ct", 90),
        (872, 134, 208, "AI · Agent Systems", "am", 160),
        (904, 204, 176, "Intelligent Systems", "pm", 230),
    ]
    for x, y, w, label, acc, cy in layers:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="52" rx="10" fill="{p[acc + "_fill"]}" stroke="{p[acc]}" stroke-width="1.6"/>')
        b.append(text(x + 16, y + 32, label, p["ink"], 14, 650))
        b.append(f'<path d="M{x + w} {cy}H1114" stroke="{p[acc]}" stroke-width="1.6"/>')
        b.append(f'<circle cx="1120" cy="{cy}" r="5" fill="{p[acc]}"/>')
    return svg(1200, 300, "Siri Zhao — undergraduate student, lifelong learner, open-source contributor",
               "Profile banner: software engineering, AI and agent systems, and intelligent systems connected as one layered stack.",
               "\n".join(b), p)


# ------------------------------------------------- pestmotion system
def pestmotion(p):
    b = [
        eyebrow(40, 44, "PESTMOTION · UNDERGRADUATE RESEARCH SYSTEM", p["pm"]),
        text(40, 72, "Motion intelligence for agricultural robotics · hardware integration and on-device validation completed", p["muted"], 13.5),
        text(40, 110, "VISION & EDGE PERCEPTION", p["pm"], 11.5, 700, 1.6),
    ]
    r1 = [
        (40, "Vision sources", ["K230 · CanMV camera", "USB · LAN/RTSP · local replay"], False),
        (330, "Detection ingest", ["YOLO adapter · normalize", "typed DetectionFrame"], False),
        (620, "Protocol & capture", ["UART v1.1 decode · assemble", "JSONL capture + SHA-256"], False),
        (910, "Edge platforms", ["Jetson Orin NX · ARM64", "K230 link validated on device"], False),
    ]
    for x, t, ls, d in r1:
        b.append(box(x, 122, 250, 96, t, ls, p, "pm", dashed=d))
    b += [harrow(290, 330, 170, p["pm"]), harrow(580, 620, 170, p["pm"]), harrow(870, 910, 170, p["pm"])]
    b.append(text(40, 254, "MOTION INTELLIGENCE", p["pm2"], 11.5, 700, 1.6))
    r2 = [
        (40, "Multi-object tracking", ["identity · Mahalanobis gating", "Kalman (Joseph form)"]),
        (272, "Motion state", ["image coordinates", "behavior-aware estimate"]),
        (504, "Prediction models", ["CV · CA · CTRV-lite", "IMM fusion"]),
        (736, "Model selection", ["adaptive · field-adaptive", "shadow evaluation"]),
        (968, "Structured output", ["trajectories · diagnostics", "advisory planning only"]),
    ]
    for x, t, ls in r2:
        b.append(box(x, 266, 208, 96, t, ls, p, "pm2", tsize=13))
    for x1, x2 in [(248, 272), (480, 504), (712, 736), (944, 968)]:
        b.append(harrow(x1, x2, 314, p["pm2"]))
    b.append(elbow(745, 218, 230, 266, p["pm"], mid=242))
    b.append(bar(40, 386, 1136, 52, "PestMotion Studio — monitoring · visualization · replay · experiment records", p, "neutral"))
    b.append(f'<path d="M608 362V386" stroke="{p["neutral"]}" stroke-width="1.8"/>')
    b.append(text(40, 476, "ROBOTICS · RESEARCH & INTEGRATION", p["muted"], 11.5, 700, 1.6))
    r3 = [
        (40, "Spatial mapping", ["image → robot coordinates", "research in progress"]),
        (432, "ROS 2 / navigation", ["planned data interfaces", "future sensors & autonomy"]),
        (824, "Robot platform", ["RoboMaster C board · chassis", "team responsibility"]),
    ]
    for x, t, ls in r3:
        b.append(box(x, 488, 352, 96, t, ls, p, "neutral", dashed=True))
    b.append(elbow(1072, 362, 370, 488, p["muted"], dashed=True, mid=452))
    b.append(legend(40, 616, p, "implemented · hardware validated", "research / planned / team boundary"))
    b.append(text(40, 642, "STABLE_CV is the default profile · advanced lanes stay research/shadow · robot autonomy is the next research stage", p["muted"], 12))
    return svg(1200, 660, "PestMotion research system overview",
               "Vision and edge perception feed motion intelligence validated on real hardware; robotics autonomy remains the next research stage. Studio provides monitoring, replay and experiment records.",
               "\n".join(b), p)


# ------------------------------------------------- alpha architecture
def alpha_arch(p):
    b = [
        eyebrow(40, 44, "ALPHA MOSAIC · AGENT-NATIVE QUANTITATIVE RESEARCH HUB", p["am"]),
        text(40, 72, "One ApplicationService boundary · evidence-first contracts · broker access disabled", p["muted"], 13.5),
    ]
    hosts = [
        (40, "Agent hosts", ["ChatGPT · Codex · Claude Code", "Skills discover the workflow"]),
        (432, "5 Agent Skills", ["incl. multi-agent-research", "bounded polling · evidence"]),
        (824, "MCP server · 37 tools", ["stdio + authenticated HTTP", "read-only research surface"]),
    ]
    for x, t, ls in hosts:
        b.append(box(x, 96, 352, 84, t, ls, p, "am"))
    b += [harrow(392, 432, 138, p["am"]), harrow(784, 824, 138, p["am"])]
    b.append(bar(40, 204, 1136, 48, "ApplicationService — single orchestration authority", p, "am"))
    b += [f'<path d="M310 180V204" stroke="{p["am"]}" stroke-width="1.8"/>',
          f'<path d="M890 180V204" stroke="{p["am"]}" stroke-width="1.8"/>']
    # left panel: external agent foundation
    b.append(f'<rect x="40" y="276" width="540" height="176" rx="10" fill="{p["panel"]}" stroke="{p["am"]}" stroke-width="1.6"/>')
    b.append(text(56, 302, "External Agent Foundation", p["ink"], 14, 650))
    rows = [
        "Adapter contract + registry · version-bound discovery",
        "Worker supervisor · fixed commands · shell=False",
        "NDJSON v1 events · sequence · tool evidence · provenance",
        "SQLite task store · idempotency · INTERRUPTED fencing",
    ]
    for i, r in enumerate(rows):
        y = 326 + i * 30
        b.append(f'<rect x="56" y="{y - 16}" width="508" height="26" rx="6" fill="{p["am_fill"]}"/>')
        b.append(text(68, y + 2, r, p["sub"], 12))
    # right panel: engines
    b.append(f'<rect x="620" y="276" width="540" height="176" rx="10" fill="{p["panel"]}" stroke="{p["line"]}" stroke-width="1.6"/>')
    b.append(text(636, 302, "Data & research engines", p["ink"], 14, 650))
    engines = [
        (636, 316, "OpenBB / Nasdaq", "verified", False),
        (898, 316, "QuantStats", "verified", False),
        (636, 360, "PyPortfolioOpt", "verified", False),
        (898, 360, "TradingAgents 1.0.1", "WSL2 blocked", True),
        (636, 404, "Danelfin MCP", "not configured", True),
        (898, 404, "QuantConnect LEAN", "env blocked", True),
    ]
    for x, y, name, state, d in engines:
        stroke = p["muted"] if d else p["pm"]
        dash = ' stroke-dasharray="5 4"' if d else ""
        b.append(f'<rect x="{x}" y="{y}" width="246" height="36" rx="8" fill="{p["panel"]}" stroke="{stroke}" stroke-width="1.4"{dash}/>')
        b.append(text(x + 12, y + 16, name, p["ink"], 12, 600))
        b.append(text(x + 12, y + 30, state, p["muted"], 10.5))
    b.append(f'<path d="M310 252V276" stroke="{p["am"]}" stroke-width="1.8"/>')
    b.append(f'<path d="M890 252V276" stroke="{p["am"]}" stroke-width="1.8"/>')
    b.append(harrow(580, 620, 364, p["am"]))
    b.append(bar(40, 476, 1136, 48, "Evidence → evaluation → reports · JSON / Markdown · provenance · SHA-256", p, "neutral"))
    b.append(f'<path d="M608 452V476" stroke="{p["neutral"]}" stroke-width="1.8"/>')
    b.append(legend(40, 556, p, "implemented / verified locally", "adapter present but unavailable / blocked"))
    b.append(text(40, 582, "v0.3.0-rc1 prerelease · 502 tests passed · Ruff / Pyright clean · research infrastructure, no order route", p["muted"], 12))
    return svg(1200, 600, "Alpha Mosaic agent-native architecture",
               "Agent hosts and Skills reach one ApplicationService through MCP; an external agent foundation supervises version-bound adapters, NDJSON events and a durable task store; research engines produce evidence-backed reports. Broker access is disabled.",
               "\n".join(b), p)


# ---------------------------------------------- cleantext architecture
def cleantext_arch(p):
    b = [
        eyebrow(40, 44, "CLEANTEXT STUDIO · LOCAL-FIRST DOCUMENT WORKBENCH", p["ct"]),
        text(40, 72, "Deterministic structure engine + optional AI layer · desktop and web clients", p["muted"], 13.5),
        box(40, 96, 540, 84, "Desktop", ["PySide6 / Qt — v2.5.5 stable", "Tauri 2 + React 19 — v3.0 upcoming"], p, "ct"),
        box(620, 96, 540, 84, "Web", ["TypeScript · Vite · Web Worker", "local processing · 12 interface languages"], p, "ct"),
        f'<path d="M310 180V212" stroke="{p["ct"]}" stroke-width="1.8"/>',
        f'<path d="M480 180V196H890V212" stroke="{p["ct"]}" stroke-width="1.8" fill="none"/>',
        f'<path d="M700 180V204H460V212" stroke="{p["ct"]}" stroke-width="1.8" fill="none"/>',
    ]
    b.append(f'<rect x="40" y="212" width="540" height="164" rx="10" fill="{p["panel"]}" stroke="{p["ct"]}" stroke-width="1.6"/>')
    b.append(text(56, 238, "Deterministic engine", p["ink"], 14, 650))
    for i, r in enumerate([
        "Markdown / HTML / DOCX parsing → DocumentTree",
        "cleanup rules · structure-aware conversion",
        "TXT / Markdown / DOCX (OOXML · OMML) export",
        "diagnostics · reproducible, reviewable output",
    ]):
        y = 262 + i * 28
        b.append(f'<rect x="56" y="{y - 15}" width="508" height="25" rx="6" fill="{p["ct_fill"]}"/>')
        b.append(text(68, y + 2, r, p["sub"], 12))
    b.append(f'<rect x="620" y="212" width="540" height="164" rx="10" fill="{p["panel"]}" stroke="{p["ct"]}" stroke-width="1.6" stroke-dasharray="0"/>')
    b.append(text(636, 238, "Optional AI layer", p["ink"], 14, 650))
    for i, r in enumerate([
        "BYOK cloud providers · user-confirmed requests",
        "llama.cpp local runtime · Qwen3.5 GGUF (v3.0)",
        "AI writing · rewriting · Prompt Studio",
        "suggestions reviewed before acceptance",
    ]):
        y = 262 + i * 28
        b.append(f'<rect x="636" y="{y - 15}" width="508" height="25" rx="6" fill="{p["ct_fill"]}"/>')
        b.append(text(648, y + 2, r, p["sub"], 12))
    b.append(f'<path d="M580 286H613m0 0-6-4.5m6 4.5-6 4.5" fill="none" stroke="{p["ct"]}" stroke-width="1.8"/>')
    b.append(f'<path d="M620 316H587m0 0 6-4.5m-6 4.5 6 4.5" fill="none" stroke="{p["ct"]}" stroke-width="1.8"/>')
    b.append(text(600, 392, "complementary", p["muted"], 10.5, anchor="middle"))
    b.append(bar(40, 400, 1120, 44, "Local-first · cleanup and conversion do not upload files · light / dark / system themes", p, "neutral"))
    return svg(1200, 470, "CleanText Studio architecture",
               "Desktop and web clients share product concepts; a deterministic document engine handles parsing, conversion and export, while an optional AI layer handles writing and rewriting with user review. The local model runtime ships with the upcoming v3.0 release.",
               "\n".join(b), p)


# ------------------------------------------- cleantext product ecosystem
def cleantext_ecosystem(p):
    b = [
        eyebrow(40, 44, "CLEANTEXT STUDIO · ONE PRODUCT, FOUR FORMS", p["ct"]),
        text(40, 72, "Shared cleaning and structure specification · platform-native runtimes · local-first processing", p["muted"], 13.5),
        bar(40, 96, 1136, 56, "Shared core specification", p, "ct",
            "structure parsing · cleanup rules · formula / table protection · diagnostics"),
    ]
    forms = [
        (40, "Desktop", ["Tauri 2 + React 19 · Python core", "v3.0 upcoming · Windows", "long documents · DOCX export"], False),
        (330, "Web", ["React 19 · Vite · Web Worker", "browser-local · 12 languages", "install-free · light / dark"], False),
        (620, "WeChat Mini Program", ["净文 v2.0.0 · TypeScript", "7 pages · Word export", "mobile capture · local history"], False),
        (910, "Anna Edition", ["Anna Executa host runtime", "JSON-RPC bridge · CleanText core", "submitted for App Store review"], True),
    ]
    for x, t, ls, d in forms:
        b.append(box(x, 196, 250, 116, t, ls, p, "ct", dashed=d, tsize=13.5))
    for cx in (165, 455, 745, 1035):
        b.append(f'<path d="M{cx} 152V189m0 0-4.5-6m4.5 6 4.5-6" fill="none" stroke="{p["ct"]}" stroke-width="1.8" stroke-linecap="round"/>')
    b.append(bar(40, 336, 1136, 48, "Rule sync keeps the mini program aligned with the desktop cleaning specification", p, "neutral"))
    b.append(text(40, 414, "Solid = released or in review · dashed = host App Store release pending · screenshots and mini program code in the project section", p["muted"], 12))
    return svg(1200, 434, "CleanText Studio product ecosystem",
               "Desktop, web, WeChat mini program and Anna Edition share one cleaning and structure specification, each running on its platform-native runtime; a rule-sync script keeps the mini program aligned with the desktop specification.",
               "\n".join(b), p)


# ------------------------------------------------ recallforge loop
def recallforge_loop(p):
    b = [
        eyebrow(40, 44, "RECALLFORGE SKILL · INTERACTIVE LEARNING LOOP", p["rf"]),
        text(40, 72, "Progress updates only from answers the learner actually submits", p["muted"], 13.5),
    ]
    row1 = [
        (40, "Materials", ["slides · notes · past papers"]),
        (323, "Knowledge map", ["course structure rebuild"]),
        (606, "Module teaching", ["one small module at a time"]),
        (889, "Active recall", ["retrieve before reveal"]),
    ]
    for x, t, ls in row1:
        b.append(box(x, 96, 250, 84, t, ls, p, "rf"))
    b += [harrow(290, 323, 138, p["rf"]), harrow(573, 606, 138, p["rf"]), harrow(856, 889, 138, p["rf"])]
    row2 = [
        (889, "Original quiz", ["fresh questions · partial credit"]),
        (606, "Feedback & scoring", ["first error · visible rubric"]),
        (323, "Variant retest", ["weakness-targeted variants"]),
        (40, "State update", ["snapshot · chapter gate"]),
    ]
    for x, t, ls in row2:
        b.append(box(x, 216, 250, 84, t, ls, p, "rf"))
    b.append(elbow(1014, 180, 1014, 216, p["rf"], mid=198))
    b += [f'<path d="M889 258H863m0 0 6-4.5m-6 4.5 6 4.5" fill="none" stroke="{p["rf"]}" stroke-width="1.8"/>',
          f'<path d="M606 258H580m0 0 6-4.5m-6 4.5 6 4.5" fill="none" stroke="{p["rf"]}" stroke-width="1.8"/>',
          f'<path d="M323 258H297m0 0 6-4.5m-6 4.5 6 4.5" fill="none" stroke="{p["rf"]}" stroke-width="1.8"/>']
    b.append(f'<path d="M165 216V198H731V187m0 0-4.5-6m4.5 6 4.5-6" fill="none" stroke="{p["rf"]}" stroke-width="1.8"/>')
    b.append(text(450, 194, "next module · retest queue", p["muted"], 10.5, anchor="middle"))
    b.append(text(40, 326, "Past papers stay reserved for explicit mock exams · installed and tested in Doubao Office · host-native controls with text fallback", p["muted"], 12))
    return svg(1200, 340, "RecallForge learning loop",
               "Materials become a knowledge map, then module teaching, active recall, original quizzes, scored feedback, variant retests and a state update that drives the next module.",
               "\n".join(b), p)


# --------------------------------------------- engineering workflow
def engineering(p):
    b = [eyebrow(40, 44, "ENGINEERING METHOD · AI-ASSISTED, HUMAN-DECIDED", p["neutral"])]
    stages = [
        ("Problem", "real need"),
        ("Specification", "written spec"),
        ("Architecture", "boundaries"),
        ("Implementation", "AI agents assist"),
        ("Validation", "tests · review"),
        ("Release", "CI/CD · notes"),
        ("Iteration", "feedback"),
    ]
    x = 28
    for i, (t, s) in enumerate(stages):
        b.append(f'<rect x="{x}" y="76" width="148" height="72" rx="10" fill="{p["neutral_fill"]}" stroke="{p["neutral"]}" stroke-width="1.6"/>')
        b.append(text(x + 74, 106, t, p["ink"], 13.5, 650, anchor="middle"))
        b.append(text(x + 74, 128, s, p["muted"], 10.5, anchor="middle"))
        if i < 6:
            b.append(harrow(x + 148, x + 166, 112, p["neutral"]))
        x += 166
    b.append(f'<path d="M1098 148V196H102V155m0 0-4.5-6m4.5 6 4.5-6" fill="none" stroke="{p["neutral"]}" stroke-width="1.6"/>')
    b.append(text(600, 190, "iterate on evidence", p["muted"], 10.5, anchor="middle"))
    for cx, label in [(426, "human decision"), (758, "human review")]:
        b.append(f'<path d="M{cx} 212l7 8-7 8-7-8z" fill="{p["ct"]}"/>')
        b.append(text(cx + 14, 224, label, p["sub"], 11.5, 600))
    b.append(text(40, 248, "Specification-driven development · modular architecture · agent-assisted implementation · automated tests · CI/CD and release engineering.", p["muted"], 12))
    return svg(1200, 264, "Engineering workflow",
               "Problem, specification, architecture, AI-assisted implementation, validation, release and iteration, with human decision and review gates.",
               "\n".join(b), p)


# ------------------------------------------------ meridian cards (kept)
def meridian(p):
    b = [
        text(24, 31, "MERIDIAN ALPHA", p["muted"], 11, 600, 1.5),
        text(545, 31, "DECISION SYSTEM", p["muted"], 10, 500, 1.1),
        f'<line x1="24" y1="43" x2="696" y2="43" stroke="{p["line"]}"/>',
    ]
    labels = [(24, "DATA"), (161, "RESEARCH"), (298, "DECISION"), (435, "RISK"), (572, "PAPER")]
    for i, (x, label) in enumerate(labels):
        b += [
            f'<rect x="{x}" y="66" width="118" height="46" fill="{p["neutral_fill"]}" stroke="{p["line"]}"/>',
            text(x + 12, 94, label, p["ink"], 11, 600, 0.8),
        ]
        if i < 4:
            b.append(f'<path d="M{x + 119} 89h17m-6-5 6 5-6 5" fill="none" stroke="{p["neutral"]}" stroke-width="1.25"/>')
    b += [
        f'<line x1="24" y1="133" x2="696" y2="133" stroke="{p["line"]}"/>',
        text(24, 158, "Evidence checks", p["muted"], 12),
        text(207, 158, "Explicit states", p["muted"], 12),
        text(394, 158, "Deterministic gates", p["muted"], 12),
        text(602, 158, "PAPER_ONLY", p["neutral"], 10, 600, 1),
    ]
    body = "\n".join(b)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="184" viewBox="0 0 720 184" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">Meridian Alpha decision stages</title>'
            f'<desc id="desc">Data, research, decision, and risk gates precede the paper ledger. Broker execution is disabled.</desc>\n'
            f'<rect x="0.5" y="0.5" width="719" height="183" fill="{p["paper"]}" stroke="{p["line"]}"/>\n{body}\n</svg>')


def meridian_mobile(p):
    b = [text(16, 24, "MERIDIAN ALPHA / DECISIONS", p["muted"], 10, 600, 1),
         f'<line x1="16" y1="34" x2="344" y2="34" stroke="{p["line"]}"/>']
    for y, left, right in [(49, "DATA", "RESEARCH"), (97, "DECISION", "RISK")]:
        b += [f'<rect x="16" y="{y}" width="145" height="34" fill="{p["neutral_fill"]}" stroke="{p["line"]}"/>',
              f'<rect x="199" y="{y}" width="145" height="34" fill="{p["neutral_fill"]}" stroke="{p["line"]}"/>',
              text(29, y + 22, left, p["ink"], 12, 600, .6), text(212, y + 22, right, p["ink"], 12, 600, .6),
              f'<path d="M167 {y + 17}h25m-7-5 7 5-7 5" fill="none" stroke="{p["neutral"]}" stroke-width="1.3"/>']
    b += [f'<line x1="16" y1="148" x2="344" y2="148" stroke="{p["line"]}"/>',
          text(16, 173, "GATED PAPER LEDGER", p["neutral"], 11, 600, 1),
          text(270, 173, "PAPER_ONLY", p["neutral"], 9, 600)]
    body = "\n".join(b)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="188" viewBox="0 0 360 188" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">Meridian Alpha decision stages</title>'
            f'<desc id="desc">Explicit data, research, decision, and risk gates lead to paper only.</desc>\n'
            f'<rect x="0.5" y="0.5" width="359" height="187" fill="{p["paper"]}" stroke="{p["line"]}"/>\n{body}\n</svg>')


for mode, palette in PALETTES.items():
    (PROFILE / f"hero-{mode}.svg").write_text(hero(palette), encoding="utf-8")
    (PROFILE / f"pestmotion-architecture-{mode}.svg").write_text(pestmotion(palette), encoding="utf-8")
    (PROFILE / f"ai-engineering-{mode}.svg").write_text(engineering(palette), encoding="utf-8")
    (PROJECTS / f"alpha-architecture-{mode}.svg").write_text(alpha_arch(palette), encoding="utf-8")
    (PROJECTS / f"cleantext-architecture-{mode}.svg").write_text(cleantext_arch(palette), encoding="utf-8")
    (PROJECTS / f"cleantext-ecosystem-{mode}.svg").write_text(cleantext_ecosystem(palette), encoding="utf-8")
    (PROJECTS / f"recallforge-loop-{mode}.svg").write_text(recallforge_loop(palette), encoding="utf-8")
    (PROJECTS / f"meridian-{mode}.svg").write_text(meridian(palette), encoding="utf-8")
    (PROJECTS / f"meridian-mobile-{mode}.svg").write_text(meridian_mobile(palette), encoding="utf-8")

print("Generated paired diagrams for light and dark themes.")