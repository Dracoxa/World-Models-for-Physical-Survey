<div align="center">

# 面向物理智能的世界模型
### 接口、实验证据与下游效用

[返回英文主页](https://github.com/Dracoxa/World-Models-for-Physical-Survey) ·
[项目官网](https://dracoxa.github.io/World-Models-for-Physical-Survey/) ·
[证据浏览器](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) ·
[论文 PDF（34 页）](docs/assets/survey.pdf) ·
[审稿版 PDF（32 页）](docs/assets/survey-review.pdf) ·
[证据附录包](docs/assets/Evidence-companion.zip)

</div>

<br>

<p align="center">
  <a href="docs/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="图 1：四章综述组织结构" width="860">
  </a>
</p>

## 简介

本仓库是综述 *World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility* 的配套主页与数据存档。全文不按生成模型骨干堆砌文献，而是按“预测目标—动作接口—下游使用方式”组织 **82 篇核心研究**（提取 **105 条比较记录**，共 **143 条参考文献**），区分预测保真度、策略效用与运行可靠性。

在入选语料中，63 篇报告仿真或真机任务执行结果，36 篇包含合格的组件级对照（剔除 5 条捆绑记录后为 33 篇）。此外，我们对 2026 年 11 月 10 日的 **RoboTwin 2.0**（33 个配置、1,650 组干净/随机化任务对）与 **RoboDojo**（66 个仿真配置、3,536 个可见任务单元格）快照做了逐任务复算，并在表 10 给出四项受控后续实验设计。

## 仓库内容

- **论文 PDF** — [排版预览版（34 页）](docs/assets/survey.pdf) 与 [带行号审稿版（32 页）](docs/assets/survey-review.pdf)。
- **证据附录包** — [Evidence-companion.zip](docs/assets/Evidence-companion.zip) 内含 `comparisons.csv`（`R001–R105`）、`coding_decisions.csv`、`shared_arms.csv`（7 组共享实验臂）、`Quantitative_Analysis.xlsx`、`summarize.py` 与冻结榜单快照。
- **交互浏览器** — 在 [项目官网](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) 按用途、方向或关键词检索全部 105 条比较记录、切换表 9 敏感性复核并查看 RoboTwin / RoboDojo 逐配置分布。
- **论文插图** — 全部 7 张图的 WebP 与矢量 PDF 均位于 [`docs/assets/`](docs/assets/)。

<details>
<summary>展开查看图 7 及全部 7 张插图链接</summary>

<br>

<p align="center">
  <a href="docs/assets/figure-07.pdf">
    <img src="docs/assets/figure-07.webp" alt="图 7：从世界模型设计三轴到主张匹配证据" width="840">
  </a>
</p>

- 图 1 — 四章综述组织：[WebP](docs/assets/figure-01.webp) · [PDF](docs/assets/figure-01.pdf)
- 图 2 — 领域主题图谱：[WebP](docs/assets/figure-02.webp) · [PDF](docs/assets/figure-02.pdf)
- 图 3 — 数据、表征与偏移场景：[WebP](docs/assets/figure-03.webp) · [PDF](docs/assets/figure-03.pdf)
- 图 4 — 训练与部署信息通路：[WebP](docs/assets/figure-04.webp) · [PDF](docs/assets/figure-04.pdf)
- 图 5 — 评估一致性与训练效用（*DexTouch-WM*）：[WebP](docs/assets/figure-05.webp) · [PDF](docs/assets/figure-05.pdf)
- 图 6 — 运行时可编辑动作窗口（*FutureRTC* vs. *TacPAC*）：[WebP](docs/assets/figure-06.webp) · [PDF](docs/assets/figure-06.pdf)
- 图 7 — 设计三轴到主张匹配证据：[WebP](docs/assets/figure-07.webp) · [PDF](docs/assets/figure-07.pdf)

</details>

## 引用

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
