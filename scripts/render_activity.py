"""Add descriptions and a motion preference to the contribution SVGs from snk."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets" / "generated"
TITLE = "<title>GitHub contributions · Siri Zhao</title>"
DESCRIPTION = "A snake collects the daily squares on Siri Zhao’s GitHub contribution calendar."
REDUCED_MOTION = "@media (prefers-reduced-motion: reduce){*{animation:none!important}.s{display:none}}"


def prepare(path: Path) -> None:
    svg = path.read_text(encoding="utf-8")
    if not all(marker in svg for marker in ("<desc>", "</style>", "@keyframes", 'class="s ')):
        raise ValueError(f"Expected an animated contribution calendar in {path.name}")
    if TITLE not in svg:
        svg = svg.replace("<desc>", f"{TITLE}<desc>{DESCRIPTION} ", 1)
    if REDUCED_MOTION not in svg:
        svg = svg.replace("</style>", REDUCED_MOTION + "</style>", 1)
    path.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for theme in ("light", "dark"):
        prepare(ROOT / f"activity-{theme}.svg")
