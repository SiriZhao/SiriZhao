# Profile maintenance

This repository is the public profile README for `SiriZhao`. Keep every claim tied to public project source, releases or documentation. Identity facts (undergraduate, Agronomy major, Computer Science and Technology minor) come from the owner.

## File map

| Path | Role |
| --- | --- |
| `README.md` | Full Chinese homepage (GitHub default) |
| `README.en.md` | Full English homepage, same structure and facts |
| `README.zh-CN.md` | Compatibility redirect for old links only |
| `assets/profile/` | Hero, PestMotion system diagram, engineering workflow (light/dark pairs) |
| `assets/projects/` | Project diagrams, brand banner, real screenshots |
| `assets/generated/` | Activity snapshot + contribution trail, written only by the workflow |
| `scripts/make_project_art.py` | Regenerates all hand-designed light/dark SVG pairs |
| `scripts/render_activity.py` | Renders the activity snapshot from public repo metadata |
| `scripts/check_profile.py` | Local asset / link / anchor / language-parity checks |
| `.github/workflows/activity.yml` | Monday & Thursday activity asset refresh |

## Edit the page

1. Edit `README.md` and `README.en.md` together. Project order is fixed: CleanText Studio → PestMotion → Alpha Mosaic → RecallForge Skill, then more projects, method, research, open source, activity, contact.
2. Keep the tech-stack table grouped by domain, not by project. Mark unreleased work as **开发中 / in development** and unverified hardware or planned work as **研究中 / 计划 / research / planned**.
3. Status lines must distinguish: released version, prerelease, development candidate (unreleased), private research. Never describe a plan as shipped, or host-side tests as on-device acceptance.
4. Run `python scripts/check_profile.py` before committing. It verifies local assets, SVG validity, internal anchors, and zh/en link parity; add `--network` to also check external URLs.

## Visual assets

- **Generated pairs** (run `python scripts/make_project_art.py`): `hero-*`, `pestmotion-architecture-*`, `ai-engineering-*`, `alpha-architecture-*`, `cleantext-architecture-*`, `recallforge-loop-*`, `meridian-*`, `meridian-mobile-*`. Geometry lives once in the script; light and dark palettes are emitted together. Solid stroke = implemented with evidence; dashed = research / planned / unavailable / team boundary.
- **Binary assets, not generated** — replace only with real captures and update the caption version:
  - `cleantext-light.png` / `cleantext-dark.png` / `cleantext-conversion.png`: CleanText Studio **v2.5.5** desktop screenshots (hash-matched to `CleanText-Studio/assets/screenshots/v2.5.5/`). Replace both theme copies together when the release changes.
  - `cleantext-v3-prompt-studio.png` / `cleantext-v3-ai-writing.png`: **v3.0.0 development candidate** Web workspace captures (Chromium). Unreleased; replace or remove when v3 ships and new captures exist. Do not use captures with placeholder text defects.
  - `pestmotion-studio-live.jpg`: real Windows USB/CanMV Studio capture; keep the "not hardware acceptance" caption.
  - `recallforge-banner.svg`: copied from `recallforge-skill/assets/brand/`; refresh from upstream when the brand changes.
- SVGs must stay script-free, external-font-free and tracker-free. All important banner text is repeated in Markdown body.

## Version hygiene

- CleanText Studio: check `releases/latest` and the public `main` README release block. v3 work lives in local branches; do not describe it as released until a public release exists.
- Alpha Mosaic: check `releases` (prerelease tags included) and `CURRENT_STATE.md` / delivery reports on the release branch.
- RecallForge Skill / AI, Meridian Alpha, C·Path: check `releases/latest` and README status lines.
- PestMotion: private. Public text stays at the authorized abstraction level; no private paths, parameters, datasets or commit history.

## Activity workflow

Open **Actions → Update profile activity → Run workflow** to refresh manually; it also runs Monday and Thursday (`23 4 * * 1,4`). It commits only changed files under `assets/generated/`. If images stop updating, check run logs; leave the previous valid image in place when an API request fails. The workflow does not fabricate statistics.

## Language parity

`README.md` (zh) and `README.en.md` (en) must keep identical project order, section order, status facts, tech-stack rows, asset references and project links. English is written for an international open-source / academic audience, not machine-translated. `README.zh-CN.md` stays a redirect; do not rebuild a third full copy.

## Source checks

- CleanText Studio: [README](https://github.com/SiriZhao/CleanText-Studio/blob/main/README.md), [latest release](https://github.com/SiriZhao/CleanText-Studio/releases/latest)
- Alpha Mosaic: [README](https://github.com/SiriZhao/alpha-mosaic/blob/main/README.md), [current state](https://github.com/SiriZhao/alpha-mosaic/blob/main/CURRENT_STATE.md)
- RecallForge Skill: [README](https://github.com/SiriZhao/recallforge-skill/blob/main/README.md), [SKILL.md](https://github.com/SiriZhao/recallforge-skill/blob/main/SKILL.md)
- RecallForge AI: [README](https://github.com/SiriZhao/recallforge-ai/blob/main/README.md)
- Meridian Alpha: [README](https://github.com/SiriZhao/meridian-alpha/blob/main/README.md), [ADR-001](https://github.com/SiriZhao/meridian-alpha/blob/main/docs/adr/ADR-001-system-boundaries.md)
- C·Path: [README](https://github.com/SiriZhao/c-path/blob/main/README.md)

For manual pinning, use this order where space permits: CleanText Studio, alpha-mosaic, recallforge-skill, meridian-alpha, c-path, recallforge-ai. GitHub's profile editor controls pins; this repository does not use a private API to alter them.