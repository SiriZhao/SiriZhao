# Maintaining Siri Zhao’s profile

[简体中文](../README.md) and [English](../README.en.md) share the same project order, sections, images and links. [README.zh-CN.md](../README.zh-CN.md) preserves the original entry point.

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

Use the rendered heading IDs (including the `user-content-` prefix) in the Chinese profile index and navigation. On the profile overview a bare fragment can change the URL without scrolling. The English file view resolves standard GitHub heading fragments. After a heading change, click the links in both the profile overview and the file view and check that the target is on screen.

## Sources and media

- **CleanText Studio** · [v3.0.0](https://github.com/SiriZhao/CleanText-Studio/releases/tag/v3.0.0) and [architecture](https://github.com/SiriZhao/CleanText-Studio/blob/main/docs/ARCHITECTURE.md). The cleanup PNGs show the released Web ZIP in Chrome at 1280 × 800. Import a sample Markdown field notebook, run cleanup, and capture the source and rendered equation together in each theme. The three JingWen images are the original public v2.0.0 assets. Preserve the official WeChat code as supplied. Check Anna Edition’s distribution status separately from desktop releases.
- **PestMotion** · Phase I on-device integration is the owner’s research milestone. The existing public Studio stills show frame 480 of a replay with a general-purpose COCO detector. The 12-second MP4 covers the same sequence as the former GIF. Use approved public materials for future updates.
- **Alpha Mosaic** · Keep the [release](https://github.com/SiriZhao/alpha-mosaic/releases/tag/v0.5.0), [architecture](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/ARCHITECTURE.md) and [case study](https://github.com/SiriZhao/alpha-mosaic/blob/v0.5.0/docs/research-walkthrough.md) on the same tag. The figure compares five out-of-sample windows at two slippage settings.
- **RecallForge Skill** · Check the [release](https://github.com/SiriZhao/recallforge-skill/releases/tag/v3.0.0) and [evaluation design](https://github.com/SiriZhao/recallforge-skill/blob/main/docs/teaching-evaluation.md). Compatibility and teaching progress are summarized at the project level.
- **C·Path** · Check [the original exercise bank](https://github.com/SiriZhao/c-path/tree/main/src/data) and the [live workspace](https://sirizhao.github.io/c-path/). The dashboard images come from [C·Path v1.0.0 screenshots](https://github.com/SiriZhao/c-path/tree/8a98528e90574dbbe97840415386a4e532382958/assets/screenshots/v1.0.0). Capture the two-integer sum exercise on Pages. In each theme, capture the program with input `13 29`, output `42` and the test result. Keep the banner example and counts in sync.
- **Other work** · Check [RecallForge AI](https://github.com/SiriZhao/recallforge-ai) and [Meridian Alpha](https://github.com/SiriZhao/meridian-alpha) before revising their descriptions.

## Contribution snake

[Update contribution snake](../.github/workflows/activity.yml) runs daily at 04:23 UTC and supports manual runs. [Platane/snk](https://github.com/Platane/snk) draws the owner's GitHub contribution calendar in two palettes. [render_activity.py](../scripts/render_activity.py) adds accessible titles and a static view for readers who prefer reduced motion. The workflow checks both READMEs and commits the SVG pair when it changes.

Edit the two color palettes in the workflow together. To preview the calendar on a branch, run the workflow on that branch, pull the generated files and check both themes in a browser.
