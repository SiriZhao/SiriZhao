# Maintaining Siri Zhao’s profile

[English](../README.md) is the profile default. [简体中文](../README.zh-CN.md) is the full Chinese edition. [README.en.md](../README.en.md) keeps the previous English URL useful with links to both pages.

## Editing

1. Update the two pages together. Keep the project index, headings, stage labels, captions and image alternatives in sync. Use the entry year for the undergraduate cohort.
2. Check public releases, tags and documentation before changing a version. Match the architecture link to the version being described. Confirm research milestones and distribution updates with the owner.
3. Update the shared palette, labels and geometry in [make_project_art.py](../scripts/make_project_art.py). Each of the eight figures has wide and narrow layouts in light and dark themes. The Chinese filename includes `-zh` before any `-mobile` suffix. Keep the Chinese and English labels in the same drawing functions. Keep key facts in ordinary Markdown for readers on narrow screens and those using assistive technology.
4. Run the checks below with Python 3.10 or newer from the repository root. Review the diff and open both pages on GitHub at phone and desktop widths in both themes. Expand every disclosure, follow all project links and test the language switch.

```sh
python scripts/make_project_art.py
python scripts/check_profile.py --network
git diff --check
```

## Reading order

Show PestMotion, CleanText Studio, Alpha Mosaic, CodeTrail and RecallForge Skill in that order. Keep the index near the introduction. Use a two-column Markdown table for the toolkit and a list for the nine interests so readers can search, copy and translate them. Keep implementation notes in disclosures and the main outcome of each project visible above them.

PestMotion is a RoboMaster infantry robot adapted for autonomous patrols and laser pest control in soybean fields. Siri handles the Jetson host and robot simulation. Teammates focus on YOLO vision, mechanical design and fabrication, and RoboMaster development. Siri plans to join the RoboMaster work. Distinguish on-device milestones, offline simulation and future integration plans when changing them. The diagram shows the robot’s two tasks above three areas of research. The Studio replay shows tracking and prediction during an insect’s jump.

## Profile navigation

Use GitHub’s rendered heading IDs (including the `user-content-` prefix) for navigation in the English profile. The Chinese file view uses standard heading fragments. After changing a heading, try the links on the profile overview and in each file view.

## Sources and media

- **CleanText Studio** · [v3.5.0](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.5.0) and [architecture](https://github.com/SiriZhao/CleanText-Studio/blob/v3.5.0/docs/architecture/structure-core.md). The conversion PNGs show the released Web ZIP in Chrome at 1280 × 848. Import Markdown containing a table with a missing separator row and a leaf area equation. Convert to DOCX with structure preserved and capture both themes in each locale. For Chinese, open 叶面积测量.md in 格式转换, select DOCX and click 开始转换. Keep the three original JingWen v2.0.0 images, including the official WeChat code. Check Anna Edition’s distribution separately.
- **PestMotion** · Phase I on-device integration is the owner’s research milestone. The 15-second jump replay uses the Studio 1.0.5rc1 integration build and `FIELD_MULTISCALE` with a COCO detector on the original 25 fps recording. The English and Chinese stills show frame 297 at 11.88 s. The left pane comes from the Studio canvas. The right pane plots the same run’s vertical coordinates and forecasts at 50, 100 and 250 ms. At quarter speed, hollow markers plot earlier 100 ms forecasts at their target times. Keep both MP4 files in sync with the [English](https://sirizhao.github.io/#jump) and [Chinese](https://sirizhao.github.io/zh/#jump) replays. The two edits use the same source frames and timecodes with different labels and captions.
- **CodeTrail** · See the [v2.2.0 release](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0) and [live site](https://sirizhao.github.io/code-trail/). Capture both languages in light and dark mode. For array insertion, submit `12`, `5` and `3 5 7 8 9 12` to illustrate partial credit. Capture step 5 of the shortest path lesson with weights `9 1 2` and run the six tests for the Python name badge. Update the banner and course counts together.
- **Alpha Mosaic** · Check the [v0.8.0 release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.8.0) and [agent suite](https://github.com/SiriZhao/alpha-mosaic/blob/v0.8.0/docs/agent-suite.md) for the tool groups. The [NVIDIA case study](https://github.com/SiriZhao/alpha-mosaic/blob/main/docs/reference/nvda-stress.md) reports annualized differences against SPTR in percentage points. Refresh both sizes and languages with the study.
- **RecallForge Skill** · Check the [release](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) and [evaluation design](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md). Compatibility and teaching progress are summarized at the project level.
- **Other work** · Check [RecallForge AI](https://github.com/SiriZhao/recallforge-ai) and [Meridian Alpha](https://github.com/SiriZhao/meridian-alpha) before revising their descriptions.

## Open source contributions

Link each contribution to its upstream pull request and describe the user experience it changes. Use the upstream status when updating the entry. Keep the [portfolio](https://sirizhao.github.io/#open-source) in sync.

## Contribution snake

[Update contribution snake](../.github/workflows/activity.yml) runs daily at 04:23 UTC and supports manual runs. [Platane/snk](https://github.com/Platane/snk) draws the owner's GitHub contribution calendar in two palettes. [render_activity.py](../scripts/render_activity.py) adds accessible titles and a static view for readers who prefer reduced motion. The workflow checks both READMEs and commits the SVG pair when it changes.

Edit the two color palettes in the workflow together. To preview the calendar on a branch, run the workflow on that branch, pull the generated files and check both themes in a browser.
