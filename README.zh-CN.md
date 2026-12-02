<div align="center">

# 面向物理智能的世界模型

### 接口、实验证据与下游效用

*系统审计学到的环境预测究竟通过哪一接口进入 Physical AI 系统，以及什么样的受控实验才能真正证明其下游物理效用。*

<br>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目官网" height="32"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/zh-explorer.svg" alt="交互证据浏览器" height="32"></a>&nbsp;
  <a href="docs/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文全文 PDF" height="32"></a>&nbsp;
  <a href="docs/assets/survey-review.pdf"><img src=".github/assets/badges/zh-review.svg" alt="带行号审稿版" height="32"></a>&nbsp;
  <a href="docs/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据附录包" height="32"></a>
</p>

<p>
  <a href="https://github.com/Dracoxa/World-Models-for-Physical-Survey">English</a> · <strong>简体中文</strong>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="#核心发现">核心发现</a> ·
  <a href="#全文路线图">路线图</a> ·
  <a href="#定量证据覆盖表-9">表 9</a> ·
  <a href="#公开榜单逐任务取证">榜单取证</a> ·
  <a href="#四项受控后续实验表-10">拟议实验</a> ·
  <a href="#论文插图一览">插图</a> ·
  <a href="#引用方式">引用</a>
</p>

<br>

<img src=".github/assets/badges/zh-stats.svg" alt="82 篇核心研究 · 105 条提取比较 · 36 (33) 篇组件测试 · 1,650 / 3,536 榜单评测单元 · 143 篇核验参考文献" width="880">

<br><br>

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">
  <img src="docs/assets/figure-07.webp" alt="图 7：从世界模型设计三轴到主张匹配证据" width="880">
</a>

<sub>
  <strong>图 7（§4.4）：</strong>从世界模型设计三轴（预测目标、动作查询、下游消费者）到三组主张匹配证据对照——递归精度 vs. 规划、评估相关性 vs. 重训结果、执行期前瞻 vs. 触觉后缀纠偏。
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">在线浏览全部 7 张插图 ↗</a>
</sub>

</div>

<br>

> [!IMPORTANT]
> **核心追问：** 学习到的世界模型能够预测物理环境的演化，但**更高的预测保真度并不会自动转化为更好的物理执行表现**。预测通过五类接口进入 Physical AI 系统——**训练监督、候选规划打分、动作生成条件、基于世界模型的策略评估、运行时纠偏**——每一类角色都需要对应的受控实验。
>
> 本综述以**机器人操作为定量锚点**，以**自动驾驶**与**导航**作为跨领域接口对照，将实验级归因账本（**82 篇核心研究 / 105 条提取比较**）与冻结快照下的 **RoboTwin 2.0**、**RoboDojo** 逐任务取证并行结合。

---

## 核心发现

