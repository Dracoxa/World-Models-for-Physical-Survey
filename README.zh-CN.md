<p align="right"><a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey#user-content-english" lang="en">English</a></p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-zh-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/hero-zh-light.svg">
  <img src=".github/assets/hero-zh-light.svg" alt="面向物理智能的世界模型：接口、实验证据与下游效用" width="840">
</picture>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 · 34 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目官网" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/zh-explorer.svg" alt="证据浏览器" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/zh-review.svg" alt="审稿版 · 32 页" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据附录包" height="30"></a>
</p>

</div>

**预测动作后果，究竟何时能帮助机器人做出更好的决策？** 本综述不将更高的预测保真度直接等同于策略收益，而是沿着预测进入学习与控制的具体接口，系统梳理了 **82 篇物理智能核心研究**中的 **105 项可追溯实验比较**（共引用 143 篇文献），并对 **RoboTwin 2.0**（33 组配置、1,650 对匹配任务）和 **RoboDojo**（66 组配置、3,536 个已观测单元）开展了任务级基准剖析。

[核心发现](#核心发现) · [研究版图与结构](#研究版图与综述结构) · [方法与证据分类](#按预测用途分类的方法与证据) · [基准任务级剖析](#基准任务级剖析) · [开放对照实验](#四项开放对照实验方案) · [证据包与引用](#可复现证据包与引用)

## 核心发现

- **训练期未来监督在部署不生成视频时依然有效，但动态场景下的实机时延不可忽视。** 在 RoboTwin 仿真中，用未来视频监督训练 [Fast-WAM Base](https://arxiv.org/abs/2603.16666v2) 可将平均成功率从 **83.8% 提升至 91.8%**（+8.0 个百分点），尽管部署时仅输入当前观测与任务指令、不生成未来视频；[DyPES-VLA](https://arxiv.org/abs/2608.06374v1) 分别训练的无未来监督消融变体也在 RoboTwin、RoboCasa 与 LIBERO 上呈现一致增益。但在运动场景中，[FoveaWAM](https://arxiv.org/abs/2611.31705v1) 在物理正常推进时提升 **+4.3 个百分点**，而推理时暂停物理则变为 **−0.2 个百分点**。
- **更高的离线拟合度或评估器相关性，在下游可能发生反转。** 在 RoboCasa（每次决策 *K* = 8 个候选）上，[GeoBoN](https://arxiv.org/abs/2607.17454v1) 表明一致性打分在离线轨迹误差上更接近理想上限，但闭环任务完成率反而是几何验证更高（**82.5% vs. 77.4%**；*K* = 1 参考为 80.8%）。在 [DexTouch-WM](https://arxiv.org/abs/2609.20649v2) 中，`WM-Mix` 与参考策略的相关性更高（*r* = **0.844** vs. 0.646），但用其想象数据训练 π₀.₅ 与 X-VLA 的得分反而更低。
- **汇总榜单分数掩盖了普遍的任务级退化与“零完成却给进度分”现象。** 在 RoboTwin 2.0 中，场景随机化导致 **33 组配置中的 32 组**平均成功率下降（**12 组**在全部 50 个任务上均下降）。在 RoboDojo 中，3,536 个已观测单元里有 **858 个（24.3%）**在任务完成率为 **0%** 时仍获得正向进度分，全部 66 组配置均受影响。
- **现有组件级对照实验高度集中在策略训练与规划，其余环节证据稀疏。** 在 **82 篇**核心研究中，**63 篇**报告了闭环执行结果，**36 篇**包含符合条件的组件级对照（剔除 4 篇中的 5 条打包比较后为 **33 篇**），主要分布在策略训练（17 篇）与规划筛选（12 篇）；动作生成（4 → 2）、运行时干预（4 → 3）及与执行挂钩的策略评估（0 篇）仍缺乏隔离对照。

## 研究版图与综述结构

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="960" alt="面向物理智能世界模型的研究版图：涵盖预测式策略、潜空间世界建模、基于模型的强化学习、评估基准与直接动作策略对照。"></a>

全文以**三个分析轴**——*预测目标*（像素视频、潜表示、三维几何、接触状态）、*动作查询接口*（动作条件推演、目标条件或联合世界–动作生成）与*下游使用环节*（训练、规划、生成、评估、运行时）——和**六级验证阶梯**（`L1` 感知拟合 → `L2` 物理状态 → `L3` 动作实现 → `L4` 物理交互 → `L5` 策略效用 → `L6` 运行时可靠性）贯穿四大部分：

1. **第一部分（§1）——从预测到物理动作：** 明确预测与决策之间的接口契约、文献遴选与编码标准，以及本综述与 2026 年同类综述的互补边界。
2. **第二部分（§2）——面向下游使用的信息需求：** 剖析动作–后果监督、任务状态读出、递归推演漂移、历史观测窗口、视角变化与跨本体迁移。
3. **第三部分（§3）——预测如何进入学习与动作：** 分别梳理策略训练、候选规划筛选、条件与联合动作生成、离线策略评估及截止时间约束下运行时干预的实验证据。
4. **第四部分（§4）——下游效用与可靠性评估：** 呈现 RoboTwin 2.0 与 RoboDojo 的任务级剖析、82 篇研究的归因漏斗（表 9），以及四项可证伪对照方案（表 10）。

## 按预测用途分类的方法与证据

括号中为**表 9** 统计的去重论文数（`核心 / 执行结果 / 组件对照`，方括号为剔除打包比较后的严格口径）。点击右侧 **证据浏览** 可直接筛选对应的结构化比较记录、共变因素与原文出处。

- **预测表示**（`11 / 0 / 0`）— 粒子、网格、潜空间与动作条件视频的动力学推演保真度：[GNS](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html)、[MeshGraphNets](https://arxiv.org/abs/2010.03409v1)、[V-JEPA 2](https://arxiv.org/abs/2506.09985v1)、[DreamDojo](https://proceedings.mlr.press/v306/gao26q.html) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)
- **策略训练**（`29 / 27 / 17`）— 基于想象轨迹的强化学习与仅在训练期引入未来预测监督：[DreamerV3](https://www.nature.com/articles/s41586-025-08744-2)、[DayDreamer](https://proceedings.mlr.press/v205/wu23c.html)、[Fast-WAM](https://arxiv.org/abs/2603.16666v2)、[DyPES-VLA](https://arxiv.org/abs/2608.06374v1)、[PrismWAM](https://arxiv.org/abs/2610.26564v1) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)
- **规划与候选筛选**（`19 / 16 / 12`）— 模型预测控制、接触感知规划与测试时候选验证打分：[PETS](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html)、[TD-MPC2](https://proceedings.iclr.cc/paper_files/paper/2024/file/cf73d57b6dcda32b293df7c2d5341f49-Paper-Conference.pdf)、[NWM](https://openaccess.thecvf.com/content/CVPR2025/html/Bar_Navigation_World_Models_CVPR_2025_paper.html)、[GeoBoN](https://arxiv.org/abs/2607.17454v1)、[ContactWorld](https://arxiv.org/abs/2606.13877v3) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)
- **动作生成**（`21 / 18 / 4 [2]`）— 视频到动作流水线、预测器特征读出与联合世界–动作模型：[UniPi](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html)、[RoboDreamer](https://proceedings.mlr.press/v235/zhou24f.html)、[VideoVLA](https://papers.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html)、[V-JEPA Policy](https://arxiv.org/abs/2609.37250v1)、[OmniVTA](https://arxiv.org/abs/2603.19201v3) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)
- **策略评估**（`8 / 0 / 0`）— 用学习型仿真器做离线策略评测，并与策略训练效用区分检验：[UniSim](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html)、[WorldEval](https://arxiv.org/abs/2505.19017v1)、[DexTouch-WM](https://arxiv.org/abs/2609.20649v2) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)
- **执行与运行时干预**（`9 / 9 / 4 [3]`）— 面向时延的上下文预判、未执行动作后缀修正与预测式安全护盾：[FutureRTC](https://arxiv.org/abs/2607.24008v1)、[TacPAC](https://arxiv.org/abs/2609.05266v1)、[DreamAvoid](https://arxiv.org/abs/2605.11750v2)、[Aegis-VLA](https://arxiv.org/abs/2611.33993v1) · [证据浏览 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)

*同步对照的直接动作策略与基准资源：* [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html)、[Octo](https://roboticsproceedings.org/rss20/p090.html)、[OpenVLA](https://proceedings.mlr.press/v270/kim25c.html) 及 [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html)、[RoboTwin 2.0](https://proceedings.mlr.press/v306/chen26j.html)、[RoboDojo](https://arxiv.org/abs/2607.04434v3)。

## 基准任务级剖析

基于 **2026 年 11 月 10 日**冻结的排行榜快照（完整 99 组配置交互视图见 [基准浏览器](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)）：

- **RoboTwin 2.0（33 组配置 · 1,650 对匹配任务）：** 场景随机化使 **32 / 33** 组配置平均成功率下降（联合训练组为 **27 / 28**），其中 **12 / 33** 组在全部 50 个任务上无一幸免（Fast-WAM 纯净训练配置平均降幅达 −75.8 个百分点）；唯一均值微升的 **GigaBrain-0.7**（+1.12 个百分点）也有 **18 个任务**下滑。
- **RoboDojo（66 组配置 · 3,536 个已观测单元）：** **858 个单元（24.3%）**在完成率为 **0%** 的情况下仍获得进度分，波及**全部 66 组配置**（中位数 13、范围 3–26；例如 VPP2 在 `organize_table` 上 Score 达 **63.17** 而完成率仅 **7.33%**）。在表 8A 选列的 9 组代表配置中对比 WALL-OSS-1.0-lite 与 VPP2，二者在 Memory 上接近（56.00% vs. 55.56%），但在 Open（19.58% vs. 4.08%）与 Precision（29.08% vs. 35.17%）上显著分化。

## 四项开放对照实验方案

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf"><img src="docs/assets/figure-07.webp" width="960" alt="从世界模型设计到证据匹配的综合框架：区分推演精度与规划收益、评估相关性与训练收益，以及前瞻预判与闭环修正。"></a>

为在不混淆算力、结构与仿真器偏差的前提下回答尚未收口的归因分歧，**表 10** 给出了四项可直接落地的对照实验协议：

1. **Test 1 — 候选打分检验（`L5`）：** 在匹配物理重置与相同候选预算 *K* 下（*K* = 1 单独报告作为低预算参考），基于共享预测对比随机均匀选择、视觉一致性与完成度预测；记录全部候选得分，并通过独立匹配重置试验或仿真回放估计未选候选的执行结果。
2. **Test 2 — 预测输入与接触代价解耦（`L2, L4, L5`）：** 固定视觉编码器、视觉目标代价、搜索预算与重规划规则，分别通过 `B − A` 检验视触觉动力学输入增益、通过 `C − B` 检验显式预测接触代价项增益。
3. **Test 3 — 训练监督与未来特征读出解耦（`L5`）：** 对齐网络结构（含辅助头）、数据、动作损失、更新步数与三模式读出日程，仅向 `B` 加入未来目标损失（`B − A` 测训练收益）；在 `B` 的检查点上将未来特征读出（`C`）与等算力固定替换 token（`D`）对照。
4. **Test 4 — 截止时间内的运行时修正（`L5, L6`）：** 固定已提交前缀、算力预算、可编辑后缀窗口与硬性实时截止线，在连续闭环中对比无辅助执行、无缓存反应式修正与缓存预测后缀修正，并统计涵盖常规回合与超时丢帧的净完成率。

## 可复现证据包与引用

- **论文与图表：** [期刊预览版 PDF（34 页）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf) · [带行号审稿版 PDF（32 页）](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf) · [全部 7 张交互图表](https://dracoxa.github.io/World-Models-for-Physical-Survey/#fig-switcher)
- **数据归档（[Evidence-companion.zip](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip)）：** 包含全部冻结提取表（`papers.csv`、`comparisons.csv`、`coding_decisions.csv`、`shared_arms.csv`、`summary.csv`）及 `benchmark_tasks.zip`，可完整复现表 7–9 及基准统计。
- **静态伴随网站（`docs/`）：** 零外部构建依赖，可在仓库根目录执行 `python3 docs/check_site.py` 校验全部页面、锚点、7 张图表与 JSON 计数。

<details>
<summary>BibTeX</summary>

```bibtex
@misc{worldmodelsphysical2026,
  title  = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  author = {{Author details pending}},
  year   = {2026},
  url    = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note   = {Survey manuscript}
}
```

</details>
