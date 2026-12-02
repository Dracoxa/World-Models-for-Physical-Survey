<p align="center"><strong>English</strong> · <a href="README.zh-CN.md" lang="zh-CN">简体中文</a> · <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html">Evidence Explorer</a></p>

<p align="center"><img src=".github/assets/emblem.svg" width="44" alt=""></p>
<h1 align="center">World Models for Physical AI</h1>
<p align="center"><strong>Interfaces, Experimental Evidence, and Downstream Utility</strong></p>

<p align="center">
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper · 34 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/"><img src=".github/assets/badges/en-website.svg" alt="Project Website" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/survey-review.pdf"><img src=".github/assets/badges/en-review.svg" alt="Review · 32 pp" height="30"></a>&nbsp;
  <a href="https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Companion Data" height="30"></a>
</p>

## When does prediction improve a physical decision?

World models can support learning, planning, action generation, policy evaluation, and runtime correction. This survey follows **what is predicted, how actions enter prediction, and where the prediction is used**, then examines the evidence for downstream benefit.

In Fast-WAM Base's mixed-data RoboTwin experiment, adding video co-training raises mean task success from **83.8% to 91.8%**, while the deployed policy generates actions without future video. The comparison supports a training-supervision benefit with the action architecture and inference procedure held fixed. [Source — Yuan et al., v2, §3.3 and Table 1](https://arxiv.org/abs/2603.16666v2)

Across the review, we distinguish prediction quality, policy benefit, and execution reliability, and connect each claim to the experiment that supports it.

## Where the evidence is

The review includes **82 purposively selected studies** and **105 within-study comparison records**. Of these studies, **63** report simulated or physical task execution and **36** include a qualifying component control. Excluding five bundled comparison records leaves **33** studies with component controls.

<p align="center">
  <a href="https://raw.githubusercontent.com/Dracoxa/World-Models-for-Physical-Survey/main/.github/assets/evidence-coverage.pdf"><img src=".github/assets/evidence-coverage.svg" width="840" alt="Table 9 evidence coverage across six prediction uses. Numerical values are available in the expandable table below."></a>
</p>

[Download figure (PDF)](https://raw.githubusercontent.com/Dracoxa/World-Models-for-Physical-Survey/main/.github/assets/evidence-coverage.pdf) · [SVG](.github/assets/evidence-coverage.svg) · [Inspect the evidence](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html)

<details>
<summary>Numerical table and counting notes</summary>

| Prediction use | Studies | With execution | With controls | After exclusion |
| --- | ---: | ---: | ---: | ---: |
| Policy training | 29 | 27 | 17 | 17 |
| Action generation | 21 | 18 | 4 | 2 |
| Planning and selection | 19 | 16 | 12 | 12 |
| Predictive representation | 11 | 0 | 0 | 0 |
| Assessment | 8 | 0 | 0 | 0 |
| Execution and intervention | 9 | 9 | 4 | 3 |

Counts are deduplicated studies within each use. Categories overlap, and execution includes simulation and hardware. “After exclusion” removes the five bundled comparison records in the sensitivity analysis. A zero marks no qualifying task-execution endpoint in the extracted comparisons. These counts describe evidence coverage within the selected sample. Effect sizes and protocols are examined within each study.

</details>

## What benchmark averages hide

We separately re-analyze the **10 November 2026** snapshots of two manipulation benchmarks.

- **RoboTwin 2.0** — 33 configurations and 1,650 clean/randomized task pairs. Mean success declines under scene randomization in **32 of 33** configurations.
- **RoboDojo** — 66 simulation configurations and 3,536 visible task cells. **858 cells** award positive progress scores with zero task completion.

[Explore the benchmark records](https://dracoxa.github.io/World-Models-for-Physical-Survey/explorer.html#benchmarks). The [evidence companion](https://dracoxa.github.io/World-Models-for-Physical-Survey/assets/Evidence-companion.zip) includes the comparison ledger, shared-control links, coding decisions, Excel workbook, frozen benchmark snapshots, and reproduction scripts.

<details>
<summary>Original manuscript figures (1–7)</summary>

| Figure | Topic | Files |
| --- | --- | --- |
| 1 | Four-part survey organization | [Image](docs/assets/figure-01.webp) · [PDF](docs/assets/figure-01.pdf) |
| 2 | Thematic landscape | [Image](docs/assets/figure-02.webp) · [PDF](docs/assets/figure-02.pdf) |
| 3 | Data, representations, and generalization | [Image](docs/assets/figure-03.webp) · [PDF](docs/assets/figure-03.pdf) |
| 4 | Training and deployment information paths | [Image](docs/assets/figure-04.webp) · [PDF](docs/assets/figure-04.pdf) |
| 5 | Evaluator agreement and training utility | [Image](docs/assets/figure-05.webp) · [PDF](docs/assets/figure-05.pdf) |
| 6 | Editable action windows | [Image](docs/assets/figure-06.webp) · [PDF](docs/assets/figure-06.pdf) |
| 7 | Design axes and claim-matched evidence | [Image](docs/assets/figure-07.webp) · [PDF](docs/assets/figure-07.pdf) |

</details>

## Citation

```bibtex
@misc{worldmodelsphysical2026,
  title = {World Models for Physical AI: Interfaces, Experimental Evidence, and Downstream Utility},
  year  = {2026},
  url   = {https://dracoxa.github.io/World-Models-for-Physical-Survey/},
  note  = {Survey manuscript}
}
```

<details>
<summary>Star history</summary>

<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" width="760" />
  </picture>
</a>
</details>
