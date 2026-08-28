"""Draw figures/example-plot.pdf.

The point of this script is not the plot. It is that the plot has a script
at all: a figure you can regenerate is a figure you can fix when a reviewer
asks for one more condition, and a figure pasted in as a screenshot is a
figure you will redraw by hand at midnight.

Four things here are worth copying into your own plotting code.

1. Save as PDF. It is vector, so it stays sharp at any zoom, and it keeps
   the text as text. A 150 dpi PNG of a chart is the commonest reason a
   printed thesis looks amateur.
2. Set the figure to the width it will actually be printed at, and set the
   font size to the size it will actually be read at. Scaling a figure down
   in LaTeX scales its labels down with it.
3. Separate the series by shape as well as by color. Roughly one male
   reader in twelve cannot rely on the color, and every reader who prints
   in grayscale is in the same position.
4. No chartjunk. No gradient, no shadow, no box around the whole plot, no
   gridlines heavier than the data.

Run:  python tools/make-example-figure.py
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Text in the figure should match the text around it. This template sets
# 11pt body text, and a figure printed at 80% of the line width needs its
# labels a little smaller than that to look right.
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.linewidth": 0.6,
    "pdf.fonttype": 42,       # embed real TrueType, not Type 3 outlines
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})

TRIALS = [1, 2, 3, 4, 5]

# Invented numbers. Replace them with a read of your own data file.
BASELINE = [2.40, 2.31, 2.28, 2.25, 2.22]
BASELINE_CI = [0.14, 0.13, 0.15, 0.12, 0.13]
PROTOTYPE = [2.20, 2.05, 1.92, 1.74, 1.60]
PROTOTYPE_CI = [0.15, 0.14, 0.12, 0.13, 0.11]


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(here, "figures", "example-plot.pdf")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    # 4.4 inches is roughly 0.8 of the text width this template sets.
    fig, ax = plt.subplots(figsize=(4.4, 2.7))

    ax.errorbar(TRIALS, BASELINE, yerr=BASELINE_CI,
                marker="o", markersize=4.5, linestyle="-", linewidth=1.2,
                color="#22314e", capsize=2.5, label="Baseline")
    ax.errorbar(TRIALS, PROTOTYPE, yerr=PROTOTYPE_CI,
                marker="s", markersize=4.5, linestyle="--", linewidth=1.2,
                color="#b4622a", capsize=2.5, label="Prototype")

    ax.set_xlabel("Trial")
    ax.set_ylabel("Response time (s)")
    ax.set_xticks(TRIALS)
    ax.set_ylim(1.3, 2.7)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.grid(True, linewidth=0.4, alpha=0.35)
    ax.set_axisbelow(True)

    ax.legend(frameon=False, loc="lower left")

    fig.savefig(out)
    plt.close(fig)
    print("wrote", os.path.relpath(out, here))


if __name__ == "__main__":
    main()
