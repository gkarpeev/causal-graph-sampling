"""Figures of the paper's computational experiment.

A figure function takes loaded parts, each (arrays, record, config) as
``experiment.load_part`` and the configuration of the runner give them,
with the archive name in ``record["part"]`` for diagnostics. It
returns the figure and its caption data, including the number of runs
behind a point that rests on fewer runs than its neighbours.
Only ``save`` writes files. The numbers drawn
come from the functions of the tables (``experiment_tables``,
``experiment_prices_tables``) or from the same rule, which the tests pin
to the tables, so that a figure and a table cannot disagree.

The style is set by ``configure``. Labels are Russian by default.
Call ``set_language("en")`` before drawing for English labels.
Four of the colours are below 3:1 contrast on white, so every series
has its marker and an entry in the legend.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from scipy.stats import binomtest

from .experiment_criteria import expanded
from .experiment_metrics import calibration
from .experiment_prices import hidden_pairs, price_name, stability_name
from .experiment_prices_tables import _column as _price_column
from .experiment_prices_tables import _nearest
from .experiment_sampling import MEASURES as SAMPLING_MEASURES
from .experiment_search import MEASURES as SEARCH_MEASURES
from .experiment_search import reaches
from .experiment_tables import (
    EFFECTS_MARK,
    POPULATION_AT_MARKS,
    TRACE_AT_MARKS,
    _check_part,
    _condition_rows,
    _final_diversity,
    _indexed_rows,
    _method_name,
    _reference_rows,
    _sampler_rows,
    _share_rows,
    _target_label,
    _target_rows,
)
from .scoring import OBSERVATIONAL_DATA, REGIME

# The validated categorical colours in their order, and the inks. No
# other hue is drawn.
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN = (
    "#257de0",
    "#f47230",
    "#00b894",
    "#f2a600",
    "#ee7fac",
    "#008a17",
)
INK = "#191919"
SECONDARY = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
GRAY = "#b9b8b2"
WIDTH = 7.4
LINE = 1.8
MARKER = 6.5
BAND = 0.08

# One colour per entity, the same in every figure. Methods and criteria
# never share a figure, so blue and orange serve both.
COLORS = {
    "MH uniform": BLUE,
    "population MH": AQUA,
    "GA crossover, tuned": ORANGE,
    "GA diffusion, tuned": YELLOW,
    "greedy, restarts": MAGENTA,
    "MH lab 3 informed": GREEN,
    "MH lab 3 informed, reversal 1": GREEN,
    "MH T=0.5": GRAY,
    "MH T=0.1": GRAY,
    "MH all graphs, soft acyclicity": GRAY,
    "MH locally balanced": GRAY,
    "observational": GRAY,
    "pooled": BLUE,
    "regime": ORANGE,
    # The likelihood of GnIES with every node declared a target, in the
    # figures of criteria alone, where the population of chains is absent.
    "regime, own shift": AQUA,
    # The literature algorithms (``baselines.METHODS``) recede into gray;
    # each has its name written at its marks.
    "pc": GRAY,
    "ges": GRAY,
    "notears": GRAY,
    "gies": GRAY,
    "igsp": GRAY,
    "ut-igsp": GRAY,
    "gnies": GRAY,
    "gnies-every": GRAY,
    # Family I: its criteria in ink beside the methods of its search,
    # SINDy in gray; the methods without tuning wear the colours of the
    # tuned ones of experiment 3.
    "no stability term": INK,
    "stability term": INK,
    "doubled edge price": INK,
    "fitted edge price": INK,
    "sindy tuned": GRAY,
    "sindy default": GRAY,
    "MH T=0.3": GRAY,
    "GA crossover": ORANGE,
    "GA diffusion, no effect tests": YELLOW,
    "true edge": INK,
    "extra edge": "#f18a59",
    "missing edge": GRAY,
    "available edge": GRAY,
}
# The stability term W is a diamond in the colour of its likelihood.
MARKERS = {
    "MH uniform": "o",
    "population MH": "s",
    "GA crossover, tuned": "^",
    "GA diffusion, tuned": "v",
    "greedy, restarts": "X",
    "MH lab 3 informed": "P",
    "MH lab 3 informed, reversal 1": "P",
    "MH T=0.5": "<",
    "MH T=0.1": ">",
    "MH all graphs, soft acyclicity": "d",
    "MH locally balanced": "h",
    "observational": "o",
    "pooled": "s",
    "regime": "^",
    "W": "D",
    "regime, own shift": "v",
    "pc": "o",
    "ges": "<",
    "notears": "p",
    "gies": ">",
    "igsp": "h",
    "ut-igsp": "H",
    "gnies": "d",
    "gnies-every": "8",
    # The samples of family I: every sample, then each kind.
    "all": "o",
    "synthetic": "^",
    "lab": "s",
    "MH T=0.3": "<",
    "GA crossover": "^",
    "GA diffusion, no effect tests": "v",
}
# Every text a figure shows, keyed by the name the parts store (methods,
# criteria, conditions, settings as ``experiment_tables._target_label``
# names them) or by the role of an axis.
RUSSIAN = {
    "MH uniform": "цепь, равномерное предложение",
    "population MH": "популяция цепей",
    "GA crossover, tuned": "алгоритм со скрещиванием, настроен",
    "GA diffusion, tuned": "алгоритм диффузии, настроен",
    "greedy, restarts": "жадный поиск",
    "MH lab 3 informed": "цепь, предложение ЛР3",
    "MH lab 3 informed, reversal 1": "цепь, предложение ЛР3",
    "MH T=0.5": "цепь при T = 0.5",
    "MH T=0.1": "цепь при T = 0.1",
    "MH all graphs, soft acyclicity": "цепь по всем графам",
    "MH locally balanced": "цепь, локально сбалансированная",
    "context": "прочие методы и варианты",
    "observational": "по наблюдениям",
    "pooled": "опорная невязка",
    "regime": "дисперсия по режимам",
    "observational + W λ=1": "по наблюдениям + W",
    "pooled + W λ=1": "опорная + W",
    "regime + W λ=1": "по режимам + W",
    "pooled + γ=ln(m)/2": "опорная, цена ×2",
    "regime + γ=ln(m)/2": "по режимам, цена ×2",
    "base": "основное",
    "rows 100/33": "строк 100 / 33",
    "rows 1000/333": "строк 1000 / 333",
    "2 random targets": "интервенция в 2 узла из 5",
    "1 random target": "интервенция в 1 узел из 5",
    "α=0.5": "сила α = 0.5",
    "α=2": "сила α = 2",
    "do": "интервенция do",
    "noise, hidden targets": "шумовая, место скрыто",
    "do, hidden targets": "do, место скрыто",
    "pooled + γ=ln(m)/2, known targets": (
        "1 · опорная невязка,\nцена ×2, место известно"
    ),
    "regime + γ=ln(m)/2, hidden targets": (
        "2 · дисперсия по режимам,\nцена ×2, место скрыто"
    ),
    "pooled + γ=ln(m)/2, 1 random target, known": (
        "3 · опорная невязка,\nцена ×2, интервенция в 1 узел"
    ),
    "observational + γ=ln(m)/2, known targets": (
        "4 · по наблюдениям, цена ×2,\nкритерий читает режим 0"
    ),
    "pooled + W λ=1, known targets": (
        "5 · опорная невязка + W,\nместо известно"
    ),
    "pooled + W λ=1, hidden targets": (
        "6 · опорная невязка + W,\nместо скрыто"
    ),
    "evaluations": "число вычислений критерия",
    "reached": "доля выборок,\nгде вычислен\nточный минимум",
    "covered": "масса π\nна вычисленных\nграфах",
    "distance": "рёбер различия\nмежду членами\nпопуляции",
    "distinct": "разных графов\nв популяции",
    "end": "в конце,\nмедиана",
    "weak": "полая точка: не все запуски",
    "unique": "доля выборок, где порождающий граф — единственный минимум",
    "price": "цена ребра, в единицах цены BIC",
    "steps": "шагов на цепь",
    "tv": "полная вариация до π, среднее",
    "floor": "точное семплирование",
    "probability": "точная вероятность ребра",
    "frequency": "частота ребра в выборке",
    "bin": "частота ребра",
    "truth share": "доля рёбер, которые есть\nв порождающем графе",
    "identity": "частота = вероятность",
    "size": "{}, {} узлов",
    "place known": "место интервенции известно",
    "place hidden": "место интервенции скрыто",
    "few edges": "полая точка: в интервале меньше {} рёбер",
    "sample_edges": "{}, выборка",
    "final_edges": "{}, последняя популяция",
    "last steps": "{},\n{} шагов на цепь",
    "known": "{} узлов · место интервенции известно",
    "hidden": "{} узлов · место интервенции скрыто",
    "gies": "GIES",
    "gnies": "GnIES",
    "ges, regime 0": "GES, режим 0",
    "pooled, place known": "опорная невязка, место известно",
    "regime, place hidden": "дисперсия по режимам, место скрыто",
    "regime, own shift, place hidden": (
        "дисперсия по режимам, свой сдвиг, место скрыто"
    ),
    "published": (
        "доля подвыборок, где точный минимум\n"
        "единственен и равен опубликованному графу"
    ),
    "cell main": "основная ячейка",
    "cell colours": "только цвета",
    "cell large": "больше строк",
    "cell channels": "оба канала датчиков",
    "cell": "{}: переменных {},\nопытов {}, строк {} / {}",
    "pc, all rows": "PC, все строки",
    "ges, all rows": "GES, все строки",
    "notears, all rows": "NOTEARS, все строки",
    "gies, known targets": "GIES, места известны",
    "igsp, known targets": "IGSP, места известны",
    "ut-igsp, regimes, targets withheld": "UT-IGSP, места не даны",
    "gnies, regimes, targets withheld": "GnIES, места не даны",
    "gnies-every, regimes, targets withheld": "GnIES, все узлы — цели",
    "panel nodes": "{} узлов · выборок {}",
    "true DAG": "доля выборок, где ответ — порождающий граф",
    "literature main": "алгоритм, по умолчанию",
    "literature second": "он же, настроен\n(«все узлы — цели»: цена ×2)",
    "pooled, place known main": "опорная, место известно,\nцена ×2",
    "pooled, place known second": "то же, цена ×1",
    "regime, place hidden main": "по режимам, место скрыто,\nцена ×2",
    "regime, place hidden second": "то же, цена ×1",
    "no stability term": "без слагаемого устойчивости W",
    "stability term": "со слагаемым устойчивости W",
    "doubled edge price": "без W, цена ребра ×2",
    "fitted edge price": "без W, подобранная цена ребра",
    "sindy tuned": "SINDy, настроен на других моделях",
    "sindy default": "SINDy по умолчанию",
    "MH T=0.3": "цепь при T = 0.3",
    "GA crossover": "алгоритм со скрещиванием",
    "GA diffusion, no effect tests": (
        "алгоритм диффузии,\nбез проверок эффектов"
    ),
    "collection": "вся коллекция",
    "recovered": "доля выборок, где восстановлен\nпорождающий граф",
    "search budget": "поиск при бюджете\nв четверть графов",
    "share of samples": "доля выборок",
    "samples n": "выборок {}",
    "exact minimum": "точный минимум",
    "group all": "все выборки ({})",
    "group synthetic": "синтетические ({})",
    "group lab": "из проектов ({})",
    "evaluated minimum": "вычислен точный минимум",
    "chose truth": "выбран порождающий граф",
    "pooled, variance by regime": "дисперсия по режимам",
    "pooled, variance by regime + γ=ln(m)/2": "по режимам, цена ×2",
    "pooled, variance by regime + W λ=1": "по режимам + W",
    "bodies": "тел в цепи: {} · систем {}",
    "selected": "доля систем, где выбран\nпорождающий граф",
    "condition": "условие",
    "search outcome": "полая точка: граф опорного поиска",
    "prior row": "{}, тел {}",
    "without prior": "без априорного распределения (выше)",
    "with prior": (
        "с априорным распределением, оценённым\n"
        "на другой половине систем (ниже)"
    ),
    "wave": "I. Физическое уравнение: волна с затуханием",
    "step": "шаг",
    "shown chain": "цепь, показанная сверху",
    "shown steps": "шаги, показанные сверху",
    "state extra": "ребро вне\nпорождающего графа",
    "state missing": "ребро порождающего графа,\nкоторого нет в состоянии",
    "other chains": "остальные цепи",
    "generating equations": "порождающие уравнения:",
    "best equations": "уравнения графа с наименьшими потерями:",
    "chain": "II. Цепочка из двух тел",
    "random graph": "III. Случайная линейная модель, 10 узлов",
    "tunnel graph": "IV. Световой туннель: опубликованный граф",
    "sharp": "постановка 1: распределение острое",
    "flat": "постановка 3: распределение размытое",
    "exact edges": "точное распределение π",
    "crossover edges": "алгоритм со скрещиванием,\nконечная популяция",
    "main graph": "основная ячейка, цена ×2",
    "channels graph": "оба канала датчиков, цена ×4",
    "true edge": "ребро порождающего графа",
    "published edge": "ребро опубликованного графа",
    "extra edge": "ребро, которого нет в порождающем графе (показано от 0.05)",
    "extra published": "ребро вне опубликованного графа (показано от 0.05)",
    "missing edge": "ребро порождающего графа, которого нет в ответе",
    "available edge": "допустимое ребро, которого нет в графе",
    "edge probability": "толщина линии — вероятность ребра",
    "edge frequency": "толщина линии — частота ребра",
    "edge share": "толщина линии — доля подвыборок",
}
ENGLISH = {
    "MH uniform": "chain, uniform proposal",
    "population MH": "population of chains",
    "GA crossover, tuned": "GA with crossover, tuned",
    "GA diffusion, tuned": "diffusion GA, tuned",
    "greedy, restarts": "greedy search",
    "MH lab 3 informed": "chain, informed proposal",
    "MH lab 3 informed, reversal 1": "chain, informed proposal",
    "MH T=0.5": "chain at T = 0.5",
    "MH T=0.1": "chain at T = 0.1",
    "MH all graphs, soft acyclicity": "chain over all digraphs",
    "MH locally balanced": "chain, locally balanced",
    "context": "other methods and variants",
    "observational": "observational",
    "pooled": "pooled",
    "regime": "regime variance",
    "observational + W λ=1": "observational + W",
    "pooled + W λ=1": "pooled + W",
    "regime + W λ=1": "regime variance + W",
    "pooled + γ=ln(m)/2": "pooled, price ×2",
    "regime + γ=ln(m)/2": "regime variance, price ×2",
    "base": "base",
    "rows 100/33": "rows 100 / 33",
    "rows 1000/333": "rows 1000 / 333",
    "2 random targets": "intervention in 2 nodes of 5",
    "1 random target": "intervention in 1 node of 5",
    "α=0.5": "strength α = 0.5",
    "α=2": "strength α = 2",
    "do": "do-intervention",
    "noise, hidden targets": "noise, targets hidden",
    "do, hidden targets": "do, targets hidden",
    "pooled + γ=ln(m)/2, known targets": (
        "1 · pooled, price ×2,\ntargets known"
    ),
    "regime + γ=ln(m)/2, hidden targets": (
        "2 · regime variance, price ×2,\ntargets hidden"
    ),
    "pooled + γ=ln(m)/2, 1 random target, known": (
        "3 · pooled, price ×2,\nintervention in 1 node"
    ),
    "observational + γ=ln(m)/2, known targets": (
        "4 · observational, price ×2,\ncriterion reads regime 0"
    ),
    "pooled + W λ=1, known targets": "5 · pooled + W,\ntargets known",
    "pooled + W λ=1, hidden targets": "6 · pooled + W,\ntargets hidden",
    "evaluations": "criterion evaluations",
    "reached": "share of datasets\nwith the exact\nminimum evaluated",
    "covered": "mass of π\non the evaluated\ngraphs",
    "distance": "edges in which\ntwo members\ndiffer",
    "distinct": "distinct graphs\nin the population",
    "end": "at the end,\nmedian",
    "weak": "hollow point: not all runs",
    "unique": (
        "share of datasets where the generating graph is the unique minimiser"
    ),
    "price": "price of an edge, in units of the BIC price",
    "steps": "steps per chain",
    "tv": "total variation to π, mean",
    "floor": "exact sampling",
    "probability": "exact probability of the edge",
    "frequency": "frequency of the edge in the sample",
    "bin": "frequency of the edge",
    "truth share": "share of edges that are\nin the generating graph",
    "identity": "frequency = probability",
    "size": "{}, {} nodes",
    "place known": "intervention targets known",
    "place hidden": "intervention targets hidden",
    "few edges": "hollow point: fewer than {} edges in the bin",
    "sample_edges": "{}, sample",
    "final_edges": "{}, final population",
    "last steps": "{},\n{} steps per chain",
    "known": "{} nodes · targets known",
    "hidden": "{} nodes · targets hidden",
    "gies": "GIES",
    "gnies": "GnIES",
    "ges, regime 0": "GES, regime 0",
    "pooled, place known": "pooled, targets known",
    "regime, place hidden": "regime variance, targets hidden",
    "regime, own shift, place hidden": (
        "regime variance, own shift, targets hidden"
    ),
    "published": (
        "share of subsamples where the exact minimiser\n"
        "is unique and equals the published graph"
    ),
    "cell main": "main cell",
    "cell colours": "colours only",
    "cell large": "more rows",
    "cell channels": "both channels of the sensors",
    "cell": "{}: {} variables,\n{} experiments, rows {} / {}",
    "pc, all rows": "PC, all rows",
    "ges, all rows": "GES, all rows",
    "notears, all rows": "NOTEARS, all rows",
    "gies, known targets": "GIES, targets known",
    "igsp, known targets": "IGSP, targets known",
    "ut-igsp, regimes, targets withheld": "UT-IGSP, targets withheld",
    "gnies, regimes, targets withheld": "GnIES, targets withheld",
    "gnies-every, regimes, targets withheld": "GnIES, every node a target",
    "panel nodes": "{} nodes · {} datasets",
    "true DAG": "share of datasets where the answer is the generating graph",
    "literature main": "algorithm, default",
    "literature second": (
        'the same, tuned\n("every node a target": price ×2)'
    ),
    "pooled, place known main": "pooled, targets known,\nprice ×2",
    "pooled, place known second": "the same, price ×1",
    "regime, place hidden main": "regime variance, targets hidden,\nprice ×2",
    "regime, place hidden second": "the same, price ×1",
    "no stability term": "without the stability term W",
    "stability term": "with the stability term W",
    "doubled edge price": "without W, edge price ×2",
    "fitted edge price": "without W, fitted edge price",
    "sindy tuned": "SINDy, tuned on the other models",
    "sindy default": "SINDy, defaults",
    "MH T=0.3": "chain at T = 0.3",
    "GA crossover": "GA with crossover",
    "GA diffusion, no effect tests": "diffusion GA,\nno effect tests",
    "collection": "whole collection",
    "recovered": "share of samples where the\ngenerating graph is recovered",
    "search budget": "search at a budget\nof a quarter of the graphs",
    "share of samples": "share of samples",
    "samples n": "{} samples",
    "exact minimum": "exact minimum",
    "group all": "all samples ({})",
    "group synthetic": "synthetic ({})",
    "group lab": "from projects ({})",
    "evaluated minimum": "exact minimum evaluated",
    "chose truth": "generating graph chosen",
    "pooled, variance by regime": "regime variance",
    "pooled, variance by regime + γ=ln(m)/2": "regime variance, price ×2",
    "pooled, variance by regime + W λ=1": "regime variance + W",
    "bodies": "bodies in the chain: {} · {} systems",
    "selected": "share of systems where the\ngenerating graph is selected",
    "condition": "condition",
    "search outcome": "hollow point: graph of the reference search",
    "prior row": "{}, bodies: {}",
    "without prior": "without the prior (upper)",
    "with prior": (
        "with the prior learnt\non the other half of the systems (lower)"
    ),
    "wave": "I. Physical equation: damped wave",
    "step": "step",
    "shown chain": "chain shown above",
    "shown steps": "steps shown above",
    "state extra": "edge outside the\ngenerating graph",
    "state missing": "edge of the generating graph\nmissing from this state",
    "other chains": "other chains",
    "generating equations": "generating equations:",
    "best equations": "equations of the lowest-loss graph:",
    "chain": "II. Lumped chain of two bodies",
    "random graph": "III. Random linear model, 10 nodes",
    "tunnel graph": "IV. Light tunnel: published graph",
    "sharp": "setting 1: sharp distribution",
    "flat": "setting 3: flat distribution",
    "exact edges": "exact distribution π",
    "crossover edges": "GA with crossover,\nfinal population",
    "main graph": "main cell, price ×2",
    "channels graph": "both channels of the sensors, price ×4",
    "true edge": "edge of the generating graph",
    "published edge": "edge of the published graph",
    "extra edge": "edge absent from the generating graph (shown from 0.05)",
    "extra published": "edge outside the published graph (shown from 0.05)",
    "missing edge": "edge of the generating graph missing from the answer",
    "available edge": "admissible edge absent from the graph",
    "edge probability": "line width: probability of the edge",
    "edge frequency": "line width: frequency of the edge",
    "edge share": "line width: share of subsamples",
}
LANGUAGES = {"ru": RUSSIAN, "en": ENGLISH}
LABELS = RUSSIAN.copy()


def set_language(language):
    """Choose Russian (``ru``) or English (``en``) for subsequent figures."""
    if language not in LANGUAGES:
        raise ValueError(f"Unknown figure language {language!r}")
    # Both companion modules import LABELS, so keep the same dictionary.
    LABELS.update(LANGUAGES[language])


def configure():
    """One quiet style: 9 pt text in the inks, a hairline solid grid and
    axes, 2 px lines."""
    plt.rcParams.update(
        {
            "figure.dpi": 110,
            "savefig.dpi": 200,
            "font.size": 9,
            "axes.titlesize": 9,
            "axes.titleweight": "normal",
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.titlecolor": INK,
            "axes.edgecolor": AXIS,
            "axes.linewidth": 0.6,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.axisbelow": True,
            "grid.color": GRID,
            "grid.linewidth": 0.6,
            "grid.linestyle": "-",
            "xtick.color": AXIS,
            "ytick.color": AXIS,
            "xtick.labelcolor": SECONDARY,
            "ytick.labelcolor": SECONDARY,
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "xtick.minor.visible": False,
            "lines.linewidth": LINE,
            "lines.markersize": MARKER,
            "legend.frameon": False,
            "pdf.fonttype": 42,
        }
    )


def save(figure, directory, name):
    """Write ``figure`` as ``name``.png at 200 dpi and ``name``.pdf into
    ``directory``; the paths written."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    paths = [directory / f"{name}.{suffix}" for suffix in ("png", "pdf")]
    for path in paths:
        figure.savefig(path, dpi=200)
    return paths


