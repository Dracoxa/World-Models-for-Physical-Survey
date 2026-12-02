<div align="center">

# World Models for Physical AI

### Interfaces, Experimental Evidence, and Downstream Utility

*Auditing where learned environmental predictions enter Physical AI systems—and which controlled experiments actually establish downstream utility.*

<br>

<p>
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project Website" height="32"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="32"></a>&nbsp;
  <a href="docs/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Survey PDF" height="32"></a>&nbsp;
  <a href="docs/assets/survey-review.pdf"><img src=".github/assets/badges/en-review.svg" alt="Line-Numbered PDF" height="32"></a>&nbsp;
  <a href="docs/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Evidence Companion" height="32"></a>
</p>

<p>
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="#key-findings">Findings</a> ·
  <a href="#survey-roadmap">Roadmap</a> ·
  <a href="#evidence-coverage-table-9">Table 9</a> ·
  <a href="#benchmark-forensics">Benchmarks</a> ·
  <a href="#proposed-follow-up-tests-table-10">Open Tests</a> ·
  <a href="#figure-gallery">Figures</a> ·
  <a href="#citation">Citation</a>
</p>

<br>

<img src=".github/assets/badges/en-stats.svg" alt="82 Core Studies · 105 Extracted Comparisons · 36 (33) Component-Test Studies · 1,650 / 3,536 Benchmark Units · 143 Verified References" width="880">

<br><br>

<a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">
  <img src="docs/assets/figure-07.webp" alt="Figure 7: From world-model design to claim-matched evidence" width="880">
</a>

<sub>
  <strong>Figure 7 (§4.4).</strong> From world-model design axes (<em>Prediction Target</em>, <em>Action Query</em>, <em>Prediction Consumer</em>) to three claim-matched evidence contrasts: recursive fidelity vs. planning, evaluator agreement vs. training outcomes, and execution-time anticipation vs. tactile suffix correction.
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/#findings">Explore all 7 interactive figures ↗</a>
</sub>

</div>

<br>

> [!IMPORTANT]
> **Core Question:** Learned world models predict how physical environments evolve, yet **higher forecast fidelity does not automatically improve physical behavior**. Forecasts enter Physical AI through five interfaces—**training supervision**, **candidate-plan scoring**, **action-generation context**, **world-model-based policy evaluation**, and **runtime correction**—and each role requires its own experimental control.
>
> Anchored quantitatively in **robotic manipulation** with **autonomous driving** and **navigation** as cross-domain contrasts, this survey pairs an experiment-level attribution audit (**82 studies / 105 comparisons**) with task-level forensics of frozen **RoboTwin 2.0** and **RoboDojo** snapshots.

---

## Key Findings

