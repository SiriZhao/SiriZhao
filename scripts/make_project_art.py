"""Draw the profile from editable SVG primitives. Run with Python 3.10+."""
from html import escape
from math import atan2, cos, degrees, sin, tau
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets"
THEMES = {
    "light": dict(bg="#F1F6F8", panel="#FFFFFF", ink="#122C45", soft="#455F75",
                  blue="#225C9F", teal="#096C70", leaf="#287551", gold="#996226",
                  line="#C7D8DF"),
    "dark": dict(bg="#101F30", panel="#192D41", ink="#F3F7FB", soft="#B0C7D8",
                 blue="#90BFFF", teal="#72D4CE", leaf="#99D9AF", gold="#F0C581",
                 line="#334C61"),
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


def orbit(p):
    """Project elliptical sections along a figure eight, starting at its lower opening."""
    sections = []
    for i in range(160):
        t = tau * i / 160
        x = 145 * cos(t)
        y = 52 * sin(2 * t) - 22 * cos(t)
        order = t if t < 3.75 else t - tau
        rx = 40 + 12 * cos(t * 3)
        ry = 22 + 8 * sin(t * 2)
        angle = degrees(atan2(104 * cos(2 * t) + 22 * sin(t), -145 * sin(t))) + 90
        color = "url(#signal)" if t <= tau / 2 else p["blue"]
        sections.append((order, f'<ellipse cx="0" cy="0" rx="{rx:.1f}" ry="{ry:.1f}" '
                         f'transform="translate({x:.1f} {y:.1f}) rotate({angle:.1f})" '
                         f'fill="{p["bg"]}" fill-opacity=".42" stroke="{color}" stroke-width="1.45"/>'))
    return "\n".join(ellipse for _, ellipse in sorted(sections))


def hero(p, narrow=False):
    w, h = (560, 202) if narrow else (960, 272)
    x, y, scale = (432, 102, .58) if narrow else (728, 133, 1)
    a = [f'<linearGradient id="signal" x1="0" x2="1"><stop stop-color="{p["teal"]}"/>'
         f'<stop offset="1" stop-color="{p["blue"]}"/></linearGradient>',
         f'<g transform="translate({x} {y}) scale({scale})">',
         f'<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
         f'{dot(8, 8, 1.2, p["line"])}</pattern>',
         rect(-212, -122, 424, 244, "url(#dots)"),
         path("M-210 0H210M0 -120V120", p["line"], 1),
         path("M-169 -90h22m-11 -11v22M141 90h22m-11 -11v22", p["soft"], 1.5),
         orbit(p), "</g>"]
    left = 21 if narrow else 44
    a.extend([label(left, 32 if narrow else 43, "NANJING AGRICULTURAL UNIVERSITY",
                    p["teal"], 14 if narrow else 17, 650, track=.4 if narrow else 1.7),
              label(left - 4, 109 if narrow else 151, "Siri Zhao", p["ink"],
                    60 if narrow else 89, 700, track=-2.6 if narrow else -4),
              label(left, 149 if narrow else 204, "AI Agent  /  Robotics  /  Software", p["blue"],
                    17 if narrow else 27, 600),
              label(left, 181 if narrow else 242, "UNDERGRADUATE  ·  2025 COHORT",
                    p["soft"], 15 if narrow else 18, 500, font=MONO, track=1)])
    return svg("Siri Zhao", "Nanjing Agricultural University, 2025 cohort. "
               "AI Agent, Robotics and Software.", w, h, a, p)






# Each glyph uses a 48-unit square. Shared strokes keep small figures legible.
GLYPHS = {
    "network": "M10 12L24 24L39 9M24 24L10 37M24 24L39 37 M5 7h10v10H5z M34 4h10v10H34z M5 32h10v10H5z M34 32h10v10H34z",
    "layers": "M3 14L24 4L45 14L24 24Z M3 24L24 34L45 24 M3 34L24 44L45 34",
    "report": "M8 4H30L40 14V44H8Z M29 5V15H39 M15 34V28M23 34V21M31 34V25",
    "book": "M4 8Q14 5 24 12Q34 5 44 8V39Q34 36 24 43Q14 36 4 39Z M24 12V43",
    "recall": "M14 17a10 10 0 1 1 15 8q-5 3-5 8 M23 40h2",
    "feedback": "M5 6H43V35H24L14 43V35H5Z M15 20l6 6 12-12",
    "repeat": "M6 21A18 18 0 0 1 38 13L42 18M42 7v11H31M42 27A18 18 0 0 1 10 35L6 30M6 41V30H17",
    "desktop": "M4 6h40v27H4zM24 34v8M14 42h20",
    "web": "M4 8h40v32H4z M4 17h40M10 12h1M16 12h1M22 12h1",
    "phone": "M12 4h24v40H12zM20 9h8M22 39h4",
    "bridge": "M8 5h13v13H8zM27 30h13v13H27z M14 18v18h13M34 30V12H21",
}


def glyph(name, x, y, color, scale=1):
    return (f'<g transform="translate({x} {y}) scale({scale})">' +
            path(GLYPHS[name], color, 2.65) + "</g>")


def cards(p, title, desc, items, accent):
    """Parallel product and architecture cards."""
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
    return svg(title, desc, w, 258, a, p)


def ecosystem(p):
    return cards(p, "CleanText Studio   /   Products", "Four ways to work with structured text.", [
        ("desktop", "Desktop", "Windows", "macOS · Linux"),
        ("web", "Web", "Browser", "Web Workers"),
        ("phone", "JingWen", "WeChat", "Mini Program"),
        ("bridge", "Anna Edition", "Executa", "DOCX · TXT"),
    ], "teal")


def architecture(p):
    return cards(p, "CleanText Studio   /   v3.5.0",
                 "Desktop and Web share a Rust table scanner through a native library and WebAssembly.", [
        ("desktop", "Desktop", "Tauri 2 · React 19", "Python sidecar"),
        ("layers", "Table scanner", "Rust · cts-structure", "Native library · WASM"),
        ("web", "Web", "React 19 · Workers", "KaTeX · DOCX"),
    ], "teal")


def motion_sketch(index, p):
    """Conceptual diagrams use normalized geometry, independent of research data."""
    c = (p["blue"], p["teal"], p["leaf"])[index]
    if index == 0:
        shapes = [rect(13, 4, 161, 96, p["bg"], p["line"], 8),
                  path("M25 27V16h12 M150 16h12v11 M25 77v11h12 M150 88h12V77", c),
                  path("M13 51h161M92 4v96", p["line"], 1)]
        for x, y, size in [(41, 29, 35), (88, 62, 24), (130, 22, 19)]:
            shapes.extend([rect(x, y, size, size, "none", c, 2),
                           dot(x + size / 2, y + size / 2, 3.5, c)])
        return shapes
    if index == 1:
        shapes = [path("M8 93H180 M8 14V93", p["line"]),
                  path("M86 53Q134 11 177 9Q155 44 168 77Q119 36 86 53Z", c, 1, .13, c),
                  path("M8 83C31 82 64 69 86 53", c, 2.8),
                  path("M86 53Q125 27 175 43", c, 2.8, extra='stroke-dasharray="5 6"'),
                  path("M86 53L150 8", p["soft"], 1.5, .8, extra='stroke-dasharray="2 5"')]
        for x, y in [(15, 82), (37, 77), (60, 70), (86, 53)]:
            shapes.append(dot(x, y, 4, p["panel"], c, 2.5))
        shapes.append(dot(175, 43, 5, c))
        return shapes
    shapes = [path("M20 88L57 15H177L140 88Z", p["line"], 1.5, fill=p["bg"])]
    for x in range(40, 140, 20):
        shapes.append(path(f"M{x} 88l37-73", p["line"], 1))
    for i in range(1, 4):
        shapes.append(path(f"M{20+i*9} {88-i*18}h120", p["line"], 1))
    shapes.extend([path("M40 88L68 33H88L69 70H89L108 33H128L109 70H129L148 33",
                        c, 2.8), dot(40, 88, 5, c), dot(148, 33, 6, p["panel"], c, 3)])
    return shapes


def pestmotion(p, narrow=False):
    title = "PestMotion   /   Vision  ·  Algorithm  ·  Robotics"
    desc = "System concept. Visual observations feed tracking and prediction. The robotics team studies mapping and navigation in simulation."
    w, h = (468, 528) if narrow else (900, 336)
    a = [label(24, 38, "PESTMOTION   /   RESEARCH MAP", p["soft"], 18, 650, track=1.8)]
    items = [("Vision", "K230  /  Jetson", "Detection frames"),
             ("Algorithm", "Multi-scale forecasts", "Tracking  /  IMM"),
             ("Robotics", "ROS 2  /  Gazebo", "Mapping  /  Nav2")]
    for i, (name, line1, line2) in enumerate(items):
        left, top = (14, 58 + i * 157) if narrow else (18 + i * 297, 60)
        color = (p["blue"], p["teal"], p["leaf"])[i]
        a.append(rect(left, top, 440 if narrow else 270, 141 if narrow else 255, p["panel"], p["line"]))
        dx, dy = (left + 4, top + 20) if narrow else (left + 40, top + 19)
        a.extend([f'<g transform="translate({dx} {dy})">', *motion_sketch(i, p), "</g>"])
        tx = left + 202 if narrow else left + 135
        ty = top + 49 if narrow else top + 164
        align = "start" if narrow else "middle"
        a.extend([label(tx, ty, name, color, 27, 650, align),
                  label(tx, ty + 35, line1, p["ink"], 21, 500, align),
                  label(tx, ty + 63, line2, p["soft"], 20, 500, align)])
        if i and not narrow:
            a.append(path(f"M{left-22} 132h17m-6-6 6 6-6 6", p["soft"], 2))
        elif i:
            a.append(path(f"M99 {top-14}v12m-5-5 5 5 5-5", p["soft"], 2))
    return svg(title, desc, w, h, a, p)



def alpha(p, narrow=False):
    """Native connector and paired backtests from docs/agent-suite.md and docs/reference/nvda-stress.csv."""
    w, h = (468, 574) if narrow else (900, 320)
    ink, soft, key = p["ink"], p["soft"], p["blue"]
    a = [label(24, 38, "ALPHA MOSAIC   /   AGENT RESEARCH", key, 18, 650, track=1.5)]
    # A tile represents one tool on the corresponding local MCP server.
    x = 22 if narrow else 18
    groups = [("Research", 10, key), ("Evidence", 4, p["teal"]), ("Lab", 14, p["leaf"])]
    a.extend([rect(x, 58, 424, 242, p["panel"], p["line"]),
              label(x + 22, 99, "6 Skills", ink, 26, 650),
              path(f"M{x+126} 90h40m-8-8 8 8-8 8", key, 2.5),
              label(x + 188, 99, "3 MCP servers", ink, 26, 650),
              label(x + 22, 131, "Local servers", soft, 20),
              label(x + 402, 131, "28 tools", soft, 20, 600, "end"),
              path(f"M{x+22} 146h380", p["line"], 1.5)])
    for i, (name, n, accent) in enumerate(groups):
        y = 179 + 44 * i
        a.extend([label(x + 22, y, name, ink, 22, 550),
                  label(x + 402, y, str(n), accent, 23, 650, "end", MONO)])
        for j in range(n):
            a.append(rect(x + 142 + 15 * j, y - 16, 11, 18, accent, radius=3))

    # The two bars share a zero baseline. Both runs use the same one-way costs.
    x, y = (22, 313) if narrow else (458, 58)
    a.extend([rect(x, y, 424, 242, p["panel"], p["line"]),
              label(x + 22, y + 41, "Net CAGR vs. SPTR", ink, 26, 650),
              label(x + 22, y + 73, "Backtest  ·  2015–2025  ·  15 bp per side", soft, 20),
              path(f"M{x+22} {y+88}h380", p["line"], 1.5)])
    zero = x + 166
    for i, (name, gap, accent) in enumerate([("Baseline", 0.56, p["teal"]),
                                              ("Excluding NVDA", -0.28, p["gold"])]):
        baseline = y + 123 + 66 * i
        length = round(abs(gap) * 375)
        a.extend([label(x + 22, baseline, name, ink, 22, 550),
                  label(x + 402, baseline, f"{gap:+.2f} pp".replace("-", "−"), accent, 23, 650, "end", MONO),
                  path(f"M{x+22} {baseline+21}h380", p["line"], 1.5),
                  rect(zero if gap > 0 else zero - length, baseline + 14, length, 14, accent, radius=5),
                  path(f"M{zero} {baseline+10}v22", ink, 2)])
    return svg("Alpha Mosaic", "Six Skills use 28 tools across three local MCP servers "
               "(Research 10, Evidence 4, Lab 14). "
               "In the 2015–2025 backtest at 15 bp per side, the net CAGR gap versus SPTR "
               "was +0.56 percentage points at baseline and −0.28 after excluding NVDA.", w, h, a, p)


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


def codetrail(p):
    """Illustrate the three right shifts in the array insertion exercise."""
    key = p["teal"]
    a = [label(32, 52, "38 LANGUAGES   /   12 STUDY PLANS", key, 18, 650, track=1.25),
         label(30, 119, "CodeTrail", p["ink"], 58, 600, font=SERIF),
         label(33, 161, "944 lessons   ·   3,064 exercises", p["soft"], 23),
         rect(428, 18, 392, 164, p["panel"], p["line"])]
    for row, values in enumerate(((3, 5, 8, 9, 12), (3, 5, 7, 8, 9, 12))):
        y = 57 + 86 * row
        for col, value in enumerate(values):
            x = 474 + 60 * col
            new = value == 7
            ink = p["panel"] if new else p["blue"] if value > 7 else p["soft"]
            a.extend([rect(x - 24, y - 22, 48, 44, key if new else p["bg"],
                           key if new else p["line"], 8),
                      label(x, y + 8, str(value), ink, 24, 650, "middle", MONO)])
    for x in (594, 654, 714):
        a.append(path(f"M{x} 86l55 28m-4-10 4 10-11 2", p["blue"], 2.5))
    return svg("CodeTrail", "Insert 7 at index 2. The values 12, 9 and 8 each move one place "
               "to the right.", 840, 200, a, p)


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


FIGURES = {
    "profile/hero": hero,
    "profile/pestmotion-architecture": pestmotion, "profile/learning": method,
    "profile/hero-mobile": lambda p: hero(p, narrow=True),
    "profile/pestmotion-architecture-mobile": lambda p: pestmotion(p, narrow=True),
    "profile/learning-mobile": lambda p: method(p, narrow=True),
    "projects/cleantext-ecosystem": ecosystem, "projects/cleantext-architecture": architecture,
    "projects/alpha-architecture": alpha,
    "projects/alpha-architecture-mobile": lambda p: alpha(p, narrow=True),
    "projects/recallforge-loop": recall,
    "projects/codetrail": codetrail,
}


if __name__ == "__main__":
    for name, draw in FIGURES.items():
        for mode, colors in THEMES.items():
            out = ROOT / f"{name}-{mode}.svg"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(draw(colors), encoding="utf-8", newline="\n")
    print(f"Rendered {len(FIGURES)} illustrations in {len(THEMES)} themes.")