def _panels(rows, columns, height, **shared):
    """A figure of ``rows`` × ``columns`` panels in the style, ``height``
    inches per row and room below for the legend."""
    configure()
    return plt.subplots(
        rows,
        columns,
        figsize=(WIDTH, height * rows + 0.9),
        squeeze=False,
        layout="constrained",
        **shared,
    )


def _legend(figure, handles, labels, columns=3):
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=columns,
        handlelength=1.6,
        columnspacing=1.2,
    )


def _dashed(axis, x, y, *, gid):
    """A reference: dashed, thin, under the data."""
    return axis.plot(
        x,
        y,
        color=INK,
        linewidth=0.9,
        linestyle=(0, (4, 3)),
        zorder=1,
        gid=gid,
    )


def _dashed_handle(color=INK, marker=None):
    return Line2D(
        [],
        [],
        color=color,
        linewidth=0.9,
        linestyle=(0, (4, 3)),
        marker=marker,
        markersize=MARKER,
        markeredgecolor="white",
        markeredgewidth=0.8,
    )


def wilson(successes, runs):
    """The Wilson 95 % score interval of a share of ``successes`` among
    ``runs`` independent runs (``scipy.stats.binomtest``), NaN for none.
    It holds for a count of whole successes only."""
    if not runs:
        return np.nan, np.nan
    if not float(successes).is_integer():
        raise ValueError(f"{successes} successes is not a count")
    found = binomtest(int(successes), int(runs)).proportion_ci(0.95, "wilson")
    return found.low, found.high


