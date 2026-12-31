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
SANS = "Segoe UI, Helvetica, Arial, PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"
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


def hero(p, zh, narrow):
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

    x = 23 if narrow else 42
    school = "南京农业大学   /   2025 级本科生" if zh else "NANJING AGRICULTURAL UNIVERSITY"
    fields = "机器人  /  AI 智能体  /  软件开发" if zh else "Robotics  /  AI Agents  /  Software"
    study = "主修农学  ·  辅修计算机科学与技术" if zh else "Undergraduate  ·  2025 cohort"
    a.extend([
        label(x, 36 if narrow else 38, school, p["teal"], (19 if zh else 14) if narrow else (21 if zh else 17), 650, track=.3 if narrow else 1.2),
        label(x-3, 106 if narrow else 148, "Siri Zhao", p["ink"], 60 if narrow else 88, 700, track=-2.8),
        label(x, 147 if narrow else 199, fields, p["blue"], 19 if zh and narrow else 17 if narrow else 26, 650),
        label(x, 179 if narrow else 238, study, p["soft"], 17 if narrow else 20)
    ])
    return svg("Siri Zhao", " · ".join((school, fields, study)), w, h, a, p)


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


def motion_sketch(index, p):
    """Illustrate one crop, three forecast horizons and a simulated inspection route."""
    blue, teal, green = p["blue"], p["teal"], p["leaf"]
    line, paper = p["line"], p["panel"]
    if index == 0:
        # A crop from the full view, linked to the same target at greater magnification.
        a = [rect(4, 8, 130, 89, p["bg"], line, 8),
             path("M18 83Q18 22 101 26Q90 83 18 83Z", green, 1.5, .14, green),
             path("M12 89Q59 45 101 26M35 69L34 48M43 63L71 65M57 54L59 36", green, 1.6, .8),
             path("M14 30V18H26M112 18h12v12M14 75v12h12", blue, 2.2),
             rect(59, 37, 26, 26, "none", blue, 2),
             dot(72, 50, 3.5, teal)]
        for y, yy in [(37, 15), (63, 97)]:
            a.append(path(f"M85 {y}L147 {yy}", blue, 1.5, .85, extra='stroke-dasharray="4 4"'))
        a.extend([dot(146, 56, 39, paper, blue, 2.4),
                  path("M115 70Q142 42 167 34M128 59L129 36M143 49L166 56", green, 2, .55),
                  path("M125 46v-9h9M158 37h9v9M125 66v9h9M158 75h9v-9", teal, 2.2),
                  path("M134 50L157 62M134 62L157 50M138 43L154 69", teal, 2.5),
                  dot(146, 56, 8, teal, paper, 1.6), dot(140, 47, 4, teal)])
        return a
    if index == 1:
        # A curved path and three estimates. The width suggests growing uncertainty.
        a = [path("M6 94H182 M6 9V94", line, 1.6),
             path("M76 59Q121 6 173 12Q156 33 168 68Q128 34 76 59Z", teal, 1, .15, teal),
             path("M7 82C32 88 49 74 76 59", teal, 3.4),
             path("M76 59Q117 21 169 39", teal, 3, extra='stroke-dasharray="5 6"'),
             path("M76 59L157 7", p["soft"], 1.5, .8, extra='stroke-dasharray="2 5"')]
        for x, y in [(12, 83), (33, 81), (54, 72), (76, 59)]:
            a.append(dot(x, y, 4, paper, teal, 2.4))
        for x, y in [(93, 46), (111, 38), (169, 39)]:
            a.append(dot(x, y, 5.5, teal, paper, 1.7))
        a.extend([path("M7 12Q40 20 69 46", blue, 2.1, .75),
                  dot(8, 12, 4, paper, blue, 2), dot(36, 23, 4, paper, blue, 2),
                  dot(57, 36, 4, paper, blue, 2)])
        return a

    # Overhead view of a robot looking sideways into the neighbouring row.
    a = []
    for x in (18, 62, 106, 150):
        a.append(path(f"M{x} 6V101", line, 2))
        for y in (14, 36, 58, 80, 102):
            a.append(path(f"M{x} {y}q-10 0-10-10q10 0 10 10q10 0 10-10q-10 0-10 10",
                          green, 1.3, .78, green))
    a.extend([path("M40 98V24Q40 4 62 4T84 24V98", green, 3.2),
              path("M84 98Q84 111 106 111T128 95V15", green, 2, .9, extra='stroke-dasharray="5 5"'),
              dot(40, 98, 4, green), dot(128, 15, 5, paper, green, 2.5),
              path("M84 60L118 42Q128 60 118 78Z", teal, 1, .23, teal),
              rect(71, 43, 26, 34, paper, green, 6),
              path("M71 49v8m0 7v8M97 49v8m0 7v8", green, 4),
              path("M79 57l5 8 5-8", green, 2.4), dot(106, 60, 4.5, teal, paper, 2)])
    return a


