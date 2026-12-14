"""Draw the profile from editable SVG primitives. Run with Python 3.10+."""
from html import escape
from math import sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets"
THEMES = {
    "light": dict(bg="#F1F6F8", panel="#FFFFFF", ink="#122C45", soft="#455F75",
                  blue="#225C9F", teal="#096C70", leaf="#287551", gold="#996226",
                  line="#C7D8DF", haze="#E0EFEB", grain="#C79340"),
    "dark": dict(bg="#101F30", panel="#192D41", ink="#F3F7FB", soft="#B0C7D8",
                 blue="#90BFFF", teal="#72D4CE", leaf="#99D9AF", gold="#F0C581",
                 line="#334C61", haze="#193838", grain="#EACA8D"),
}
SANS = "Segoe UI, Helvetica, Arial, sans-serif"
SERIF = "Georgia, Times New Roman, serif"
MONO = "Consolas, Menlo, monospace"


def path(d, color, width=2, opacity=1, fill="none", extra=""):
    return (f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" '
            f'opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def dot(x, y, r, color, stroke="none", width=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="{width}"/>'


def rect(x, y, w, h, paper, line="none", radius=13):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{paper}" stroke="{line}"/>')


def label(x, y, value, color, size=20, weight=500, anchor="start", font=SANS, track=0):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{font}" '
            f'font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{track}">{escape(value)}</text>')


def svg(title, desc, width, height, body, p):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="t d">',
        f'<title id="t">{escape(title)}</title>', f'<desc id="d">{escape(desc)}</desc>',
        rect(1, 1, width - 2, height - 2, p["bg"], p["line"], 18), *body, "</svg>", ""
    ])


def ear(x, y, angle, scale, p):
    """A grain spike with alternating spikelets and fine awns."""
    a = [f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})">',
         path("M0 184 Q-3 75 0 -6", p["leaf"], 2.6)]
    for i in range(14):
        sign = 1 if i % 2 else -1
        size = round(0.73 + 0.26 * sin(i / 14 * 3.14), 2)
        a.extend([f'<g transform="translate(0 {i * 6}) scale({round(size * sign, 2)} {size})">',
                  path("M1 2 Q0 -15 15 -23 Q20 -8 1 2Z", p["grain"], 1, 1, p["grain"]),
                  path("M14 -21 L24 -46", p["gold"], 1.1),
                  path("M2 0 L12 -17", p["bg"], 1, .65), "</g>"])
    a.append("</g>")
    return "\n".join(a)


def field(p):
    # Curved contour lines echo rows in a field. The orbit follows a tracked point.
    a = [dot(746, 151, 127, p["haze"])]
    for x in range(512, 967, 24):
        for y in range(32, 290, 24):
            a.append(dot(x, y, 1.25, p["line"]))
    for i in range(22):
        d = (f'M{370 - i * 7} {309 + i * 4} C570 {300 - 6*i} 670 {126 + 13*i} '
             f'820 {188 + 7*i} S1010 {170 + 4*i} 1060 {90 + 5*i}')
        a.append(path(d, p["teal"], 1.35, .34))
    a.extend([dot(746, 151, 110, "none", p["line"], 1.6),
              path("M530 206 C651 219 754 18 964 60", p["blue"], 1.7, .78,
                   extra='stroke-dasharray="5 7"'),
              path("M722 306 Q689 156 580 129 Q675 189 722 306Z", p["teal"], 1, .9, p["teal"]),
              path("M730 312 Q753 174 892 129 Q790 181 730 312Z", p["leaf"], 1, .94, p["leaf"]),
              path("M736 303 Q750 202 835 146 Q771 219 736 303Z", p["teal"], 1, .6, p["teal"]),
              path("M731 298 Q713 197 645 165 Q710 227 731 298Z", p["leaf"], 1, .8, p["leaf"]),
              ear(677, 109, -18, .98, p), ear(789, 58, 17, 1.12, p),
              path("M730 302L733 280 M730 296L729 255", p["leaf"], 2.5),
              path("M709 73V57H725 M811 57H827V73 M709 137V153H725 M811 153H827V137",
                   p["ink"], 2.4)])
    for x, y in [(560, 204), (662, 162), (863, 62)]:
        a.extend([dot(x, y, 8, p["bg"], p["blue"], 1.7), dot(x, y, 3.4, p["blue"])])
    return "\n".join(a)