- **Training Supervision (§3.1) — Predictive supervision helps learning even without test-time generation, subject to scene dynamics.**<br>
  Removing video co-training from *Fast-WAM Base* lowers RoboTwin success from **91.8% to 83.8%** (`−8.0 pp`) while holding deployment inference fixed (`190 ms` vs. `810 ms` for IDM). *FoveaWAM* shows a **+4.3 pp** gain at native latency that vanishes (**−0.2 pp**) under paused physics; consistent training gains also appear in *DyPES-VLA*, *Cosmos Policy*, *JOPAT*, and *Aegis-VLA* (`48.11% → 50.56%`). ([Fast-WAM](https://arxiv.org/html/2603.16666v2#S4) · [FoveaWAM](https://arxiv.org/abs/2609.04885) · [Aegis-VLA](https://arxiv.org/abs/2611.33993))

- **Candidate-Plan Scoring (§3.2) — Offline ranking can reverse in closed loop, and candidate pools bound headroom.**<br>
  On RoboCasa (*X-WAM*, $K=8$), consensus scoring leads offline trajectory-error recovery (**8.6% vs. 6.9%**) yet reverses in closed loop (**77.4% vs. 82.5%** for *GeoBoN* geometric scoring). In *Yuan et al.*, only **3 of 48** replanning states at $K=4$ and **6 of 48** at $K=16$ have mixed outcomes. In *ContactWorld*, lowest 6-step error (*TacRGB*) differs from highest 12-task planning mean (*TacFF*), and on Valve dimension matching (**65.3%**) surpasses full TacFF (**60.8%**). ([GeoBoN](https://arxiv.org/html/2607.17454v1#S4.SS4) · [Yuan et al.](https://arxiv.org/abs/2609.24745) · [ContactWorld](https://arxiv.org/abs/2606.13877))

- **Policy Evaluation (§3.4) — Higher evaluator agreement does not guarantee better training outcomes for new learners.**<br>
  In *DexTouch-WM*, `WM-Mix` lifts mean evaluator correlation from **0.646 to 0.844** (Table III), yet yields lower recomputed physical training means than `WM-Robot` for two of three learners (**0.494 vs. 0.563** on $\pi_{0.5}$; **0.400 vs. 0.506** on X-VLA, Table IV). ([DexTouch-WM](https://arxiv.org/html/2609.20649v2#S4) · [IWS](https://arxiv.org/abs/2603.08546))

- **Runtime Correction (§3.5) — Timing windows and net completion across all attempts govern runtime utility.**<br>
  *FutureRTC* shows action-index alignment shifting LIBERO success from **96.6% to 0.9%**; *TacPAC* lifts 5-task physical mean **47% → 64%** via cached tactile suffix revision; *WAtcher* cuts hazardous trials **13/60 → 6/60**; *Aegis-VLA* gating lifts DOM success **50.56% → 56.72%**; *VLA-FixBench* shows automated VLM judges can drop net completion to **0–25%** vs. **30%** unassisted. ([TacPAC](https://arxiv.org/abs/2609.05266) · [WAtcher](https://arxiv.org/abs/2611.33728) · [VLA-FixBench](https://proceedings.mlr.press/v306/yan26r.html))

---

## Survey Roadmap

<p align="center">
  <a href="docs/assets/figure-01.pdf">
    <img src="docs/assets/figure-01.webp" alt="Figure 1: Organization of the four-part survey" width="880">
  </a>
</p>

- **§1 · Foundations & Scope** — Grasp contrast (*Fast-WAM Base* vs. *GeoBoN*), 3 analytical axes ($y$, action query $p_\theta(y_{t+1:t+H}\mid h_t, a_{t:t+H-1})$, consumer), L1–L6 ladder, purposive-selection protocol, and positioning against 7 recent 2026 surveys (*Table 1, Figs. 1–2*).
- **§2 · Information Requirements** — Command–consequence supervision, task state initialization, recursive rollout stability, history, viewpoint consistency, and embodiment transfer (*Table 2, Fig. 3*).
- **§3 · How Predictions Enter Learning & Action** — Interface-by-interface audit across policy learning (§3.1), planning (§3.2), action generation (§3.3), policy evaluation (§3.4), and runtime timing, correction, and safety (§3.5) (*Tables 3–6, Figs. 4–6*).
- **§4 · Utility, Forensics & Open Tests** — Frozen RoboTwin 2.0 & RoboDojo forensics, 82-study / 105-comparison attribution funnel, synthesis, and four controlled follow-up protocols (*Tables 7–10, Fig. 7*).

<details>
<summary><strong>Claim-Matched Evaluation Ladder (L1–L6, §1.2) — click to expand</strong></summary>

- **L1 · Perceptual fidelity** — Visual coherence of predicted frames *(plausible frames can still misplace objects or contacts)*.
- **L2 · Physical state** — Dynamics, geometry, or contact state error *(lower rollout error does not ensure planner gain)*.
- **L3 · Action realization** — Predicted robot motion follows supplied commands *(accurate finger motion does not guarantee object response)*.
- **L4 · Interaction grounding** — Realized motion produces correct object/contact response *(local accuracy does not isolate closed-loop selection)*.
- **L5 · Downstream policy utility** — Closed-loop task completion under a defined consumer *(offline ranking or evaluator agreement can reverse online)*.
- **L6 · Operational reliability** — Deadline compliance, recovery, and net completion *(alarm accuracy or conditional recovery can lower net success)*.

</details>

---

## Evidence Coverage (Table 9)

Every extracted record in our **82-study / 105-comparison** ledger is anchored to a pinned source version, exact table/section locator, experimental arms, co-varying factors, and shared-arm links.

| Predictive Use | Core Papers | Execution | Component *(Strict)* | Anchor Example |
| :--- | :---: | :---: | :---: | :--- |
| **Predictive representation** | 11 | 0 | 0 | *GNS* (L2) |
| **Policy training** | **29** | **27** | **17** | *Fast-WAM Base* (`83.8% → 91.8%`) |
| **Planning & selection** | 19 | 16 | 12 | *GeoBoN* (`77.4% → 82.5%`, $K=8$) |
| **Action generation** | 21 | 18 | **4 (2)** | *OmniVTA* (`0.66→0.70` / `0.40→0.38`, `230→480 ms`) |
| **Assessment** | 8 | 0 | 0 | *DexTouch-WM* ($r = 0.844$ vs. $0.646$) |
| **Execution & intervention** | 9 | 9 | **4 (3)** | *TacPAC* (`47% → 64%`, 5-task physical mean) |
| **Any use (deduplicated)** | **82** | **63** | **36 (33)** | **39 component records: 28↑ · 9 mixed · 1 = · 1↓** |

> [!NOTE]
> Counts reflect the **29 November 2026** purposively selected corpus (updated from the 22 November 75-study roster). Parenthetical counts omit **five bundled records across four studies** (*NavForesee*, *NavThinker*, *DreamAvoid*, *Aegis-VLA* trained gating); **seven shared-arm groups (14 links)** are tracked in `Evidence-companion.zip`. Closed-loop autonomous driving component tests = **0**.
>
> 👉 **[Filter all 105 comparisons interactively in the Evidence Explorer →](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#evidence)**

---

## Benchmark Forensics

Independent task-level re-analyses of the frozen **10 November 2026** public snapshots—kept separate from component-level ablations so complete-system differences are never mistaken for predictor effects:

- **RoboTwin 2.0 (§4.2, Table 7) — 33 configs × 50 bimanual tasks = 1,650 matched clean/randomized pairs**<br>
  Mean success drops under scene randomization in **32 / 33** configurations (**27 / 28** co-trained), and **12** configurations (**11** co-trained) decline on **all 50 tasks**. *Fast-WAM* drops `75.84 pp` mean (`84.50 pp` median); even sole mean-gainer *GigaBrain-0.7* (`+1.12 pp`) still falls on **18 tasks**. → [Inspect all 33 configs ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)

- **RoboDojo (§4.3, Table 8) — 66 simulation configs (3,536 visible cells, 28 missing) + 14 physical submissions**<br>
  **Every configuration (66 / 66)** exhibits positive-Score, zero-SR cells (median **13**, range `3–26`), totaling **858 / 3,536 cells (24.3%)** crediting partial progress at `0%` completion. On `organize_table`, *VPP2* pairs **63.17** Score with **7.33%** SR, while *WALL-OSS-1.0-lite* matches *VPP2* on Memory (`56.00% vs. 55.56%`) with higher overall SR (`34.97% vs. 32.26%`). → [Inspect all 66 configs ↗](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks)

---

## Proposed Follow-Up Tests (Table 10)

Four proposed controlled protocols (**not executed experiments**) designed to resolve the open execution-loop splits:

1. **Candidate availability vs. scoring rule *(L5)*** — At matched physical resets with fixed candidate pool, continuation policy, and budget $K$, compare **(A)** uniform selection, **(B)** visual-consistency score, and **(C)** predicted task completion on identical forecasts and context (randomize order, log rejected branches, keep $K=1$ reference). *Failing to beat equal-budget uniform selection at acceptable latency counts against the scorer.*
2. **Predictive dynamics vs. goal geometry in contact planning *(L2, L4, L5)*** — Train **(A)** visual dynamics and **(B)** vision–tactile dynamics under matched data/budgets with one frozen visual encoder, visual goal cost, search budget, and replanning rule; in **(C)**, reuse B's predictor with a prespecified predicted-contact cost. *Compare B vs. A (predictive input at fixed cost) and C vs. B (contact term at fixed predictor) by task.*
3. **Training supervision vs. deployment-time future readout *(L5)*** — Train two models with identical architecture, data, action loss, update count, and three-mode readout schedule (adding future supervision only to the second; log extra compute). Disable readout for **(A)** and **(B)**; on B's checkpoint compare **(C)** pure-future readout vs. **(D)** matched-compute fixed-token readout seen during training. *B − A estimates the training effect at fixed updates; C must beat both B and D by the prespecified margin at acceptable latency to attribute gains to future features.*
4. **Deadline-bound runtime correction and net completion *(L5, L6)*** — Match observation history, base chunk, action index, and committed prefix up to intervention under fixed compute, editable window, and hard deadline in continuous closed loop; compare **(A)** unassisted execution, **(B)** reactive no-cache correction, and **(C)** cached predictive suffix correction. *Judge by net completion across all attempts (including late updates), p50/p95 latency, and missed-deadline rate.*

---

## Figure Gallery

<p align="center">
  <a href="docs/assets/figure-05.pdf"><img src="docs/assets/figure-05.webp" alt="Figure 5: DexTouch-WM evaluator agreement vs policy training outcomes" width="840"></a>
</p>
<p align="center">
  <sub><strong>Figure 5 (§3.4).</strong> <em>DexTouch-WM</em> evaluator correlation (Table III) vs. recomputed policy-training scores (Table IV). <a href="docs/assets/figure-05.pdf">Vector PDF ↗</a></sub>
</p>

<details>
<summary><strong>All 7 manuscript figures (WebP previews & Vector PDFs) — click to expand</strong></summary>

- **Fig. 1 (§1.2) · Four-Part Survey Organization** — [WebP](docs/assets/figure-01.webp) · [Vector PDF](docs/assets/figure-01.pdf)
- **Fig. 2 (§1.2) · Thematic Landscape** — [WebP](docs/assets/figure-02.webp) · [Vector PDF](docs/assets/figure-02.pdf)
- **Fig. 3 (§2) · Data, Representations & Generalization** — [WebP](docs/assets/figure-03.webp) · [Vector PDF](docs/assets/figure-03.pdf)
- **Fig. 4 (§3.3) · Training vs. Deployment Information Paths** — [WebP](docs/assets/figure-04.webp) · [Vector PDF](docs/assets/figure-04.pdf)
- **Fig. 5 (§3.4) · Evaluator Agreement vs. Training Utility** — [WebP](docs/assets/figure-05.webp) · [Vector PDF](docs/assets/figure-05.pdf)
- **Fig. 6 (§3.5) · Editable Action Windows (*FutureRTC* vs. *TacPAC*)** — [WebP](docs/assets/figure-06.webp) · [Vector PDF](docs/assets/figure-06.pdf)
- **Fig. 7 (§4.4) · From World-Model Design to Claim-Matched Evidence** — [WebP](docs/assets/figure-07.webp) · [Vector PDF](docs/assets/figure-07.pdf)

</details>

---

## Downloads & Repository Layout

- **Manuscript (Typeset Preview, 34 pp):** [docs/assets/survey.pdf](docs/assets/survey.pdf)
- **Manuscript (Line-Numbered Review Copy, 32 pp):** [docs/assets/survey-review.pdf](docs/assets/survey-review.pdf)
- **Evidence Companion Archive:** [docs/assets/Evidence-companion.zip](docs/assets/Evidence-companion.zip) — 105-comparison ledger, 105 coding decisions, 7 shared-arm groups, quantitative Excel workbook, and frozen benchmark snapshots
- **Literature Discovery Catalogue:** [literature/current/README.md](literature/current/README.md) · [catalog.csv](literature/current/catalog.csv)

<details>
<summary><strong>Repository structure — click to expand</strong></summary>

```text
World-Models-for-Physical-Survey/
├── docs/                           # Companion website & interactive 105-comparison explorer (GitHub Pages)
│   ├── index.html                  # Editorial overview, interactive Table 9 toggle & 7-figure viewer
│   ├── explorer.html               # Searchable 105-comparison table + RoboTwin (33) & RoboDojo (66) forensics
│   ├── check_site.py               # Automated integrity check for HTML anchors, 7 figures, and JSON counts
│   └── assets/                     # Survey PDFs, WebP/PNG/PDF figures, Evidence-companion.zip & JSON data
├── literature/current/             # Discovery catalogue & structured literature index
├── paper/                          # Manuscript source tree
├── README.md                       # English repository homepage
└── README.zh-CN.md                 # Simplified Chinese repository homepage (简体中文版)
```

</details>

---

## Citation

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

## Star History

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

[Copy BibTeX on Project Website](https://dracoxa.github.io/World-Models-for-Physical-Survey/#cite) · [Open Interactive Explorer](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html) · [Report a Correction or Missing Study](https://github.com/Dracoxa/World-Models-for-Physical-Survey/issues/new)

</div>
