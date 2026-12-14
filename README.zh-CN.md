<p align="right"><a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey#user-content-english" lang="en">English (Full Awesome List)</a></p>

<h1 align="center"><a name="面向物理智能的世界模型"></a><img src=".github/assets/survey-globe.svg" width="34" height="34" align="absmiddle" alt="">&nbsp; 面向物理智能的世界模型（Awesome List）</h1>

<p align="center"><em>接口、下游用途与实验证据</em></p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 PDF" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目主页" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/zh-explorer.svg" alt="Evidence Explorer" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据数据" height="30"></a>
</p>

本仓库维护综述《**World Models for Physical AI: Interfaces, Downstream Uses, and Experimental Evidence**》的同源文献清单（**143 项已核验文献与资源**：141 篇学术文献 + 2 份冻结基准榜单，覆盖 **82 篇核心研究 / 105 项研究内比较**）。

论文核心发现、全部 7 张交互高清图、RoboTwin 2.0 / RoboDojo 任务级剖析图表以及四项开放对照实验方案，请直接访问 **[交互式项目主页](https://dracoxa.github.io/World-Models-for-Physical-Survey/)**。

<p align="center"><a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="900" alt="面向物理智能的世界模型研究版图"></a></p>

## 快速导航（直达完整英文清单与交互证据浏览器）

- **最新增补（论文定稿后持续更新）**：[Recent Papers](README.md#recent-papers-post-survey-updates)
- **核心证据样本（82 篇独立研究 · 严守论文 Table 9）**
  - [01. 预测表征与动态建模（§2 · 11 篇）](README.md#01-predictive-representations--dynamics) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)
  - [02. 策略训练与想象推演（§3.1 · 29 篇）](README.md#02-policy-training--imagined-experience) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)
  - [03. 规划与候选筛选（§3.2 · 19 篇）](README.md#03-planning--candidate-selection) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)
  - [04. 动作生成与世界–动作模型（§3.3 · 21 篇）](README.md#04-action-generation--worldaction-models) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)
  - [05. 策略评估与离线评测（§3.4 · 8 篇）](README.md#05-policy-evaluation--offline-assessment) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)
  - [06. 运行时干预与安全（§3.5 · 9 篇）](README.md#06-runtime-intervention--safety) · [Explorer 筛选 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)
- **支撑文献与基准资源（61 项）**
  - [相关综述与分类（9 篇）](README.md#surveys--taxonomies-9) · [基准、数据集与诊断（21 项）](README.md#benchmarks-datasets--diagnostics-21) · [奠基与邻近 WM/WAM（21 篇）](README.md#foundational--adjacent-world-models--wams-21) · [安全、恢复与直接策略对照（10 篇）](README.md#safety-failure-recovery--direct-policy-controls-10)

> 完整清单中的每条核心记录均支持**单条精准直达**（如 [Fast-WAM `R077`](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R077#explorer)），点击即可在 Evidence Explorer 中自动展开对应的实验对比、协变因素与原文定位。

## 参与贡献

欢迎通过 Issue 或 Pull Request 补充新工作、正式发表版本或官方代码/项目链接：
- **补充论文定稿后的新研究**：追加到 `scripts/recent_papers.json`（与冻结综述统计口径隔离，不影响论文定量计数）；
- **补充已有文献的官方 Code / Project 链接**：按 BibTeX 键添加到 `scripts/resources_manifest.json`；
- 运行 `python3 scripts/build_awesome_list.py` 重新生成 `README.md` 后提交 PR。

## 引用

```bibtex
@article{wmphysicalai2026survey,
  title  = {World Models for Physical AI: Interfaces, Downstream Uses, and Experimental Evidence},
  author = {Author details pending},
  year   = {2026},
  url    = {https://github.com/Dracoxa/World-Models-for-Physical-Survey}
}
```
