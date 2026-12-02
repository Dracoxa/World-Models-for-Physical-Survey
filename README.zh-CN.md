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
  <a href="#分析框架与全文路线图">分析框架</a> ·
  <a href="#定量证据审计表-9">证据审计</a> ·
  <a href="#公开榜单逐任务取证">榜单取证</a> ·
  <a href="#四项可证伪受控实验表-10">拟议实验</a> ·
  <a href="#论文插图一览">插图一览</a> ·
  <a href="#引用方式">引用</a>
</p>

<br>

<table>
  <tr>
    <td align="center" width="160"><strong>82 篇</strong><br><sub>核心精读研究</sub></td>
    <td align="center" width="160"><strong>105 条</strong><br><sub>提取比较记录</sub></td>
    <td align="center" width="160"><strong>1,650 对</strong><br><sub>RoboTwin 2.0 配对</sub></td>
    <td align="center" width="160"><strong>3,536 格</strong><br><sub>RoboDojo 评测单元</sub></td>
    <td align="center" width="160"><strong>143 篇</strong><br><sub>逐条核验参考文献</sub></td>
  </tr>
</table>

<br>

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">
  <img src="docs/assets/figure-04.webp" alt="Fast-WAM Base、V-JEPA Policy 与 Fast-WAM Joint 的训练与部署信息通路对比" width="880">
</a>

<sub>
  <strong>图 4（§3.3）：</strong>对比未来预测介入计算的不同路径——仅训练期监督且部署跳过未来生成（<em>Fast-WAM Base</em>）、动作专家读取预测器上下文 K/V（<em>V-JEPA Policy</em>），以及视频—动作联合去噪（<em>Fast-WAM Joint</em>）。
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">在线浏览全部 7 张插图 ↗</a>
</sub>

</div>

<br>

> [!IMPORTANT]
> **核心追问：** 学习到的世界模型能够预测物理环境的演化，但**更高的预测保真度（forecast fidelity）并不会自动转化为更好的物理执行表现（downstream physical utility）**。预测结果通过五类截然不同的计算接口进入 Physical AI 系统——**训练监督、候选规划打分、动作生成条件、基于世界模型的策略评估、运行时纠偏**——每一类角色都需要相匹配的受控实验来验证。
>
> 本综述以**机器人操作（robotic manipulation）为定量锚点**，以**自动驾驶**与**导航**作为跨领域接口对照，将实验级微观归因账本（**82 篇核心研究 / 105 条提取比较**）与冻结快照下的 **RoboTwin 2.0**、**RoboDojo** 逐任务榜单取证并行结合。

---

## 核心发现

