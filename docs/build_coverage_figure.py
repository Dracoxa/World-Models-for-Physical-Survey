"""Export the website's Table 9 coverage chart from its existing JSON data."""

from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from check_site import check_evidence_summary, coverage_digest


def main() -> None:
    root = Path(__file__).resolve().parent
    evidence = json.loads((root / "assets/data/evidence.json").read_text())
    check_evidence_summary(evidence)
    rows = evidence["summary_by_use"]
    meta = evidence["meta"]
    ink, muted, control, screened = "#202e2e", "#648e88", "#165b52", "#dce5df"
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": 10,
        "text.color": ink,
        "axes.labelcolor": ink,
        "xtick.color": "#61716c",
        "pdf.fonttype": 42,
        "svg.fonttype": "none",
        "svg.hashsalt": "wm-evidence-coverage",
    })
    fig = plt.figure(figsize=(11.2, 6.6), facecolor="white")
    fig.text(.045, .925, "Evidence coverage by prediction use", fontsize=22, weight="bold")
    fig.text(.045, .875,
             f"{meta['core_papers']} purposively selected studies  ·  {meta['comparisons']} extracted comparisons  ·  Table 9",
             fontsize=10.5, color="#61716c")
    legends = [(screened, "Screened studies"), (muted, "Task execution"), (control, "Component control")]
    for x, (color, label) in zip((.045, .255, .448), legends):
        fig.add_artist(Line2D([x, x + .025], [.818, .818], transform=fig.transFigure,
                             color=color, linewidth=7, solid_capstyle="butt"))
        fig.text(x + .035, .818, label, va="center", fontsize=9.3)

    ax = fig.add_axes([.335, .285, .285, .455])
    ax.set_xlim(0, 30)
    ax.set_ylim(-.5, len(rows) - .5)
    ax.invert_yaxis()
    ax.set_xticks([0, 10, 20, 30])
    ax.tick_params(axis="x", labelsize=9, length=0, pad=9)
    ax.set_yticks([])
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#edf1ee", linewidth=.7)
    for spine in ax.spines.values():
        spine.set_visible(False)

    columns = [(.685, "Screened", "core_papers"),
               (.773, "Task\nexecution", "execution_papers"),
               (.867, "Component\ncontrol", "component_papers"),
               (.961, "Excluding\nbundles", "sensitivity_papers")]
    for x, label, key in columns:
        fig.text(x, .77, label, ha="center", va="bottom", fontsize=9,
                 color=control if key in {"component_papers", "sensitivity_papers"} else "#61716c")

    fig.text(.045, .77, "Prediction use", fontsize=9, va="bottom", color="#61716c")
    for index, row in enumerate(rows):
        ax.barh(index, row["core_papers"], height=.40, color=screened)
        ax.barh(index, row["execution_papers"], height=.27, color=muted)
        ax.barh(index, row["component_papers"], height=.13, color=control)
        center_y = fig.transFigure.inverted().transform(ax.transData.transform((0, index)))[1]
        fig.text(.045, center_y, row["label"], fontsize=11, va="center")
        for x, _, key in columns:
            fig.text(x, center_y, str(row[key]), ha="center", va="center", fontsize=12,
                     weight="bold" if key == "component_papers" else "normal",
                     color=control if key in {"component_papers", "sensitivity_papers"} else ink)

    fig.text(.335, .22, "Number of studies", fontsize=9, color="#61716c")
    fig.add_artist(Line2D([.045, .98], [.195, .195], transform=fig.transFigure,
                         color=screened, linewidth=.8))
    fig.text(.045, .154,
             "Categories overlap. Task execution includes simulated and physical experiments.", fontsize=9)
    fig.text(.045, .113,
             f"Excluding {meta['bundled_records_omitted']} bundled comparisons retains {meta['sensitivity_papers']} studies overall, versus {meta['component_papers']} in the full set.",
             fontsize=9)
    fig.text(.045, .072,
             "Zero indicates no qualifying task-execution evidence in the extracted comparisons. Counts describe this selected corpus.",
             fontsize=8.6, color="#61716c")

    description = f"Source SHA256 {coverage_digest(evidence)}"
    fig.savefig(root / "assets/evidence-coverage.svg", metadata={"Title": "Evidence coverage by prediction use", "Description": description, "Date": None})
    fig.savefig(root / "assets/evidence-coverage.pdf", metadata={"Title": "Evidence coverage by prediction use", "Subject": description, "CreationDate": None, "ModDate": None})
    plt.close(fig)
    print("Exported evidence-coverage.svg and evidence-coverage.pdf from verified Table 9 data.")


if __name__ == "__main__":
    main()
