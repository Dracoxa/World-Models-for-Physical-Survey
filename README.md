<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>

<h1 align="center"><a name="world-models-for-physical-ai"></a><img src=".github/assets/survey-globe.svg" width="42" height="42" valign="middle" alt="">&nbsp;&nbsp;Awesome World Models for Physical AI</h1>

<p align="center"><em>A Survey from Prediction to Decision Utility</em></p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src="https://img.shields.io/badge/Paper-PDF-b31b1b?style=flat" alt="Paper PDF"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src="https://img.shields.io/badge/Website-Link-1f80c0?style=flat" alt="Project Website"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src="https://img.shields.io/badge/Explorer-105%20Comparisons-0e8a6d?style=flat" alt="Evidence Explorer"></a>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src="https://img.shields.io/badge/Data-Companion-24292f?style=flat&logo=github&logoColor=white" alt="Evidence Data"></a>
</p>

## Contents

- [01. Predictive Representations & Dynamics](#01-predictive-representations--dynamics)
- [02. Policy Training & Imagined Experience](#02-policy-training--imagined-experience)
- [03. Planning & Candidate Selection](#03-planning--candidate-selection)
- [04. Action Generation & World–Action Models](#04-action-generation--worldaction-models)
- [05. Policy Evaluation & Offline Assessment](#05-policy-evaluation--offline-assessment)
- [06. Runtime Intervention & Safety](#06-runtime-intervention--safety)
- [Supporting Literature & Resources (61)](#supporting-literature--resources-61)
- [Contributing](#contributing) · [Citation](#citation)

### 01. Predictive Representations & Dynamics

> *What information must a world model preserve for decision-making?* (§2 · 11 studies)

- **[ICML'26] DreamDojo** — *DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/gao26q.html) [![arXiv](https://img.shields.io/badge/arXiv-2602.06949-b31b1b?style=flat)](https://arxiv.org/abs/2602.06949) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://dreamdojo-world.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R014-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R014#explorer)
- **[ICML'26] VLAW** — *VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/guo26i.html) [![Evidence](https://img.shields.io/badge/Evidence-R017-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R017#explorer)
- **[arXiv'26.10] Video Prediction Policy 2** — *Video Prediction Policy 2: Predict Better, Act Better*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2610.10270-b31b1b?style=flat)](https://arxiv.org/abs/2610.10270v4) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/roboterax/video-prediction-policy-2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://robert-gyj.github.io/video-prediction-policy-2) [![Evidence](https://img.shields.io/badge/Evidence-R064-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R064#explorer)
- **[arXiv'26.11] ActRosetta** — *Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.34739-b31b1b?style=flat)](https://arxiv.org/abs/2611.34739v1) [![Evidence](https://img.shields.io/badge/Evidence-R099-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R099#explorer)
- **[RLJ'25] AVID** — *AVID: Adapting Video Diffusion Models to World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-RLJ-5a626a?style=flat)](https://rlj.org/papers/rigter2025avid) [![arXiv](https://img.shields.io/badge/arXiv-2410.12822-b31b1b?style=flat)](https://arxiv.org/abs/2410.12822v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://sites.google.com/view/avid-world-model-adapters/home) [![Evidence](https://img.shields.io/badge/Evidence-R057-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R057#explorer)
- **[CoRL'25] ParticleFormer** — *ParticleFormer: A 3D Point Cloud World Model for Multi-Object, Multi-Material Robotic Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v305/huang25c.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://suninghuang19.github.io/particleformer_page/) [![Evidence](https://img.shields.io/badge/Evidence-R029-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R029#explorer)
- **[ICLR'24] UniSim** — *Learning Interactive Real-World Simulators*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html) [![arXiv](https://img.shields.io/badge/arXiv-2310.06114-b31b1b?style=flat)](https://arxiv.org/abs/2310.06114) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://universal-simulator.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R072-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R072#explorer)
- **[ICLR'21] MeshGraphNets** — *Learning Mesh-Based Simulation with Graph Networks*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://arxiv.org/abs/2010.03409v1) [![arXiv](https://img.shields.io/badge/arXiv-2010.03409-b31b1b?style=flat)](https://arxiv.org/abs/2010.03409v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://sites.google.com/view/meshgraphnets) [![Evidence](https://img.shields.io/badge/Evidence-R052-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R052#explorer)
- **[arXiv'20.07] NeuralSim** — *Augmenting Differentiable Simulators with Neural Networks to Close the Sim2Real Gap*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2007.06045-b31b1b?style=flat)](https://arxiv.org/abs/2007.06045v1) [![Evidence](https://img.shields.io/badge/Evidence-R024-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R024#explorer)
- **[ICLR'20] C-SWM** — *Contrastive Learning of Structured World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://arxiv.org/abs/1911.12247v2) [![arXiv](https://img.shields.io/badge/arXiv-1911.12247-b31b1b?style=flat)](https://arxiv.org/abs/1911.12247v2) [![Evidence](https://img.shields.io/badge/Evidence-R037-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R037#explorer)
- **[ICML'20] GNS** — *Learning to Simulate Complex Physics with Graph Networks*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) [![arXiv](https://img.shields.io/badge/arXiv-2002.09405-b31b1b?style=flat)](https://arxiv.org/abs/2002.09405) [![Evidence](https://img.shields.io/badge/Evidence-R058-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R058#explorer)

### 02. Policy Training & Imagined Experience

> *Can predicting the future improve a policy that acts without generating it?* (§3.1 · 29 studies · 27 Exec · 17 Comp)

- **[arXiv'26.08] 4D-WAM** — *4D-WAM: Infusing Spatiotemporal Awareness into World Action Models through Trajectory Fields*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.08023-b31b1b?style=flat)](https://arxiv.org/abs/2608.08023v2) [![Evidence](https://img.shields.io/badge/Evidence-R013%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R013#explorer)
- **[arXiv'26.11] Aegis-VLA** — *Aegis-VLA: Reliability-Gated Action Refinement via a Trajectory World Model for Dynamic Object Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.33993-b31b1b?style=flat)](https://arxiv.org/abs/2611.33993v1) [![Evidence](https://img.shields.io/badge/Evidence-R101%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R101#explorer)
- **[ICLR'26] Cosmos Policy** — *Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/748becc400a57c0e31cfe6a2e7951467-Abstract-Conference.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://research.nvidia.com/labs/dir/cosmos-policy/) [![Evidence](https://img.shields.io/badge/Evidence-R035%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R035#explorer)
- **[arXiv'26.09] DexTouch-WM** — *DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.20649-b31b1b?style=flat)](https://arxiv.org/abs/2609.20649v2) [![Evidence](https://img.shields.io/badge/Evidence-R055%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R055#explorer)
- **[arXiv'26.08] DyPES-VLA** — *DyPES-VLA: Learning Shared Dynamics Priors and Embodiment-Specific Control for Cross-Embodiment Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.06374-b31b1b?style=flat)](https://arxiv.org/abs/2608.06374v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://livfour.github.io/DyPES-VLA_RELEASE/) [![Evidence](https://img.shields.io/badge/Evidence-R041%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R041#explorer)
- **[arXiv'26.03] Fast-WAM** — *Fast-WAM: Do World Action Models Need Test-time Future Imagination?*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.16666-b31b1b?style=flat)](https://arxiv.org/abs/2603.16666v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://yuantianyuan01.github.io/FastWAM/) [![Evidence](https://img.shields.io/badge/Evidence-R077%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R077#explorer)
- **[arXiv'26.11] FoveaWAM** — *FoveaWAM: Role-Aware 4D World-Action Modeling for Dynamic Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.31705-b31b1b?style=flat)](https://arxiv.org/abs/2611.31705v1) [![Evidence](https://img.shields.io/badge/Evidence-R094%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R094#explorer)
- **[arXiv'26.03] IWS** — *Interactive World Simulator for Robot Policy Training and Evaluation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.08546-b31b1b?style=flat)](https://arxiv.org/abs/2603.08546v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://www.yixuanwang.me/interactive_world_sim/) [![Evidence](https://img.shields.io/badge/Evidence-R067%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R067#explorer)
- **[arXiv'26.05] JOPAT** — *Point Tracking Improves World Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.23856-b31b1b?style=flat)](https://arxiv.org/abs/2605.23856v1) [![Evidence](https://img.shields.io/badge/Evidence-R098%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R098#explorer)
- **[arXiv'26.10] PrismWAM** — *PrismWAM: Decoupling State Representations in World Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2610.26564-b31b1b?style=flat)](https://arxiv.org/abs/2610.26564v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://prism-wam.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R053%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R053#explorer)
- **[arXiv'26.04] X-WAM** — *Unified 4D World Action Modeling from Video Priors with Asynchronous Denoising*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2604.26694-b31b1b?style=flat)](https://arxiv.org/abs/2604.26694v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://sharinka0715.github.io/X-WAM/) [![Evidence](https://img.shields.io/badge/Evidence-R071%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R071#explorer)
- **[arXiv'26.09] V-JEPA Policy** — *V-JEPA Policy: Building Effective World–Action Models on Predictive Visual Latents*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.37250-b31b1b?style=flat)](https://arxiv.org/abs/2609.37250v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/breez3young/VJEPA-Policy) [![Evidence](https://img.shields.io/badge/Evidence-R083%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R083#explorer)
- **[arXiv'26.02] World-VLA-Loop** — *World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2602.06508-b31b1b?style=flat)](https://arxiv.org/abs/2602.06508v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://showlab.github.io/World-VLA-Loop/) [![Evidence](https://img.shields.io/badge/Evidence-R047%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R047#explorer)
- **[Nature'25] DreamerV3** — *Mastering diverse control tasks through world models*<br>
  [![Paper](https://img.shields.io/badge/Paper-Nature-5a626a?style=flat)](https://www.nature.com/articles/s41586-025-08744-2) [![Evidence](https://img.shields.io/badge/Evidence-R022%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R022#explorer)
- **[ICLR'25] PWM** — *PWM: Policy Learning with Multi-Task World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2025/hash/240ea1741b205ea295721d55184ac43b-Abstract-Conference.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://www.imgeorgiev.com/pwm/) [![Evidence](https://img.shields.io/badge/Evidence-R015%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R015#explorer)
- **[ICLR'20] Dream to Control** — *Dream to Control: Learning Behaviors by Latent Imagination*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://openreview.net/forum?id=S1lOTC4tDS) [![arXiv](https://img.shields.io/badge/arXiv-1912.01603-b31b1b?style=flat)](https://arxiv.org/abs/1912.01603) [![Evidence](https://img.shields.io/badge/Evidence-R020%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R020#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R021%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R021#explorer)
- **[NeurIPS'19] MBPO** — *When to Trust Your Model: Model-Based Policy Optimization*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper/2019/hash/5faf461eff3099671ad63c6f3f094f7f-Abstract.html) [![arXiv](https://img.shields.io/badge/arXiv-1906.08253-b31b1b?style=flat)](https://arxiv.org/abs/1906.08253) [![Evidence](https://img.shields.io/badge/Evidence-R033%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R033#explorer)
- **[arXiv'26.04] DriveDreamer-Policy** — *DriveDreamer-Policy: A Geometry-Grounded World–Action Model for Unified Generation and Planning*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2604.01765-b31b1b?style=flat)](https://arxiv.org/abs/2604.01765v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://drivedreamer-policy.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R092-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R092#explorer)
- **[arXiv'26.05] DriveWAM** — *DriveWAM: Video Generative Priors Enable Scalable World-Action Modeling for Autonomous Driving*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.28544-b31b1b?style=flat)](https://arxiv.org/abs/2605.28544v1) [![Evidence](https://img.shields.io/badge/Evidence-R060-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R060#explorer)
- **[arXiv'26.06] Mem-World** — *Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.18960-b31b1b?style=flat)](https://arxiv.org/abs/2606.18960v1) [![Evidence](https://img.shields.io/badge/Evidence-R089%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R089#explorer)
- **[arXiv'26.08] SCVC** — *Selective Cross-View Consistency for World Action Models: Held-Out Viewpoint Robustness Without Test-Time Camera Information*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.21402-b31b1b?style=flat)](https://arxiv.org/abs/2608.21402v1) [![Evidence](https://img.shields.io/badge/Evidence-R031%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R031#explorer)
- **[ICML'26] VLAW** — *VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/guo26i.html) [![Evidence](https://img.shields.io/badge/Evidence-R018%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R018#explorer)
- **[ICLR'26] WMPO** — *WMPO: World Model-based Policy Optimization for Vision-Language-Action Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://openreview.net/pdf?id=qE2FyvRvuF) [![arXiv](https://img.shields.io/badge/arXiv-2511.09515-b31b1b?style=flat)](https://arxiv.org/abs/2511.09515) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://wm-po.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R093%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R093#explorer)
- **[arXiv'26.02] DreamZero** — *World Action Models are Zero-shot Policies*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2602.15922-b31b1b?style=flat)](https://arxiv.org/abs/2602.15922v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/dreamzero0/dreamzero) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://dreamzero0.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R075%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R075#explorer)
- **[arXiv'26.07] WorldScape Policy 2.0** — *WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.18840-b31b1b?style=flat)](https://arxiv.org/abs/2607.18840v1) [![Evidence](https://img.shields.io/badge/Evidence-R062%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R062#explorer)
- **[CoRL'25] DreamGen** — *DreamGen: Unlocking Generalization in Robot Learning through Video World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v305/jang25a.html) [![arXiv](https://img.shields.io/badge/arXiv-2505.12705-b31b1b?style=flat)](https://arxiv.org/abs/2505.12705) [![Evidence](https://img.shields.io/badge/Evidence-R032%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R032#explorer)
- **[Frontiers'25] DreamerNav** — *DreamerNav: Learning-Based Autonomous Navigation in Dynamic Indoor Environments Using World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-Frontiers-5a626a?style=flat)](https://doi.org/10.3389/frobt.2025.1655171) [![arXiv](https://img.shields.io/badge/arXiv-2025.16551-b31b1b?style=flat)](https://arxiv.org/abs/2025.16551) [![Evidence](https://img.shields.io/badge/Evidence-R059%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R059#explorer)
- **[ICLR'24] UniSim** — *Learning Interactive Real-World Simulators*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html) [![arXiv](https://img.shields.io/badge/arXiv-2310.06114-b31b1b?style=flat)](https://arxiv.org/abs/2310.06114) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://universal-simulator.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R073%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R073#explorer)
- **[NeurIPS'21] SMBPO** — *Safe Reinforcement Learning by Imagining the Near Future*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper/2021/hash/73b277c11266681122132d024f53a75b-Abstract.html) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/gwthomas/Safe-MBPO) [![Evidence](https://img.shields.io/badge/Evidence-R063%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R063#explorer)

### 03. Planning & Candidate Selection

> *How can predicted outcomes help select better actions?* (§3.2 · 19 studies · 16 Exec · 12 Comp)

- **[arXiv'26.09] Beyond Visual Quality** — *Beyond Visual Quality: A Study of Test-Time Planning with World Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.24745-b31b1b?style=flat)](https://arxiv.org/abs/2609.24745v1) [![Evidence](https://img.shields.io/badge/Evidence-R079%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R079#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R080%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R080#explorer)
- **[arXiv'26.06] ContactWorld** — *ContactWorld: What Representations Matter for Vision–Tactile Latent World Models in Contact-Rich Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.13877-b31b1b?style=flat)](https://arxiv.org/abs/2606.13877v3) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://contact-world.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R081%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R081#explorer)
- **[arXiv'26.07] PGRD** — *Learning Physics-Guided Residual Dynamics for Deformable Object Simulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.13451-b31b1b?style=flat)](https://arxiv.org/abs/2607.13451v1) [![Evidence](https://img.shields.io/badge/Evidence-R051%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R051#explorer)
- **[arXiv'26.11] Learning What Actions Change** — *Learning What Actions Change: Action Effect Matching for Dynamics-Faithful World Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.25980-b31b1b?style=flat)](https://arxiv.org/abs/2611.25980v1) [![Evidence](https://img.shields.io/badge/Evidence-R095%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R095#explorer)
- **[arXiv'26.07] GeoBoN** — *Test-Time Scaling for World Action Models via Zero-Shot Geometric Verification*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.17454-b31b1b?style=flat)](https://arxiv.org/abs/2607.17454v1) [![Evidence](https://img.shields.io/badge/Evidence-R085%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R085#explorer)
- **[arXiv'26.09] Physically Grounded JEPA** — *Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.03565-b31b1b?style=flat)](https://arxiv.org/abs/2609.03565v2) [![Evidence](https://img.shields.io/badge/Evidence-R046%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R046#explorer)
- **[arXiv'26.11] ActRosetta** — *Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.34739-b31b1b?style=flat)](https://arxiv.org/abs/2611.34739v1) [![Evidence](https://img.shields.io/badge/Evidence-R100%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R100#explorer)
- **[RSS'25] From Foresight to Forethought** — *From Foresight to Forethought: VLM-In-the-Loop Policy Steering via Latent Alignment*<br>
  [![Paper](https://img.shields.io/badge/Paper-RSS-5a626a?style=flat)](https://www.roboticsproceedings.org/rss21/p076.html) [![Evidence](https://img.shields.io/badge/Evidence-R097%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R097#explorer)
- **[CoRL'25] ParticleFormer** — *ParticleFormer: A 3D Point Cloud World Model for Multi-Object, Multi-Material Robotic Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v305/huang25c.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://suninghuang19.github.io/particleformer_page/) [![Evidence](https://img.shields.io/badge/Evidence-R028%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R028#explorer)
- **[ICLR'23] SlotFormer** — *SlotFormer: Unsupervised Visual Dynamics Simulation with Object-Centric Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://arxiv.org/abs/2210.05861v2) [![arXiv](https://img.shields.io/badge/arXiv-2210.05861-b31b1b?style=flat)](https://arxiv.org/abs/2210.05861v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://slotformer.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R069%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R069#explorer)
- **[ICML'19] PlaNet** — *Learning Latent Dynamics for Planning from Pixels*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v97/hafner19a.html) [![arXiv](https://img.shields.io/badge/arXiv-1811.04551-b31b1b?style=flat)](https://arxiv.org/abs/1811.04551) [![Evidence](https://img.shields.io/badge/Evidence-R019%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R019#explorer)
- **[NeurIPS'18] PETS** — *Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) [![arXiv](https://img.shields.io/badge/arXiv-1805.12114-b31b1b?style=flat)](https://arxiv.org/abs/1805.12114) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/kchua/handful-of-trials) [![Evidence](https://img.shields.io/badge/Evidence-R008%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R008#explorer)
- **[ICLR'26] Cosmos Policy** — *Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/748becc400a57c0e31cfe6a2e7951467-Abstract-Conference.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://research.nvidia.com/labs/dir/cosmos-policy/) [![Evidence](https://img.shields.io/badge/Evidence-R036%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R036#explorer)
- **[AAAI'25] Drive-OccWorld** — *Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving*<br>
  [![Paper](https://img.shields.io/badge/Paper-AAAI-5a626a?style=flat)](https://ojs.aaai.org/index.php/AAAI/article/view/33010) [![Evidence](https://img.shields.io/badge/Evidence-R074-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R074#explorer)
- **[CVPR'25] NWM** — *Navigation World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2025/html/Bar_Navigation_World_Models_CVPR_2025_paper.html) [![Evidence](https://img.shields.io/badge/Evidence-R006-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R006#explorer)
- **[arXiv'25.06] V-JEPA 2** — *V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2506.09985-b31b1b?style=flat)](https://arxiv.org/abs/2506.09985v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/facebookresearch/vjepa2) [![Evidence](https://img.shields.io/badge/Evidence-R002%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R002#explorer)
- **[CVPR'24] Driving into the Future** — *Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) [![arXiv](https://img.shields.io/badge/arXiv-2311.17918-b31b1b?style=flat)](https://arxiv.org/abs/2311.17918) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/BraveGroup/Drive-WM) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://drive-wm.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R066-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R066#explorer)
- **[ICLR'24] TD-MPC2** — *TD-MPC2: Scalable, Robust World Models for Continuous Control*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2024/file/cf73d57b6dcda32b293df7c2d5341f49-Paper-Conference.pdf) [![arXiv](https://img.shields.io/badge/arXiv-2310.16828-b31b1b?style=flat)](https://arxiv.org/abs/2310.16828) [![Evidence](https://img.shields.io/badge/Evidence-R023%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R023#explorer)
- **[arXiv'18.12] Visual Foresight** — *Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-1812.00568-b31b1b?style=flat)](https://arxiv.org/abs/1812.00568v1) [![Evidence](https://img.shields.io/badge/Evidence-R010%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R010#explorer)

### 04. Action Generation & World–Action Models

> *How do world models participate in generating actions?* (§3.3 · 21 studies · 18 Exec · 4 Comp (2 strict))

- **[arXiv'26.03] OmniVTA** — *OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.19201-b31b1b?style=flat)](https://arxiv.org/abs/2603.19201v3) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://mrsecant.github.io/OmniVTA) [![Evidence](https://img.shields.io/badge/Evidence-R090%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R090#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R091%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R091#explorer)
- **[NeurIPS'23] UniPi** — *Learning Universal Policies via Text-Guided Video Generation*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) [![arXiv](https://img.shields.io/badge/arXiv-2302.00111-b31b1b?style=flat)](https://arxiv.org/abs/2302.00111) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://universal-policy.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R009%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R009#explorer)
- **[CVPR'26] NavForesee** — *NavForesee: A Unified Vision-Language World Model for Hierarchical Planning and Dual-Horizon Navigation Prediction*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_NavForesee_A_Unified_Vision-Language_World_Model_for_Hierarchical_Planning_and_CVPR_2026_paper.pdf) [![arXiv](https://img.shields.io/badge/arXiv-2512.01550-b31b1b?style=flat)](https://arxiv.org/abs/2512.01550v2) [![Evidence](https://img.shields.io/badge/Evidence-R044%20%C2%B7%20Bundled-c77d1a?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R044#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R045%20%C2%B7%20Bundled-c77d1a?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R045#explorer)
- **[arXiv'26.03] NavThinker** — *NavThinker: Action-Conditioned World Models for Coupled Prediction and Planning in Social Navigation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.15359-b31b1b?style=flat)](https://arxiv.org/abs/2603.15359v1) [![Evidence](https://img.shields.io/badge/Evidence-R025%20%C2%B7%20Bundled-c77d1a?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R025#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R026%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R026#explorer)
- **[arXiv'26.06] AHA-WAM** — *AHA-WAM: Asynchronous Horizon-Adaptive World-Action Modeling with Observation-Guided Context Routing*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.09811-b31b1b?style=flat)](https://arxiv.org/abs/2606.09811v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://serene-sivy.github.io/aha-wam/) [![Evidence](https://img.shields.io/badge/Evidence-R001%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R001#explorer)
- **[RSS'26] LingBot-VA** — *Causal World Modeling for Robot Control*<br>
  [![Paper](https://img.shields.io/badge/Paper-RSS-5a626a?style=flat)](https://roboticsproceedings.org/rss22/p016.html) [![arXiv](https://img.shields.io/badge/arXiv-2601.21998-b31b1b?style=flat)](https://arxiv.org/abs/2601.21998) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/robbyant/lingbot-va) [![Evidence](https://img.shields.io/badge/Evidence-R043%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R043#explorer)
- **[ICLR'26] DriveVLA-W0** — *DriveVLA-W0: World Models Amplify Data Scaling Law in Autonomous Driving*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html) [![Evidence](https://img.shields.io/badge/Evidence-R040-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R040#explorer)
- **[CVPR'26] Sim-to-Real WAM** — *Efficient Sim-to-Real Transfer of World-Action Models from Synthetic Priors*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://arxiv.org/abs/2606.31101v1) [![arXiv](https://img.shields.io/badge/arXiv-2606.31101-b31b1b?style=flat)](https://arxiv.org/abs/2606.31101v1) [![Evidence](https://img.shields.io/badge/Evidence-R068%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R068#explorer)
- **[arXiv'26.03] Fast-WAM** — *Fast-WAM: Do World Action Models Need Test-time Future Imagination?*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.16666-b31b1b?style=flat)](https://arxiv.org/abs/2603.16666v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://yuantianyuan01.github.io/FastWAM/) [![Evidence](https://img.shields.io/badge/Evidence-R078%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R078#explorer)
- **[ICML'26] Latent Reasoning VLA** — *Latent Reasoning VLA: Latent Thinking and Prediction for Vision-Language-Action Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/bai26h.html) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/LoveJu1y/LaRA-VLA) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://loveju1y.github.io/Latent-Reasoning-VLA) [![Evidence](https://img.shields.io/badge/Evidence-R005%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R005#explorer)
- **[CVPR'26] Motus** — *Motus: A Unified Latent Action World Model*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/html/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.html) [![arXiv](https://img.shields.io/badge/arXiv-2512.13030-b31b1b?style=flat)](https://arxiv.org/abs/2512.13030) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://motus-robotics.github.io/motus) [![Evidence](https://img.shields.io/badge/Evidence-R007%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R007#explorer)
- **[arXiv'26.06] NavWAM** — *NavWAM: A Navigation World Action Model for Goal-Conditioned Visual Navigation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.13494-b31b1b?style=flat)](https://arxiv.org/abs/2606.13494v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://dachii-azm.github.io/navwam/) [![Evidence](https://img.shields.io/badge/Evidence-R003%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R003#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R004-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R004#explorer)
- **[arXiv'26.09] OpenWAM** — *OpenWAM: An Open, Modular Exploration Towards Systematic World-Action Model Pretraining*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.07398-b31b1b?style=flat)](https://arxiv.org/abs/2609.07398v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/OpenWAM-Official/OpenWAM) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://openwam-official.github.io/) [![Evidence](https://img.shields.io/badge/Evidence-R050%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R050#explorer)
- **[arXiv'26.05] JOPAT** — *Point Tracking Improves World Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.23856-b31b1b?style=flat)](https://arxiv.org/abs/2605.23856v1) [![Evidence](https://img.shields.io/badge/Evidence-R016%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R016#explorer)
- **[arXiv'26.05] DAWN** — *The DAWN of World-Action Interactive Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.11550-b31b1b?style=flat)](https://arxiv.org/abs/2605.11550v1) [![Evidence](https://img.shields.io/badge/Evidence-R048-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R048#explorer)
- **[arXiv'26.09] V-JEPA Policy** — *V-JEPA Policy: Building Effective World–Action Models on Predictive Visual Latents*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.37250-b31b1b?style=flat)](https://arxiv.org/abs/2609.37250v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/breez3young/VJEPA-Policy) [![Evidence](https://img.shields.io/badge/Evidence-R084%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R084#explorer)
- **[arXiv'26.10] Video Prediction Policy 2** — *Video Prediction Policy 2: Predict Better, Act Better*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2610.10270-b31b1b?style=flat)](https://arxiv.org/abs/2610.10270v4) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/roboterax/video-prediction-policy-2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://robert-gyj.github.io/video-prediction-policy-2) [![Evidence](https://img.shields.io/badge/Evidence-R065%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R065#explorer)
- **[arXiv'26.02] DreamZero** — *World Action Models are Zero-shot Policies*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2602.15922-b31b1b?style=flat)](https://arxiv.org/abs/2602.15922v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/dreamzero0/dreamzero) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://dreamzero0.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R076%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R076#explorer)
- **[arXiv'26.07] WorldScape Policy 2.0** — *WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.18840-b31b1b?style=flat)](https://arxiv.org/abs/2607.18840v1) [![Evidence](https://img.shields.io/badge/Evidence-R061%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R061#explorer)
- **[Proceedings of the I'25] TesserAct** — *Learning 4D Embodied World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-Proceedings%20of%20the%20I-5a626a?style=flat)](https://openaccess.thecvf.com/content/ICCV2025/html/Zhen_Learning_4D_Embodied_World_Models_ICCV_2025_paper.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://TesserActWorld.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R086%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R086#explorer)
- **[ECCV'24] OccWorld** — *OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving*<br>
  [![Paper](https://img.shields.io/badge/Paper-ECCV-5a626a?style=flat)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) [![arXiv](https://img.shields.io/badge/arXiv-2311.16038-b31b1b?style=flat)](https://arxiv.org/abs/2311.16038) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/wzzheng/OccWorld) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://wzzheng.net/OccWorld) [![Evidence](https://img.shields.io/badge/Evidence-R087-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R087#explorer)

### 05. Policy Evaluation & Offline Assessment

> *Can simulated outcomes predict real policy performance?* (§3.4 · 8 studies)

- **[CoRL-W'26] Detecting Is Not Choosing** — *Detecting Is Not Choosing: What a World Model Needs to Keep a VLA Policy Safe*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL--W-5a626a?style=flat)](https://arxiv.org/abs/2611.29553v1) [![arXiv](https://img.shields.io/badge/arXiv-2611.29553-b31b1b?style=flat)](https://arxiv.org/abs/2611.29553v1) [![Evidence](https://img.shields.io/badge/Evidence-R104-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R104#explorer)
- **[arXiv'26.09] DexTouch-WM** — *DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.20649-b31b1b?style=flat)](https://arxiv.org/abs/2609.20649v2) [![Evidence](https://img.shields.io/badge/Evidence-R054-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R054#explorer)
- **[arXiv'26.07] FoMo-FD** — *Failure Detection for Surgical Robot Imitation Policies via Flow-Matching World Modeling*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.27511-b31b1b?style=flat)](https://arxiv.org/abs/2607.27511v1) [![Evidence](https://img.shields.io/badge/Evidence-R030-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R030#explorer)
- **[arXiv'26.06] Foresight** — *Foresight: Failure Detection for Long-Horizon Robotic Manipulation with Action-Conditioned World Model Latents*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.23085-b31b1b?style=flat)](https://arxiv.org/abs/2606.23085v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://haoranzhangumich.github.io/Forsight_web) [![Evidence](https://img.shields.io/badge/Evidence-R082-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R082#explorer)
- **[arXiv'26.06] Mem-World** — *Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.18960-b31b1b?style=flat)](https://arxiv.org/abs/2606.18960v1) [![Evidence](https://img.shields.io/badge/Evidence-R088-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R088#explorer)
- **[arXiv'26.06] OSCAR** — *OSCAR: Omni-Embodiment Action-Conditioned World Model for Robotics*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.04463-b31b1b?style=flat)](https://arxiv.org/abs/2606.04463v2) [![Evidence](https://img.shields.io/badge/Evidence-R070-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R070#explorer)
- **[ICLR'26] WorldGym** — *WorldGym: World Model as An Environment for Policy Evaluation*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) [![Evidence](https://img.shields.io/badge/Evidence-R056-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R056#explorer)
- **[arXiv'25.05] WorldEval** — *WorldEval: World Model as Real-World Robot Policies Evaluator*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2505.19017-b31b1b?style=flat)](https://arxiv.org/abs/2505.19017v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://worldeval.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R038-6c757d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R038#explorer)

### 06. Runtime Intervention & Safety

> *Can predictions arrive in time to correct an action?* (§3.5 · 9 studies · 9 Exec · 4 Comp (3 strict))

- **[arXiv'26.11] Aegis-VLA** — *Aegis-VLA: Reliability-Gated Action Refinement via a Trajectory World Model for Dynamic Object Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.33993-b31b1b?style=flat)](https://arxiv.org/abs/2611.33993v1) [![Evidence](https://img.shields.io/badge/Evidence-R102%20%C2%B7%20Bundled-c77d1a?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R102#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R103%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R103#explorer)
- **[arXiv'26.09] TacPAC** — *TacPAC: Tactile Prediction and Real-Time Action Correction in World-Action Models for Contact-Rich Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.05266-b31b1b?style=flat)](https://arxiv.org/abs/2609.05266v1) [![Evidence](https://img.shields.io/badge/Evidence-R049%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R049#explorer)
- **[arXiv'26.11] WAtcher** — *WAtcher: Watching Ahead for Safe Robotic Manipulation with Efficient World-Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2611.34124-b31b1b?style=flat)](https://arxiv.org/abs/2611.34124v1) [![Evidence](https://img.shields.io/badge/Evidence-R096%20%C2%B7%20Comp-0e8a6d?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R096#explorer)
- **[arXiv'26.05] DreamAvoid** — *DreamAvoid: Critical-Phase Test-Time Dreaming to Avoid Failures in VLA Policies*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.11750-b31b1b?style=flat)](https://arxiv.org/abs/2605.11750v2) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/XianzheFan/DreamAvoid) [![Evidence](https://img.shields.io/badge/Evidence-R011%20%C2%B7%20Bundled-c77d1a?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R011#explorer) [![Evidence](https://img.shields.io/badge/Evidence-R012%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R012#explorer)
- **[CoRL-W'26] Detecting Is Not Choosing** — *Detecting Is Not Choosing: What a World Model Needs to Keep a VLA Policy Safe*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL--W-5a626a?style=flat)](https://arxiv.org/abs/2611.29553v1) [![arXiv](https://img.shields.io/badge/arXiv-2611.29553-b31b1b?style=flat)](https://arxiv.org/abs/2611.29553v1) [![Evidence](https://img.shields.io/badge/Evidence-R105%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R105#explorer)
- **[arXiv'26.01] Failure-Aware RL** — *Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2601.07821-b31b1b?style=flat)](https://arxiv.org/abs/2601.07821v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://failure-aware-rl.github.io) [![Evidence](https://img.shields.io/badge/Evidence-R042%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R042#explorer)
- **[arXiv'26.07] FutureRTC** — *FutureRTC: Real-Time Robot Execution with Anticipatory-Conditioned Action Chunking*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.24008-b31b1b?style=flat)](https://arxiv.org/abs/2607.24008v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://jianghaiscu.github.io/FutureRTC_proj/) [![Evidence](https://img.shields.io/badge/Evidence-R034%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R034#explorer)
- **[arXiv'26.03] Dream2Fix** — *Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.13528-b31b1b?style=flat)](https://arxiv.org/abs/2603.13528v1) [![Evidence](https://img.shields.io/badge/Evidence-R039%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R039#explorer)
- **[ICLR'24] SafeDreamer** — *SafeDreamer: Safe Reinforcement Learning with World Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2024/file/ece182f93af26c64187ba3f7dfd4309a-Paper-Conference.pdf) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/PKU-Alignment/SafeDreamer) [![Evidence](https://img.shields.io/badge/Evidence-R027%20%C2%B7%20Exec-1f80c0?style=flat)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R027#explorer)

---

## Supporting Literature & Resources (61)

### Surveys & Taxonomies (9)

- **[Discover AI'26] A Survey of World Models for Physical AI with Uncertainty Representation and Control**<br>
  [![Paper](https://img.shields.io/badge/Paper-Discover%20AI-5a626a?style=flat)](https://doi.org/10.1007/s44163-026-02122-1)
- **[arXiv'26.09] Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.29669-b31b1b?style=flat)](https://arxiv.org/abs/2609.29669v1)
- **[arXiv'26.06] World Action Models** — *World Action Models: A Survey*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2606.20781-b31b1b?style=flat)](https://arxiv.org/abs/2606.20781v1)
- **[IJRR'26] World Model for Robot Learning: A Comprehensive Survey**<br>
  [![Paper](https://img.shields.io/badge/Paper-IJRR-5a626a?style=flat)](https://doi.org/10.1177/02783649261488980) [![arXiv](https://img.shields.io/badge/arXiv-2605.00080-b31b1b?style=flat)](https://arxiv.org/abs/2605.00080)
- **[arXiv'26.09] World Models for Embodied Intelligence: From Plausible to Controllable to Actionable**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.16697-b31b1b?style=flat)](https://arxiv.org/abs/2609.16697v1)
- **[SmartBot'26] World Models for Robotic Manipulation: A Survey**<br>
  [![Paper](https://img.shields.io/badge/Paper-SmartBot-5a626a?style=flat)](https://doi.org/10.1002/smb2.70053)
- **[arXiv'26.09] World-Action Models for Robot Learning and Control: A Survey**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.16074-b31b1b?style=flat)](https://arxiv.org/abs/2609.16074v1)
- **[FnT ML'23] Model-based Reinforcement Learning: A Survey**<br>
  [![Paper](https://img.shields.io/badge/Paper-FnT%20ML-5a626a?style=flat)](https://doi.org/10.1561/2200000086) [![arXiv](https://img.shields.io/badge/arXiv-1903.00374-b31b1b?style=flat)](https://arxiv.org/abs/1903.00374)
- **[JMLR'15] A Comprehensive Survey on Safe Reinforcement Learning**<br>
  [![Paper](https://img.shields.io/badge/Paper-JMLR-5a626a?style=flat)](https://www.jmlr.org/papers/v16/garcia15a.html)

### Benchmarks, Datasets & Diagnostics (21)

- **[arXiv'26.09] Beyond Task Success** — *Beyond Task Success: Stage-Wise Reliability of World Model Planning under Sensing Degradation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.07126-b31b1b?style=flat)](https://arxiv.org/abs/2609.07126v1)
- **[ICML'26] VLAFixBench** — *Can VLMs Diagnose and Recover from VLA Manipulation Faults?*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/yan26r.html)
- **[arXiv'26.03] Do World Action Models Generalize Better than VLAs? A Robustness Study**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.22078-b31b1b?style=flat)](https://arxiv.org/abs/2603.22078v5)
- **[arXiv'26.09] LIBERO-RECOVER** — *LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.05178-b31b1b?style=flat)](https://arxiv.org/abs/2609.05178v1)
- **[CVPR'26] PhysInOne** — *PhysInOne: Visual Physics Learning and Reasoning in One Suite*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_PhysInOne_Visual_Physics_Learning_and_Reasoning_in_One_Suite_CVPR_2026_paper.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://vlar-group.github.io/PhysInOne.html)
- **[arXiv'26.09] REBOOT** — *REBOOT: From Failure to Recovery—A Dataset and Benchmark for Precision Assembly*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2609.22591-b31b1b?style=flat)](https://arxiv.org/abs/2609.22591v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://nanayawoa.github.io/REBOOT)
- **[Leaderboard'26] RoboDojo Leaderboard**<br>
  [![Website](https://img.shields.io/badge/Website-Leaderboard-1f80c0?style=flat)](https://robodojo-benchmark.com/leaderboard)
- **[arXiv'26.07] RoboDojo** — *RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.04434-b31b1b?style=flat)](https://arxiv.org/abs/2607.04434v3) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/RoboDojo-Benchmark/RoboDojo) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](http://robodojo-benchmark.com/)
- **[Leaderboard'26] RoboTwin 2.0 Leaderboard**<br>
  [![Website](https://img.shields.io/badge/Website-Leaderboard-1f80c0?style=flat)](https://robotwin-platform.github.io/leaderboard)
- **[ICML'26] RoboTwin 2.0** — *RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/chen26j.html) [![arXiv](https://img.shields.io/badge/arXiv-2506.18088-b31b1b?style=flat)](https://arxiv.org/abs/2506.18088) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/robotwin-Platform/robotwin) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://robotwin-platform.github.io/)
- **[arXiv'26.05] WorldArena 2.0** — *WorldArena 2.0: Extending Embodied World Model Benchmarking on Modality, Functionality and Platform*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2605.17912-b31b1b?style=flat)](https://arxiv.org/abs/2605.17912v1)
- **[arXiv'26.02] WorldArena** — *WorldArena: A Unified Benchmark for Evaluating Perception and Functional Utility of Embodied World Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2602.08971-b31b1b?style=flat)](https://arxiv.org/abs/2602.08971v1)
- **[CVPR'26] WorldLens** — *WorldLens: Full-Spectrum Evaluations of Driving World Models in Real World*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/papers/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.pdf) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/worldbench/WorldLens) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://worldbench.github.io/worldlens)
- **[arXiv'26.01] Wow, wo, val! A Comprehensive Embodied World Model Evaluation Turing Test**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2601.04137-b31b1b?style=flat)](https://arxiv.org/abs/2601.04137v1)
- **[arXiv'25.06] IntPhys 2** — *IntPhys 2: Benchmarking Intuitive Physics Understanding In Complex Synthetic Environments*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2506.09849-b31b1b?style=flat)](https://arxiv.org/abs/2506.09849v1) [![GitHub](https://img.shields.io/badge/GitHub-code-181717?style=flat&logo=github&logoColor=white)](https://github.com/facebookresearch/IntPhys2)
- **[RSS'24] DROID** — *DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset*<br>
  [![Paper](https://img.shields.io/badge/Paper-RSS-5a626a?style=flat)](https://www.roboticsproceedings.org/rss20/p120.html) [![arXiv](https://img.shields.io/badge/arXiv-2403.12945-b31b1b?style=flat)](https://arxiv.org/abs/2403.12945)
- **[arXiv'24.07] GRUtopia** — *GRUtopia: Dream General Robots in a City at Scale*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2407.10943-b31b1b?style=flat)](https://arxiv.org/abs/2407.10943v1)
- **[ICRA'24] Open X-Embodiment** — *Open X-Embodiment: Robotic Learning Datasets and RT-X Models*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICRA-5a626a?style=flat)](https://doi.org/10.1109/ICRA57147.2024.10611477) [![arXiv](https://img.shields.io/badge/arXiv-7147.2024-b31b1b?style=flat)](https://arxiv.org/abs/7147.2024)
- **[NeurIPS'23] LIBERO** — *LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) [![arXiv](https://img.shields.io/badge/arXiv-2306.03310-b31b1b?style=flat)](https://arxiv.org/abs/2306.03310)
- **[RA-L'22] CALVIN** — *CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks*<br>
  [![Paper](https://img.shields.io/badge/Paper-RA--L-5a626a?style=flat)](https://doi.org/10.1109/LRA.2022.3180108) [![arXiv](https://img.shields.io/badge/arXiv-2022.31801-b31b1b?style=flat)](https://arxiv.org/abs/2022.31801)
- **[NeurIPS'21] Physion** — *Physion: Evaluating Physical Prediction from Vision in Humans and Machines*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/file/d09bf41544a3365a46c9077ebb5e35c3-Paper-round1.pdf) [![arXiv](https://img.shields.io/badge/arXiv-2106.08261-b31b1b?style=flat)](https://arxiv.org/abs/2106.08261)

### Foundational & Adjacent World Models / WAMs (21)

- **[ICLR'26] Ctrl-World** — *Ctrl-World: A Controllable Generative World Model for Robot Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICLR-5a626a?style=flat)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0ae94013da7cd459402fd77874e09ee3-Abstract-Conference.html) [![arXiv](https://img.shields.io/badge/arXiv-2510.10125-b31b1b?style=flat)](https://arxiv.org/abs/2510.10125v3)
- **[arXiv'26.08] WorldSync** — *Do Robotic World Models Really Follow Actions? Diagnosing and Aligning Action-Conditioned Generation for Policy Learning*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.24885-b31b1b?style=flat)](https://arxiv.org/abs/2608.24885v1)
- **[CVPR'26] DynBridge** — *DynBridge: Bridging Imagination and Control through Interaction Dynamics for Robot Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_DynBridge_Bridging_Imagination_and_Control_through_Interaction_Dynamics_for_Robot_CVPR_2026_paper.html)
- **[arXiv'26.04] Hi-WM** — *Hi-WM: Human-in-the-World-Model for Scalable Robot Post-Training*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2604.21741-b31b1b?style=flat)](https://arxiv.org/abs/2604.21741v2)
- **[arXiv'26.02] JEPA-VLA** — *JEPA-VLA: Video Predictive Embedding is Needed for VLA Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2602.11832-b31b1b?style=flat)](https://arxiv.org/abs/2602.11832v1)
- **[arXiv'26.08] JEPA-WAM** — *JEPA-WAM: Learning Vision–Language–Action Policies with Joint-Embedding World Modeling*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.09381-b31b1b?style=flat)](https://arxiv.org/abs/2608.09381v1)
- **[ICML'26] Task-Sufficient WM** — *Learning Task-Sufficient World Models by Synergizing Agentic Exploration and Structured Modeling*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/feng26aa.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://sites.google.com/view/mist-wm/home)
- **[CVPR'26] MM-ACT** — *MM-ACT: Learn from Multimodal Parallel Generation to Act*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_MM-ACT_Learn_from_Multimodal_Parallel_Generation_to_Act_CVPR_2026_paper.html)
- **[ICML'26] MVISTA-4D** — *MVISTA-4D: View-Consistent 4D World Model with Test-Time Action Inference for Robotic Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v306/wang26jw.html)
- **[arXiv'26.07] RoboWorld** — *RoboWorld: Fast and Reliable Neural Simulators for Generalist Robot Policy Evaluation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.01060-b31b1b?style=flat)](https://arxiv.org/abs/2607.01060v4)
- **[arXiv'26.07] TouchWorld** — *TouchWorld: A Predictive and Reactive Tactile Foundation Model for Dexterous Manipulation*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.07287-b31b1b?style=flat)](https://arxiv.org/abs/2607.07287v2)
- **[arXiv'26.03] VAMPO** — *VAMPO: Policy Optimization for Improving Visual Dynamics in Video Action Models*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.19370-b31b1b?style=flat)](https://arxiv.org/abs/2603.19370v1)
- **[ECCV'26] VLA-JEPA** — *VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model*<br>
  [![Paper](https://img.shields.io/badge/Paper-ECCV-5a626a?style=flat)](https://doi.org/10.1007/978-3-032-37196-6_26) [![arXiv](https://img.shields.io/badge/arXiv-2602.10098-b31b1b?style=flat)](https://arxiv.org/abs/2602.10098v2)
- **[arXiv'26.03] VTAM** — *VTAM: Video-Tactile-Action Models for Complex Physical Interaction Beyond VLAs*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2603.23481-b31b1b?style=flat)](https://arxiv.org/abs/2603.23481v1)
- **[ECCV'26] DexWM** — *World Models for Learning Dexterous Hand-Object Interactions from Human Videos*<br>
  [![Paper](https://img.shields.io/badge/Paper-ECCV-5a626a?style=flat)](https://doi.org/10.1007/978-3-032-37138-6_33) [![arXiv](https://img.shields.io/badge/arXiv-2512.13644-b31b1b?style=flat)](https://arxiv.org/abs/2512.13644v2)
- **[arXiv'26.07] WorldSample** — *WorldSample: Closed-loop Real-robot RL with World Modelling*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2607.02431-b31b1b?style=flat)](https://arxiv.org/abs/2607.02431v1)
- **[arXiv'26.08] Zero-WAM** — *Zero-WAM: In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization*<br>
  [![arXiv](https://img.shields.io/badge/arXiv-2608.26103-b31b1b?style=flat)](https://arxiv.org/abs/2608.26103v2) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://robbyant-research.github.io/Zero-WAM/)
- **[ICML'25] DINO-WM** — *DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning*<br>
  [![Paper](https://img.shields.io/badge/Paper-ICML-5a626a?style=flat)](https://proceedings.mlr.press/v267/zhou25t.html) [![arXiv](https://img.shields.io/badge/arXiv-2411.04983-b31b1b?style=flat)](https://arxiv.org/abs/2411.04983)
- **[CoRL'23] DayDreamer** — *DayDreamer: World Models for Physical Robot Learning*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v205/wu23c.html) [![arXiv](https://img.shields.io/badge/arXiv-2206.14176-b31b1b?style=flat)](https://arxiv.org/abs/2206.14176)
- **[arXiv'18.03] World Models**<br>
  [![arXiv](https://img.shields.io/badge/arXiv-1803.10122-b31b1b?style=flat)](https://arxiv.org/abs/1803.10122v4)
- **[SIGART'91] Dyna** — *Dyna, an integrated architecture for learning, planning, and reacting*<br>
  [![Paper](https://img.shields.io/badge/Paper-SIGART-5a626a?style=flat)](https://doi.org/10.1145/122344.122377) [![arXiv](https://img.shields.io/badge/arXiv-2344.12237-b31b1b?style=flat)](https://arxiv.org/abs/2344.12237)

### Safety, Failure Recovery & Direct-Policy Controls (10)

- **[CVPR'26] ViFailback** — *Diagnose, Correct, and Learn from Manipulation Failures via Visual Symbols*<br>
  [![Paper](https://img.shields.io/badge/Paper-CVPR-5a626a?style=flat)](https://openaccess.thecvf.com/content/CVPR2026/html/Zeng_Diagnose_Correct_and_Learn_from_Manipulation_Failures_via_Visual_Symbols_CVPR_2026_paper.html) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://x1nyuzhou.github.io/vifailback.github.io/)
- **[RSS'26] From Reaction to Anticipation** — *From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-RSS-5a626a?style=flat)](https://roboticsproceedings.org/rss22/p180.html) [![arXiv](https://img.shields.io/badge/arXiv-2605.11951-b31b1b?style=flat)](https://arxiv.org/abs/2605.11951v1) [![Website](https://img.shields.io/badge/Website-page-1f80c0?style=flat)](https://shengxu.net/AgentChord/)
- **[CoRL'26] WHIRL** — *How to Learn from What a Human Would Avoid? Intervention-Aware World Models with Real-World RL for Dexterous Manipulation*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://arxiv.org/abs/2609.06009v1) [![arXiv](https://img.shields.io/badge/arXiv-2609.06009-b31b1b?style=flat)](https://arxiv.org/abs/2609.06009v1)
- **[CoRL'25] OpenVLA** — *OpenVLA: An Open-Source Vision-Language-Action Model*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v270/kim25c.html) [![arXiv](https://img.shields.io/badge/arXiv-2406.09246-b31b1b?style=flat)](https://arxiv.org/abs/2406.09246)
- **[CoRL'23] KnowNo** — *Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v229/ren23a.html)
- **[CoRL'22] ThriftyDAgger** — *ThriftyDAgger: Budget-Aware Novelty and Risk Gating for Interactive Imitation Learning*<br>
  [![Paper](https://img.shields.io/badge/Paper-CoRL-5a626a?style=flat)](https://proceedings.mlr.press/v164/hoque22a.html)
- **[Automatica'21] PSF** — *A predictive safety filter for learning-based control of constrained nonlinear dynamical systems*<br>
  [![Paper](https://img.shields.io/badge/Paper-Automatica-5a626a?style=flat)](https://doi.org/10.1016/j.automatica.2021.109597) [![arXiv](https://img.shields.io/badge/arXiv-2021.10959-b31b1b?style=flat)](https://arxiv.org/abs/2021.10959)
- **[RA-L'21] Recovery RL** — *Recovery RL: Safe Reinforcement Learning with Learned Recovery Zones*<br>
  [![Paper](https://img.shields.io/badge/Paper-RA--L-5a626a?style=flat)](https://doi.org/10.1109/LRA.2021.3070252) [![arXiv](https://img.shields.io/badge/arXiv-2021.30702-b31b1b?style=flat)](https://arxiv.org/abs/2021.30702)
- **[ECC'19] Control Barrier Functions** — *Control Barrier Functions: Theory and Applications*<br>
  [![Paper](https://img.shields.io/badge/Paper-ECC-5a626a?style=flat)](https://doi.org/10.23919/ECC.2019.8796030) [![arXiv](https://img.shields.io/badge/arXiv-2019.87960-b31b1b?style=flat)](https://arxiv.org/abs/2019.87960)
- **[NeurIPS'17] Safe MBRL** — *Safe Model-based Reinforcement Learning with Stability Guarantees*<br>
  [![Paper](https://img.shields.io/badge/Paper-NeurIPS-5a626a?style=flat)](https://proceedings.neurips.cc/paper/2017/hash/766ebcd59621e305170616ba3d3dac32-Abstract.html)

---

## Contributing

Contributions are warmly welcome! If you notice a missing Physical AI world-model paper, an updated formal proceedings version, or an official code repository or project website, please feel free to open an [Issue](https://github.com/Dracoxa/World-Models-for-Physical-Survey/issues/new) or submit a Pull Request.

## Citation

```bibtex
@article{wmphysicalai2026survey,
  title  = {World Models for Physical AI: A Survey from Prediction to Decision Utility},
  author = {Author details pending},
  year   = {2026},
  url    = {https://github.com/Dracoxa/World-Models-for-Physical-Survey}
}
```

## Star History

<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
 </picture>
</a>
