# Awesome World Models for Physical AI

[Paper PDF](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf) · [Project Website](https://dracoxa.github.io/World-Models-for-Physical-Survey/) · [Evidence Explorer](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) · [Evidence Data](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip) · [Survey README](README.md)

**Last Updated:** 2026-12-14 · **Survey Collection (Frozen):** 143 references (141 scholarly papers + 2 frozen benchmark leaderboards; 82 core studies across 105 within-study comparisons) · **Recent Papers:** 0 post-survey entries

> Source-verified reading list accompanying *World Models for Physical AI: Interfaces, Downstream Uses, and Experimental Evidence*. Every core entry links directly to its exact experimental comparison record (`?record=Rxxx`) in the interactive Evidence Explorer.

**Per-record tags:** `Exec` = simulated/physical task execution outcome · `Comp` = qualifying within-study component test (Table 9) · `Bundled` = specific record excluded in the strict sensitivity check (multi-component change; other records from the same paper may remain retained). Studies spanning multiple uses appear under each assigned section.

## Contents

- [Recent Papers (Post-Survey Updates)](#recent-papers-post-survey-updates)
- [Survey Collection · Core Evidence Sample (82 Distinct Studies · Table 9)](#survey-collection--core-evidence-sample-82-distinct-studies--table-9)
  - [01. Predictive Representations & Dynamics](#01-predictive-representations--dynamics)
  - [02. Policy Training & Imagined Experience](#02-policy-training--imagined-experience)
  - [03. Planning & Candidate Selection](#03-planning--candidate-selection)
  - [04. Action Generation & World–Action Models](#04-action-generation--worldaction-models)
  - [05. Policy Evaluation & Offline Assessment](#05-policy-evaluation--offline-assessment)
  - [06. Runtime Intervention & Safety](#06-runtime-intervention--safety)
- [Supporting Literature & Resources (61 References)](#supporting-literature--resources-61-references)
  - [Surveys & Taxonomies (9)](#surveys--taxonomies-9)
  - [Benchmarks, Datasets & Diagnostics (21)](#benchmarks-datasets--diagnostics-21)
  - [Foundational & Adjacent World Models / WAMs (21)](#foundational--adjacent-world-models--wams-21)
  - [Safety, Failure Recovery & Direct-Policy Controls (10)](#safety-failure-recovery--direct-policy-controls-10)
- [Contributing](#contributing)
- [Citation](#citation)

---

## Recent Papers (Post-Survey Updates)

*Maintained separately from the frozen Survey Collection below so new Physical AI world-model studies can be added continuously without altering the manuscript's quantitative counts.*

- *No post-survey additions yet (manuscript frozen December 2026). Submit new papers via [Pull Request or Issue](https://github.com/dracoxa/World-Models-for-Physical-Survey/issues) by appending to `scripts/recent_papers.json`.*

---

## Survey Collection · Core Evidence Sample (82 Distinct Studies · Table 9)

### 01. Predictive Representations & Dynamics

> *What information must a world model preserve for decision-making?*

*§2 · 11 core studies* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=representation#explorer)

- **DreamDojo** — [A Generalist Robot World Model from Large-Scale Human Videos](https://proceedings.mlr.press/v306/gao26q.html) · *Gao et al.* · ICML 2026 · [Evidence R014](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R014#explorer)
- **VLAW** — [Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://proceedings.mlr.press/v306/guo26i.html) · *Guo et al.* · ICML 2026 · [Evidence R017](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R017#explorer)
- **Video Prediction Policy 2** — [Predict Better, Act Better](https://arxiv.org/abs/2610.10270v4) · *Guo et al.* · arXiv 2026 · [Evidence R064](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R064#explorer)
- **ActRosetta** — [Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models](https://arxiv.org/abs/2611.34739v1) · *Apon et al.* · arXiv 2026 · [Evidence R099](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R099#explorer)
- **AVID** — [Adapting Video Diffusion Models to World Models](https://rlj.org/papers/rigter2025avid) · *Rigter et al.* · RLJ 2025 · [Evidence R057](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R057#explorer)
- **ParticleFormer** — [A 3D Point Cloud World Model for Multi-Object, Multi-Material Robotic Manipulation](https://proceedings.mlr.press/v305/huang25c.html) · *Huang et al.* · CoRL 2025 · [Evidence R029](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R029#explorer)
- **UniSim** — [Learning Interactive Real-World Simulators](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html) · *Yang et al.* · ICLR 2024 · [Evidence R072](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R072#explorer)
- **MeshGraphNets** — [Learning Mesh-Based Simulation with Graph Networks](https://arxiv.org/abs/2010.03409v1) · *Pfaff et al.* · ICLR 2021 · [Evidence R052](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R052#explorer)
- **NeuralSim** — [Augmenting Differentiable Simulators with Neural Networks to Close the Sim2Real Gap](https://arxiv.org/abs/2007.06045v1) · *Heiden et al.* · arXiv 2020 · [Evidence R024](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R024#explorer)
- **C-SWM** — [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247v2) · *Kipf et al.* · ICLR 2020 · [Evidence R037](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R037#explorer)
- **GNS** — [Learning to Simulate Complex Physics with Graph Networks](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) · *Sanchez-Gonzalez et al.* · ICML 2020 · [Evidence R058](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R058#explorer)

### 02. Policy Training & Imagined Experience

> *Can predicting the future improve a policy that acts without generating it?*

*§3.1 · 29 core studies (27 Exec · 17 Comp)* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=train#explorer)

- **4D-WAM** — [Infusing Spatiotemporal Awareness into World Action Models through Trajectory Fields](https://arxiv.org/abs/2608.08023v2) · *Yang et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R013 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R013#explorer)
- **Aegis-VLA** — [Reliability-Gated Action Refinement via a Trajectory World Model for Dynamic Object Manipulation](https://arxiv.org/abs/2611.33993v1) · *Wei et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R101 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R101#explorer)
- **Cosmos Policy** — [Fine-Tuning Video Models for Visuomotor Control and Planning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/748becc400a57c0e31cfe6a2e7951467-Abstract-Conference.html) · *Kim et al.* · ICLR 2026 · `Exec` `Comp` · [Evidence R035 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R035#explorer)
- **DexTouch-WM** — [Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation](https://arxiv.org/abs/2609.20649v2) · *Qin et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R055 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R055#explorer)
- **DyPES-VLA** — [Learning Shared Dynamics Priors and Embodiment-Specific Control for Cross-Embodiment Manipulation](https://arxiv.org/abs/2608.06374v1) · *Li et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R041 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R041#explorer)
- **Fast-WAM** — [Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666v2) · *Yuan et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R077 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R077#explorer)
- **FoveaWAM** — [Role-Aware 4D World-Action Modeling for Dynamic Manipulation](https://arxiv.org/abs/2611.31705v1) · *Yin et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R094 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R094#explorer)
- **IWS** — [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546v1) · *Wang et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R067 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R067#explorer)
- **JOPAT** — [Point Tracking Improves World Action Models](https://arxiv.org/abs/2605.23856v1) · *Guan et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R098 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R098#explorer)
- **PrismWAM** — [Decoupling State Representations in World Action Models](https://arxiv.org/abs/2610.26564v1) · *Xin et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R053 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R053#explorer)
- **X-WAM** — [Unified 4D World Action Modeling from Video Priors with Asynchronous Denoising](https://arxiv.org/abs/2604.26694v2) · *Guo et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R071 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R071#explorer)
- **V-JEPA Policy** — [Building Effective World–Action Models on Predictive Visual Latents](https://arxiv.org/abs/2609.37250v1) · *Zhang et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R083 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R083#explorer)
- **World-VLA-Loop** — [Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508v2) · *Liu et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R047 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R047#explorer)
- **DreamerV3** — [Mastering diverse control tasks through world models](https://www.nature.com/articles/s41586-025-08744-2) · *Hafner et al.* · Nature 2025 · `Exec` `Comp` · [Evidence R022 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R022#explorer)
- **PWM** — [Policy Learning with Multi-Task World Models](https://proceedings.iclr.cc/paper_files/paper/2025/hash/240ea1741b205ea295721d55184ac43b-Abstract-Conference.html) · *Georgiev et al.* · ICLR 2025 · `Exec` `Comp` · [Evidence R015 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R015#explorer)
- **Dream to Control** — [Learning Behaviors by Latent Imagination](https://openreview.net/forum?id=S1lOTC4tDS) · *Hafner et al.* · ICLR 2020 · `Exec` `Comp` · [Evidence R020 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R020#explorer) · [Evidence R021 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R021#explorer)
- **MBPO** — [When to Trust Your Model: Model-Based Policy Optimization](https://proceedings.neurips.cc/paper/2019/hash/5faf461eff3099671ad63c6f3f094f7f-Abstract.html) · *Janner et al.* · NeurIPS 2019 · `Exec` `Comp` · [Evidence R033 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R033#explorer)
- **DriveDreamer-Policy** — [A Geometry-Grounded World–Action Model for Unified Generation and Planning](https://arxiv.org/abs/2604.01765v1) · *Zhou et al.* · arXiv 2026 · [Evidence R092](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R092#explorer)
- **DriveWAM** — [Video Generative Priors Enable Scalable World-Action Modeling for Autonomous Driving](https://arxiv.org/abs/2605.28544v1) · *Shi et al.* · arXiv 2026 · [Evidence R060](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R060#explorer)
- **Mem-World** — [Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960v1) · *Zheng et al.* · arXiv 2026 · `Exec` · [Evidence R089 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R089#explorer)
- **SCVC** — [Selective Cross-View Consistency for World Action Models: Held-Out Viewpoint Robustness Without Test-Time Camera Information](https://arxiv.org/abs/2608.21402v1) · *Huang et al.* · arXiv 2026 · `Exec` · [Evidence R031 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R031#explorer)
- **VLAW** — [Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://proceedings.mlr.press/v306/guo26i.html) · *Guo et al.* · ICML 2026 · `Exec` · [Evidence R018 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R018#explorer)
- **WMPO** — [World Model-based Policy Optimization for Vision-Language-Action Models](https://openreview.net/pdf?id=qE2FyvRvuF) · *Zhu et al.* · ICLR 2026 · `Exec` · [Evidence R093 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R093#explorer)
- **DreamZero** — [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922v1) · *Ye et al.* · arXiv 2026 · `Exec` · [Evidence R075 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R075#explorer)
- **WorldScape Policy 2.0** — [Empowering Steerable World Action Modeling with Reasoning-Augmented Memory](https://arxiv.org/abs/2607.18840v1) · *Su et al.* · arXiv 2026 · `Exec` · [Evidence R062 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R062#explorer)
- **DreamGen** — [Unlocking Generalization in Robot Learning through Video World Models](https://proceedings.mlr.press/v305/jang25a.html) · *Jang et al.* · CoRL 2025 · `Exec` · [Evidence R032 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R032#explorer)
- **DreamerNav** — [Learning-Based Autonomous Navigation in Dynamic Indoor Environments Using World Models](https://doi.org/10.3389/frobt.2025.1655171) · *Shanks et al.* · Frontiers in Robotics & AI 2025 · `Exec` · [Evidence R059 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R059#explorer)
- **UniSim** — [Learning Interactive Real-World Simulators](https://proceedings.iclr.cc/paper_files/paper/2024/hash/c4d66eae503694424123b93ac0fbaf17-Abstract-Conference.html) · *Yang et al.* · ICLR 2024 · `Exec` · [Evidence R073 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R073#explorer)
- **SMBPO** — [Safe Reinforcement Learning by Imagining the Near Future](https://proceedings.neurips.cc/paper/2021/hash/73b277c11266681122132d024f53a75b-Abstract.html) · *Thomas et al.* · NeurIPS 2021 · `Exec` · [Evidence R063 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R063#explorer)

### 03. Planning & Candidate Selection

> *How can predicted outcomes help select better actions?*

*§3.2 · 19 core studies (16 Exec · 12 Comp)* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=plan#explorer)

- **Beyond Visual Quality** — [A Study of Test-Time Planning with World Action Models](https://arxiv.org/abs/2609.24745v1) · *Yuan et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R079 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R079#explorer) · [Evidence R080 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R080#explorer)
- **ContactWorld** — [What Representations Matter for Vision–Tactile Latent World Models in Contact-Rich Manipulation](https://arxiv.org/abs/2606.13877v3) · *Zhang et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R081 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R081#explorer)
- **PGRD** — [Learning Physics-Guided Residual Dynamics for Deformable Object Simulation](https://arxiv.org/abs/2607.13451v1) · *Patel et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R051 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R051#explorer)
- **Learning What Actions Change** — [Action Effect Matching for Dynamics-Faithful World Models](https://arxiv.org/abs/2611.25980v1) · *Won et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R095 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R095#explorer)
- **GeoBoN** — [Test-Time Scaling for World Action Models via Zero-Shot Geometric Verification](https://arxiv.org/abs/2607.17454v1) · *Zhao et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R085 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R085#explorer)
- **Physically Grounded JEPA** — [Toward Physically Grounded JEPA World Models for Goal-Conditioned Robotic Planning](https://arxiv.org/abs/2609.03565v2) · *Liu et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R046 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R046#explorer)
- **ActRosetta** — [Was the Model Given the Right Action? Auditing and Repairing Action Interfaces in Navigation World Models](https://arxiv.org/abs/2611.34739v1) · *Apon et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R100 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R100#explorer)
- **From Foresight to Forethought** — [VLM-In-the-Loop Policy Steering via Latent Alignment](https://www.roboticsproceedings.org/rss21/p076.html) · *Wu et al.* · RSS 2025 · `Exec` `Comp` · [Evidence R097 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R097#explorer)
- **ParticleFormer** — [A 3D Point Cloud World Model for Multi-Object, Multi-Material Robotic Manipulation](https://proceedings.mlr.press/v305/huang25c.html) · *Huang et al.* · CoRL 2025 · `Exec` `Comp` · [Evidence R028 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R028#explorer)
- **SlotFormer** — [Unsupervised Visual Dynamics Simulation with Object-Centric Models](https://arxiv.org/abs/2210.05861v2) · *Wu et al.* · ICLR 2023 · `Exec` `Comp` · [Evidence R069 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R069#explorer)
- **PlaNet** — [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) · *Hafner et al.* · ICML 2019 · `Exec` `Comp` · [Evidence R019 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R019#explorer)
- **PETS** — [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://proceedings.neurips.cc/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) · *Chua et al.* · NeurIPS 2018 · `Exec` `Comp` · [Evidence R008 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R008#explorer)
- **Cosmos Policy** — [Fine-Tuning Video Models for Visuomotor Control and Planning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/748becc400a57c0e31cfe6a2e7951467-Abstract-Conference.html) · *Kim et al.* · ICLR 2026 · `Exec` · [Evidence R036 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R036#explorer)
- **Drive-OccWorld** — [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://ojs.aaai.org/index.php/AAAI/article/view/33010) · *Yang et al.* · AAAI 2025 · [Evidence R074](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R074#explorer)
- **NWM** — [Navigation World Models](https://openaccess.thecvf.com/content/CVPR2025/html/Bar_Navigation_World_Models_CVPR_2025_paper.html) · *Bar et al.* · CVPR 2025 · [Evidence R006](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R006#explorer)
- **V-JEPA 2** — [Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985v1) · *Assran et al.* · arXiv 2025 · `Exec` · [Evidence R002 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R002#explorer)
- **Driving into the Future** — [Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) · *Wang et al.* · CVPR 2024 · [Evidence R066](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R066#explorer)
- **TD-MPC2** — [Scalable, Robust World Models for Continuous Control](https://proceedings.iclr.cc/paper_files/paper/2024/file/cf73d57b6dcda32b293df7c2d5341f49-Paper-Conference.pdf) · *Hansen et al.* · ICLR 2024 · `Exec` · [Evidence R023 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R023#explorer)
- **Visual Foresight** — [Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568v1) · *Ebert et al.* · arXiv 2018 · `Exec` · [Evidence R010 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R010#explorer)

### 04. Action Generation & World–Action Models

> *How do world models participate in generating actions?*

*§3.3 · 21 core studies (18 Exec · 4 Comp (2 strict))* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=generate#explorer)

- **OmniVTA** — [Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201v3) · *Zheng et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R090 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R090#explorer) · [Evidence R091 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R091#explorer)
- **UniPi** — [Learning Universal Policies via Text-Guided Video Generation](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) · *Du et al.* · NeurIPS 2023 · `Exec` `Comp` · [Evidence R009 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R009#explorer)
- **NavForesee** — [A Unified Vision-Language World Model for Hierarchical Planning and Dual-Horizon Navigation Prediction](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_NavForesee_A_Unified_Vision-Language_World_Model_for_Hierarchical_Planning_and_CVPR_2026_paper.pdf) · *Liu et al.* · CVPR 2026 · `Exec` · [Evidence R044 (Bundled)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R044#explorer) · [Evidence R045 (Bundled)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R045#explorer)
- **NavThinker** — [Action-Conditioned World Models for Coupled Prediction and Planning in Social Navigation](https://arxiv.org/abs/2603.15359v1) · *Hu et al.* · arXiv 2026 · `Exec` · [Evidence R025 (Bundled)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R025#explorer) · [Evidence R026 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R026#explorer)
- **AHA-WAM** — [Asynchronous Horizon-Adaptive World-Action Modeling with Observation-Guided Context Routing](https://arxiv.org/abs/2606.09811v1) · *Cai et al.* · arXiv 2026 · `Exec` · [Evidence R001 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R001#explorer)
- **LingBot-VA** — [Causal World Modeling for Robot Control](https://roboticsproceedings.org/rss22/p016.html) · *Xu* · RSS 2026 · `Exec` · [Evidence R043 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R043#explorer)
- **DriveVLA-W0** — [World Models Amplify Data Scaling Law in Autonomous Driving](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d70423f59c5fdd24f0dd3fa52e34623-Abstract-Conference.html) · *Li et al.* · ICLR 2026 · [Evidence R040](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R040#explorer)
- **Sim-to-Real WAM** — [Efficient Sim-to-Real Transfer of World-Action Models from Synthetic Priors](https://arxiv.org/abs/2606.31101v1) · *Wang et al.* · CVPR 2026 · `Exec` · [Evidence R068 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R068#explorer)
- **Fast-WAM** — [Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666v2) · *Yuan et al.* · arXiv 2026 · `Exec` · [Evidence R078 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R078#explorer)
- **Latent Reasoning VLA** — [Latent Thinking and Prediction for Vision-Language-Action Models](https://proceedings.mlr.press/v306/bai26h.html) · *Bai et al.* · ICML 2026 · `Exec` · [Evidence R005 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R005#explorer)
- **Motus** — [A Unified Latent Action World Model](https://openaccess.thecvf.com/content/CVPR2026/html/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.html) · *Bi et al.* · CVPR 2026 · `Exec` · [Evidence R007 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R007#explorer)
- **NavWAM** — [A Navigation World Action Model for Goal-Conditioned Visual Navigation](https://arxiv.org/abs/2606.13494v1) · *Azuma et al.* · arXiv 2026 · `Exec` · [Evidence R003 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R003#explorer) · [Evidence R004](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R004#explorer)
- **OpenWAM** — [An Open, Modular Exploration Towards Systematic World-Action Model Pretraining](https://arxiv.org/abs/2609.07398v1) · *Wang et al.* · arXiv 2026 · `Exec` · [Evidence R050 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R050#explorer)
- **JOPAT** — [Point Tracking Improves World Action Models](https://arxiv.org/abs/2605.23856v1) · *Guan et al.* · arXiv 2026 · `Exec` · [Evidence R016 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R016#explorer)
- **DAWN** — [The DAWN of World-Action Interactive Models](https://arxiv.org/abs/2605.11550v1) · *Lu et al.* · arXiv 2026 · [Evidence R048](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R048#explorer)
- **V-JEPA Policy** — [Building Effective World–Action Models on Predictive Visual Latents](https://arxiv.org/abs/2609.37250v1) · *Zhang et al.* · arXiv 2026 · `Exec` · [Evidence R084 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R084#explorer)
- **Video Prediction Policy 2** — [Predict Better, Act Better](https://arxiv.org/abs/2610.10270v4) · *Guo et al.* · arXiv 2026 · `Exec` · [Evidence R065 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R065#explorer)
- **DreamZero** — [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922v1) · *Ye et al.* · arXiv 2026 · `Exec` · [Evidence R076 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R076#explorer)
- **WorldScape Policy 2.0** — [Empowering Steerable World Action Modeling with Reasoning-Augmented Memory](https://arxiv.org/abs/2607.18840v1) · *Su et al.* · arXiv 2026 · `Exec` · [Evidence R061 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R061#explorer)
- **TesserAct** — [Learning 4D Embodied World Models](https://openaccess.thecvf.com/content/ICCV2025/html/Zhen_Learning_4D_Embodied_World_Models_ICCV_2025_paper.html) · *Zhen et al.* · Proceedings of the IEEE/CVF Internat 2025 · `Exec` · [Evidence R086 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R086#explorer)
- **OccWorld** — [Learning a 3D Occupancy World Model for Autonomous Driving](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) · *Zheng et al.* · ECCV 2024 · [Evidence R087](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R087#explorer)

### 05. Policy Evaluation & Offline Assessment

> *Can simulated outcomes predict real policy performance?*

*§3.4 · 8 core studies* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=assess#explorer)

- **Detecting Is Not Choosing** — [What a World Model Needs to Keep a VLA Policy Safe](https://arxiv.org/abs/2611.29553v1) · *Bolla* · CoRL Workshop 2026 · [Evidence R104](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R104#explorer)
- **DexTouch-WM** — [Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation](https://arxiv.org/abs/2609.20649v2) · *Qin et al.* · arXiv 2026 · [Evidence R054](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R054#explorer)
- **FoMo-FD** — [Failure Detection for Surgical Robot Imitation Policies via Flow-Matching World Modeling](https://arxiv.org/abs/2607.27511v1) · *Huang et al.* · arXiv 2026 · [Evidence R030](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R030#explorer)
- **Foresight** — [Failure Detection for Long-Horizon Robotic Manipulation with Action-Conditioned World Model Latents](https://arxiv.org/abs/2606.23085v1) · *Zhang et al.* · arXiv 2026 · [Evidence R082](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R082#explorer)
- **Mem-World** — [Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960v1) · *Zheng et al.* · arXiv 2026 · [Evidence R088](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R088#explorer)
- **OSCAR** — [Omni-Embodiment Action-Conditioned World Model for Robotics](https://arxiv.org/abs/2606.04463v2) · *Wu & Gao* · arXiv 2026 · [Evidence R070](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R070#explorer)
- **WorldGym** — [World Model as An Environment for Policy Evaluation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) · *Quevedo et al.* · ICLR 2026 · [Evidence R056](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R056#explorer)
- **WorldEval** — [World Model as Real-World Robot Policies Evaluator](https://arxiv.org/abs/2505.19017v1) · *Li et al.* · arXiv 2025 · [Evidence R038](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R038#explorer)

### 06. Runtime Intervention & Safety

> *Can predictions arrive in time to correct an action?*

*§3.5 · 9 core studies (9 Exec · 4 Comp (3 strict))* · [Filter category in Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?use=execute#explorer)

- **Aegis-VLA** — [Reliability-Gated Action Refinement via a Trajectory World Model for Dynamic Object Manipulation](https://arxiv.org/abs/2611.33993v1) · *Wei et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R102 (Bundled)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R102#explorer) · [Evidence R103 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R103#explorer)
- **TacPAC** — [Tactile Prediction and Real-Time Action Correction in World-Action Models for Contact-Rich Manipulation](https://arxiv.org/abs/2609.05266v1) · *Ma et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R049 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R049#explorer)
- **WAtcher** — [Watching Ahead for Safe Robotic Manipulation with Efficient World-Action Models](https://arxiv.org/abs/2611.34124v1) · *Shan et al.* · arXiv 2026 · `Exec` `Comp` · [Evidence R096 (Comp)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R096#explorer)
- **DreamAvoid** — [Critical-Phase Test-Time Dreaming to Avoid Failures in VLA Policies](https://arxiv.org/abs/2605.11750v2) · *Fan et al.* · arXiv 2026 · `Exec` · [Evidence R011 (Bundled)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R011#explorer) · [Evidence R012 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R012#explorer)
- **Detecting Is Not Choosing** — [What a World Model Needs to Keep a VLA Policy Safe](https://arxiv.org/abs/2611.29553v1) · *Bolla* · CoRL Workshop 2026 · `Exec` · [Evidence R105 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R105#explorer)
- **Failure-Aware RL** — [Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation](https://arxiv.org/abs/2601.07821v1) · *Li et al.* · arXiv 2026 · `Exec` · [Evidence R042 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R042#explorer)
- **FutureRTC** — [Real-Time Robot Execution with Anticipatory-Conditioned Action Chunking](https://arxiv.org/abs/2607.24008v1) · *Jiang et al.* · arXiv 2026 · `Exec` · [Evidence R034 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R034#explorer)
- **Dream2Fix** — [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528v1) · *Li et al.* · arXiv 2026 · `Exec` · [Evidence R039 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R039#explorer)
- **SafeDreamer** — [Safe Reinforcement Learning with World Models](https://proceedings.iclr.cc/paper_files/paper/2024/file/ece182f93af26c64187ba3f7dfd4309a-Paper-Conference.pdf) · *Huang et al.* · ICLR 2024 · `Exec` · [Evidence R027 (Exec)](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html?record=R027#explorer)

---

## Supporting Literature & Resources (61 References)

### Surveys & Taxonomies (9)

- [A Survey of World Models for Physical AI with Uncertainty Representation and Control](https://doi.org/10.1007/s44163-026-02122-1) · *Kirchner et al.* · Discover AI 2026
- [Do World Models Make Better Robots? A Survey of Evaluation Benchmarks for Predictive Embodied Intelligence](https://arxiv.org/abs/2609.29669v1) · *Jena et al.* · arXiv 2026
- **World Action Models** — [A Survey](https://arxiv.org/abs/2606.20781v1) · *Shen et al.* · arXiv 2026
- [World Model for Robot Learning: A Comprehensive Survey](https://doi.org/10.1177/02783649261488980) · *Hou et al.* · IJRR 2026
- [World Models for Embodied Intelligence: From Plausible to Controllable to Actionable](https://arxiv.org/abs/2609.16697v1) · *Yao et al.* · arXiv 2026
- [World Models for Robotic Manipulation: A Survey](https://doi.org/10.1002/smb2.70053) · *Wang et al.* · SmartBot 2026
- [World-Action Models for Robot Learning and Control: A Survey](https://arxiv.org/abs/2609.16074v1) · *Lu et al.* · arXiv 2026
- [Model-based Reinforcement Learning: A Survey](https://doi.org/10.1561/2200000086) · *Moerland et al.* · FnT ML 2023
- [A Comprehensive Survey on Safe Reinforcement Learning](https://www.jmlr.org/papers/v16/garcia15a.html) · *García & Fernández* · JMLR 2015

### Benchmarks, Datasets & Diagnostics (21)

- **Beyond Task Success** — [Stage-Wise Reliability of World Model Planning under Sensing Degradation](https://arxiv.org/abs/2609.07126v1) · *Lee & Zhang* · arXiv 2026
- **VLAFixBench** — [Can VLMs Diagnose and Recover from VLA Manipulation Faults?](https://proceedings.mlr.press/v306/yan26r.html) · *Yan et al.* · ICML 2026
- [Do World Action Models Generalize Better than VLAs? A Robustness Study](https://arxiv.org/abs/2603.22078v5) · *Zhang et al.* · arXiv 2026
- **LIBERO-RECOVER** — [Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models](https://arxiv.org/abs/2609.05178v1) · *Liu et al.* · arXiv 2026
- **PhysInOne** — [Visual Physics Learning and Reasoning in One Suite](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_PhysInOne_Visual_Physics_Learning_and_Reasoning_in_One_Suite_CVPR_2026_paper.html) · *Zhou et al.* · CVPR 2026
- **REBOOT** — [From Failure to Recovery—A Dataset and Benchmark for Precision Assembly](https://arxiv.org/abs/2609.22591v1) · *Ofori-Ampofo et al.* · arXiv 2026
- [RoboDojo Leaderboard](https://robodojo-benchmark.com/leaderboard) · *Team* · Leaderboard 2026
- **RoboDojo** — [A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434v3) · *Chen et al.* · arXiv 2026
- [RoboTwin 2.0 Leaderboard](https://robotwin-platform.github.io/leaderboard) · *Team* · Leaderboard 2026
- **RoboTwin 2.0** — [A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://proceedings.mlr.press/v306/chen26j.html) · *Chen et al.* · ICML 2026
- **WorldArena 2.0** — [Extending Embodied World Model Benchmarking on Modality, Functionality and Platform](https://arxiv.org/abs/2605.17912v1) · *Shang et al.* · arXiv 2026
- **WorldArena** — [A Unified Benchmark for Evaluating Perception and Functional Utility of Embodied World Models](https://arxiv.org/abs/2602.08971v1) · *Shang et al.* · arXiv 2026
- **WorldLens** — [Full-Spectrum Evaluations of Driving World Models in Real World](https://openaccess.thecvf.com/content/CVPR2026/papers/Liang_WorldLens_Full-Spectrum_Evaluations_of_Driving_World_Models_in_Real_World_CVPR_2026_paper.pdf) · *Liang et al.* · CVPR 2026
- [Wow, wo, val! A Comprehensive Embodied World Model Evaluation Turing Test](https://arxiv.org/abs/2601.04137v1) · *Fan et al.* · arXiv 2026
- **IntPhys 2** — [Benchmarking Intuitive Physics Understanding In Complex Synthetic Environments](https://arxiv.org/abs/2506.09849v1) · *Bordes et al.* · arXiv 2025
- **DROID** — [A Large-Scale In-The-Wild Robot Manipulation Dataset](https://www.roboticsproceedings.org/rss20/p120.html) · *Khazatsky et al.* · RSS 2024
- **GRUtopia** — [Dream General Robots in a City at Scale](https://arxiv.org/abs/2407.10943v1) · *Wang et al.* · arXiv 2024
- **Open X-Embodiment** — [Robotic Learning Datasets and RT-X Models](https://doi.org/10.1109/ICRA57147.2024.10611477) · *Collaboration* · ICRA 2024
- **LIBERO** — [Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) · *Liu et al.* · NeurIPS 2023
- **CALVIN** — [A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://doi.org/10.1109/LRA.2022.3180108) · *Mees et al.* · IEEE RA-L 2022
- **Physion** — [Evaluating Physical Prediction from Vision in Humans and Machines](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/file/d09bf41544a3365a46c9077ebb5e35c3-Paper-round1.pdf) · *Bear et al.* · NeurIPS 2021

### Foundational & Adjacent World Models / WAMs (21)

- **Ctrl-World** — [A Controllable Generative World Model for Robot Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0ae94013da7cd459402fd77874e09ee3-Abstract-Conference.html) · *Guo et al.* · ICLR 2026
- **WorldSync** — [Do Robotic World Models Really Follow Actions? Diagnosing and Aligning Action-Conditioned Generation for Policy Learning](https://arxiv.org/abs/2608.24885v1) · *Chen et al.* · arXiv 2026
- **DynBridge** — [Bridging Imagination and Control through Interaction Dynamics for Robot Manipulation](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_DynBridge_Bridging_Imagination_and_Control_through_Interaction_Dynamics_for_Robot_CVPR_2026_paper.html) · *Wang et al.* · CVPR 2026
- **Hi-WM** — [Human-in-the-World-Model for Scalable Robot Post-Training](https://arxiv.org/abs/2604.21741v2) · *Li et al.* · arXiv 2026
- **JEPA-VLA** — [Video Predictive Embedding is Needed for VLA Models](https://arxiv.org/abs/2602.11832v1) · *Miao et al.* · arXiv 2026
- **JEPA-WAM** — [Learning Vision–Language–Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381v1) · *Lin et al.* · arXiv 2026
- **Task-Sufficient WM** — [Learning Task-Sufficient World Models by Synergizing Agentic Exploration and Structured Modeling](https://proceedings.mlr.press/v306/feng26aa.html) · *Feng et al.* · ICML 2026
- **MM-ACT** — [Learn from Multimodal Parallel Generation to Act](https://openaccess.thecvf.com/content/CVPR2026/html/Liang_MM-ACT_Learn_from_Multimodal_Parallel_Generation_to_Act_CVPR_2026_paper.html) · *Liang et al.* · CVPR 2026
- **MVISTA-4D** — [View-Consistent 4D World Model with Test-Time Action Inference for Robotic Manipulation](https://proceedings.mlr.press/v306/wang26jw.html) · *Wang et al.* · ICML 2026
- **RoboWorld** — [Fast and Reliable Neural Simulators for Generalist Robot Policy Evaluation](https://arxiv.org/abs/2607.01060v4) · *Jeon et al.* · arXiv 2026
- **TouchWorld** — [A Predictive and Reactive Tactile Foundation Model for Dexterous Manipulation](https://arxiv.org/abs/2607.07287v2) · *Zhou et al.* · arXiv 2026
- **VAMPO** — [Policy Optimization for Improving Visual Dynamics in Video Action Models](https://arxiv.org/abs/2603.19370v1) · *Ge et al.* · arXiv 2026
- **VLA-JEPA** — [Enhancing Vision-Language-Action Model with Latent World Model](https://doi.org/10.1007/978-3-032-37196-6_26) · *Sun et al.* · ECCV 2026
- **VTAM** — [Video-Tactile-Action Models for Complex Physical Interaction Beyond VLAs](https://arxiv.org/abs/2603.23481v1) · *Yuan et al.* · arXiv 2026
- **DexWM** — [World Models for Learning Dexterous Hand-Object Interactions from Human Videos](https://doi.org/10.1007/978-3-032-37138-6_33) · *Goswami et al.* · ECCV 2026
- **WorldSample** — [Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431v1) · *Xue et al.* · arXiv 2026
- **Zero-WAM** — [In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization](https://arxiv.org/abs/2608.26103v2) · *Zhou et al.* · arXiv 2026
- **DINO-WM** — [World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) · *Zhou et al.* · ICML 2025
- **DayDreamer** — [World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) · *Wu et al.* · CoRL 2023
- [World Models](https://arxiv.org/abs/1803.10122v4) · *Ha & Schmidhuber* · arXiv 2018
- **Dyna** — [Dyna, an integrated architecture for learning, planning, and reacting](https://doi.org/10.1145/122344.122377) · *Sutton* · ACM SIGART 1991

### Safety, Failure Recovery & Direct-Policy Controls (10)

- **ViFailback** — [Diagnose, Correct, and Learn from Manipulation Failures via Visual Symbols](https://openaccess.thecvf.com/content/CVPR2026/html/Zeng_Diagnose_Correct_and_Learn_from_Manipulation_Failures_via_Visual_Symbols_CVPR_2026_paper.html) · *Zeng et al.* · CVPR 2026
- **From Reaction to Anticipation** — [Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation](https://roboticsproceedings.org/rss22/p180.html) · *Xu et al.* · RSS 2026
- **WHIRL** — [How to Learn from What a Human Would Avoid? Intervention-Aware World Models with Real-World RL for Dexterous Manipulation](https://arxiv.org/abs/2609.06009v1) · *Yin et al.* · CoRL 2026
- **OpenVLA** — [An Open-Source Vision-Language-Action Model](https://proceedings.mlr.press/v270/kim25c.html) · *Kim et al.* · CoRL 2025
- **KnowNo** — [Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners](https://proceedings.mlr.press/v229/ren23a.html) · *Ren et al.* · CoRL 2023
- **ThriftyDAgger** — [Budget-Aware Novelty and Risk Gating for Interactive Imitation Learning](https://proceedings.mlr.press/v164/hoque22a.html) · *Hoque et al.* · CoRL 2022
- **Predictive Safety Filter** — [A predictive safety filter for learning-based control of constrained nonlinear dynamical systems](https://doi.org/10.1016/j.automatica.2021.109597) · *Wabersich & Zeilinger* · Automatica 2021
- **Recovery RL** — [Safe Reinforcement Learning with Learned Recovery Zones](https://doi.org/10.1109/LRA.2021.3070252) · *Thananjeyan et al.* · IEEE RA-L 2021
- **Control Barrier Functions** — [Theory and Applications](https://doi.org/10.23919/ECC.2019.8796030) · *Ames et al.* · ECC 2019
- **Safe MBRL (Lyapunov)** — [Safe Model-based Reinforcement Learning with Stability Guarantees](https://proceedings.neurips.cc/paper/2017/hash/766ebcd59621e305170616ba3d3dac32-Abstract.html) · *Berkenkamp et al.* · NeurIPS 2017

---

## Contributing

Contributions are welcome! To keep the survey's quantitative counts reproducible while keeping this list up to date:
- **New papers (post-survey):** add an entry to `scripts/recent_papers.json` with the official paper URL, venue/year, downstream use, and optional Code/Project links.
- **Official Code / Project links for existing papers:** add verified links under the BibTeX key in `scripts/resources_manifest.json`.
- **Regenerate:** run `python3 scripts/build_awesome_list.py` and open a Pull Request.

## Citation

```bibtex
@article{wmphysicalai2026survey,
  title  = {World Models for Physical AI: Interfaces, Downstream Uses, and Experimental Evidence},
  author = {Author details pending},
  year   = {2026},
  url    = {https://github.com/dracoxa/World-Models-for-Physical-Survey}
}
```

*Generated automatically by `scripts/build_awesome_list.py` from `paper/references.bib`, `docs/assets/data/evidence.json`, `scripts/recent_papers.json`, and `scripts/resources_manifest.json`.*