- **训练期监督（§3.1）——即便部署跳过未来生成，训练期预测监督仍能提升策略学习，但动态场景中受时序条件制约。**<br>
  *Fast-WAM Base* 移除视频联合训练后，RoboTwin 均分从 **91.8% 降至 83.8%**（`−8.0 pp`，部署延迟固定 `190 ms` vs. IDM `810 ms`）；*FoveaWAM* 在原生延迟下提升 **+4.3 pp**、物理暂停时变为 **−0.2 pp**；*DyPES-VLA*、*Cosmos Policy*、*JOPAT* 与 *Aegis-VLA*（`48.11% → 50.56%`）亦呈一致趋势。（[Fast-WAM](https://arxiv.org/html/2603.16666v2#S4) · [FoveaWAM](https://arxiv.org/abs/2609.04885) · [Aegis-VLA](https://arxiv.org/abs/2611.33993)）

- **候选规划打分（§3.2）——离线拟合与闭环排序可能反转，且候选池本身限制了重排上限。**<br>
  在 RoboCasa（*X-WAM*，<i>K</i> = 8）上，共识打分在离线轨迹误差恢复占优（**8.6% vs. 6.9%**），闭环后反转为 *GeoBoN* 几何打分领先（**82.5% vs. 77.4%**）。*Yuan et al.* 的 48 个重规划状态在 <i>K</i> = 4 时仅 **3 个**、<i>K</i> = 16 时仅 **6 个**存在混合结果。*ContactWorld* 中 6 步误差最低表征（*TacRGB*）与 12 任务规划均值最高表征（*TacFF*）不一致，且 Valve 上维度匹配组（**65.3%**）反超完整 TacFF（**60.8%**）。（[GeoBoN](https://arxiv.org/html/2607.17454v1#S4.SS4) · [Yuan et al.](https://arxiv.org/abs/2609.24745) · [ContactWorld](https://arxiv.org/abs/2606.13877)）

- **策略评估（§3.4）——对已有策略评估更一致的模拟器，拿来训练新学习器时可能反而更差。**<br>
  在 *DexTouch-WM* 中，`WM-Mix` 将评估平均相关性从 **0.646 提至 0.844**（表 III），但在重训实验中，其在三类学习器中的两类上重算真机均分低于 `WM-Robot`（π<sub>0.5</sub>：**0.494 vs. 0.563**；X-VLA：**0.400 vs. 0.506**，表 IV）。（[DexTouch-WM](https://arxiv.org/html/2609.20649v2#S4) · [IWS](https://arxiv.org/abs/2603.08546)）

- **运行时纠偏（§3.5）——运行时价值取决于更新能否赶在动作锁死前到达，以及全样本净完成率是否提高。**<br>
  *FutureRTC* 表明动作索引对齐可令 LIBERO 成功率从 **96.6% 跌至 0.9%**；*TacPAC* 借缓存预测触觉将 5 项真机均分从 **47% 提至 64%**；*WAtcher* 将危险试次由 **13/60 降至 6/60**；*Aegis-VLA* 门控将 DOM 成功率由 **50.56% 提至 56.72%**；*VLA-FixBench* 显示自动 VLM 判定器可将净完成率拉低至 **0–25%**（低于无干预的 **30%**）。（[TacPAC](https://arxiv.org/abs/2609.05266) · [WAtcher](https://arxiv.org/abs/2611.33728) · [VLA-FixBench](https://proceedings.mlr.press/v306/yan26r.html)）

---

## 全文路线图

<p align="center">
  <a href="docs/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="图 1：四章综述结构总览" width="880">
  </a>
</p>

- **§1 · 基础与范围** — 以 *Fast-WAM Base* 与 *GeoBoN* 对比破题，确立三轴框架、L1–L6 标尺、目的抽样透明声明，并对标 7 篇 2026 年最新综述（*表 1，图 1–2*）。
- **§2 · 下游控制的信息前提** — 指令—后果监督、任务状态初始化、递归滚动稳定性、观测历史、视角一致性与跨本体迁移（*表 2，图 3*）。
- **§3 · 预测进入学习与行动** — 按五大接口逐一审计：策略训练（§3.1）、候选规划（§3.2）、动作生成（§3.3）、策略评估（§3.4）与运行时时序、纠偏及安全（§3.5）（*表 3–6，图 4–6*）。
- **§4 · 定量复算、归因与实验规范** — RoboTwin 2.0 与 RoboDojo 逐任务取证、82 篇/105 条比较归因漏斗、综合结论与四项受控后续实验协议（*表 7–10，图 7*）。

<details>
<summary><strong>主张匹配的六级评测标尺（L1–L6，§1.2）——点击展开</strong></summary>

- **L1 · 感知保真度** — 生成画面的视觉连贯性*（画面逼真仍可能画错物体位置或接触细节）*。
- **L2 · 物理状态** — 动力学、几何或接触状态误差*（滚动误差更低不代表闭环规划更优）*。
- **L3 · 动作实现** — 预测中的机械臂运动遵循给定指令*（手指轨迹准确不保证物体按物理规律响应）*。
- **L4 · 交互落地** — 运动引发正确的物体位移或接触反馈*（局部准确仍未验证闭环动作选择收益）*。
- **L5 · 下游策略效用** — 指定消费者与协议下的闭环任务完成率*（离线排序或评估器相关性可能在闭环反转）*。
- **L6 · 运行可靠性** — 截止时间达标、故障恢复与全样本净完成率*（报警准确或局部恢复可能拉低整体净成功率）*。

</details>

---

## 定量证据覆盖（表 9）

**82 篇核心研究 / 105 条提取比较**中，每条记录均锚定固定文献版本、具体表格/章节定位、对比组设置、混杂因素与共享实验臂依赖。

| 检验用途 | 核心论文 | 含执行结果 | 合格组件 *（去捆绑）* | 代表性锚点研究 |
| :--- | :---: | :---: | :---: | :--- |
| **预测表征** | 11 | 0 | 0 | *GNS*（L2） |
| **策略训练** | **29** | **27** | **17** | *Fast-WAM Base*（`83.8% → 91.8%`） |
| **规划与选择** | 19 | 16 | 12 | *GeoBoN*（`77.4% → 82.5%`，<i>K</i> = 8） |
| **动作生成** | 21 | 18 | **4 (2)** | *OmniVTA*（`0.66→0.70` / `0.40→0.38`，`230→480 ms`） |
| **策略评估** | 8 | 0 | 0 | *DexTouch-WM*（<i>r</i> = 0.844 vs. 0.646） |
| **执行与运行时干预** | 9 | 9 | **4 (3)** | *TacPAC*（`47% → 64%`，5 项真机均分） |
| **任意用途（去重总计）** | **82** | **63** | **36 (33)** | **39 条组件记录：28↑ · 9 混合 · 1 不变 · 1↓** |

> [!NOTE]
> 以上统计刻画截至 **2026 年 11 月 29 日**的目的抽样语料（在 11 月 22 日 75 篇名单基础上定向增补）。括号内数字排除 **4 篇研究内的 5 条捆绑记录**（*NavForesee*、*NavThinker*、*DreamAvoid*、*Aegis-VLA* 门控包）；`Evidence-companion.zip` 另显式关联了 **7 组（14 条）共享实验臂**。本语料中自动驾驶闭环组件测试为 **0**。
>
> 👉 **[在交互式证据浏览器中筛选全部 105 条比较记录 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#evidence)**

---

## 公开榜单逐任务取证

对冻结于 **2026 年 11 月 10 日**的原始公开榜单快照做独立逐任务复算（与组件消融严格分离，避免把完整系统差异误归因给预测模块）：

- **RoboTwin 2.0（§4.2，表 7）——33 个配置 × 50 双臂任务 = 1,650 组干净/随机化配对**<br>
  场景随机化后 **32 / 33** 个配置均分下降（共训 **27 / 28**），**12** 个配置（`11` 共训）在**全部 50 个任务上均下降**。*Fast-WAM* 均值降 `75.84 pp`（中位数降 `84.50 pp`）；唯一均分微涨的 *GigaBrain-0.7*（`+1.12 pp`）仍有 **18 个任务下降**。 → [查看全部 33 个配置 ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)

- **RoboDojo（§4.3，表 8）——66 个仿真配置（3,536 个可见格，28 缺失）+ 14 个真机提交**<br>
  **全部 66 / 66 个配置**均存在“正进度分、零完成率”单元（中位数 **13**，范围 `3–26`），共计 **858 / 3,536 格（24.3%）** 在 `0%` 完成率下获进度分。*VPP2* 在 `organize_table` 上进度分 **63.17**、完成率仅 **7.33%**；*WALL-OSS-1.0-lite* 在 Memory 持平 *VPP2*（`56.00% vs. 55.56%`）且总成功率更高（`34.97% vs. 32.26%`）。 → [查看全部 66 个配置 ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)

---

## 四项受控后续实验（表 10）

以下四项均为**拟议的后续受控协议**（非已执行实验），用于拆解悬而未决的执行闭环归因：

1. **候选可用性 vs. 打分规则 *（L5）*** — 在匹配物理重置下固定同一候选池、延续策略与预算 <i>K</i>，对比 **（A）** 均匀随机选、**（B）** 视觉一致性打分与 **（C）** 预测任务完成打分（B/C 接收相同预测与上下文；随机化执行顺序，记录淘汰分支，保留 <i>K</i> = 1 参考）。*可接受延迟内未优于等预算随机选即反证打分器。*
2. **接触规划中的预测动力学 vs. 目标几何 *（L2、L4、L5）*** — 同数据与预算下训练 **（A）** 纯视觉动力学与 **（B）** 视触觉动力学，共享冻结视觉编码器、视觉目标代价、搜索预算与重规划规则；**（C）** 复用 B 预测器并加入预设的预测接触代价。*逐任务分别比较 B vs. A（固定代价的预测输入）与 C vs. B（固定预测器的接触代价）。*
3. **训练期未来监督 vs. 部署期未来读出 *（L5）*** — 同架构、数据、动作损失、更新步数与三模式读取日程训练两套模型（仅第二套加未来监督并记录额外算力）。部署时 **（A）**、**（B）** 关读出；在 B 的同一检查点上对比 **（C）** 读纯未来特征与 **（D）** 等算力替换为训练期见过的固定标记走同读取路径。*B − A 估计固定更新步数下的训练效应；C 须在可接受延迟下同时超过 B 与 D 达预设门槛才支持未来信息价值。*
4. **硬截止时间下的运行时纠偏与净完成率 *（L5、L6）*** — 对齐干预前观测历史、基础动作块、动作索引与已锁死前缀，在连续闭环中固定算力、可编辑窗口与硬截止时间；对比 **（A）** 不干预、**（B）** 无预测缓存反应式纠偏与 **（C）** 读取缓存预测参考的后缀纠偏。*以含超时更新在内的全样本净完成率、p50/p95 延迟与错失截止时间率判定。*

---

## 论文插图一览

<p align="center">
  <a href="docs/assets/figure-05.pdf"><img src="docs/assets/figure-05.webp" alt="图 5：DexTouch-WM 评估相关性与重训得分反差" width="840"></a>
</p>
<p align="center">
  <sub><strong>图 5（§3.4）：</strong><em>DexTouch-WM</em> 评估相关性（表 III）与新策略重训均分（表 IV）反差。<a href="docs/assets/figure-05.pdf">矢量 PDF ↗</a></sub>
</p>

<details>
<summary><strong>全部 7 张论文插图索引（WebP 预览与矢量 PDF）——点击展开</strong></summary>

- **图 1（§1.2）· 四章综述组织总览** — [WebP](docs/assets/figure-01.webp) · [矢量 PDF](docs/assets/figure-01.pdf)
- **图 2（§1.2）· 领域主题图谱** — [WebP](docs/assets/figure-02.webp) · [矢量 PDF](docs/assets/figure-02.pdf)
- **图 3（§2）· 数据、表征与泛化总览** — [WebP](docs/assets/figure-03.webp) · [矢量 PDF](docs/assets/figure-03.pdf)
- **图 4（§3.3）· 训练与部署信息通路** — [WebP](docs/assets/figure-04.webp) · [矢量 PDF](docs/assets/figure-04.pdf)
- **图 5（§3.4）· 评估一致性 vs. 训练效用** — [WebP](docs/assets/figure-05.webp) · [矢量 PDF](docs/assets/figure-05.pdf)
- **图 6（§3.5）· 运行时可编辑动作窗口（*FutureRTC* vs. *TacPAC*）** — [WebP](docs/assets/figure-06.webp) · [矢量 PDF](docs/assets/figure-06.pdf)
- **图 7（§4.4）· 从世界模型设计到主张匹配证据** — [WebP](docs/assets/figure-07.webp) · [矢量 PDF](docs/assets/figure-07.pdf)

</details>

---

## 资源下载与仓库结构

- **论文排印预览版 PDF（34 页）：** [docs/assets/survey.pdf](docs/assets/survey.pdf)
- **论文带行号审稿版 PDF（32 页）：** [docs/assets/survey-review.pdf](docs/assets/survey-review.pdf)
- **证据附录压缩包：** [docs/assets/Evidence-companion.zip](docs/assets/Evidence-companion.zip)（含 105 条比较记录、105 条编码理由、7 组共享实验臂、定量分析工作簿与冻结榜单快照）
- **文献检索目录：** [literature/current/README.md](literature/current/README.md) · [catalog.csv](literature/current/catalog.csv)

<details>
<summary><strong>展开查看仓库目录结构</strong></summary>

```text
World-Models-for-Physical-Survey/
├── docs/                           # 项目官网与交互式 105 条证据浏览器（GitHub Pages）
│   ├── index.html                  # 综述总览、表 9 敏感性切换器与 7 张插图浏览器
│   ├── explorer.html               # 可检索 105 条比较表 + RoboTwin（33）与 RoboDojo（66）逐任务取证
│   ├── check_site.py               # 站点链接、锚点、7 图及 JSON 数据自动化校验脚本
│   └── assets/                     # 论文 PDF、WebP/PNG/PDF 插图、证据附录压缩包与 JSON 数据
├── literature/current/             # 文献发现目录与结构化索引
├── paper/                          # 论文源码目录
├── README.md                       # 英文主仓库首页
└── README.zh-CN.md                 # 简体中文仓库首页
```

</details>

---

## 引用方式

```bibtex
@misc{worldmodelsphysical2026,
  title  = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  author = {{Author details pending}},
  year   = {2026},
  url    = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note   = {Survey manuscript}
}
```

---

## Star 历史趋势

<p align="center">
  <a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
      <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" width="820" />
    </picture>
  </a>
</p>

<div align="center">

[在官网复制 BibTeX](https://dracoxa.github.io/World-Models-for-Physical-Survey/#cite) · [打开交互证据浏览器](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) · [提交纠错或补充建议](https://github.com/Dracoxa/World-Models-for-Physical-Survey/issues/new)

</div>
