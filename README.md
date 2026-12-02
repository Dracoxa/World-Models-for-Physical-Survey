<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>

<h1 align="center"><a name="world-models-for-physical-ai"></a><img src=".github/assets/survey-globe.svg" width="32" height="32" align="absmiddle" alt="">&nbsp; World Models for Physical AI: A Survey</h1>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper PDF" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project website" height="30"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>
</p>

**When does predicting the consequences of an action help a robot make a better decision?** This survey follows where predictions enter learning and control, drawing on **105 source-linked comparisons from 82 studies** and task-level analyses of RoboTwin 2.0 and RoboDojo.

[Research landscape](#research-landscape) · [Representative methods](#representative-methods) · [Benchmark analyses](#benchmark-analyses) · [Evidence framework](#from-prediction-to-decision) · [Citation](#citation)

## Research landscape

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="960" alt="Figure 2. Research landscape of predictive policies, latent world models, model-based reinforcement learning, and evaluation, alongside direct action policies and data resources."></a>

**Figure 2.** [Open PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf)

## Representative methods

- **Predictive Policies** · [UniPi](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) · [RoboDreamer](https://proceedings.mlr.press/v235/zhou24f.html)
- **Joint / Shared Backbone** · [Octo](https://roboticsproceedings.org/rss20/p090.html) · [VideoVLA](https://papers.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html)
- **Action Policies** · [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) · [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html)
- **Latent World Modeling** · [DreamerV3](https://www.nature.com/articles/s41586-025-08744-2) · [V-JEPA 2](https://arxiv.org/abs/2506.09985v1)
- **Model-Based RL: Planning & Learning** · [PETS](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) · [DayDreamer](https://proceedings.mlr.press/v205/wu23c.html)
- **Evaluation Methods & Benchmarks** · [WorldEval](https://arxiv.org/abs/2505.19017v1) · [LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) (benchmark)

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
