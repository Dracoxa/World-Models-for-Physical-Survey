<p align="right"><a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey#user-content-english" lang="en">English</a></p>

<h1 align="center"><a name="面向物理智能的世界模型"></a><img src=".github/assets/survey-globe.svg" width="32" height="32" align="absmiddle" alt="">&nbsp; 面向物理智能的世界模型综述</h1>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 PDF" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目网站" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>
</p>

**预测动作后果，什么时候能帮机器人做出更好的决策？** 我们梳理了 **82 篇论文中的 105 项可追溯实验比较**，考察预测如何进入策略学习与控制，并对 RoboTwin 2.0 和 RoboDojo 做了任务级分析。

## 研究版图

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="960" alt="图 2。预测式策略、联合与共享主干、动作策略、潜空间世界建模、基于模型的强化学习，以及评估方法与基准。"></a>

[查看图 2 原图](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf) · [训练与部署路径（图 4）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf) · [设计与证据框架（图 7）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

## 代表方法

- **预测式策略** · [UniPi](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) · [RoboDreamer](https://proceedings.mlr.press/v235/zhou24f.html)
- **联合／共享主干** · [Octo](https://roboticsproceedings.org/rss20/p090.html) · [VideoVLA](https://papers.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html)
- **动作策略** · [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) · [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html)
- **潜空间世界建模** · [DreamerV3](https://www.nature.com/articles/s41586-025-08744-2) · [V-JEPA 2](https://arxiv.org/abs/2506.09985v1)
- **基于模型的强化学习（规划与学习）** · [PETS](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) · [DayDreamer](https://proceedings.mlr.press/v205/wu23c.html)
- **评估方法与基准** · [WorldEval](https://arxiv.org/abs/2505.19017v1) · [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html)（基准）

## 基准分析

以下结果来自 **2026 年 11 月 10 日**的排行榜快照。

- **RoboTwin 2.0** · 在 33 个配置的 1,650 对任务结果中，场景随机化后，32 个配置的平均成功率下降。
- **RoboDojo** · 在公开的 3,536 个模型–任务单元中，858 个（24.3%）获得了进度分，但任务完成率为零。

[浏览两项基准快照](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks) · [下载配套证据包](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip) · [带行号的论文 PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf) · [引用本文](https://github.com/Dracoxa/World-Models-for-Physical-Survey#citation)
