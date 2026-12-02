<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>

<h1 align="center"><a name="world-models-for-physical-ai"></a><img src=".github/assets/survey-globe.svg" width="32" height="32" align="absmiddle" alt="">&nbsp; World Models for Physical AI: A Survey</h1>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper PDF" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project website" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>
</p>

**When does predicting the consequences of an action help a robot make a better decision?** This survey follows where predictions enter learning and control, drawing on **105 source-linked comparisons from 82 studies** and task-level analyses of RoboTwin 2.0 and RoboDojo.

[Representative methods](#representative-methods) · [Benchmark analyses](#benchmark-analyses) · [Evidence framework](#from-prediction-to-decision) · [Citation](#citation)

## Representative methods

Browse by how the prediction is used. Each group links to example papers and the corresponding records in the Evidence Explorer.

- **Predictive representation** · Graph-based dynamics in [GNS](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) and action-conditioned video in [DreamDojo](https://proceedings.mlr.press/v306/gao26q.html). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)
- **Policy training** · Learning from imagined trajectories in [DreamerV3](https://www.nature.com/articles/s41586-025-08744-2) and future-video supervision in [Fast-WAM](https://arxiv.org/abs/2603.16666v2). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)
- **Planning and selection** · Latent model predictive control in [TD-MPC2](https://arxiv.org/abs/2310.16828v2), geometry-based candidate scoring in [GeoBoN](https://arxiv.org/abs/2607.17454v1), and visual navigation planning in [Navigation World Models](https://openaccess.thecvf.com/content/CVPR2025/papers/Bar_Navigation_World_Models_CVPR_2025_paper.pdf). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)
- **Action generation** · Actions conditioned on predictor-context features in [V-JEPA Policy](https://arxiv.org/abs/2609.37250v1) and visual–tactile prediction in [OmniVTA](https://arxiv.org/abs/2603.19201v3). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)
- **Policy evaluation** · Evaluating robot policies with [WorldEval](https://arxiv.org/abs/2505.19017v1) and vision–tactile rollouts with [DexTouch-WM](https://arxiv.org/abs/2609.20649v2). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)
- **Runtime intervention** · Anticipating the context for the next action chunk in [FutureRTC](https://arxiv.org/abs/2607.24008v1) and revising unexecuted actions with tactile feedback in [TacPAC](https://arxiv.org/abs/2609.05266v1). [Evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="960" alt="Figure 2. Research landscape of predictive policies, latent world models, model-based reinforcement learning, and evaluation, alongside direct action policies and data resources."></a>

**Figure 2. Research landscape.** The survey maps predictive methods alongside direct action policies, datasets, and benchmarks. [Open PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf)

## Benchmark analyses

Task-level results use the **10 November 2026** leaderboard snapshots.

- **RoboTwin 2.0.** Across **1,650 matched task pairs** from 33 configurations, scene randomization lowers mean success in **32 of 33** configurations.
- **RoboDojo.** Across **3,536 reported model–task cells**, **858 (24.3%)** show positive progress scores with zero task completions.

[Explore both snapshots](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks) · [Download the evidence companion](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip)

## From prediction to decision

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf"><img src="docs/assets/figure-07.webp" width="960" alt="Figure 7. Prediction targets, action interfaces, and uses, with separate comparisons for planning, policy evaluation, and runtime correction."></a>

**Figure 7. What each experiment measures.** The examples distinguish rollout accuracy from planning success, evaluator agreement from policy training gains, and anticipation from feedback correction. [Open PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf) · [Training and deployment paths (Figure 4)](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-04.pdf) · [All seven figures](https://dracoxa.github.io/World-Models-for-Physical-Survey/#fig-switcher)

## Citation

[Line-numbered survey PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf)

<details>
<summary>BibTeX</summary>

```bibtex
@misc{worldmodelsphysical2026,
  title = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year  = {2026},
  url   = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note  = {Survey manuscript}
}
```

</details>