def hero(p):
    a = ['<clipPath id="frame"><rect x="1" y="1" width="958" height="296" rx="18"/></clipPath>',
         '<g clip-path="url(#frame)">', field(p), "</g>"]
    a.extend([path("M46 49h28", p["leaf"], 4),
              label(87, 55, "NANJING AGRICULTURAL UNIVERSITY", p["teal"], 17, 650, track=1.55),
              label(42, 159, "Siri Zhao", p["ink"], 99, 500, font=SERIF, track=-4),
              label(48, 217, "Agronomy × Computer Science", p["ink"], 30, 500),
              label(49, 257, "UNDERGRADUATE   /   2025 COHORT", p["soft"], 18, 600, font=MONO, track=1.3)])
    return svg("Siri Zhao", "Agronomy and computer science at Nanjing Agricultural University. "
               "Grain spikes framed by a vision sensor above field contours.", 960, 298, a, p)


# Each glyph uses a 48-unit square. Shared strokes keep small figures legible.
GLYPHS = {
    "network": "M10 12L24 24L39 9M24 24L10 37M24 24L39 37 M5 7h10v10H5z M34 4h10v10H34z M5 32h10v10H5z M34 32h10v10H34z",
    "vision": "M4 15V5h11 M33 5h11v10 M4 33v10h11 M33 43h11V33 M7 24Q24 3 41 24Q24 45 7 24Z M18 24a6 6 0 1 0 12 0a6 6 0 1 0 -12 0",
    "field": "M3 40q18-20 42-6M14 43q11-12 29-4M26 42q7-4 13 1M24 29V17Q23 4 6 5Q6 20 24 20M24 24Q24 9 42 8Q42 23 24 24",
    "layers": "M3 14L24 4L45 14L24 24Z M3 24L24 34L45 24 M3 34L24 44L45 34",
    "report": "M8 4H30L40 14V44H8Z M29 5V15H39 M15 34V28M23 34V21M31 34V25",
    "book": "M4 8Q14 5 24 12Q34 5 44 8V39Q34 36 24 43Q14 36 4 39Z M24 12V43",
    "recall": "M14 17a10 10 0 1 1 15 8q-5 3-5 8 M23 40h2",
    "feedback": "M5 6H43V35H24L14 43V35H5Z M15 20l6 6 12-12",
    "repeat": "M6 21A18 18 0 0 1 38 13L42 18M42 7v11H31M42 27A18 18 0 0 1 10 35L6 30M6 41V30H17",
    "chip": "M10 10h28v28H10z M18 18h12v12H18z M18 4v6M30 4v6M18 38v6M30 38v6M4 18h6M4 30h6M38 18h6M38 30h6",
    "track": "M4 36Q10 17 19 22T32 20L42 7M34 7h8v8M5 42h38",
    "desktop": "M4 6h40v27H4zM24 34v8M14 42h20",
    "web": "M4 8h40v32H4z M4 17h40M10 12h1M16 12h1M22 12h1",
    "phone": "M12 4h24v40H12zM20 9h8M22 39h4",
    "bridge": "M8 5h13v13H8zM27 30h13v13H27z M14 18v18h13M34 30V12H21",
}


def glyph(name, x, y, color, scale=1):
    return (f'<g transform="translate({x} {y}) scale({scale})">' +
            path(GLYPHS[name], color, 2.65) + "</g>")