def _reject(wrong, part, message, rows=None, axes=("dataset",)):
    """Raise ValueError at the first defect, using zero-based archive
    indices even when a summary uses only the given rows."""
    if np.any(wrong):
        indices = np.argwhere(wrong)[0]
        if rows is not None:
            indices[0] = rows[indices[0]]
        where = ", ".join(
            f"{name} {index}"
            for name, index in zip(axes, indices, strict=True)
        )
        raise ValueError(f"{part}, {where}: {message}")


def _check_outcomes(values, failed, part, rows=None, axes=("dataset",)):
    """Raise ValueError for a nonbinary outcome except NaN on a failed
    or refused run."""
    wrong = (values != 0) & (values != 1) & ~(failed & np.isnan(values))
    _reject(wrong, part, "a run has no outcome of 0 or 1", rows, axes)


def share(outcomes, failed, *, part="share", rows=None, axes=("dataset",)):
    """Return the success share, successes and runs, or (NaN, 0, 0).

    A failed run counts as a miss even if it holds a successful answer.
    A nonbinary or nonfinite outcome raises ValueError, except that a
    failed run may hold NaN.
    """
    outcomes = np.asarray(outcomes, dtype=float)
    failed = np.asarray(failed, dtype=bool)
    _check_outcomes(outcomes, failed, part, rows, axes)
    if not len(outcomes):
        return np.nan, 0, 0
    successes = int(np.count_nonzero((outcomes == 1) & ~failed))
    return successes / len(outcomes), successes, len(outcomes)


def _criteria_arrays(arrays, part):
    """Return expanded outcomes. Raise ValueError on a completed run
    with a nonbinary outcome or a nonfinite or nonpositive count."""
    ran = (
        (arrays["digest"] != "")[:, None]
        & ~arrays["skipped"]
        & ~arrays["failed"]
    )
    among = arrays["among"]
    axes = ("dataset", "criterion")
    _reject(
        ran & (among != 0) & (among != 1),
        part,
        "no binary among outcome",
        axes=axes,
    )
    counts = arrays["minimisers"]
    _reject(
        ran & (~np.isfinite(counts) | (counts < 1)),
        part,
        "invalid minimiser count",
        axes=axes,
    )
    return expanded(arrays)


