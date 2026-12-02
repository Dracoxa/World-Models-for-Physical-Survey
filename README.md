<p align="right"><a name="english"></a><strong>English</strong> · <a href="#user-content-chinese" lang="zh-CN">简体中文</a></p>

<p align="center"><img src=".github/assets/survey-globe.svg" width="40" height="40" align="absmiddle" alt=""> &nbsp; <strong>Research survey</strong></p>

<h1 align="center">World Models for Physical AI</h1>

<p align="center"><em>Interfaces, Experimental Evidence, and Downstream Utility</em></p>

<p align="center"><strong>When does predicting the consequences of an action help a robot make a better decision?</strong><br>
Drawing on 105 comparisons from 82 studies, we ask where predictions help robots learn a policy, choose between plans, or correct a movement in progress.</p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper · 34 pp" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project Website" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/en-review.svg" alt="Review · 32 pp" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Companion Data" height="30"></a>
</p>

## From prediction to decision

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf"><img src="docs/assets/figure-07.webp" width="960" alt="Manuscript Figure 7. Prediction targets, action interfaces, and uses appear above three contrasts in planning, policy evaluation, and runtime correction."></a>

**Figure 7 · The survey framework.** The three examples distinguish rollout accuracy from planning utility, evaluator agreement from training gains, and anticipation from correction during execution. [↗ Open original PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

## Information flow at training and deployment

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf"><img src="docs/assets/figure-04.webp" width="960" alt="Manuscript Figure 4. Parallel training and deployment paths for Fast-WAM Base, V-JEPA Policy, and Fast-WAM Joint."></a>

**Figure 4 · Three paths to action.** Fast-WAM Base uses future video as a training signal, V-JEPA Policy reads predictor features at deployment, and Fast-WAM Joint generates video and actions together. [↗ Open original PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf)

<details>
<summary>Cite this survey</summary>

```bibtex
@misc{worldmodelsphysical2026,
  title = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year  = {2026},
  url   = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note  = {Survey manuscript}
}
```

</details>

---

<p align="right"><a name="chinese"></a><a href="#user-content-english" lang="en">English</a> · <strong>简体中文</strong></p>

<p align="center"><img src=".github/assets/survey-globe.svg" width="40" height="40" align="absmiddle" alt=""> &nbsp; <strong>研究综述</strong></p>

<h1 align="center">面向物理智能的世界模型</h1>

<p align="center"><em>接口、实验证据与下游效用</em></p>

<p align="center"><strong>预测一个动作的后果，什么时候能帮机器人做出更好的决策？</strong><br>
我们梳理了 82 篇论文中的 105 项实验比较，考察机器人在学习策略、选择方案或修正正在执行的动作时，哪些环节能从预测中获益。</p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/zh-pdf.svg" alt="论文 · 34 页" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/zh-website.svg" alt="项目官网" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer（英文）" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/zh-review.svg" alt="审稿版 · 32 页" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/zh-data.svg" alt="证据附录包" height="30"></a>
</p>

## 从预测到决策

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf"><img src="docs/assets/figure-07.webp" width="960" alt="论文图 7。上半部给出预测目标、动作接口和预测用途，下半部展示三组实验对照。"></a>

**图 7 · 综述框架。** 三个例子分别考察轨迹预测误差与规划成效、评估器的一致性与策略训练收益，以及提前预测与执行中的反馈修正。 [↗ 打开原图 PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf)

## 训练与部署中的信息流

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf"><img src="docs/assets/figure-04.webp" width="960" alt="论文图 4。左右两列分别展示 Fast-WAM Base、V-JEPA Policy 和 Fast-WAM Joint 在训练与部署阶段的信息流。"></a>

**图 4 · 三条动作生成路径。** Fast-WAM Base 在训练时使用未来视频监督，V-JEPA Policy 在部署时读取预测器的特征，Fast-WAM Joint 则联合生成视频和动作。 [↗ 打开原图 PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf)

<details>
<summary>引用本文</summary>

```bibtex
@misc{worldmodelsphysical2026,
  title = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year  = {2026},
  url   = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note  = {Survey manuscript}
}
```

</details>
