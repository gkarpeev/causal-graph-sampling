"""Distances between slope estimates of two regimes, on the two-node example.

    .venv/bin/python slides/q1_problem_figures.py

The data are the first repeat of dagselect.batch_slopes: graph 1 -> 2,
x1 = e1, x2 = x1 + e2, unit variances, 300 rows per regime. The repeat is
the first one rather than a chosen one, so the picture is not selected.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import ks_2samp, wasserstein_distance  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from dagselect.batch_slopes import (  # noqa: E402
    BATCHES,
    REGIMES,
    REPEATS,
    SEED,
    SIZE,
    fit_batches,
)
from dagselect.scm import LinearSCM, sample  # noqa: E402

OUT = HERE / "figures"
INK, SECONDARY, GRID = "#191919", "#666666", "#e7e7e7"
SHOWN = {
    "base": ("режим 0: без интервенций", "#6b6b6b", "-"),
    "noise x1": ("режим 1: шум в узле 1", "#257de0", "--"),
}


def first_repeat():
    """Rows (regime, 300, 2) of repeat 0, drawn exactly as in the module."""
    rng = np.random.default_rng(SEED)
    scm = LinearSCM([[0, 1], [0, 0]], [1, 1])
    total = REPEATS * BATCHES * SIZE
    return {
        name: sample(scm, total, rng, added_std=extra)[: BATCHES * SIZE]
        for name, extra in REGIMES.items()
    }


def style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#c2c2c2")
    ax.tick_params(colors=SECONDARY, labelsize=11, length=3)
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def distances(rows):
    """Distribution functions of ten slopes per regime, both directions."""
    names = ("base", "noise x1")
    slopes = {
        name: fit_batches(
            rows[name].reshape(1, BATCHES, SIZE, 2), np.random.default_rng(0)
        )[0][0]
        for name in names
    }
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.9), layout="constrained")
    titles = (
        "Регрессия $x_2$ на $x_1$ (верное ребро)",
        "Регрессия $x_1$ на $x_2$ (обратное ребро)",
    )
    for side, (ax, title) in enumerate(zip(axes, titles, strict=True)):
        old, new = (np.sort(slopes[name][:, side]) for name in names)
        low, high = min(old[0], new[0]), max(old[-1], new[-1])
        pad = 0.12 * (high - low)
        grid = np.linspace(low - pad, high + pad, 4001)
        curves = [
            np.searchsorted(s, grid, side="right") / BATCHES
            for s in (old, new)
        ]
        ax.fill_between(
            grid,
            *curves,
            step="post",
            color="#f2a600",
            alpha=0.28,
            lw=0,
            label="площадь между кривыми: расстояние Вассерштейна",
        )
        for name, curve in zip(names, curves, strict=True):
            label, colour, dash = SHOWN[name]
            ax.step(
                grid,
                curve,
                where="post",
                color=colour,
                ls=dash,
                lw=2.6,
                label=label,
            )
        gap = np.abs(curves[0] - curves[1])
        widest = np.flatnonzero(gap > gap.max() - 1e-9)
        # The gap is constant between two estimates: mark the middle of
        # the first run.
        run = widest[
            : np.flatnonzero(np.diff(widest, append=widest[-1] + 2) > 1)[0] + 1
        ]
        at = run[len(run) // 2]
        ax.annotate(
            "",
            (grid[at], curves[0][at]),
            (grid[at], curves[1][at]),
            arrowprops={"arrowstyle": "<->", "color": "#c8102e", "lw": 2.4},
        )
        ks = ks_2samp(old, new, method="exact")
        assert np.isclose(ks.statistic, gap.max())
        print(
            title,
            f"KS {ks.statistic:.2f} p {ks.pvalue:.4f}",
            f"W1 {wasserstein_distance(old, new):.3f}",
            f"share {wasserstein_distance(old, new) / np.abs(old).mean():.3f}",
            f"means {old.mean():.3f} {new.mean():.3f}",
        )
        ax.plot(
            [],
            [],
            color="#c8102e",
            lw=2.4,
            label="наибольший разрыв: статистика Колмогорова — Смирнова",
        )
        ax.set_title(title, fontsize=14, color=INK)
        ax.set(ylim=(0, 1.03), xlim=(grid[0], grid[-1]))
        ax.set_xlabel("оценка коэффициента", fontsize=12.5)
        style(ax)
    axes[0].set_ylabel("доля оценок не выше", fontsize=12.5)
    handles, labels = axes[0].get_legend_handles_labels()
    order = [1, 2, 3, 0]
    fig.legend(
        [handles[i] for i in order],
        [labels[i] for i in order],
        loc="outside lower center",
        ncols=2,
        fontsize=11.5,
        frameon=False,
    )
    return fig


def main():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": INK,
            "axes.labelcolor": INK,
        }
    )
    OUT.mkdir(exist_ok=True)
    figure = distances(first_repeat())
    for suffix in ("pdf", "png"):
        figure.savefig(OUT / f"distances.{suffix}", dpi=110)


if __name__ == "__main__":
    main()
