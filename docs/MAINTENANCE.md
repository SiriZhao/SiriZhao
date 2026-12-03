# Profile maintenance

This repository is the public profile README for `SiriZhao`. Keep every claim tied to public project source, releases, documentation or real experiment records. Identity facts (undergraduate, Agronomy major, Computer Science and Technology minor) come from the owner.

## File map

| Path | Role |
| --- | --- |
| `README.md` | Full Chinese homepage (GitHub default) |
| `README.en.md` | Full English homepage, same structure and facts |
| `README.zh-CN.md` | Compatibility redirect for old links only |
| `assets/profile/` | Hero, PestMotion system diagram, engineering workflow, PestMotion stills / demo (light/dark pairs) |
| `assets/projects/` | Project diagrams, product ecosystem, brand banner, real screenshots, WeChat assets |
| `assets/generated/` | Contribution trail (shown) + activity snapshot (workflow output, no longer referenced), written only by the workflow |
| `scripts/make_project_art.py` | Regenerates all hand-designed light/dark SVG pairs |
| `scripts/render_activity.py` | Renders the activity snapshot from public repo metadata |
| `scripts/check_profile.py` | Local asset / link / anchor / language-parity checks |
| `.github/workflows/activity.yml` | Monday & Thursday activity asset refresh |

## Edit the page

1. Edit `README.md` and `README.en.md` together. Project order is fixed: CleanText Studio → PestMotion → Alpha Mosaic → RecallForge Skill, then more projects, method, research, open source, activity, contact.
2. Keep the tech-stack table grouped by domain, not by project, and place it before the projects. Mark release-finalizing candidates as **即将发布 / upcoming** and study or planning work as **研究中 / 计划 / research / planned**.
3. Status lines must distinguish: released version, upcoming release, prerelease, submitted-for-review, private research. State completed validation plainly (e.g. PestMotion hardware integration and on-device acceptance completed); never describe a plan as shipped.
4. Tone: natural, confident, positive. Describe what was built and validated; avoid audit-style disclaimers ("does not claim / does not constitute / evidence boundary" phrasing). Keep factual limits as plain engineering statements (private source, team-owned parts, generic detector classes in public replays).
5. Run `python scripts/check_profile.py` before committing. It verifies local assets, SVG validity, internal anchors, and zh/en link parity; add `--network` to also check external URLs.

## Visual assets

- **Generated pairs** (run `python scripts/make_project_art.py`): `hero-*`, `pestmotion-architecture-*`, `ai-engineering-*`, `alpha-architecture-*`, `cleantext-architecture-*`, `cleantext-ecosystem-*`, `recallforge-loop-*`, `meridian-*`, `meridian-mobile-*`. Geometry lives once in the script; light and dark palettes are emitted together. Solid stroke = implemented and validated; dashed = research / planned / unavailable / team boundary.
- **Binary assets, not generated** — replace only with real captures and update the caption version:
  - `cleantext-v3-cleanup-{light,dark}.png`, `cleantext-v3-prompt-{light,dark}.png`, `cleantext-v3-writing-{light,dark}.png`, `cleantext-v3-conversion-{light,dark}.png`: **v3.0.0 candidate** web workbench captures (Chromium, Chinese UI, real processed documents). Replace both theme copies together; never use captures with placeholder-text defects. When v3.0.0 ships, refresh captures from the released build.
  - `cleantext-wechat-about.webp` / `cleantext-wechat-features.webp`: JingWen mini program v2.0.0 about / feature pages (phone status bar cropped only). `cleantext-wechat-code.webp`: **official mini-program code, original image — never redraw, regenerate or AI-reconstruct it**; replace only with a newly exported official code.
  - `pestmotion-studio-{light,dark}.png`: real Studio experiment replay stills (frame 480, four tracked targets, detailed-label layer off). `pestmotion-workbench.gif` / `.mp4`: 12-second workbench replay demo assembled from real consecutive captures. Keep the caption stating that public replays use a generic COCO detector and pest-specific weights stay in the research workspace.
  - `recallforge-banner.svg`: copied from `recallforge-skill/assets/brand/`; refresh from upstream when the brand changes.
- **Never publish**: Anna developer-console review screenshots (reference-only material), private PestMotion source / parameters / datasets, local machine paths.
- SVGs must stay script-free, external-font-free and tracker-free. All important banner text is repeated in Markdown body.

## Version hygiene

- CleanText Studio: stable line is v2.5.5-r1 (`releases/latest`); **v3.0.0 is upcoming** — candidate validation passed, release finalization in progress. Do not describe v3 as released until a public release exists. JingWen mini program version comes from its `package.json` (v2.0.0), not from stale config descriptions. Anna Edition status is **Submitted for Review**; update only when the review outcome is known.
- Alpha Mosaic: check `releases` (prerelease tags included) and `CURRENT_STATE.md` / delivery reports on the release branch.
- RecallForge Skill / AI, Meridian Alpha, C·Path: check `releases/latest` and README status lines. RecallForge Skill host facts include the completed Doubao Office installation test.
- PestMotion: private source. Hardware–software integration and on-device acceptance are completed (K230 serial capture, edge-CPU inference, 30-minute stability run); public text stays at the authorized abstraction level with no private paths, parameters, datasets or commit history.

## Activity workflow

Open **Actions → Update profile activity → Run workflow** to refresh manually; it also runs Monday and Thursday (`23 4 * * 1,4`). It commits only changed files under `assets/generated/`. The contribution trail (snake) is shown expanded by default in both READMEs; the activity snapshot SVGs remain workflow output but are no longer referenced by the pages. If images stop updating, check run logs; leave the previous valid image in place when an API request fails.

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