def counted_share(arrays, rows, column, measure="unique", *, part="criteria"):
    """Return the share, successes, datasets and failures for a criterion.

    Count built datasets whose design the scorer accepted. As in
    ``share``, a nonbinary or nonfinite outcome raises ValueError unless
    it is NaN on a failed run.
    """
    counted = _share_rows(arrays, rows, column)
    failed = arrays["failed"][counted, column]
    values = arrays[measure][counted, column]
    source = f"{part}, criterion {column}, {measure}"
    result = share(values, failed, part=source, rows=counted)
    return (*result, int(failed.sum()))


def _check_search(*parts):
    """Raise ValueError for infinite values on successful runs or a
    violation of the table's checkpoint, reference or cap rules."""
    for arrays, record, config in parts:
        part = record.get("part", _target_label(config))
        ran = ~arrays["failed"]
        for name in ("reference", "log_relative"):
            _reject(
                ran.any(axis=1) & ~np.isfinite(arrays[name]),
                part,
                f"invalid {name}",
            )
        # Preserve the checkpoint index before the table checks reduce
        # each trace to a single flag per method and dataset.
        evaluations = arrays["measures"][
            ..., SEARCH_MEASURES.index("evaluations")
        ]
        reached = evaluations[..., None] >= config.marks
        for name in TRACE_AT_MARKS + POPULATION_AT_MARKS:
            if name not in arrays:
                continue
            values = arrays[name]
            population = name in POPULATION_AT_MARKS
            required = reached if population else True
            axes = ("dataset", "method", "checkpoint")
            _reject(
                ran[..., None]
                & (np.isinf(values) | (required & np.isnan(values))),
                part,
                f"invalid {name}",
                axes=axes,
            )
            if population:
                _reject(
                    ran[..., None] & ~reached & ~np.isnan(values),
                    part,
                    f"{name} at a checkpoint the run did not reach",
                    axes=axes,
                )
        for name in ("measures", "sample_edges", "final_edges"):
            axis = "measure" if name == "measures" else "edge"
            _reject(
                ran[..., None] & np.isinf(arrays[name]),
                part,
                f"infinite {name}",
                axes=("dataset", "method", axis),
            )
        _check_part(part, arrays, config)


def _column(config, name, part):
    names = [method.name for method in config.methods]
    if name not in names:
        raise ValueError(f"{part}: no method {name!r}")
    return names.index(name)


def _finished(arrays, column):
    """Datasets with an exact reference on which the run did not fail:
    where a reference failed, every method failed alike and the tables
    leave the dataset out."""
    valid = _reference_rows(arrays)
    return valid[~arrays["failed"][valid, column]]


def reached_shares(arrays, column, *, part="search"):
    """Return a ``share`` result per checkpoint for reaching the exact
    minimum on datasets with a reference (``experiment_search.reaches``).
    A nonfinite best loss on a completed run raises ValueError."""
    valid = _reference_rows(arrays)
    ran = _finished(arrays, column)
    _reject(
        ~np.isfinite(arrays["best"][ran, column]),
        f"{part}, method {column}",
        "invalid best loss",
        ran,
        ("dataset", "checkpoint"),
    )
    reached = np.array(
        [
            reaches(best, reference)
            for best, reference in zip(
                arrays["best"][valid, column], arrays["reference"][valid]
            )
        ]
    ).reshape(len(valid), -1)
    failed = arrays["failed"][valid, column]
    return [share(outcomes, failed) for outcomes in reached.T]


def covered_quartiles(arrays, column, *, part="search"):
    """Return quartiles of covered mass at each checkpoint and the number
    of completed runs. A nonfinite mass on such a run raises ValueError."""
    rows = _finished(arrays, column)
    values = arrays["covered"][rows, column]
    _reject(
        ~np.isfinite(values),
        f"{part}, method {column}",
        "invalid covered mass",
        rows,
        ("dataset", "checkpoint"),
    )
    if not len(values):
        return np.full((3, values.shape[1]), np.nan), 0
    return np.quantile(values, (0.25, 0.5, 0.75), axis=0), len(values)


def diversity_means(arrays, column, measure, *, part="search"):
    """Return the mean and run count at each checkpoint for ``measure``.

    As in ``experiment_tables._at_mark``, a run stopped by the cap has
    no population at later checkpoints. Infinite values or a population
    with only one of distinct count and distance raise ValueError.
    """
    rows = _finished(arrays, column)
    distinct = arrays["distinct"][rows, column]
    distance = arrays["distance"][rows, column]
    _reject(
        (np.isnan(distinct) != np.isnan(distance))
        | np.isinf(distinct)
        | np.isinf(distance),
        f"{part}, method {column}",
        "invalid population diversity",
        rows,
        ("dataset", "checkpoint"),
    )
    both = np.isfinite(distinct)
    values = arrays[measure][rows, column]
    counts = both.sum(axis=0)
    means = np.array(
        [
            values[both[:, mark], mark].mean() if count else np.nan
            for mark, count in enumerate(counts)
        ]
    )
    return means, counts


def final_diversity(arrays, config, column, *, part="search"):
    """Return the median final pairwise edge distance and its run count.

    Omit runs without a final distance. An infinite distance or a
    population inconsistent with its size raises ValueError.
    """
    rows = _finished(arrays, column)
    source = f"{part}, method {column}"
    try:
        values = _final_diversity(arrays, config, column, None, rows)
    except ValueError as problem:
        raise ValueError(f"{source}: {problem}") from problem
    _reject(np.isinf(values), source, "infinite final diversity", rows)
    known = np.isfinite(values)
    median = float(np.median(values[known])) if known.any() else np.nan
    return median, int(known.sum())


def _handle(key, marker=None, line=True):
    return Line2D(
        [],
        [],
        color=COLORS[key],
        marker=marker or MARKERS[key],
        markersize=MARKER,
        markeredgecolor="white",
        markeredgewidth=0.8,
        linewidth=LINE if line else 0,
    )


def _weak_handle():
    return Line2D(
        [],
        [],
        linestyle="none",
        marker="o",
        markersize=MARKER,
        markerfacecolor="white",
        markeredgecolor=SECONDARY,
        markeredgewidth=1.2,
    )


def _points(axis, x, values, runs, total, key, marker=None, color=None):
    """Markers of the series ``key``: filled where a point rests on all
    ``total`` runs of the series, hollow where it rests on fewer."""
    x, values, runs = np.asarray(x), np.asarray(values), np.asarray(runs)
    marker = marker or MARKERS[key]
    color = color or COLORS[key]
    whole = (runs > 0) & (runs >= np.asarray(total))
    weak = (runs > 0) & ~whole
    for where, face, edge, width in (
        (whole, color, "white", 0.8),
        (weak, "white", color, 1.2),
    ):
        if where.any():
            axis.plot(
                x[where],
                values[where],
                linestyle="none",
                color=color,
                marker=marker,
                markersize=MARKER,
                markerfacecolor=face,
                markeredgecolor=edge,
                markeredgewidth=width,
                zorder=4,
                gid=key,
            )


def _curve(axis, x, values, runs, total, key):
    """Draw the series and return (x, count) for each reduction or gap.

    Points with fewer than ``total`` observations are hollow. A failed
    run or an unreached checkpoint can reduce the count. Below half of
    ``total`` the line breaks, and a count of zero leaves no point.
    """
    values, runs = np.asarray(values, dtype=float), np.asarray(runs)
    joined = (runs > 0) & (runs >= total / 2)
    axis.plot(
        x,
        np.where(joined, values, np.nan),
        color=COLORS[key],
        linewidth=LINE,
        zorder=3,
        gid=key,
    )
    _points(axis, x, values, runs, total, key)
    return [
        (mark.item(), int(count))
        for mark, count in zip(np.asarray(x), runs)
        if count < total or not count
    ]


def _band(axis, x, low, high, key):
    axis.fill_between(
        x, low, high, color=COLORS[key], alpha=BAND, linewidth=0, gid=key
    )


def _marks_axis(axis, marks, room=None, end=False, every=1):
    """A log axis of the evaluations at the checkpoints, labelled at every
    ``every``-th of them back from the last, with ``room`` right of them
    for the values of the final population, labelled there when ``end``.
    Panels of one column keep the same room, so that their checkpoints
    stand above each other."""
    axis.set_xscale("log", base=2)
    ticks = list(marks)
    labels = [
        str(mark) if (len(marks) - 1 - index) % every == 0 else ""
        for index, mark in enumerate(marks)
    ]
    if end:
        ticks.append(room)
        labels.append(LABELS["end"])
    axis.set_xticks(ticks, labels)
    axis.minorticks_off()
    axis.set_xlim(marks[0] / 1.35, (room or marks[-1]) * 1.35)


# The series of the summary figure; greedy search keeps no population
# between its climbs, so it has no diversity row.
HIGHLIGHT = (
    "MH uniform",
    "population MH",
    "GA crossover, tuned",
    "GA diffusion, tuned",
    "greedy, restarts",
)
DIVERSE = HIGHLIGHT[:4]
# Where the values of the final population stand, in steps of the log2
# axis right of the last checkpoint.
END_STEP = 2**1.6


