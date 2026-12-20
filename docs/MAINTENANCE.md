# Maintaining Siri Zhao’s profile

[English](../README.md) is the profile default. [简体中文](../README.zh-CN.md) is the full Chinese edition. [README.en.md](../README.en.md) keeps the previous English URL useful with links to both pages.

## Editing

1. Update the two pages together. Keep the project index, headings, stage labels, captions and image alternatives in sync. Use the entry year for the undergraduate cohort.
2. Check public releases, tags and documentation before changing a version. Match the architecture link to the version being described. Confirm research milestones and distribution updates with the owner.
3. Update the shared palette, labels and geometry in [make_project_art.py](../scripts/make_project_art.py). Edit both theme variants through the generator. Keep key facts in ordinary Markdown for readers on narrow screens and those using assistive technology.
4. Run the checks below with Python 3.10 or newer from the repository root. Review the diff and open both pages on GitHub at phone and desktop widths in both themes. Expand every disclosure, follow all project links and test the language switch.

```sh
python scripts/make_project_art.py
python scripts/check_profile.py --network
git diff --check
```

## Reading order

Keep the five-project index near the introduction. Use a two-column Markdown table for the toolkit and a list for the nine interests so readers can search, copy and translate them. Keep implementation notes in disclosures and the main outcome of each project visible above them.

PestMotion has three research sections, Algorithm, Vision and Robotics. Distinguish on-device milestones, offline simulation and future integration plans when changing them. The camera, trajectory and coverage drawings illustrate the method. The Studio replay shows an actual session.

## Profile navigation

Use GitHub’s rendered heading IDs (including the `user-content-` prefix) for navigation in the English profile. The Chinese file view uses standard heading fragments. After changing a heading, try the links on the profile overview and in each file view.

## Sources and media

- **CleanText Studio** · [v3.5.0](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) and [architecture](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/architecture/structure-core.md). The conversion PNGs show the released Web ZIP in Chrome at 1280 × 848. Import Markdown containing a table with a missing separator row and a leaf area equation. Convert to DOCX with structure preserved and capture both themes. Keep the three original JingWen v2.0.0 images, including the official WeChat code. Check Anna Edition’s distribution separately.
- **PestMotion** · Phase I on-device integration is the owner’s research milestone. The existing public Studio stills show frame 480 of a replay with a general-purpose COCO detector. The 12-second MP4 covers the same sequence as the former GIF. Use approved public materials for future updates.
- **CodeTrail** · See the [v2.1.0 examples](https://github.com/SiriZhao/code-trail/tree/v2.1.0/assets/screenshots/v2.1.0) and [live site](https://sirizhao.github.io/code-trail/). Capture both languages in light and dark mode. For array insertion, submit `12`, `5` and `3 5 7 8 9 12` to illustrate partial credit. Capture step 5 of the shortest path lesson with weights `9 1 2` and run the six tests for the Python name badge. Update the banner and course counts together.
- **Alpha Mosaic** · Keep the [release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.6.0), [architecture](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/ARCHITECTURE.md) and [case study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.6.0/docs/reference/selection-study.md) on the same tag. The bars count paired historical replays with lower turnover, higher net annualized returns and more windows beating SPY after adding a rank buffer. Each count uses the same 60 pairs.
- **RecallForge Skill** · Check the [release](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) and [evaluation design](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md). Compatibility and teaching progress are summarized at the project level.
- **Other work** · Check [RecallForge AI](https://github.com/SiriZhao/recallforge-ai) and [Meridian Alpha](https://github.com/SiriZhao/meridian-alpha) before revising their descriptions.

## Contribution snake

[Update contribution snake](../.github/workflows/activity.yml) runs daily at 04:23 UTC and supports manual runs. [Platane/snk](https://github.com/Platane/snk) draws the owner's GitHub contribution calendar in two palettes. [render_activity.py](../scripts/render_activity.py) adds accessible titles and a static view for readers who prefer reduced motion. The workflow checks both READMEs and commits the SVG pair when it changes.

Edit the two color palettes in the workflow together. To preview the calendar on a branch, run the workflow on that branch, pull the generated files and check both themes in a browser.