def cards(p, title, desc, items, accent, *, flow=False, domains=()):
    """An index, parallel platforms, or a left-to-right architecture."""
    w = 840
    n = len(items)
    step = (w - 24) // n
    ink, key = p["ink"], p[accent]
    a = [label(26, 40, title.upper(), key, 18, 650, track=1.9),
         path("M731 33h81", key, 2)]
    for i, (symbol, heading, line1, line2) in enumerate(items):
        cx = 12 + step // 2 + i * step
        x = cx - step // 2 + 11
        a.extend([rect(x, 62, step - 22, 174, p["panel"], p["line"]),
                  glyph(symbol, cx - 20, 78, key, .84),
                  label(cx, 150, heading, ink, 24, 650, "middle"),
                  label(cx, 185, line1, p["soft"], 20, 500, "middle"),
                  label(cx, 212, line2, p["soft"], 20, 500, "middle")])
        if flow and i:
            a.append(path(f"M{x-18} 147h14m-6-6 6 6-6 6", key, 2.4))
    if domains:
        for i, domain in enumerate(domains):
            a.append(label(148 + i * step, 278, domain, key, 20, 600, "middle"))
        a.extend([dot(284, 272, 3, key), dot(556, 272, 3, key)])
    return svg(title, desc, w, 302 if domains else 258, a, p)


def interests(p):
    return cards(p, "Areas of interest", "Computing, perception and intelligent machines.", [
        ("network", "Applied AI", "Software systems", "Multi-agent systems"),
        ("vision", "Perception", "Computer vision", "Embedded & edge AI"),
        ("field", "Robotics", "Intelligent machines", "Autonomous systems"),
    ], "teal", domains=("Smart agriculture", "Intelligent driving", "Smart manufacturing"))


def ecosystem(p):
    return cards(p, "CleanText Studio   /   Products", "Four ways to work with structured text.", [
        ("desktop", "Desktop", "Windows", "macOS · Linux"),
        ("web", "Web", "Browser", "Web Workers"),
        ("phone", "JingWen", "WeChat", "Mini Program"),
        ("bridge", "Anna Edition", "Executa", "DOCX · TXT"),
    ], "teal")


def architecture(p):
    return cards(p, "CleanText Studio   /   Desktop v3.0.0",
                 "React and Tauri connect to a Python sidecar for document and AI tasks.", [
        ("desktop", "Workspace", "React 19", "Tauri 2 · Rust"),
        ("layers", "Python sidecar", "JSON Lines", "Document structure"),
        ("chip", "AI writing", "llama.cpp · GGUF", "Cloud APIs"),
    ], "teal", flow=True)


def pestmotion(p):
    return cards(p, "PestMotion   /   Phase I on-device integration complete",
                 "From camera observations to tracks and short-term predictions.", [
        ("vision", "Vision", "K230 · CanMV", "YOLO detections"),
        ("track", "Tracking", "Jetson Orin NX", "Kalman filter"),
        ("layers", "Prediction", "CV · CA · CTRV-lite", "IMM · Replay"),
    ], "leaf", flow=True)


def alpha(p):
    # The application service branches to two independent sources of evidence.
    key = p["blue"]
    a = [label(28, 42, "ALPHA MOSAIC   /   AGENT-NATIVE RESEARCH", key, 18, 650, track=1.7),
         path("M731 35h81", key),
         path("M209 178H232Q248 178 248 162V122Q248 106 264 106H282 "
              "M232 178Q248 178 248 194V234Q248 250 264 250H282 "
              "M558 106H576Q592 106 592 122V162Q592 178 608 178H632 "
              "M558 250H576Q592 250 592 234V194Q592 178 608 178", key, 2.2),
         path("M620 170l9 8-9 8", key, 2.2)]
    for cx, symbol, name, one, two in [(119, "network", "Agent Skills", "MCP", "ApplicationService"),
                                       (721, "report", "Report", "Sources", "Calculations")]:
        a.extend([glyph(symbol, cx - 24, 97, key),
                  label(cx, 184, name, p["ink"], 25, 650, "middle"),
                  label(cx, 217, one, p["soft"], 20, 500, "middle"),
                  label(cx, 245, two, p["soft"], 19, 500, "middle")])
    for cy, title, desc, accent in [(108, "External agents", "Structured evidence", key),
                                    (248, "Research tools", "Factors & risk", p["teal"])]:
        a.extend([rect(282, cy - 48, 276, 98, p["panel"], p["line"]),
                  label(420, cy - 5, title, accent, 24, 650, "middle"),
                  label(420, cy + 26, desc, p["soft"], 21, 500, "middle")])
    return svg("Alpha Mosaic", "Agent Skills use MCP and ApplicationService to combine "
               "external research with deterministic analysis in a reproducible report.", 840, 322, a, p)


