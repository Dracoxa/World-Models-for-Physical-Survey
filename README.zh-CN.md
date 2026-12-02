<p align="center"><a href="README.md" lang="en">English</a> · <strong>简体中文</strong> · <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html">Evidence Explorer（英文）</a></p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/hero-zh-light.svg">
  <img src=".github/assets/hero-zh-light.svg" alt="面向物理智能的世界模型：接口、实验证据与下游效用" width="840">
</picture>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 · 34 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目官网" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/zh-explorer.svg" alt="Evidence Explorer（英文）" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/zh-review.svg" alt="审稿版 · 32 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据附录包" height="30"></a>
</p>

<br>

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf">
  <img src="docs/assets/figure-07.webp" alt="图 7：从世界模型设计三轴到主张匹配证据" width="840">
</a>

</div>

<br>

## 简介

本仓库为综述 *World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility* 的配套主页与数据存档。全文不按生成模型骨干堆砌文献，而是按“预测目标—动作接口—下游使用方式”组织 **82 篇核心研究**（提取 **105 条比较记录**，**143 条参考文献**），区分预测质量、策略效用与运行可靠性。

在入选语料中，63 篇报告仿真或真机任务执行结果，36 篇包含合格的组件级对照（剔除 5 条捆绑记录后为 33 篇）。此外，我们对 2026 年 11 月 10 日的 **RoboTwin 2.0**（33 个配置、1,650 组干净/随机化任务对）与 **RoboDojo**（66 个仿真配置、3,536 个可见任务单元格）快照做了逐任务复算，并在表 10 给出四项受控后续实验设计。

## 资源与下载

- **论文全文**：[排版预览版（34 页）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf) · [带行号审稿版（32 页）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf)
- **证据附录包**：[Evidence-companion.zip](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip)（含 `comparisons.csv`、`coding_decisions.csv`、`shared_arms.csv`、`Quantitative_Analysis.xlsx`、`summarize.py` 与冻结榜单快照）
- **在线浏览**：[项目官网](https://dracoxa.github.io/World-Models-for-Physical-Survey/) · [Evidence Explorer（英文）](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html)
- **证据分布图**：[表 9 交互视图](https://dracoxa.github.io/World-Models-for-Physical-Survey/#evidence) · [下载图表（PDF）](docs/assets/evidence-coverage.pdf)

<details>
<summary>论文插图（图 1–7）</summary>

<br>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="图 1：四章综述组织结构" width="840">
  </a>
</p>

- 图 1 — 四章综述组织：[WebP](docs/assets/figure-01.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-01.pdf)
- 图 2 — 领域主题图谱：[WebP](docs/assets/figure-02.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf)
- 图 3 — 数据、表征与偏移场景：[WebP](docs/assets/figure-03.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-03.pdf)
- 图 4 — 训练与部署信息通路：[WebP](docs/assets/figure-04.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf)
- 图 5 — 评估一致性与训练效用（*DexTouch-WM*）：[WebP](docs/assets/figure-05.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-05.pdf)
- 图 6 — 运行时可编辑动作窗口（*FutureRTC* vs. *TacPAC*）：[WebP](docs/assets/figure-06.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-06.pdf)
- 图 7 — 设计三轴到主张匹配证据：[WebP](docs/assets/figure-07.webp) · [PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

</details>

## 引用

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
