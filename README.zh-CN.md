<p align="right"><a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey#user-content-english" lang="en">English</a></p>

<h1 align="center"><a name="面向物理智能的世界模型"></a><img src=".github/assets/survey-globe.svg" width="32" height="32" align="absmiddle" alt="">&nbsp; 面向物理智能的世界模型综述</h1>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 PDF" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目网站" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>
</p>

**预测动作后果，什么时候能帮机器人做出更好的决策？** 我们梳理了 **82 篇论文中的 105 项可追溯实验比较**，考察预测如何进入策略学习与控制，并对 RoboTwin 2.0 和 RoboDojo 做了任务级分析。

## 代表方法

按预测用途查阅代表论文与对应证据。[研究版图（图 2）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf) · [训练与部署路径（图 4）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf) · [设计与证据框架（图 7）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

- **预测表示** · [GNS](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html)、[DreamDojo](https://proceedings.mlr.press/v306/gao26q.html) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)
- **策略训练** · [DreamerV3](https://www.nature.com/articles/s41586-025-08744-2)、[Fast-WAM](https://arxiv.org/abs/2603.16666v2) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)
- **规划与选择** · [TD-MPC2](https://arxiv.org/abs/2310.16828v2)、[GeoBoN](https://arxiv.org/abs/2607.17454v1)、[Navigation World Models](https://openaccess.thecvf.com/content/CVPR2025/papers/Bar_Navigation_World_Models_CVPR_2025_paper.pdf) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)
- **动作生成** · [V-JEPA Policy](https://arxiv.org/abs/2609.37250v1)、[OmniVTA](https://arxiv.org/abs/2603.19201v3) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)
- **策略评估** · [WorldEval](https://arxiv.org/abs/2505.19017v1)、[DexTouch-WM](https://arxiv.org/abs/2609.20649v2) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)
- **运行时干预** · [FutureRTC](https://arxiv.org/abs/2607.24008v1)、[TacPAC](https://arxiv.org/abs/2609.05266v1) · [查看证据](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)

## 基准分析

以下结果来自 **2026 年 11 月 10 日**的排行榜快照。

- **RoboTwin 2.0** · 在 33 个配置的 1,650 对任务结果中，场景随机化后，32 个配置的平均成功率下降。
- **RoboDojo** · 在公开的 3,536 个模型–任务单元中，858 个（24.3%）获得了进度分，但任务完成率为零。

[浏览两项基准快照](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks) · [下载配套证据包](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip) · [带行号的论文 PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf) · [引用本文](https://github.com/Dracoxa/World-Models-for-Physical-Survey#citation)