def _diversity(axis, loaded, measure, caption):
    """The diversity ``measure`` of the methods of ``DIVERSE`` over the
    checkpoints and, for the distance between members, the median of the
    final population at the right edge; the points on fewer runs and the
    medians go to ``caption``."""
    arrays, record, config = loaded
    setting = _target_label(config)
    part = record.get("part", setting)
    marks = np.asarray(config.marks)
    total = len(_reference_rows(arrays))
    drawn = {}
    for name in DIVERSE:
        column = _column(config, name, part)
        means, counts = diversity_means(arrays, column, measure, part=part)
        weak = _curve(axis, marks, means, counts, total, name)
        caption["points on fewer runs"] += [
            [setting, measure, name, mark, count, total]
            for mark, count in weak
        ]
        # A genetic algorithm keeps its members distinct, so two of them
        # with as many members draw one line, the later over the former.
        for other, values in drawn.items():
            if np.array_equal(values, means, equal_nan=True):
                caption["coinciding lines"].append(
                    [setting, measure, other, name]
                )
        drawn[name] = means
        if measure != "distance":
            continue
        median, known = final_diversity(arrays, config, column, part=part)
        _points(axis, [marks[-1] * END_STEP], [median], [known], total, name)
        caption["final diversity, median"].append(
            [setting, name, median, known, total]
        )


def highlight(sharp, flat):
    """F10, the summary: a genetic algorithm finds a minimum, the sampler
    keeps the distribution. Columns: a part of experiment 3 whose π is
    sharp and one whose π is flat, at the same size. Rows, over the
    checkpoints: (a) the share of datasets on which the method has
    evaluated a graph at the exact minimum, with the Wilson 95 % interval
    over the datasets as a band; (b) the mass of π on the graphs it has
    evaluated, median over the datasets with the quartiles as a band;
    (c) the mean number of edges in which two members of its population
    differ, and at the right edge the median for the final population.
    """
    _check_search(sharp, flat)
    configure()
    figure, axes = plt.subplots(
        3, 2, figsize=(WIDTH, 6.8), sharey="row", layout="constrained"
    )
    caption = {
        "settings": [],
        "datasets": [],
        "mode of π, median": [],
        "failed runs": [],
        "points on fewer runs": [],
        "coinciding lines": [],
        "final diversity, median": [],
    }
    for (top, middle, bottom), loaded in zip(axes.T, (sharp, flat)):
        arrays, record, config = loaded
        setting = _target_label(config)
        part = record.get("part", setting)
        marks = np.asarray(config.marks)
        end = marks[-1] * END_STEP
        valid = _reference_rows(arrays)
        caption["settings"].append(setting)
        caption["datasets"].append(len(valid))
        caption["mode of π, median"].append(
            float(np.median(np.exp(-arrays["log_relative"][valid])))
        )
        top.set_title(LABELS[setting])
        for name in HIGHLIGHT:
            column = _column(config, name, part)
            failed = int(arrays["failed"][valid, column].sum())
            if failed:
                caption["failed runs"].append([setting, name, failed])
            found = reached_shares(arrays, column, part=part)
            values = [value for value, _, _ in found]
            low, high = np.transpose([wilson(*item[1:]) for item in found])
            _band(top, marks, low, high, name)
            every = np.full(len(marks), len(valid))
            _curve(top, marks, values, every, len(valid), name)
            quartiles, runs = covered_quartiles(arrays, column, part=part)
            _band(middle, marks, quartiles[0], quartiles[2], name)
            every = np.full(len(marks), runs)
            weak = _curve(middle, marks, quartiles[1], every, len(valid), name)
            caption["points on fewer runs"] += [
                [setting, "covered", name, mark, count, len(valid)]
                for mark, count in weak
            ]
        _diversity(bottom, loaded, "distance", caption)
        for axis in (top, middle, bottom):
            _marks_axis(axis, marks, end, axis is bottom)
        for axis in (top, middle):
            axis.tick_params(labelbottom=False)
            axis.set_ylim(-0.03, 1.03)
        bottom.set_xlabel(LABELS["evaluations"])
    for axis, role in zip(axes[:, 0], ("reached", "covered", "distance")):
        axis.set_ylabel(LABELS[role])
    figure.legend(
        [_handle(name) for name in HIGHLIGHT] + [_weak_handle()],
        [LABELS[name] for name in HIGHLIGHT] + [LABELS["weak"]],
        loc="outside lower center",
        ncol=3,
        handlelength=1.6,
        columnspacing=1.2,
    )
    return figure, caption


# The methods drawn in colour where a part holds them; every other
# method of the part is a gray line of context.
COLOURED = (
    "MH uniform",
    "population MH",
    "GA crossover, tuned",
    "GA diffusion, tuned",
    "greedy, restarts",
    "MH lab 3 informed, reversal 1",
)