def heading(p, width, title, side):
    return [path("M26 26v17", p["teal"], 4),
            label(40, 42, title, p["ink"], 23, 650),
            label(width-23, 41, side, p["teal"], 18, 600, "end")]


def pestmotion(p, zh, narrow):
    """The camera, track and map represent three different parts of the project."""
    title = "PestMotion"
    caption = "智能大豆除虫机器人" if zh else "Soybean pest control"
    platform = "RoboMaster 步兵战车" if zh else "RoboMaster infantry robot"
    tasks = ("自动巡检", "激光杀虫") if zh else ("Autonomous patrols", "Laser pest control")
    items = [
        ("双路视觉", "全图和局部一起看", "K230  →  Jetson Orin NX"),
        ("运动预测", "跟踪每个目标", "50、100、250 毫秒"),
        ("机器人仿真", "在大豆行间规划路线", "ROS 2  ·  Gazebo"),
    ] if zh else [
        ("Two cameras", "Full frames and crops", "K230  →  Jetson Orin NX"),
        ("Motion prediction", "One track per target", "50, 100 and 250 ms"),
        ("Robot simulation", "Routes in soybean fields", "ROS 2  ·  Gazebo"),
    ]
    w, h = (496, 611) if narrow else (960, 397)
    a = heading(p, w, title, caption)
    # Keep the robot's field tasks distinct from the three research panels.
    if narrow:
        a.extend([dot(28, 77, 5, p["leaf"]), label(43, 84, tasks[0], p["ink"], 21, 600),
                  dot(264, 77, 5, p["gold"]), label(279, 84, tasks[1], p["ink"], 21, 600)])
    else:
        a.extend([label(23, 84, platform, p["soft"], 21, 550),
                  dot(362, 77, 5, p["leaf"]), label(377, 84, tasks[0], p["ink"], 22, 600),
                  dot(673, 77, 5, p["gold"]), label(688, 84, tasks[1], p["ink"], 22, 600)])
    for i, (name, action, note) in enumerate(items):
        x, y = (16, 112 + 163*i) if narrow else (20 + i*312, 115)
        key = p[("blue", "teal", "leaf")[i]]
        a.append(rect(x, y, 464 if narrow else 296, 153 if narrow else 261, p["panel"], p["line"]))
        dx, dy = (x+11, y+20) if narrow else (x+57, y+16)
        a.extend([f'<g transform="translate({dx} {dy})">', *motion_sketch(i, p), "</g>"])
        tx, ty, align = (x+210, y+53, "start") if narrow else (x+148, y+163, "middle")
        a.extend([label(tx, ty, name, key, 27 if zh else 25, 650, align),
                  label(tx, ty+36, action, p["ink"], 22, 500, align),
                  label(tx, ty+66, note, p["soft"], 19, 500, align)])
    summary = " · ".join((caption, platform, *tasks))
    return svg(title, summary + " · " + " / ".join(" · ".join(r) for r in items), w, h, a, p)


