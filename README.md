<p align="center"><strong>English</strong> · <a href="README.zh-CN.md" lang="zh-CN">简体中文</a> · <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html">Evidence Explorer</a></p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/hero-light.svg">
  <img src=".github/assets/hero-light.svg" alt="World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility" width="840">
</picture>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper · 34 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project Website" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/en-review.svg" alt="Review · 32 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Companion Data" height="30"></a>
</p>

<br>

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf">
  <img src="docs/assets/figure-07.webp" alt="Figure 7: From world-model design to claim-matched evidence" width="840">
</a>

</div>

<br>

## Overview

This repository accompanies our survey on learned world models for Physical AI. Instead of grouping studies by generative backbone, we organize **82 papers** (**105 extracted comparisons**, **143 references**) by what a model predicts, how candidate actions enter prediction, and where predictions are consumed during training or deployment.

Of the 82 studies, 63 report physical or simulated task execution and 36 include a component-level control (33 after omitting five bundled interventions). We also re-analyze the 10 November 2026 snapshots of **RoboTwin 2.0** (33 configurations, 1,650 clean/randomized task pairs) and **RoboDojo** (66 simulation configurations, 3,536 visible cells), and specify four controlled follow-up protocols in Table 10.

## Resources

- **Manuscript**: [Typeset preview (34 pp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf) · [Line-numbered review copy (32 pp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf)
- **Evidence Companion**: [Evidence-companion.zip](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip) (`comparisons.csv`, `coding_decisions.csv`, `shared_arms.csv`, `Quantitative_Analysis.xlsx`, `summarize.py`, and frozen benchmark snapshots)
- **Interactive Portal**: [Project Website](https://dracoxa.github.io/World-Models-for-Physical-Survey/) · [105-Comparison & Benchmark Explorer](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html)
- **Evidence map**: [Interactive Table 9](https://dracoxa.github.io/World-Models-for-Physical-Survey/#evidence) · [Download figure (PDF)](docs/assets/evidence-coverage.pdf)

<details>
<summary>Manuscript Figures (1–7)</summary>

<br>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="Figure 1: Four-part survey organization" width="840">
  </a>
</p>

- Fig. 1 — Survey organization: [WebP](docs/assets/figure-01.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-01.pdf)
- Fig. 2 — Thematic landscape: [WebP](docs/assets/figure-02.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf)
- Fig. 3 — Data, representations, and shift regimes: [WebP](docs/assets/figure-03.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-03.pdf)
- Fig. 4 — Training vs. deployment information paths: [WebP](docs/assets/figure-04.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf)
- Fig. 5 — Evaluator agreement vs. training utility (*DexTouch-WM*): [WebP](docs/assets/figure-05.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-05.pdf)
- Fig. 6 — Editable action windows (*FutureRTC* vs. *TacPAC*): [WebP](docs/assets/figure-06.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-06.pdf)
- Fig. 7 — Design axes to claim-matched evidence: [WebP](docs/assets/figure-07.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

</details>

## Citation

```bibtex
@misc{worldmodelsphysical2026,
  title  = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year   = {2026},
  url    = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note   = {Survey manuscript}
}
```

## Star History

<a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey/stargazers"><img src="https://img.shields.io/github/stars/Dracoxa/World-Models-for-Physical-Survey?style=flat&logo=github&label=GitHub%20Stars&color=1d4ed8&labelColor=0f172a" alt="GitHub Stars"></a>

<details>
<summary>Star History Chart</summary>

<br>

<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" width="760" />
  </picture>
</a>

</details>