def search_budget(*parts):
    """F5: at equal numbers of criterion evaluations, which method reaches
    the exact minimum? One panel per part of experiment 3, in the order
    given, three to a row: over the checkpoints, the share of datasets
    whose best graph so far ties the exact minimum, with the Wilson 95 %
    interval over the datasets as a band for the methods in colour. A
    method that reads the effect tests beside a criterion that reads
    regime 0 alone carries the mark of the tables
    (``experiment_tables.EFFECTS_MARK``)."""
    _check_search(*parts)
    configure()
    rows = -(-len(parts) // 3)
    figure, axes = plt.subplots(
        rows,
        3,
        figsize=(WIDTH, 2.3 * rows + 0.9),
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    caption = {
        "settings": [],
        "datasets": [],
        "failed runs": [],
        "marked": [],
    }
    shown = []
    for axis, (arrays, record, config) in zip(axes.flat, parts):
        setting = _target_label(config)
        part = record.get("part", setting)
        marks = np.asarray(config.marks)
        valid = _reference_rows(arrays)
        caption["settings"].append(setting)
        caption["datasets"].append(len(valid))
        for column, method in enumerate(config.methods):
            failed = int(arrays["failed"][valid, column].sum())
            if failed:
                caption["failed runs"].append([setting, method.name, failed])
            label = _method_name(method, config)
            marked = label.endswith(EFFECTS_MARK)
            if marked:
                caption["marked"].append([setting, label])
            found = reached_shares(arrays, column, part=part)
            values = [value for value, _, _ in found]
            if method.name not in COLOURED:
                axis.plot(
                    marks, values, color=GRAY, linewidth=0.8, gid="context"
                )
                continue
            low, high = np.transpose([wilson(*item[1:]) for item in found])
            _band(axis, marks, low, high, method.name)
            every = np.full(len(marks), len(valid))
            _curve(axis, marks, values, every, len(valid), method.name)
            if method.name not in shown:
                shown.append(method.name)
            if marked:
                axis.annotate(
                    EFFECTS_MARK.strip(),
                    (marks[-1], values[-1]),
                    xytext=(6, 0),
                    textcoords="offset points",
                    va="center",
                    color=INK,
                )
        axis.set_title(LABELS[setting])
        _marks_axis(axis, marks, every=2)
        axis.set_ylim(-0.03, 1.03)
    for axis in axes.flat[len(parts) :]:
        axis.set_visible(False)
    # Under the middle panel, the label stands in the centre of the
    # figure and keeps clear of the legend below it.
    axes[-1, 1].set_xlabel(LABELS["evaluations"])
    figure.supylabel(LABELS["reached"].replace("\n", " "), fontsize=9)
    shown = [name for name in COLOURED if name in shown]
    figure.legend(
        [_handle(name) for name in shown]
        + [Line2D([], [], color=GRAY, linewidth=0.8)],
        [LABELS[name] for name in shown] + [LABELS["context"]],
        loc="outside lower center",
        ncol=3,
        handlelength=1.6,
        columnspacing=1.2,
    )
    return figure, caption


def population_diversity(*parts):
    """Return F6 and its caption data for each part of experiment 3.

    The top row shows the mean number of distinct graphs. The bottom
    shows mean pairwise edge distance, with the median final distance
    at the right. A point is hollow when fewer runs contribute than
    there are datasets with an exact reference. Below half that number
    the line breaks. Inconsistent traces or populations raise ValueError.
    """
    _check_search(*parts)
    configure()
    figure, axes = plt.subplots(
        2,
        len(parts),
        figsize=(WIDTH, 5.0),
        sharey="row",
        squeeze=False,
        layout="constrained",
    )
    caption = {
        "settings": [],
        "datasets": [],
        "members": [],
        "failed runs": [],
        "points on fewer runs": [],
        "coinciding lines": [],
        "final diversity, median": [],
    }
    for (top, bottom), loaded in zip(axes.T, parts):
        arrays, record, config = loaded
        setting = _target_label(config)
        part = record.get("part", setting)
        marks = np.asarray(config.marks)
        valid = _reference_rows(arrays)
        caption["settings"].append(setting)
        caption["datasets"].append(len(valid))
        for name in DIVERSE:
            column = _column(config, name, part)
            members = config.methods[column].members
            caption["members"].append([setting, name, members])
            failed = int(arrays["failed"][valid, column].sum())
            if failed:
                caption["failed runs"].append([setting, name, failed])
        _diversity(top, loaded, "distinct", caption)
        _diversity(bottom, loaded, "distance", caption)
        top.set_title(LABELS[setting])
        end = marks[-1] * END_STEP
        _marks_axis(top, marks, end)
        _marks_axis(bottom, marks, end, end=True)
        top.tick_params(labelbottom=False)
        bottom.set_xlabel(LABELS["evaluations"])
    axes[0, 0].set_ylabel(LABELS["distinct"])
    axes[1, 0].set_ylabel(LABELS["distance"])
    figure.legend(
        [_handle(name) for name in DIVERSE] + [_weak_handle()],
        [LABELS[name] for name in DIVERSE] + [LABELS["weak"]],
        loc="outside lower center",
        ncol=3,
        handlelength=1.6,
        columnspacing=1.2,
    )
    return figure, caption


# The criteria of F1, each likelihood with a price of an edge and with W,
# as the report compares them; the two "regime, own shift" criteria
# belong to the comparison with GnIES.
CONDITION_CRITERIA = (
    "observational",
    "observational + W λ=1",
    "pooled + γ=ln(m)/2",
    "pooled + W λ=1",
    "regime + γ=ln(m)/2",
    "regime + W λ=1",
)


def likelihood(criterion):
    """The likelihood a criterion is built on: rows of regime 0 alone,
    pooled rows, or a noise variance per regime."""
    options = criterion.options
    if options.noise == REGIME:
        return "regime"
    return "observational" if options.data == OBSERVATIONAL_DATA else "pooled"


def criterion_marker(criterion):
    """W is a diamond; a criterion without it has its likelihood's marker."""
    if criterion.options.stability_weight:
        return MARKERS["W"]
    return MARKERS[likelihood(criterion)]


def condition_shares(arrays, config, column, measure="unique", *, part="e1"):
    """For each condition of a part of experiment 1, ``counted_share`` of
    ``measure`` for the criterion in ``column`` and the datasets of the
    condition; ``arrays`` as ``experiment_criteria.expanded`` gives
    them."""
    found = []
    for condition in config.conditions:
        every = _condition_rows(arrays, config, condition.name)
        cell = counted_share(arrays, every, column, measure, part=part)
        found.append((*cell, len(every)))
    return found


def criteria_conditions(criteria):
    """F1: does the regime information in the likelihood decide whether
    the exact minimum is the generating graph, and what does W add? One
    panel per likelihood, a row per condition of experiment 1: the share
    of datasets on which the generating graph is the unique minimiser
    (``experiment_tables`` "the truth is the unique minimiser, by
    condition"), with the price of an edge above and W below, each with
    its Wilson 95 % interval over the datasets as a whisker."""
    configure()
    arrays, record, config = criteria
    part = record.get("part", "e1")
    arrays = _criteria_arrays(arrays, part)
    names = [criterion.name for criterion in config.criteria]
    missing = [name for name in CONDITION_CRITERIA if name not in names]
    if missing:
        raise ValueError(f"{part} has no criteria {missing}")
    chosen = [
        config.criteria[names.index(name)] for name in CONDITION_CRITERIA
    ]
    groups = list(dict.fromkeys(likelihood(item) for item in chosen))
    conditions = [condition.name for condition in config.conditions]
    figure, axes = plt.subplots(
        1,
        len(groups),
        figsize=(WIDTH, 4.4),
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    axes = axes[0]
    rows = np.arange(len(conditions))
    caption = {
        "conditions": conditions,
        "datasets": [],
        "fewer datasets": [],
        "failed runs": [],
    }
    weak = False
    for criterion in chosen:
        column = names.index(criterion.name)
        group = likelihood(criterion)
        axis = axes[groups.index(group)]
        found = condition_shares(arrays, config, column, part=part)
        values, successes, runs, failed, totals = map(np.array, zip(*found))
        caption["datasets"] = totals.tolist()
        low, high = np.transpose([wilson(*item[1:3]) for item in found])
        y = rows + (0.17 if criterion.options.stability_weight else -0.17)
        axis.hlines(
            y,
            low,
            high,
            color=COLORS[group],
            linewidth=0.9,
            gid=criterion.name,
        )
        _points(
            axis,
            values,
            y,
            runs,
            totals,
            criterion.name,
            criterion_marker(criterion),
            COLORS[group],
        )
        weak |= bool(np.any(runs < totals))
        for condition, count, total, lost in zip(
            conditions, runs, totals, failed
        ):
            if count < total:
                caption["fewer datasets"].append(
                    [criterion.name, condition, int(count), int(total)]
                )
            if lost:
                caption["failed runs"].append(
                    [criterion.name, condition, int(lost)]
                )
    for axis, group in zip(axes, groups):
        axis.set_title(LABELS[group])
        axis.set_xlim(-0.06, 1.06)
        axis.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
        axis.grid(axis="y", visible=False)
        axis.tick_params(axis="y", length=0)
    axes[0].set_yticks(rows, [LABELS[name] for name in conditions])
    axes[0].set_ylim(len(conditions) - 0.4, -0.6)
    axes[len(axes) // 2].set_xlabel(LABELS["unique"])
    handles = [
        _handle(likelihood(item), criterion_marker(item), line=False)
        for item in chosen
    ]
    labels = [LABELS[item.name] for item in chosen]
    if weak:
        handles.append(_weak_handle())
        labels.append(LABELS["weak"])
    # One column of the legend per panel: its price above, its W below.
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=len(groups),
        handlelength=1.6,
        columnspacing=1.6,
    )
    return figure, caption


# Prices of an edge that the axis of F2 labels; the others are ticks.
PRICE_TICKS = (0.25, 0.5, 1, 2, 4, 7)
# W is evaluated at the price the score itself charges.
W_PRICE = 1.0
LEVEL_GAP = 0.08
# Where a label of a reference level may stand: at the left or right edge
# of the panel, under or over its level, in points from that point.
LABEL_SPOTS = (
    (0, (3, -4.5), "left", "top"),
    (1, (-3, -4.5), "right", "top"),
    (0, (3, 4.5), "left", "bottom"),
    (1, (-3, 4.5), "right", "bottom"),
)


def _meets(box, axis, placed):
    """Does the display box ``box`` leave the panel ``axis``, or meet one
    of its lines or markers or one of the boxes ``placed``?"""
    inside = axis.get_window_extent()
    if not (
        inside.x0 <= box.x0
        and box.x1 <= inside.x1
        and inside.y0 <= box.y0
        and box.y1 <= inside.y1
    ):
        return True
    if any(box.overlaps(other) for other in placed):
        return True
    pixels = axis.figure.dpi / 72
    for line in axis.get_lines():
        if line.get_linestyle() == "None":
            points = line.get_transform().transform(line.get_xydata())
            grown = box.padded(line.get_markersize() * pixels / 2)
            if any(grown.contains(*point) for point in points):
                return True
            continue
        path = line.get_transform().transform_path(line.get_path())
        if path.cleaned(remove_nans=True).intersects_bbox(box, filled=False):
            return True
    for collection in axis.collections:
        if not isinstance(collection, LineCollection):
            continue
        transform = collection.get_transform()
        for path in collection.get_paths():
            if transform.transform_path(path).intersects_bbox(
                box, filled=False
            ):
                return True
    return False


def _level_labels(axis, levels):
    """Label reference levels, ``levels`` as (level, text), where the
    label stays in the panel and meets no line, marker or other label.
    Levels closer than ``LEVEL_GAP`` to a neighbour share one label under
    the lowest or over the highest of them, a line of text per drawn
    line in the order of the levels: side by side the texts would run
    across the panel into the data. Each label takes the first free spot
    of ``LABEL_SPOTS``; one that finds none stands at the first spot, and
    its texts are returned."""
    groups = []
    for level, text in sorted(levels, reverse=True):
        if groups and groups[-1][-1][0] - level < LEVEL_GAP:
            groups[-1].append((level, text))
        else:
            groups.append([(level, text)])
    placed, crowded = [], []
    for group in groups:
        lines = {}
        for level, text in group:
            lines.setdefault(level, []).append(text)
        spots = [
            (
                (x, group[-1][0] if up == "top" else group[0][0]),
                ("axes fraction", "data"),
                offset,
                across,
                up,
            )
            for x, offset, across, up in LABEL_SPOTS
        ]
        text = "\n".join(", ".join(names) for names in lines.values())
        if not _free_label(axis, text, spots, placed):
            crowded += [name for _, name in group]
    return crowded


def _free_label(axis, text, spots, placed):
    """Put ``text`` at the first of ``spots``, each (point, its
    coordinates, offset in points, horizontal and vertical alignment),
    where it stays in the panel and meets no line, marker or box of
    ``placed``, or else at the first spot; whether a spot was free. Its
    drawn box joins ``placed``, so call it once the layout is set."""
    renderer = axis.figure.canvas.get_renderer()

    def put(point, coordinates, offset, across, up):
        label = axis.annotate(
            text,
            point,
            xycoords=coordinates,
            xytext=offset,
            textcoords="offset points",
            ha=across,
            va=up,
            fontsize=8,
            color=INK,
        )
        return label, label.get_window_extent(renderer)

    for spot in spots:
        label, box = put(*spot)
        if not _meets(box, axis, placed):
            placed.append(box)
            return True
        label.remove()
    placed.append(put(*spots[0])[1])
    return False


def price_curve(*parts):
    """F2: is W more than a price per edge? One row per part of
    experiment 4, one column for its first condition, targets known, and
    one for the same rows with the targets hidden
    (``experiment_prices.hidden_pairs``). Against the total price of an
    edge in units of the BIC price: the share of datasets on which the
    exact minimum is the unique generating graph (``counted_share``, the
    rule of ``experiment_prices_tables._share``), a line per likelihood
    with the Wilson 95 % interval over the datasets as a band; the share with
    W, which is evaluated at the price the score charges, as a diamond
    there with its interval, and as a labelled dashed level, so that the
    price at which a line reaches it can be read off."""
    configure()
    figure, axes = plt.subplots(
        len(parts),
        2,
        figsize=(WIDTH, 2.05 * len(parts) + 0.8),
        sharex=True,
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    caption = {
        "panels": [],
        "datasets": [],
        "W level": [],
        "price nearest W, highest share": [],
        "failed runs": [],
        "fewer datasets": [],
        "labels over data": [],
    }
    weak, pending = False, []
    for row, (stored, record, config) in zip(axes, parts):
        nodes = config.conditions[0].nodes
        part = record.get("part", f"e4_n{nodes}")
        arrays = _criteria_arrays(stored, part)
        known, hidden = next(
            pair for pair in hidden_pairs(config.conditions) if pair[0] == 0
        )
        prices = np.asarray(config.multipliers, dtype=float)
        for axis, number, place in zip(
            row, (known, hidden), ("known", "hidden")
        ):
            condition = config.conditions[number].name
            every = _indexed_rows(arrays, number)
            caption["panels"].append(condition)
            caption["datasets"].append(len(every))
            axis.set_title(LABELS[place].format(nodes))
            axis.set_xscale("log", base=2)
            axis.set_xlim(prices[0] / 1.25, prices[-1] * 1.25)
            found = {
                name: counted_share(
                    arrays, every, _price_column(config, name), part=part
                )
                for score in config.scores
                for name in [
                    *(
                        price_name(score, price)
                        for price in config.multipliers
                    ),
                    stability_name(score),
                ]
            }
            for name, (_, _, runs, lost) in found.items():
                if lost:
                    caption["failed runs"].append([condition, name, lost])
                if runs < len(every):
                    caption["fewer datasets"].append(
                        [condition, name, runs, len(every)]
                    )
                    weak = True
            levels = []
            for score in config.scores:
                values, successes, runs, _ = map(
                    np.array,
                    zip(
                        *(
                            found[price_name(score, price)]
                            for price in config.multipliers
                        )
                    ),
                )
                low, high = np.transpose(
                    [wilson(*pair) for pair in zip(successes, runs)]
                )
                _band(axis, prices, low, high, score)
                _curve(axis, prices, values, runs, len(every), score)
                name = stability_name(score)
                level, successes, counted, _ = found[name]
                axis.axhline(
                    level,
                    color=COLORS[score],
                    linewidth=0.9,
                    linestyle=(0, (4, 3)),
                    zorder=1,
                    gid=name,
                )
                axis.vlines(
                    W_PRICE,
                    *wilson(successes, counted),
                    color=COLORS[score],
                    linewidth=0.9,
                    zorder=2,
                    gid=name,
                )
                _points(
                    axis,
                    [W_PRICE],
                    [level],
                    [counted],
                    len(every),
                    name,
                    MARKERS["W"],
                    COLORS[score],
                )
                levels.append((level, LABELS[name]))
                caption["W level"].append([condition, name, level])
                # Where a line never comes near its level, the nearest
                # price is any of its plateau: its highest share says so.
                caption["price nearest W, highest share"].append(
                    [
                        condition,
                        score,
                        _nearest(config.multipliers, values, level),
                        np.nanmax(values),
                    ]
                )
            pending.append((axis, levels))
            axis.set_xticks(
                PRICE_TICKS, [f"×{price:g}" for price in PRICE_TICKS]
            )
            axis.set_xticks(prices, [""] * len(prices), minor=True)
            axis.tick_params(which="minor", length=2)
            # Room over the shares for the labels of the levels near 1.
            axis.set_ylim(-0.03, 1.14)
            axis.set_yticks(np.linspace(0, 1, 6))
    axes[-1, 0].set_xlabel(LABELS["price"])
    axes[-1, 1].set_xlabel(LABELS["price"])
    figure.supylabel(LABELS["unique"], fontsize=9)
    # A column of the legend per likelihood: its line over its W.
    handles, labels = [], []
    for score in parts[0][2].scores:
        handles += [
            _handle(score),
            _dashed_handle(COLORS[score], MARKERS["W"]),
        ]
        labels += [LABELS[score], LABELS[stability_name(score)]]
    if weak:
        handles.append(_weak_handle())
        labels.append(LABELS["weak"])
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=len(parts[0][2].scores),
        handlelength=2.2,
        columnspacing=1.6,
    )
    # The labels are placed by their drawn size, once the layout is set.
    figure.canvas.draw()
    for axis, levels in pending:
        caption["labels over data"] += _level_labels(axis, levels)
    return figure, caption


def _sampling_rows(arrays, rows, part):
    """Return rows with an exact target. Raise ValueError if any sampler
    succeeded on a dataset without a finite target."""
    _reject(
        ~np.isfinite(arrays["exact_pick"][rows])
        & ~arrays["failed"][rows].all(axis=1),
        part,
        "missing exact target on a successful run",
        rows,
    )
    return _target_rows(arrays, rows)


def _sampler_summary(arrays, rows, number, measure, part):
    """Return means, medians and counts of completed runs by checkpoint.

    A nonfinite value raises ValueError except for a missing TV to π
    in a window with no DAGs.
    """
    at = SAMPLING_MEASURES.index(measure)
    ran = _sampler_rows(arrays, rows, number)
    values = arrays["measures"][ran, number, :, at]
    missing = ~np.isfinite(values)
    if measure == "tv_pi":
        # A soft sampler can keep no DAG in the checkpoint window.
        share_at = SAMPLING_MEASURES.index("dag_share")
        empty = arrays["measures"][ran, number, :, share_at] == 0
        missing &= ~(empty & np.isnan(values))
    _reject(
        missing,
        f"{part}, sampler {number}",
        f"invalid {measure}",
        ran,
        ("dataset", "checkpoint"),
    )
    found = [v[np.isfinite(v)] for v in values.T]
    return (
        np.array([v.mean() if len(v) else np.nan for v in found]),
        np.array([np.median(v) if len(v) else np.nan for v in found]),
        np.array([len(v) for v in found]),
    )


def exact_floor(arrays, rows, config, *, part="e2"):
    """Return mean expected TV, median and run count at each checkpoint
    for independent draws of the same size as the uniform MH sample.

    Raise ValueError if a completed run targeting π has a nonfinite
    floor or the floors disagree on a shared dataset. The summary uses
    the uniform MH runs because different samplers can fail.
    """
    at = SAMPLING_MEASURES.index("tv_floor")
    exact = np.array(
        [
            sampler.temperature == 1 and not sampler.all_graphs
            for sampler in config.samplers
        ]
    )
    # Keep the original sampler indices even when only some target π.
    floors = arrays["measures"][rows, :, :, at]
    valid = (~arrays["failed"][rows] & exact)[..., None]
    _reject(
        valid & ~np.isfinite(floors),
        part,
        "invalid tv_floor",
        rows,
        ("dataset", "sampler", "checkpoint"),
    )
    high = np.max(floors, axis=1, where=valid, initial=-np.inf)
    low = np.min(floors, axis=1, where=valid, initial=np.inf)
    _reject(
        high - low > 1e-12,
        part,
        "the samplers that target π keep unequal samples",
        rows,
        ("dataset", "checkpoint"),
    )
    uniform = [sampler.name for sampler in config.samplers].index("MH uniform")
    return _sampler_summary(arrays, rows, uniform, "tv_floor", part)


def sampler_exact(*parts):
    """F3: mean TV to π over DAGs across datasets with a value at each
    checkpoint. The dashed line gives the mean expected TV of independent
    sampling for the same number of draws as uniform MH."""
    panels = [
        (arrays, record.get("part", "e2"), config, number, criterion)
        for arrays, record, config in parts
        for number, criterion in enumerate(config.targets)
    ]
    figure, axes = _panels(-(-len(panels) // 2), 2, 2.3, sharey=True)
    caption = {
        "panels": [],
        "datasets": [],
        "failed runs": [],
        "points on fewer runs": [],
        "floor, median": [],
        "sampler medians": [],
        "labels over data": [],
    }
    shown, weak, floors = [], False, []
    for axis, (arrays, part, config, number, criterion) in zip(
        axes.flat, panels
    ):
        panel = f"{criterion.name}, {config.condition.name}"
        rows = _sampling_rows(
            arrays, np.flatnonzero(arrays["target"] == number), part
        )
        steps = np.asarray(config.checkpoints)
        caption["panels"].append(panel)
        caption["datasets"].append(len(rows))
        for column, sampler in enumerate(config.samplers):
            name = sampler.name
            lost = int(arrays["failed"][rows, column].sum())
            if lost:
                caption["failed runs"].append([panel, name, lost])
            means, medians, runs = _sampler_summary(
                arrays, rows, column, "tv_pi", part
            )
            caption["sampler medians"].append([panel, name, *medians])
            for step, count in _curve(
                axis, steps, means, runs, len(rows), name
            ):
                caption["points on fewer runs"].append(
                    [panel, name, step, count, len(rows)]
                )
                weak = True
            shown += [name] if name not in shown else []
        floor, medians, runs = exact_floor(arrays, rows, config, part=part)
        reduced = runs < len(rows)
        if reduced.any():
            _points(
                axis,
                steps[reduced],
                floor[reduced],
                runs[reduced],
                len(rows),
                "floor",
                marker="o",
                color=INK,
            )
            for step, count in zip(steps[reduced], runs[reduced]):
                caption["points on fewer runs"].append(
                    [panel, "floor", int(step), int(count), len(rows)]
                )
            weak = True
        _dashed(axis, steps, floor, gid="floor")
        floors.append((axis, panel, steps, floor))
        caption["floor, median"].append([panel, *medians])
        place = "hidden" if config.condition.hidden else "known"
        axis.set_title(
            f"{LABELS[criterion.name]}\n"
            f"{LABELS[place].format(config.condition.nodes)}"
        )
        _marks_axis(axis, steps)
        axis.set_yscale("log")
        axis.yaxis.set_major_formatter("{x:g}")
        axis.minorticks_off()
    for axis in axes.flat[len(panels) :]:
        axis.set_visible(False)
    # Room under the lowest floor for its label; a distance is at most 1.
    lowest = min(
        (v for *_, floor in floors for v in floor if v > 0), default=0.001
    )
    axes[0, 0].set_ylim(lowest / 5, 1.2)
    for axis in axes[-1]:
        axis.set_xlabel(LABELS["steps"])
    figure.supylabel(LABELS["tv"], fontsize=9)
    shown.sort(key=lambda name: COLORS[name] == GRAY)
    handles = [_handle(name) for name in shown] + [_dashed_handle()]
    labels = [LABELS[name] for name in shown] + [LABELS["floor"]]
    if weak:
        handles.append(_weak_handle())
        labels.append(LABELS["weak"])
    _legend(figure, handles, labels)
    figure.canvas.draw()
    for axis, panel, steps, floor in floors:
        if not np.isfinite(floor).any():
            continue
        spots = [
            ((steps[-1], floor[-1]), "data", (0, -5), "right", "top"),
            ((steps[0], floor[0]), "data", (0, -5), "left", "top"),
        ]
        if not _free_label(axis, LABELS["floor"], spots, []):
            caption["labels over data"].append(panel)
    return figure, caption


# The series of the reliability panels and the edge frequencies each is
# read from: the sampled graphs of a chain at T = 1; the final population
# of a genetic algorithm or of a cold chain, which searches.
RELIABILITY = (
    ("MH uniform", "sample_edges"),
    ("GA crossover, tuned", "final_edges"),
    ("GA diffusion, tuned", "final_edges"),
    ("MH T=0.1", "final_edges"),
)
# A bin with fewer edges than this is drawn hollow and, under half of it,
# not joined: its share swings by a few edges.
FEW_EDGES = 30


def edge_reliability(sampling, *parts):
    """F4: are edge frequencies probabilities? Left, for a part of
    experiment 2: the frequency of each edge among the DAGs that MH
    uniform kept by its last checkpoint against its exact probability
    under π for pooled + W with known targets, a point per edge and
    dataset over the runs that finished.
    Then a panel per part of experiment 3: in the ten bins of
    ``experiment_metrics.calibration``, the share of the edges whose
    frequency (``RELIABILITY``) falls in the bin that the generating graph
    holds, against their mean frequency, over the runs that finished, as
    the tables' calibration pools them; a bin of fewer than ``FEW_EDGES``
    edges is hollow. The diagonal, dashed and named in
    the legend, is where a frequency is a probability; in a corner its
    label would cover the points of a good sampler or the bins of an
    overconfident population. No interval: the edges of one dataset are
    not independent of each other."""
    _check_search(*parts)
    arrays, record, config = sampling
    part = record.get("part", "e2")
    target = "pooled + W λ=1"
    if config.condition.hidden:
        raise ValueError(f"{part}: edge reliability requires known targets")
    number = [item.name for item in config.targets].index(target)
    figure, axes = _panels(1, 1 + len(parts), 2.95)
    left, axes = axes[0, 0], axes[0, 1:]
    caption = {
        "points": [],
        "mean |frequency - probability|": [],
        "mean of dataset maxima of |frequency - probability|": [],
        "maximum |frequency - probability| over all points": [],
        "calibration: setting, method, edges, Brier, error": [],
        "edges per bin": [],
        "bins with few edges": [],
    }
    names = [sampler.name for sampler in config.samplers]
    column = names.index("MH uniform")
    rows = _sampling_rows(
        arrays, np.flatnonzero(arrays["target"] == number), part
    )
    rows = _sampler_rows(arrays, rows, column)
    exact = arrays["exact_marginals"][rows]
    frequency = arrays["edge_frequencies"][rows, column, -1]
    if not len(rows):
        raise ValueError(
            f"{part}: no successful uniform MH runs for pooled + W"
        )
    _reject(
        ~np.isfinite(exact) | ~np.isfinite(frequency),
        f"{part}, sampler {column}, checkpoint {len(config.checkpoints) - 1}",
        "invalid edge probability or frequency",
        rows,
        ("dataset", "edge"),
    )
    left.plot(
        exact.ravel(),
        frequency.ravel(),
        linestyle="none",
        marker=MARKERS["MH uniform"],
        markersize=2.2,
        markeredgewidth=0,
        alpha=0.3,
        color=COLORS["MH uniform"],
        gid="MH uniform",
    )
    gap = np.abs(frequency - exact)
    caption["points"].append(int(gap.size))
    caption["mean |frequency - probability|"].append(
        float(gap.mean(axis=1).mean())
    )
    # The table averages edge_error_max after taking one maximum per
    # dataset. The largest deviation visible in the scatter can be larger.
    caption["mean of dataset maxima of |frequency - probability|"].append(
        float(gap.max(axis=1).mean())
    )
    caption["maximum |frequency - probability| over all points"].append(
        float(gap.max())
    )
    left.set_title(
        LABELS["last steps"].format(
            LABELS["MH uniform"], config.checkpoints[-1]
        )
        + f"\n{LABELS[target]}\n{LABELS['place known']}"
    )
    left.set_xlabel(LABELS["probability"])
    left.set_ylabel(LABELS["frequency"])
    weak = False
    for axis, (arrays, record, config) in zip(axes, parts):
        setting = _target_label(config)
        part = record.get("part", setting)
        for name, source in RELIABILITY:
            column = _column(config, name, part)
            rows = _finished(arrays, column)
            frequencies = arrays[source][rows, column]
            found = calibration(frequencies, arrays["true_mask"][rows])
            used = found.counts > 0
            for x, count in _curve(
                axis,
                found.mean_probability[used],
                found.frequency[used],
                found.counts[used],
                FEW_EDGES,
                name,
            ):
                caption["bins with few edges"].append(
                    [setting, name, round(x, 3), count]
                )
                weak = True
            caption[
                "calibration: setting, method, edges, Brier, error"
            ].append(
                [
                    setting,
                    name,
                    int(found.size),
                    found.brier,
                    found.expected_error,
                ]
            )
            caption["edges per bin"].append(
                [setting, name, "/".join(map(str, found.counts))]
            )
        condition = config.condition
        place = "place hidden" if condition.hidden else "place known"
        axis.set_title(
            LABELS["size"].format(
                LABELS[config.criterion.name], condition.nodes
            )
            + f"\n{LABELS[place]}"
        )
        axis.set_xlabel(LABELS["bin"])
    axes[0].set_ylabel(LABELS["truth share"])
    for axis in (left, *axes):
        _dashed(axis, [0, 1], [0, 1], gid="diagonal")
        axis.set_xlim(-0.03, 1.03)
        axis.set_ylim(-0.03, 1.03)
        axis.set_aspect("equal")
    handles = [_handle(name) for name, _ in RELIABILITY] + [_dashed_handle()]
    labels = [
        LABELS[source].format(LABELS[name]) for name, source in RELIABILITY
    ]
    labels.append(LABELS["identity"])
    if weak:
        handles.append(_weak_handle())
        labels.append(LABELS["few edges"].format(FEW_EDGES))
    _legend(figure, handles, labels, columns=2)
    return figure, caption
