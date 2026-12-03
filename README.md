<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/hero-light.svg">
  <img src=".github/assets/hero-light.svg" alt="World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility" width="840">
</picture>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper · 34 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project Website" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/en-review.svg" alt="Review · 32 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Companion Data" height="30"></a>
</p>

</div>

**When does predicting the consequences of an action help a robot make a better decision?** Rather than treating higher rollout fidelity as automatic policy progress, this survey traces where predictions enter learning and control across **82 purposively selected Physical AI studies** (**105 source-linked comparisons**, 143 total references), paired with task-level analyses of **RoboTwin 2.0** (33 configurations, 1,650 matched task pairs) and **RoboDojo** (66 configurations, 3,536 observed cells).

[Key findings](#key-findings) · [Research landscape](#research-landscape) · [Methods & evidence](#methods-and-evidence-by-use) · [Benchmark forensics](#benchmark-forensics) · [Open tests](#open-controlled-tests) · [Companion](#reproducible-companion) · [Citation](#citation)

## Key findings

- **Training supervision helps without deployment video generation—yet runtime physics still matters.** In RoboTwin simulation, training [Fast-WAM Base](https://arxiv.org/abs/2603.16666v2) with future-video supervision raises mean success from **83.8% to 91.8%** (+8.0 pp), even though deployment takes only current observations and the task instruction and skips video generation. Separately trained no-future ablations in [DyPES-VLA](https://arxiv.org/abs/2608.06374v1) confirm consistent gains across RoboTwin, RoboCasa, and LIBERO. In moving scenes, however, [FoveaWAM](https://arxiv.org/abs/2611.31705v1) improves by **+4.3 pp** under native real-time physics versus **−0.2 pp** when simulation pauses during inference.
- **Stronger offline fit or evaluator correlation can reverse downstream.** On RoboCasa (*K* = 8 candidates per decision), [GeoBoN](https://arxiv.org/abs/2607.17454v1) finds that consensus scoring recovers more of the offline trajectory-error gap to an oracle, yet geometric verification achieves higher closed-loop completion (**82.5% vs. 77.4%**; *K* = 1 reference: 80.8%). In [DexTouch-WM](https://arxiv.org/abs/2609.20649v2), `WM-Mix` achieves higher evaluator correlation (*r* = **0.844** vs. 0.646) while yielding lower policy-training scores for π₀.₅ and X-VLA.
- **Aggregate leaderboard averages hide broad task-level fragility and partial-credit inflation.** On RoboTwin 2.0, scene randomization drops mean success in **32 of 33** configurations (**12 of 33** decline on all 50 tasks). On RoboDojo, **858 of 3,536** observed cells (**24.3%**) earn positive progress scores despite **0%** task completion, affecting all 66 configurations.
- **Controlled component evidence is concentrated in training and planning.** Of the **82** core studies, **63** report execution outcomes and **36** include qualifying component tests (**33** after excluding 5 bundled records across 4 studies). Component controls cluster in policy training (17) and planning (12), leaving action generation (4 → 2), runtime intervention (4 → 3), and execution-linked policy assessment (0) far more sparsely tested.

## Research landscape

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="960" alt="Research landscape of predictive policies, latent world models, model-based reinforcement learning, evaluation resources, and direct action-policy comparators."></a>

The manuscript is organized into four parts around **three analytical axes**—*prediction target* (`y`: pixels, latents, 3D geometry, contact), *action query interface* (action-conditioned rollout, goal-conditioned, or joint world–action generation), and *downstream consumer* (training, planning, generation, evaluation, runtime)—evaluated along a **six-level verification ladder** (`L1` perceptual fit → `L2` physical state → `L3` action realization → `L4` physical interaction → `L5` policy utility → `L6` runtime reliability):

1. **Part I (§1) — Interfaces, scope, and relation to prior surveys:** defines the prediction-to-action contract, evidence selection protocol, and how this evidence-centered review complements 2026 architectural taxonomies.
2. **Part II (§2) — Information requirements for downstream use:** analyzes command-consequence supervision, task-state readout, recursive rollout drift, observation history, viewpoint shift, and cross-embodiment transfer.
3. **Part III (§3) — How predictions enter learning and action:** synthesizes experimental controls across five distinct downstream interfaces—policy training, candidate selection, action generation, offline evaluation, and deadline-bound runtime intervention.
4. **Part IV (§4) — Evaluating downstream utility and reliability:** audits RoboTwin 2.0 and RoboDojo at task granularity, maps the 82-study attribution funnel (Table 9), and specifies four falsifiable follow-up protocols (Table 10).

## Methods and evidence by use

Counts below reflect **Table 9** (`Core / Execution / Component` distinct papers; strict sensitivity count in brackets). Click any category's **Explorer** link to inspect every extracted comparison, co-varying factor, shared arm, and primary source locator.

- **Predictive representation** (`11 / 0 / 0`) — Dynamics and rollout fidelity across particles, meshes, latents, and action-conditioned video: [GNS](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html), [MeshGraphNets](https://arxiv.org/abs/2010.03409v1), [V-JEPA 2](https://arxiv.org/abs/2506.09985v1), [DreamDojo](https://proceedings.mlr.press/v306/gao26q.html) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)
- **Policy training** (`29 / 27 / 17`) — Imagined-rollout RL and training-only future supervision that shapes representations without test-time rollout: [DreamerV3](https://www.nature.com/articles/s41586-025-08744-2), [DayDreamer](https://proceedings.mlr.press/v205/wu23c.html), [Fast-WAM](https://arxiv.org/abs/2603.16666v2), [DyPES-VLA](https://arxiv.org/abs/2608.06374v1), [PrismWAM](https://arxiv.org/abs/2610.26564v1) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)
- **Planning & candidate selection** (`19 / 16 / 12`) — Model-predictive control, contact-aware planning, and test-time candidate verification: [PETS](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html), [TD-MPC2](https://proceedings.iclr.cc/paper_files/paper/2024/file/cf73d57b6dcda32b293df7c2d5341f49-Paper-Conference.pdf), [NWM](https://openaccess.thecvf.com/content/CVPR2025/html/Bar_Navigation_World_Models_CVPR_2025_paper.html), [GeoBoN](https://arxiv.org/abs/2607.17454v1), [ContactWorld](https://arxiv.org/abs/2606.13877v3) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)
- **Action generation** (`21 / 18 / 4 [2]`) — Video-to-action pipelines, predictor-context readout, and joint world–action models: [UniPi](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html), [RoboDreamer](https://proceedings.mlr.press/v235/zhou24f.html), [VideoVLA](https://papers.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html), [V-JEPA Policy](https://arxiv.org/abs/2609.37250v1), [OmniVTA](https://arxiv.org/abs/2603.19201v3) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)
- **Policy evaluation & assessment** (`8 / 0 / 0`) — Learned simulators as offline policy evaluators, contrasted against downstream training utility: [UniSim](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html), [WorldEval](https://arxiv.org/abs/2505.19017v1), [DexTouch-WM](https://arxiv.org/abs/2609.20649v2) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)
- **Execution & runtime intervention** (`9 / 9 / 4 [3]`) — Anticipating latency-shifted context, revising unexecuted action suffixes, and predictive safety shields: [FutureRTC](https://arxiv.org/abs/2607.24008v1), [TacPAC](https://arxiv.org/abs/2609.05266v1), [DreamAvoid](https://arxiv.org/abs/2605.11750v2), [Aegis-VLA](https://arxiv.org/abs/2611.33993v1) · [Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)

*Contextual comparators & benchmarks covered in the survey:* direct action policies ([RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html), [Octo](https://roboticsproceedings.org/rss20/p090.html), [OpenVLA](https://proceedings.mlr.press/v270/kim25c.html)) and evaluation suites ([LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html), [RoboTwin 2.0](https://proceedings.mlr.press/v306/chen26j.html), [RoboDojo](https://arxiv.org/abs/2607.04434v3)).

## Benchmark forensics

Task-level audits use frozen **10 November 2026** leaderboard snapshots (full per-task profiles available in the [Benchmark Explorer](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)):

- **RoboTwin 2.0 (33 configurations · 1,650 matched task pairs):** Scene randomization lowers mean success in **32 of 33** configurations (**27 of 28** co-trained) and degrades **all 50 tasks** in **12 of 33** configurations (including Fast-WAM at −75.8 pp mean drop). Even the sole positive-mean entry (**GigaBrain-0.7**, +1.12 pp) declines on **18 of 50** tasks.
- **RoboDojo (66 configurations · 3,536 observed cells):** **858 cells (24.3%)** record positive progress scores at **0% completion**, spanning **all 66 configurations** (median 13, range 3–26; e.g., VPP2 scores **63.17** on `organize_table` at **7.33%** SR). Comparing WALL-OSS-1.0-lite and VPP2 (two of the 9 highlighted configurations in Table 8A), both match on Memory (56.00% vs. 55.56%) while diverging on Open (19.58% vs. 4.08%) and Precision (29.08% vs. 35.17%).

## Open controlled tests

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/figure-07.pdf"><img src="docs/assets/figure-07.webp" width="960" alt="From world-model design to claim-matched evidence: separating rollout accuracy from planning utility, evaluator agreement from training utility, and anticipation from runtime correction."></a>

To resolve the remaining attribution splits without conflating compute, architecture, or simulator bias, **Table 10** specifies four falsifiable protocols:

1. **Test 1 — Candidate scoring (`L5`):** At matched physical resets with equal candidate budget *K* (reporting *K* = 1 separately), compare uniform selection, visual consistency, and predicted completion on shared forecasts; log all candidate scores and estimate unselected candidates via separate matched-reset trials or simulator replays.
2. **Test 2 — Predictive inputs & contact cost (`L2, L4, L5`):** Under one frozen visual encoder, goal cost, search budget, and replanning rule, separate vision–tactile dynamics (`B − A`) from adding an explicit predicted-contact cost (`C − B`).
3. **Test 3 — Supervision vs. future-feature readout (`L5`):** Match architecture (including auxiliary heads), data, action loss, updates, and three-mode readout schedule; compare without vs. with future loss (`B − A`), and on `B`'s checkpoint test future-feature readout (`C`) against matched-compute fixed-token substitution (`D`).
4. **Test 4 — Deadline-bound runtime correction (`L5, L6`):** Holding prefix, compute, editable suffix window, and hard real-time deadline fixed in continuous closed loop, compare unassisted execution, reactive no-cache correction, and cached predictive suffix correction over all attempts (including nominal runs and missed deadlines).

## Reproducible companion

- **Manuscript builds:** [Journal-preview PDF (34 pp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf) · [Line-numbered review PDF (32 pp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf) · [All 7 interactive figures](https://dracoxa.github.io/World-Models-for-Physical-Survey/#fig-switcher)
- **Data archive ([Evidence-companion.zip](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip)):** contains the frozen extraction tables (`papers.csv`, `comparisons.csv`, `coding_decisions.csv`, `shared_arms.csv`, `summary.csv`) and `benchmark_tasks.zip` reproducing every Table 7–9 count and benchmark figure.
- **Static companion site (`docs/`):** zero-dependency HTML/JS portal validated with `python3 docs/check_site.py`.

## Citation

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
