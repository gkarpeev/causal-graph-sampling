"""Draw the figures of the paper for the deck, with the words of the deck.

    DAGSELECT_CHAMBERS_DIR=… .venv/bin/python slides/q1_deck_figures.py

The numbers are those of scripts/make_q1_figures.py, which also checks the
stored parts; only the labels differ. The deck writes the multiplier of the
edge price as c, the paper as ×2. The output goes to slides/figures, so the
figures of the paper in results/q1/figures stay as they are.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import make_q1_figures as paper  # noqa: E402

from dagselect import plots  # noqa: E402

WORDS = {
    "literature second": (
        "он же, настроен\n(«все узлы — цели»: цена рёбер c = 2)"
    ),
    "pooled, place known": "опорная невязка, место известно",
    "pooled, place known main": "опорная невязка,\nцена рёбер c = 2",
    "pooled, place known second": "опорная невязка,\nцена рёбер c = 1",
    "regime, place hidden": "дисперсия по режимам, место неизвестно",
    "regime, place hidden main": "дисперсия по режимам,\nцена рёбер c = 2",
    "regime, place hidden second": "дисперсия по режимам,\nцена рёбер c = 1",
    "ut-igsp, regimes, targets withheld": "UT-IGSP, места неизвестны",
    "gnies, regimes, targets withheld": "GnIES, места неизвестны",
    "pooled + γ=ln(m)/2, known targets": (
        "Шум в каждом узле,\nцена рёбер c = 2"
    ),
    "pooled + γ=ln(m)/2, 1 random target, known": (
        "Шум только в одном узле,\nцена рёбер c = 2"
    ),
    "MH uniform": "4 независимые цепи",
    "population MH": "8 цепей со скрещиванием",
    "GA crossover, tuned": "ГА 1, со скрещиванием",
    "GA diffusion, tuned": "ГА 2, с диффузией",
    "reached": "минимум:\nдоля выборок",
    "covered": "масса:\nсумма π(G)",
    "distance": "различие,\nв рёбрах",
    "evaluations": "число вычисленных графов",
    "main graph": "6 узлов, цена рёбер c = 2",
    "channels graph": "8 узлов, цена рёбер c = 4",
}
DRAWN = ("baselines", "highlight", "chambers_graph")


def tidy(figure):
    """Plain curves for the slide: one height for the labels, no separate
    points right of the curves (the medians of the final population, which
    the table of the slide gives) and no gaps. The paper breaks a curve where
    fewer than half of the runs got that far; here the hollow point says it.
    """
    figure.set_size_inches(7.0, 5.4)
    grid = [axis for axis in figure.axes if axis.lines]
    last = max(grid[0].lines[0].get_xdata())
    for axis in grid:
        points = {}
        for line in list(axis.lines):
            if line.get_linestyle() != "None":
                continue
            if min(line.get_xdata()) > last:
                line.remove()
                continue
            points.setdefault(line.get_gid(), []).extend(
                zip(line.get_xdata(), line.get_ydata(), strict=True)
            )
        for line in axis.lines:
            if line.get_linestyle() != "None":
                line.set_data(*zip(*sorted(points[line.get_gid()])))
        ticks = [tick for tick in axis.get_xticks() if tick <= last]
        labelled = axis in grid[-2:]
        axis.set_xticks(
            ticks, [f"{tick:.0f}" if labelled else "" for tick in ticks]
        )
        axis.set_xlim(ticks[0] / 1.35, last * 1.35)
    figure.align_ylabels(grid[::2])


def main():
    plots.configure()
    plots.set_language("ru")
    unknown = WORDS.keys() - plots.LABELS.keys()
    if unknown:
        raise SystemExit(f"No such labels: {sorted(unknown)}")
    plots.LABELS.update(WORDS)
    parts = paper.Parts(paper.RESULTS)
    for name in DRAWN:
        figure, _ = paper.draw_figure(name, parts)
        if name == "highlight":
            tidy(figure)
        print(*plots.save(figure, HERE / "figures", f"deck_{name}"))


if __name__ == "__main__":
    main()
