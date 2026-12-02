<p align="center"><a href="README.md" lang="en">English</a> · <strong>简体中文</strong> · <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html">Evidence Explorer（英文）</a></p>

<p align="center"><img src=".github/assets/emblem.svg" width="44" alt=""></p>
<h1 align="center">面向物理智能的世界模型</h1>
<p align="center"><strong>接口、实验证据与下游效用</strong></p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 · 34 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目官网" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer（英文）" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/zh-review.svg" alt="审稿版 · 32 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据附录包" height="30"></a>
</p>

## 预测在什么条件下能改善物理决策？

世界模型的预测可以用于策略学习、规划、动作生成、策略评估和运行时修正。本综述沿着**预测什么、动作如何进入预测、预测在哪里被使用**三条轴线梳理研究，并检查下游收益由哪些实验证据支持。

在 Fast-WAM Base 的 RoboTwin 混合数据实验中，加入视频联合训练后，平均任务成功率由 **83.8% 升至 91.8%**，部署时策略直接生成动作，无需生成未来视频。这个对照固定了动作架构和推理流程，支持的是未来预测作为训练监督带来的收益。[原文 — Yuan 等，v2，§3.3 与表 1](https://arxiv.org/abs/2603.16666v2)

全文区分预测质量、策略收益和执行可靠性，把每一类论断接回能够支撑它的实验。

## 证据分布在哪里

综述有目的地选取 **82 篇研究**，提取 **105 条研究内部比较记录**。其中 **63 篇**报告了仿真或真机任务执行结果，**36 篇**包含符合口径的组件对照。剔除五条捆绑比较记录后，仍有 **33 篇**包含组件对照。

<p align="center">
  <a href="https://raw.githubusercontent.com/Dracoxa/World-Models-for-Physical-Survey/main/.github/assets/evidence-coverage.pdf"><img src=".github/assets/evidence-coverage.svg" width="840" alt="表 9 的六类预测用途证据分布图。具体数值见下方可展开表格。"></a>
</p>

[下载图表（PDF）](https://raw.githubusercontent.com/Dracoxa/World-Models-for-Physical-Survey/main/.github/assets/evidence-coverage.pdf) · [SVG](.github/assets/evidence-coverage.svg) · [查看证据记录（英文）](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html)

<details>
<summary>展开数值表与计数说明</summary>

| 预测用途 | 研究数 | 报告执行结果 | 包含组件对照 | 剔除捆绑记录后 |
| --- | ---: | ---: | ---: | ---: |
| 策略训练 | 29 | 27 | 17 | 17 |
| 动作生成 | 21 | 18 | 4 | 2 |
| 规划与选择 | 19 | 16 | 12 | 12 |
| 预测表征 | 11 | 0 | 0 | 0 |
| 评估 | 8 | 0 | 0 | 0 |
| 执行与干预 | 9 | 9 | 4 | 3 |

各行按用途内去重后的论文计数，用途之间可以重叠。执行结果包括仿真和真机结果。最后一列来自剔除五条捆绑比较记录后的敏感性分析。零值表示本次提取的比较中没有符合口径的任务执行终点。图表描述入选样本的证据覆盖，具体收益和实验条件在各研究内部分析。

</details>

## 基准平均分背后有什么

我们分别复算了两个机器人操作基准 **2026 年 11 月 10 日**的冻结快照。

- **RoboTwin 2.0** — 33 个配置、1,650 组干净场景与随机化场景任务对。其中 **32 个配置**在场景随机化后平均成功率下降。
- **RoboDojo** — 66 个仿真配置、3,536 个可见任务单元格。其中 **858 个单元格**在任务完成率为零时仍有正的进度分。

[查看基准记录（英文）](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)。[证据附录包](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip)提供比较记录、共用对照组关联、编码判据、Excel 工作簿、冻结榜单快照和复算脚本。

<details>
<summary>论文原有插图（图 1–7）</summary>

| 图号 | 内容 | 文件 |
| --- | --- | --- |
| 1 | 四部分综述组织结构 | [图片](docs/assets/figure-01.webp) · [PDF](docs/assets/figure-01.pdf) |
| 2 | 领域主题图谱 | [图片](docs/assets/figure-02.webp) · [PDF](docs/assets/figure-02.pdf) |
| 3 | 数据、表征与泛化 | [图片](docs/assets/figure-03.webp) · [PDF](docs/assets/figure-03.pdf) |
| 4 | 训练与部署的信息通路 | [图片](docs/assets/figure-04.webp) · [PDF](docs/assets/figure-04.pdf) |
| 5 | 评估一致性与训练效用 | [图片](docs/assets/figure-05.webp) · [PDF](docs/assets/figure-05.pdf) |
| 6 | 可编辑动作窗口 | [图片](docs/assets/figure-06.webp) · [PDF](docs/assets/figure-06.pdf) |
| 7 | 设计三轴与主张匹配证据 | [图片](docs/assets/figure-07.webp) · [PDF](docs/assets/figure-07.pdf) |

</details>

## 引用

```bibtex
@misc{worldmodelsphysical2026,
  title = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year  = {2026},
  url   = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note  = {Survey manuscript}
}
```

<details>
<summary>Star history</summary>

<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" width="760" />
  </picture>
</a>
</details>