def recall(p):
    key = p["gold"]
    a = [label(26, 40, "RECALLFORGE   /   THE LEARNING CYCLE", key, 18, 650, track=1.8),
         path("M731 33h81", key),
         path("M105 110H735A80 80 0 0 1 815 190V202Q815 264 753 264H87Q25 264 25 202V190"
              "Q25 110 98 110", key, 2.2),
         path("M82 103l10 7-10 7", key, 2.4),
         rect(294, 242, 252, 38, p["bg"]),
         label(420, 271, "Saved study state", key, 22, 600, "middle")]
    for i, (symbol, name, caption) in enumerate([("book", "Study", "Topic map"),
                                                 ("recall", "Recall", "New questions"),
                                                 ("feedback", "Feedback", "Step scoring"),
                                                 ("repeat", "Retest", "Weak points")]):
        x = 138 + 188 * i
        a.extend([dot(x, 110, 40, p["panel"], key, 2), glyph(symbol, x - 22, 88, key, .92),
                  label(x, 189, name, p["ink"], 26, 650, "middle"),
                  label(x, 221, caption, p["soft"], 21, 500, "middle")])
        if i:
            a.append(path(f"M{x-100} 103l8 7-8 7", key, 2.4))
    return svg("RecallForge Skill", "Lessons, original questions, feedback and retesting. "
               "Saved progress informs the next lesson.", 840, 298, a, p)


def cpath(p):
    a = [label(32, 52, "C·PATH   /   BROWSER LAB", p["blue"], 18, 650, track=1.4),
         label(30, 116, "Learn C by Doing", p["ink"], 46, 600, font=SERIF),
         label(33, 158, "48 exercises   ·   240 local tests", p["soft"], 23),
         rect(462, 23, 354, 154, p["panel"], p["line"]),
         label(490, 65, "stdin", p["soft"], 21, font=MONO),
         label(490, 106, "a + b", p["blue"], 24, 600, font=MONO),
         label(490, 146, "stdout", p["soft"], 21, font=MONO),
         label(782, 65, "13  29", p["ink"], 22, 600, "end", MONO),
         path("M622 98H775m-8-8 8 8-8 8", p["blue"], 2),
         label(782, 146, "42", p["leaf"], 26, 700, "end", MONO)]
    return svg("C·Path", "Add two integers in the browser. 13 + 29 = 42.", 840, 200, a, p)


def toolkit(p, narrow=False):
    rows = [
        ("layers", "Computing", "Python · C · TypeScript"),
        ("network", "AI & agents", "MCP · Agent Skills · LLMs"),
        ("vision", "Vision & algorithms", "OpenCV · YOLO · Kalman"),
        ("chip", "Embedded & edge", "K230 · CanMV · Jetson"),
        ("track", "Robotics", "Tracking · Motion prediction"),
        ("web", "Software & web", "React · Tauri · FastAPI"),
        ("report", "Data & research", "SQLite · NumPy · Pandas"),
        ("bridge", "Testing & CI", "pytest · Playwright · Actions"),
    ]
    a = []
    for i, (icon, title, caption) in enumerate(rows):
        cols = 1 if narrow else 2
        x, y = 14 + i % cols * 412, 14 + i // cols * 103
        a.extend([rect(x, y, 400, 91, p["panel"], p["line"]),
                  glyph(icon, x + 17, y + 28, p["teal" if i % 2 else "blue"], .76),
                  label(x + 70, y + 37, title, p["ink"], 23, 650),
                  label(x + 70, y + 67, caption, p["soft"], 20)])
    return svg("Technical toolkit", ". ".join(f"{t} — {c}" for _, t, c in rows),
               428 if narrow else 840, 840 if narrow else 428, a, p)