| 预测接口 | 关键实证反差 | 原文定位 |
| :--- | :--- | :--- |
| **训练期监督** *（§3.1）* | **即便部署时完全跳过未来生成，训练期的未来预测监督仍能提升策略学习——但在动态场景中取决于推理期间环境是否演进。** *Fast-WAM Base* 移除视频联合训练后，RoboTwin 平均成功率从 **91.8% 降至 83.8%**（`−8.0 pp`，延迟固定 `190 ms` vs. IDM `810 ms`）；*FoveaWAM* 在原生延迟下提升 **+4.3 pp**、物理暂停时变为 **−0.2 pp**；*DyPES-VLA*、*Cosmos Policy*、*JOPAT* 与 *Aegis-VLA*（`48.11% → 50.56%`）亦呈一致趋势。 | [Fast-WAM v2 §4](https://arxiv.org/html/2603.16666v2#S4) · [FoveaWAM](https://arxiv.org/abs/2609.04885) · [Aegis-VLA](https://arxiv.org/abs/2611.33993) |
| **候选规划打分** *（§3.2）* | **离线拟合与闭环执行排序可能反转，且候选池本身限制了重排上限。** 在 RoboCasa（*X-WAM*，<i>K</i> = 8）上，共识打分在离线轨迹误差恢复上占优（**8.6% vs. 6.9%**），进入闭环后却反转为 *GeoBoN* 几何打分领先（**82.5% vs. 77.4%**）。*Yuan et al.* 的 48 个重规划状态在 <i>K</i> = 4 时仅 **3 个**、<i>K</i> = 16 时仅 **6 个**存在混合结果；*ContactWorld* 中 6 步误差最低表征（*TacRGB*）与 12 任务规划均值最高表征（*TacFF*）不一致，且 Valve 上维度匹配组（**65.3%**）反超完整 TacFF（**60.8%**）。 | [GeoBoN 表 3](https://arxiv.org/html/2607.17454v1#S4.SS4) · [Yuan et al.](https://arxiv.org/abs/2609.24745) · [ContactWorld](https://arxiv.org/abs/2606.13877) |
| **策略评估** *（§3.4）* | **对已有策略评估更一致的模拟器，拿来训练新学习器时表现可能反而更差。** 在 *DexTouch-WM* 中，`WM-Mix` 将四任务评估平均相关性从 **0.646 提升至 0.844**（表 III），但在另一组重训实验中，其在三类学习器中的两类上重算真机均分低于 `WM-Robot`（π<sub>0.5</sub>：**0.494 vs. 0.563**；X-VLA：**0.400 vs. 0.506**，表 IV）。 | [DexTouch-WM 表 III–IV](https://arxiv.org/html/2609.20649v2#S4) · [IWS](https://arxiv.org/abs/2603.08546) |
| **运行时纠偏** *（§3.5）* | **运行时价值取决于更新能否赶在动作锁死前到达，以及全样本净完成率是否提高。** *FutureRTC* 表明动作索引对齐可令 LIBERO 成功率从 **96.6% 跌至 0.9%**；*TacPAC* 借缓存预测触觉将 5 项真机均分从 **47% 提至 64%**；*WAtcher* 将危险试次由 **13/60 降至 6/60**；*Aegis-VLA* 门控将 DOM 成功率由 **50.56% 提至 56.72%**；*VLA-FixBench* 显示自动 VLM 判定器可将净完成率拉低至 **0–25%**（低于无干预的 **30%**）。 | [TacPAC](https://arxiv.org/abs/2609.05266) · [WAtcher](https://arxiv.org/abs/2611.33728) · [VLA-FixBench](https://proceedings.mlr.press/v306/yan26r.html) |

---

## 分析框架与全文路线图

本综述不按“扩散 / 自回归 / 潜变量”架构堆砌论文，而是沿着三条正交轴——**预测目标（<i>y</i>）**、**动作接口**（<i>p</i><sub>θ</sub>(<i>y</i><sub><i>t</i>+1:<i>t</i>+<i>H</i></sub> | <i>h</i><sub><i>t</i></sub>, <i>a</i><sub><i>t</i>:<i>t</i>+<i>H</i>−1</sub>) 对比目标条件 / 联合 / 被动预测）与**下游消费者**——展开，并将实验主张严格对齐到 **L1–L6 六级评测标尺**：

<table>
  <thead>
    <tr>
      <th align="left">章节</th>
      <th align="left">核心内容与研究问题</th>
      <th align="left">对应图表</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>§1 · 基础与范围</strong></td>
      <td>以 Fast-WAM Base 与 GeoBoN 对比破题；确立三轴框架、公式 (1)、L1–L6 标尺、目的抽样透明声明，并与 7 篇 2026 年最新综述对标。</td>
      <td>表 1 · 图 1–2</td>
    </tr>
    <tr>
      <td><strong>§2 · 下游控制的信息前提</strong></td>
      <td>指令—后果绑定、任务状态初始化与多步递归滚动稳定性、观测历史窗口、跨视角动作一致性及跨本体迁移接口。</td>
      <td>表 2 · 图 3</td>
    </tr>
    <tr>
      <td><strong>§3 · 预测进入学习与行动</strong></td>
      <td>按五大接口逐一审计：策略学习（§3.1）、候选规划（§3.2，公式 2）、动作生成（§3.3）、离线策略评估（§3.4）与运行时安全（§3.5）。</td>
      <td>表 3–6 · 图 4–6</td>
    </tr>
    <tr>
      <td><strong>§4 · 定量复算、归因与实验规范</strong></td>
      <td>RoboTwin 2.0 与 RoboDojo 逐任务取证、82 篇/105 条比较归因漏斗、综合结论与四项受控后续实验协议。</td>
      <td>表 7–10 · 图 7</td>
    </tr>
  </tbody>
</table>

**主张匹配的六级评测标尺（L1–L6，§1.2）：**

| 等级 | 评测维度 | 检验内容 | 为何不能替代更高等级 |
| :---: | :--- | :--- | :--- |
| **L1** | 感知保真度 | 生成画面的视觉连贯性与逼真度 | 画面逼真仍可能画错物体位置或接触细节 |
| **L2** | 物理状态 | 动力学、几何或接触状态误差 | 单步或滚动误差更低不代表闭环规划更优 |
| **L3** | 动作实现 | 预测中的机械臂运动是否遵循给定指令 | 手指轨迹准确不保证物体按物理规律响应 |
| **L4** | 交互落地 | 运动是否引发正确的物体位移或接触反馈 | 局部交互准确仍未验证闭环动作选择收益 |
| **L5** | 下游策略效用 | 指定消费者与协议下的闭环任务完成率 | 离线代理排序或评估器相关性可能在闭环反转 |
| **L6** | 运行可靠性 | 截止时间达标、故障恢复与全样本净完成率 | 报警判别或局部条件恢复可能拉低整体净成功率 |

---

## 定量证据审计（表 9）

本综述的 **82 篇核心研究 / 105 条提取比较**账本中，每一条记录均锚定至固定文献版本、具体表格或章节定位、对比组设置、结果、同步变化的混杂因素及共享实验臂依赖。

| 检验用途 | 核心论文数 | 含执行结果 | 合格组件测试 *（去捆绑）* | 代表性终点指标与结果 |
| :--- | :---: | :---: | :---: | :--- |
| **预测表征** | 11 | 0 | 0 | *GNS*（L2）：适度训练噪声恶化单步拟合，却带来最稳 Goop 递归滚动 |
| **策略训练** | **29** | **27** | **17** | *Fast-WAM Base*（L5）：仅保留训练期视频监督使 RoboTwin 均分 `83.8% → 91.8%` |
| **规划与选择** | 19 | 16 | 12 | *GeoBoN*（L5）：RoboCasa（<i>K</i> = 8）闭环几何打分 `82.5%` vs. 共识 `77.4%`（<i>K</i> = 1 为 `80.8%`） |
| **动作生成** | 21 | 18 | **4 (2)** | *OmniVTA*（L5）：加入未来视觉后已处理长度比例擦拭 `0.66 → 0.70`、剥皮 `0.40 → 0.38`，延迟 `230 → 480 ms` |
| **策略评估** | 8 | 0 | 0 | *DexTouch-WM*（Eval. L5）：平均 Pearson <i>r</i> = 0.844（`WM-Mix`）vs. `0.646`（`WM-Robot`） |
| **执行与运行时干预** | 9 | 9 | **4 (3)** | *TacPAC*（L5）：读取缓存预测触觉使 5 项真机均分 `47% → 64%`（`1.6%` 步进重叠） |
| **任意用途（去重总计）** | **82** | **63** | **36 (33)** | **39 条合格组件记录：28 条提升 · 9 条混合 · 1 条不变 · 1 条变差** |

> [!NOTE]
> **编码与范围边界（§1.3、§4.4）：** 以上统计刻画截至 **2026 年 11 月 29 日**的目的抽样语料库（在 11 月 22 日 75 篇名单基础上定向增补 7 篇及 1 条 JOPAT 比较），而非对全领域占比的估计。括号内数字为敏感性复核中排除 **4 篇研究内的 5 条捆绑记录**（*NavForesee*、*NavThinker*、*DreamAvoid*、*Aegis-VLA* 门控包）后的结果，动作生成缩至 `2` 篇、运行时干预缩至 `3` 篇；`Evidence-companion.zip` 另显式关联了 7 组（14 条）共享实验臂。本语料中**自动驾驶闭环组件测试为 0 篇**。
>
> 👉 **[在交互式证据浏览器中筛选全部 105 条比较记录 →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#evidence)**

---

## 公开榜单逐任务取证

为检验聚合总分与进度分掩盖的完整系统短板（同时避免将系统级协议差异误归因给预测模块），我们对冻结于 **2026 年 11 月 10 日**的 **RoboTwin 2.0** 与 **RoboDojo** 原始快照进行了独立逐任务复算：

| 公开基准（2026-11-10 快照） | 复算范围 | 核心发现 | 典型案例 | 交互视图 |
| :--- | :--- | :--- | :--- | :--- |
| **RoboTwin 2.0** *（§4.2，表 7）* | **33** 个配置 × 50 双臂任务 = **1,650** 组同任务干净/随机化配对（`28` 共训 + `5` 单任务） | 场景随机化后 **32 / 33** 个配置均分下降（共训 **27 / 28**）；**12** 个配置（`11` 共训）在**全部 50 个任务上均下降**。 | *Fast-WAM* 均值降 `75.84 pp`（中位数降 `84.50 pp`）；唯一均分微涨的 *GigaBrain-0.7*（`+1.12 pp`）仍有 **18 个任务下降**。 | [查看 33 个配置 ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks) |
| **RoboDojo** *（§4.3，表 8）* | **66** 个仿真配置、**3,536** 个可见任务条件单元格（`28` 缺失）+ **14** 个真机提交 | **全部 66 / 66 个配置**均存在“正进度分、零完成率”单元（中位数 **13** 个，范围 `3–26`）；**858 / 3,536 格（24.3%）** 获进度分但完成率为 `0%`。 | *VPP2* 在 `organize_table` 上进度分高达 **63.17**，完成率仅 **7.33%**；*WALL-OSS-1.0-lite* 在 Memory 持平 *VPP2*（`56.00% vs. 55.56%`）且总成功率更高（`34.97% vs. 32.26%`）。 | [查看 66 个配置 ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks) |

---

## 四项可证伪受控实验（表 10）

针对第 3–4 章查出的四项悬而未决的执行闭环归因死结，综述在 **表 10（§4.5）** 提出了四项具备明确对比臂、防混杂约束与证伪标准的受控后续实验协议：

| 拟议实验协议 | 对比臂与关键硬控制 | 指标与判定/证伪标准 |
| :--- | :--- | :--- |
| **1. 候选可用性 vs. 打分规则** *（L5）* | 在匹配物理重置下固定同一候选池、延续策略与预算 <i>K</i>；对比 **（A）** 均匀随机选、**（B）** 视觉一致性打分与 **（C）** 预测任务完成打分（B/C 接收相同预测与上下文；随机化执行顺序，记录被淘汰分支结果，保留 <i>K</i> = 1 参考）。 | 全起点完成率差值、混合状态占比、延迟及“预测 × 真实后果”交叉拆解。可接受延迟内未优于等预算随机选即反证打分器。 |
| **2. 接触规划中的预测动力学 vs. 目标几何** *（L2、L4、L5）* | 在相同数据与训练预算下训练 **（A）** 纯视觉动力学与 **（B）** 视触觉动力学，共享同一**冻结视觉编码器**、视觉目标代价、搜索预算与重规划规则；**（C）** 复用 B 的预测器并加入预设的预测接触代价项。 | 多步滚动误差（L2）、物体接触响应（L4）、闭环完成率（L5）与延迟。逐任务分别比较 B vs. A（固定代价下的预测输入）与 C vs. B（固定预测器下的接触代价）。 |
| **3. 训练期未来监督 vs. 部署期未来读出** *（L5）* | 以相同架构、数据、动作损失、更新步数与三模式读取日程训练两套模型（仅第二套加未来监督并记录额外算力）。部署时 **（A）**、**（B）** 均关读出；在 B 的同一检查点上对比 **（C）** 读纯未来特征与 **（D）** 等算力替换为训练期见过的固定标记走同读取路径。 | 完成率、决策延迟与吞吐率。B − A 估计固定更新步数下的训练监督效应；C 须在可接受延迟下**同时超过 B 与 D** 达预设门槛才支持未来信息价值；跨阈值宽区间判定未定。 |
| **4. 硬截止时间下的运行时纠偏与净完成率** *（L5、L6）* | 对齐干预前观测历史、基础动作块、动作索引与已锁死前缀，在连续闭环中固定算力预算、可编辑窗口与硬截止时间；对比 **（A）** 不干预、**（B）** 无预测缓存反应式纠偏与 **（C）** 读取缓存预测参考的后缀纠偏。 | **包含正常回合与超时更新在内的全样本净完成率**、p50/p95 端到端延迟与错失截止时间率。精确估计净增益低于预设门槛即反证运行时预测访问。 |

---

## 论文插图一览

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <a href="docs/assets/figure-05.pdf">
        <img src="docs/assets/figure-05.webp" alt="图 5：DexTouch-WM 评估相关性与重训真机得分对比" width="100%">
      </a>
      <br><sub><strong>图 5（§3.4）：</strong><em>DexTouch-WM</em> 评估器相关性与新策略重训得分反差。<a href="docs/assets/figure-05.pdf">矢量 PDF ↗</a></sub>
    </td>
    <td width="50%" align="center" valign="top">
      <a href="docs/assets/figure-06.pdf">
        <img src="docs/assets/figure-06.webp" alt="图 6：FutureRTC 与 TacPAC 运行时可编辑动作时间窗对比" width="100%">
      </a>
      <br><sub><strong>图 6（§3.5）：</strong>执行期上下文前瞻（<em>FutureRTC</em>）与触觉后缀修订（<em>TacPAC</em>）。<a href="docs/assets/figure-06.pdf">矢量 PDF ↗</a></sub>
    </td>
  </tr>
</table>

<details>
<summary><strong>展开查看全部 7 张论文插图索引（点击展开）</strong></summary>

<br>

| 图号 | 章节与说明 | 预览与矢量 PDF |
| :---: | :--- | :--- |
| **图 1** | **§1.2 · 四章组织总览**：串联基础与范围、数据与表征、学习与决策、评估可靠性与综合。 | [WebP](docs/assets/figure-01.webp) · [矢量 PDF](docs/assets/figure-01.pdf) |
| **图 2** | **§1.2 · 领域主题图谱**：将预测模型与直接动作策略、数据集（OXE）及基准环境并列定位。 | [WebP](docs/assets/figure-02.webp) · [矢量 PDF](docs/assets/figure-02.pdf) |
| **图 3** | **§2 · 数据、表征与泛化总览**：映射演示、人类视频、仿真与生成数据至表征、用途与偏移场景。 | [WebP](docs/assets/figure-03.webp) · [矢量 PDF](docs/assets/figure-03.pdf) |
| **图 4** | **§3.3 · 训练与部署信息通路**：对比 *Fast-WAM Base*、*V-JEPA Policy* 与 *Fast-WAM Joint* 的预测流向。 | [WebP](docs/assets/figure-04.webp) · [矢量 PDF](docs/assets/figure-04.pdf) |
| **图 5** | **§3.4 · 评估一致性 vs. 训练效用**：并列展示 *DexTouch-WM* 表 III 相关性与表 IV 重算训练均分。 | [WebP](docs/assets/figure-05.webp) · [矢量 PDF](docs/assets/figure-05.pdf) |
| **图 6** | **§3.5 · 运行时可编辑动作窗口**：对比 *FutureRTC* 上下文前瞻与 *TacPAC* 缓存触觉后缀修正。 | [WebP](docs/assets/figure-06.webp) · [矢量 PDF](docs/assets/figure-06.pdf) |
| **图 7** | **§4.4 · 设计到主张匹配证据**：汇总递归精度 vs. 规划、评估 vs. 训练、前瞻 vs. 纠偏三组核心反差。 | [WebP](docs/assets/figure-07.webp) · [矢量 PDF](docs/assets/figure-07.pdf) |

</details>

---

## 仓库结构与资源下载

```text
World-Models-for-Physical-Survey/
├── docs/                           # 项目官网与交互式 105 条证据浏览器（GitHub Pages）
│   ├── index.html                  # 综述总览、表 9 敏感性切换器与 7 张插图浏览器
│   ├── explorer.html               # 可检索 105 条比较表 + RoboTwin（33）与 RoboDojo（66）逐任务取证
│   ├── check_site.py               # 站点链接、锚点、7 图及 JSON 数据自动化校验脚本
│   └── assets/                     # 论文 PDF、WebP/PNG/PDF 插图、证据附录压缩包与 JSON 数据
├── literature/
│   └── current/                    # 文献发现目录（README.md + catalog.csv）
├── paper/                          # 论文源码目录
├── README.md                       # 英文主仓库首页
└── README.zh-CN.md                 # 简体中文仓库首页
```

### 直接下载

- **论文排印预览版 PDF（34 页）：** [docs/assets/survey.pdf](docs/assets/survey.pdf)
- **论文带行号审稿版 PDF（32 页）：** [docs/assets/survey-review.pdf](docs/assets/survey-review.pdf)
- **证据附录压缩包：** [docs/assets/Evidence-companion.zip](docs/assets/Evidence-companion.zip)（含带原文锚点的 105 条比较记录、105 条编码理由、7 组共享实验臂、定量分析工作簿与冻结榜单快照）
- **文献检索目录：** [literature/current/README.md](literature/current/README.md) · [catalog.csv](literature/current/catalog.csv)

---

## 引用方式

如果本综述、证据账本或榜单复算分析对您的研究有所帮助，欢迎引用：

```bibtex
@misc{worldmodelsphysical2026,
  title  = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  author = {{Author details pending}},
  year   = {2026},
  url    = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note   = {Survey manuscript}
}
```

<div align="center">

[在官网复制 BibTeX](https://dracoxa.github.io/World-Models-for-Physical-Survey/#cite) · [打开交互证据浏览器](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) · [提交纠错或补充建议](https://github.com/Dracoxa/World-Models-for-Physical-Survey/issues/new)

</div>
