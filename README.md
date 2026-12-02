<div align="center">

# World Models for Physical AI
### Interfaces, Experimental Evidence, and Downstream Utility

[Project Website](https://dracoxa.github.io/World-Models-for-Physical-Survey/) ·
[Evidence Explorer](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) ·
[Paper PDF (34 pp)](docs/assets/survey.pdf) ·
[Review Copy (32 pp)](docs/assets/survey-review.pdf) ·
[Evidence Companion (.zip)](docs/assets/Evidence-companion.zip)

</div>

<br>

<p align="center">
  <a href="docs/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="Figure 1: Organization of the four-part survey" width="860">
  </a>
</p>

## Overview

This repository accompanies our survey on learned world models for Physical AI. Rather than grouping papers by backbone architecture, we organize **82 studies** (**105 extracted comparisons**, **143 references**) by what each model predicts, how candidate actions enter prediction, and where predictions are used during training or deployment.

Across the corpus, 63 studies report physical or simulated task execution and 36 include a component-level control (33 after excluding five bundled interventions). We also re-analyze the 10 November 2026 snapshots of **RoboTwin 2.0** (33 configurations, 1,650 clean/randomized task pairs) and **RoboDojo** (66 simulation configurations, 3,536 visible task–condition cells), and outline four controlled follow-up protocols in Table 10.

<details>
<summary>中文简介（点击原地展开，不跳转页面）</summary>

<br>

本仓库是综述 *World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility* 的配套主页与数据存档。

全文共梳理 **82 篇核心研究**（提取 **105 条比较记录**，共 **143 条参考文献**），按“预测目标—动作接口—下游使用方式”三条轴线组织，区分预测质量、策略效用与运行可靠性。其中 63 篇报告仿真或真机执行结果，36 篇包含合格的组件级对照（剔除 5 条捆绑记录后为 33 篇）。此外，仓库附带对 2026 年 11 月 10 日 **RoboTwin 2.0**（33 个配置、1,650 组任务对）与 **RoboDojo**（66 个仿真配置、3,536 个可见评测格）快照的逐任务复算数据及脚本。

- [项目官网](https://dracoxa.github.io/World-Models-for-Physical-Survey/) · [交互式证据浏览器](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html)
- [论文排版预览版（34 页 PDF）](docs/assets/survey.pdf) · [带行号审稿版（32 页 PDF）](docs/assets/survey-review.pdf)
- [完整证据与复算数据（Evidence-companion.zip）](docs/assets/Evidence-companion.zip)

</details>

## What's Included

- **Manuscript PDFs** — [Typeset preview (34 pp)](docs/assets/survey.pdf) and [line-numbered review copy (32 pp)](docs/assets/survey-review.pdf).
- **Evidence Companion** — [Evidence-companion.zip](docs/assets/Evidence-companion.zip) contains `comparisons.csv` (105 records, `R001–R105`), `coding_decisions.csv`, `shared_arms.csv` (7 groups), `Quantitative_Analysis.xlsx`, `summarize.py`, and frozen benchmark snapshots.
- **Interactive Explorer** — Filter all 105 comparisons, Table 9 sensitivity toggles, and RoboTwin/RoboDojo per-task profiles on the [project website](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html).
- **Figures** — All seven manuscript figures in WebP and vector PDF under [`docs/assets/`](docs/assets/).

<details>
<summary>Preview Figure 7 and links to all 7 figures</summary>

<br>

<p align="center">
  <a href="docs/assets/figure-07.pdf">
    <img src="docs/assets/figure-07.webp" alt="Figure 7: From world-model design to claim-matched evidence" width="840">
  </a>
</p>

- Fig. 1 — Survey organization: [WebP](docs/assets/figure-01.webp) · [PDF](docs/assets/figure-01.pdf)
- Fig. 2 — Thematic landscape: [WebP](docs/assets/figure-02.webp) · [PDF](docs/assets/figure-02.pdf)
- Fig. 3 — Data, representations, and shift regimes: [WebP](docs/assets/figure-03.webp) · [PDF](docs/assets/figure-03.pdf)
- Fig. 4 — Training vs. deployment information paths: [WebP](docs/assets/figure-04.webp) · [PDF](docs/assets/figure-04.pdf)
- Fig. 5 — Evaluator agreement vs. training utility (*DexTouch-WM*): [WebP](docs/assets/figure-05.webp) · [PDF](docs/assets/figure-05.pdf)
- Fig. 6 — Editable action windows (*FutureRTC* vs. *TacPAC*): [WebP](docs/assets/figure-06.webp) · [PDF](docs/assets/figure-06.pdf)
- Fig. 7 — Design axes to claim-matched evidence: [WebP](docs/assets/figure-07.webp) · [PDF](docs/assets/figure-07.pdf)

</details>

## Citation

```bibtex
@misc{worldmodelsphysical2026,
  title  = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  author = {{Author details pending}},
  year   = {2026},
  url    = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note   = {Survey manuscript}
}
```

## Star History

<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Timeline">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Timeline&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Timeline" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Timeline" width="760" />
  </picture>
</a>