def method(p, narrow=False):
    steps = ["Explore", "Learn", "Design", "Experiment", "Build", "Validate", "Iterate"]
    if narrow:
        a = [path("M488 38Q520 38 520 80T483 122h-13m7-7-7 7 7 7", p["teal"])]
        for x, y, direction in [(105, 38, 1), (224, 38, 1), (350, 38, 1), (360, 122, -1), (190, 122, -1)]:
            a.append(path(f"M{x} {y}h{direction*18}m{-direction*6}-6 {direction*6} 6 {-direction*6} 6", p["teal"]))
        for i, (name, x) in enumerate(zip(steps, [56, 173, 296, 430, 420, 265, 102])):
            a.append(label(x, 45 if i < 4 else 129, name, p["ink"], 21, 600, "middle"))
        return svg("Learning through experiments", " → ".join(steps), 540, 160, a, p)
    a = [path("M64 48H776", p["line"], 3)]
    for i, name in enumerate(steps):
        x = [64, 175, 284, 420, 550, 658, 776][i]
        accent = p["teal" if i < 3 else "blue" if i < 5 else "leaf"]
        a.extend([dot(x, 48, 20, p["panel"], accent, 2),
                  label(x, 55, str(i + 1), accent, 20, 600, "middle", MONO),
                  label(x, 102, name, p["ink"], 21, 600, "middle")])
    return svg("Learning through experiments", " → ".join(steps), 840, 132, a, p)


def mobile_hero(p):
    # Keep the field illustration and reflow the typography on narrow screens.
    a = ['<clipPath id="crop"><rect x="324" y="2" width="214" height="216" rx="16"/></clipPath>',
         '<g clip-path="url(#crop)">', '<g transform="translate(-102 20) scale(.72)">',
         field(p), '</g>', '</g>',
         label(21, 39, "NANJING AGRICULTURAL UNIVERSITY", p["teal"], 15, 650, track=.5),
         label(18, 112, "Siri Zhao", p["ink"], 71, 500, font=SERIF, track=-2),
         label(22, 156, "Agronomy × Computer Science", p["ink"], 19, 600),
         label(22, 194, "UNDERGRADUATE  /  2025 COHORT", p["soft"], 16, 600, font=MONO)]
    return svg("Siri Zhao", "Agronomy and computer science at Nanjing Agricultural University.",
               540, 220, a, p)


FIGURES = {
    "profile/hero": hero, "profile/interests": interests,
    "profile/pestmotion-architecture": pestmotion, "profile/learning": method,
    "profile/toolkit": toolkit, "profile/hero-mobile": mobile_hero,
    "profile/toolkit-mobile": lambda p: toolkit(p, narrow=True),
    "profile/learning-mobile": lambda p: method(p, narrow=True),
    "projects/cleantext-ecosystem": ecosystem, "projects/cleantext-architecture": architecture,
    "projects/alpha-architecture": alpha, "projects/recallforge-loop": recall,
    "projects/cpath": cpath,
}


if __name__ == "__main__":
    for name, draw in FIGURES.items():
        for mode, colors in THEMES.items():
            out = ROOT / f"{name}-{mode}.svg"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(draw(colors), encoding="utf-8", newline="\n")
    print(f"Rendered {len(FIGURES)} illustrations in {len(THEMES)} themes.")