def ecosystem(p, zh, narrow):
    w, h = (484, 438) if narrow else (940, 261)
    title = "CleanText Studio"
    caption = "四种用法" if zh else "Four editions"
    a = heading(p, w, title, caption)
    items = [
        ("desktop", "桌面版", "批量整理文档", "本地模型与云端 AI"),
        ("web", "网页版", "在浏览器中转换", "文件留在本机"),
        ("phone", "微信小程序", "净文", "在手机上导出 Word"),
        ("bridge", "Anna 版", "在 AI 工作区写作", "导入和导出 DOCX"),
    ] if zh else [
        ("desktop", "Desktop", "Batch conversion", "Local or cloud AI"),
        ("web", "Web", "In your browser", "Local processing"),
        ("phone", "JingWen", "WeChat mini app", "Export to Word"),
        ("bridge", "Anna Edition", "AI workspace", "DOCX import/export"),
    ]
    for i, (symbol, name, use, extra) in enumerate(items):
        x, y = (16+i%2*232, 62+i//2*184) if narrow else (16+i*230, 62)
        cx = x + 109
        ink = p["blue" if i%2==0 else "teal"]
        a += [rect(x, y, 218, 173, p["panel"], p["line"]),
              glyph(symbol, cx-21, y+14, ink, .88),
              label(cx, y+88, name, p["ink"], 24, 650, "middle"),
              label(cx, y+122, use, ink, 20, 550, "middle"),
              label(cx, y+150, extra, p["soft"], 19, 500, "middle")]
    return svg(title, caption+" · "+" / ".join(" · ".join(i[1:]) for i in items), w, h, a, p)


def architecture(p, zh, narrow):
    """Put the shared Rust source between the two consumers."""
    w, h = (488, 428) if narrow else (950, 244)
    title = "一套表格解析器" if zh else "One table parser"
    a = heading(p, w, title, "CleanText Studio")
    blocks = [
        ("desktop", "桌面版", "Tauri 2  ·  Python"),
        ("layers", "Rust 表格解析器", "原生库 / WebAssembly"),
        ("web", "网页版", "React 19  ·  Web Worker"),
    ] if zh else [
        ("desktop", "Desktop", "Tauri 2  ·  Python"),
        ("layers", "Rust table parser", "Native library / WASM"),
        ("web", "Web", "React 19  ·  Web Worker"),
    ]
    for i, (icon, name, notes) in enumerate(blocks):
        x, y = (19, 62+i*126) if narrow else (19+i*324, 65)
        width = 450 if narrow else 264
        color = p["teal" if i==1 else "blue"]
        a.append(rect(x, y, width, 94 if narrow else 159, p["panel"], color if i==1 else p["line"]))
        a.append(glyph(icon, x+26 if narrow else x+112, y+25 if narrow else y+18, color, .84))
        tx, ty, anchor = (x+95, y+41, "start") if narrow else (x+132, y+96, "middle")
        a.extend([label(tx, ty, name, color, 24, 650, anchor),
                  label(tx, ty+32, notes, p["soft"], 20, 500, anchor)])
    if narrow:
        a.extend([path("M244 160v24m-6-6 6 6 6-6", p["teal"], 2.5),
                  path("M244 310v-24m-6 6 6-6 6 6", p["teal"], 2.5)])
    else:
        a.extend([path("M292 143h42m-8-8 8 8-8 8", p["teal"], 2.5),
                  path("M658 143h-42m8-8-8 8 8 8", p["teal"], 2.5)])
    return svg(title, " · ".join(" ".join(a[1:]) for a in blocks), w, h, a, p)


def alpha(p, zh, narrow):
    """One dot per tool. Both bars share the same scale and zero."""
    w, h = (474, 598) if narrow else (944, 336)
    a = heading(p, w, "Alpha Mosaic", "2015 – 2025")
    x = 16
    a.extend([rect(x, 65, 442, 250, p["panel"], p["line"]),
              label(x+22, 108, "6 个智能体技能  ·  3 个 MCP 服务" if zh else "6 skills  ·  3 MCP servers", p["ink"], 26, 650),
              label(x+22, 143, "共 28 个研究工具" if zh else "28 tools across three services", p["soft"], 19),
              path(f"M{x+22} 160h398", p["line"], 1.5)])
    for i, total in enumerate((10, 4, 14)):
        name = (("研究","核对","实验") if zh else ("Research","Evidence","Experiments"))[i]
        y = 193+i*45
        ink = p[("blue","teal","leaf")[i]]
        a.append(label(x+22, y, name, p["ink"], 21, 600))
        for j in range(total):
            a.append(dot(x+164+j*16, y-7, 5.5, ink))
        a.append(label(x+415, y, str(total), ink, 22, 650, "end", MONO))
    x, y = (16,331) if narrow else (486,65)
    title = "策略与指数的年化收益差" if zh else "Annualized return vs. index"
    a.extend([rect(x, y, 442, 250, p["panel"], p["line"]),
              label(x+22, y+43, title, p["ink"], 26, 650),
              label(x+22, y+77, "标普 500 全收益指数  ·  单位为百分点" if zh else "S&P 500 Total Return  ·  percentage points", p["soft"], 19)])
    zero = x+174
    for i, gap in enumerate((.56, -.28)):
        name = (("可选英伟达","剔除英伟达") if zh else ("NVIDIA eligible","NVIDIA excluded"))[i]
        color = p["teal" if i==0 else "gold"]
        baseline = y+121+68*i
        length = abs(gap)*375
        a += [label(x+22, baseline, name, p["ink"], 22, 550),
              label(x+416, baseline, f"{gap:+.2f}".replace("-", "−"), color, 24, 650, "end", MONO),
              path(f"M{x+22} {baseline+23}h396", p["line"], 2),
              rect(zero-length*i, baseline+16, length, 14, color, radius=5),
              path(f"M{zero} {baseline+12}v22", p["ink"], 2)]
    desc = ("同一策略与指数相比，可选英伟达时领先 0.56 个百分点，剔除后落后 0.28 个百分点。"
            if zh else "The strategy led by 0.56 percentage points with NVIDIA eligible and trailed by 0.28 with it excluded.")
    return svg("Alpha Mosaic", desc, w, h, a, p)


def recall(p, zh, narrow):
    """Follow one lesson around a loop, with a vertical return on phones."""
    w, h = (476, 483) if narrow else (944, 300)
    key = p["gold"]
    caption = "复习一节课" if zh else "A review session"
    a = heading(p, w, "RecallForge Skill", caption)
    names = [("读讲义", "理清知识点"), ("合上书", "独立做一道新题"),
             ("看反馈", "找到出错的步骤"), ("隔几天", "换道题再试试")] if zh else [
             ("Read", "Map the topic"), ("Recall", "Try a fresh question"),
             ("Review", "Find the missed step"), ("Revisit", "Try again later")]
    if narrow:
        a.append(path("M65 104V410Q65 459 115 459H399Q444 459 444 416V106Q444 62 401 62H112Q65 62 65 104", key, 2.5))
    else:
        a.extend([path("M126 120H816Q908 120 908 196Q908 266 832 266H112Q36 266 36 196Q36 120 126 120", key, 2.4),
                  path("M69 117l9 4-7 7", key, 2.4)])
    for i, (name, hint) in enumerate(names):
        x, y = (65, 104+i*99) if narrow else (150+i*215, 120)
        a += [dot(x, y, 33, p["panel"], key, 2.5), glyph(("book","recall","feedback","repeat")[i], x-19, y-19, key, .8)]
        if narrow:
            a += [label(126,y-5,name,p["ink"],24,650),
                  label(126,y+26,hint,p["soft"],21)]
            if i:
                a.append(path(f"M59 {y-53}l6 7 6-7", key, 2.4))
        else:
            a += [label(x,201,name,p["ink"],25,650,"middle"),label(x,232,hint,p["soft"],20,500,"middle")]
            if i:
                a.append(path(f"M{x-115} 113l8 7-8 7", key, 2.4))
    if narrow:
        a.append(path("M438 258l6-7 6 7",key,2.4))
    else:
        a += [rect(295,248,354,38,p["bg"]),
              label(472,273,"下次从错题接着学" if zh else "Save progress for next time",key,21,600,"middle")]
    return svg("RecallForge Skill", " → ".join(k+" · "+v for k,v in names), w,h,a,p)


def codetrail(p, zh, narrow):
    w, h = (480, 338) if narrow else (922, 256)
    title = "码途  ·  CodeTrail" if zh else "CodeTrail"
    caption = "顺序表插入" if zh else "Array insertion"
    a = heading(p, w, title, caption)
    x, y = (16, 114) if narrow else (451, 28)
    a.append(rect(x, y, 448, 201, p["panel"], p["line"]))
    if narrow:
        a.append(label(240, 86, "把 7 插在 5 和 8 之间，移动 3 个数" if zh else "Make room for 7 by moving 3 numbers", p["ink"],22,600,"middle"))
    else:
        a += [label(28,112,"把 7 插在 5 和 8 之间" if zh else "Insert 7 between 5 and 8",p["ink"],30,650),
              label(28,163,"从右往左，依次挪动 12、9 和 8" if zh else "Shift 12, then 9, then 8 one place right.",p["soft"],21),
              label(28,211,"共移动 3 个数" if zh else "3 values move",p["teal"],23,650)]
    for row, values in enumerate(((3,5,8,9,12), (3,5,7,8,9,12))):
        cy = y+49+103*row
        for i, n in enumerate(values):
            cx = x+54+i*68
            color = p["panel" if n==7 else "blue" if n>7 else "soft"]
            a += [rect(cx-27,cy-25,54,50,p["teal" if n==7 else "bg"],p["teal" if n==7 else "line"],10),
                  label(cx,cy+9,str(n),color,26,650,"middle",MONO)]
    for dx in (190,258,326):
        a.append(path(f"M{x+dx} {y+81}l63 39m-4-12 4 12-13 1", p["blue"], 2.8))
    return svg(title, "插入 7 时，12、9 和 8 分别右移一位。" if zh else "Shift 12, 9 and 8 by one place to insert 7.",w,h,a,p)


def method(p, zh, narrow):
    """A real case from CleanText instead of abstract stage names."""
    w, h = (484, 320) if narrow else (922, 186)
    steps = ["写下一个分式", "导出 Word", "单独改分子", "存成测试用例"] if zh else [
        "Write a fraction", "Export to Word", "Edit the numerator", "Save a test case"]
    a = []
    for i, text in enumerate(steps):
        x, y = (42,46+76*i) if narrow else (124+225*i,65)
        key = p["teal" if i%2==0 else "blue"]
        if i<3:
            d = f"M{x} {y+21}v35m-6-6 6 6 6-6" if narrow else f"M{x+33} {y}h159m-8-7 8 7-8 7"
            a.append(path(d,p["soft"],1.8))
        a.extend([dot(x,y,21 if narrow else 28,p["panel"],key,2.5),
                  label(x,y+8,str(i+1),key,24,650,"middle",MONO),
                  label(x+55 if narrow else x, y+8 if narrow else y+72, text, p["ink"],24 if zh else 22,600,"start" if narrow else "middle")])
    return svg("测试公式转换" if zh else "Testing equation conversion", " → ".join(steps), w,h,a,p)


FIGURES = {
    "profile/hero": hero,
    "profile/pestmotion-architecture": pestmotion,
    "projects/cleantext-ecosystem": ecosystem,
    "projects/cleantext-architecture": architecture,
    "projects/alpha-architecture": alpha,
    "projects/codetrail": codetrail,
    "projects/recallforge-loop": recall,
    "profile/learning": method,
}


def render():
    for name, draw in FIGURES.items():
        for zh in (False, True):
            for narrow in (False, True):
                stem = name + ("-zh" if zh else "") + ("-mobile" if narrow else "")
                for mode, palette in THEMES.items():
                    out = ROOT / f"{stem}-{mode}.svg"
                    out.parent.mkdir(parents=True, exist_ok=True)
                    out.write_text(draw(palette, zh, narrow), encoding="utf-8", newline="\n")
    print(f"Rendered {len(FIGURES)} figures in two languages, widths and themes.")


if __name__ == "__main__":
    render()
