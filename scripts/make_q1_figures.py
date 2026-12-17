"""Draw the figures of the paper from its stored parts and print the
numbers their captions need.

    .venv/bin/python scripts/make_q1_figures.py [--only FIGURE] [--language en]

Each figure takes the parts named in ``FIGURES``. As in the table
scripts, tuning parts supply the settings chosen on tuning data.
The light tunnel parts pin the recordings in DAGSELECT_CHAMBERS_DIR.
The figures compute baseline shares from the parts. When present, the
two JSON tables cross-check those shares and their failure counts.

Missing, incomplete or stale parts and inconsistent tables stop the
run. The Russian figures go to results/q1/figures as PNG and PDF.
Use --language en for English figures in results/q1/figures/en.
Use --report for the four Russian PNGs with standalone labels in
results/q1/report_figures.
"""

import argparse
import json
import sys
from contextlib import contextmanager, nullcontext
from dataclasses import dataclass, make_dataclass
from functools import partial
from io import BytesIO
from pathlib import Path
from textwrap import fill

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402

# The project and the paper's script, which configures its own parts.
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

import run_q1_chambers  # noqa: E402
import run_q1_lumped  # noqa: E402
from run_q1_experiment import EXPERIMENTS, RESULTS, Deferred  # noqa: E402

from dagselect import (  # noqa: E402
    baselines_equations,
    plots,
    plots_families,
    plots_graphs,
)
from dagselect.experiment import (  # noqa: E402
    _changes,
    _file_sha256,
    fingerprint,
    load_part,
)
from dagselect.experiment_chambers import (  # noqa: E402
    data_directory,
    price_cells,
)
from dagselect.experiment_chambers_shift import shift_part  # noqa: E402
from dagselect.experiment_equations import equations_config  # noqa: E402
from dagselect.experiment_equations_criteria import (  # noqa: E402
    criteria_config as equations_criteria_config,
)
from dagselect.experiment_examples import TraceConfig  # noqa: E402

OUTPUT = RESULTS / "figures"
REPORT_FIGURES = (
    "sampler_exact",
    "search_budget_n10",
    "search_budget_n8",
    "equations",
)
# Family II keeps its parts in a folder of its own; they are named here
# with it, "lumped/lumped_exact", and found by that path.
LUMPED = "lumped"
# scripts/run_q1_equations.py builds the configurations of its two parts
# in its main(): every base sample in the first, eight samples per
# stratum in the second. A part saved under other settings is stale.
EQUATIONS_PER_STRATUM = 8


@dataclass(frozen=True)
class Part:
    """The configuration of a stored part and the script that builds it."""

    config: object
    runner: str = "scripts/run_q1_experiment.py"


@dataclass(frozen=True)
class Later:
    """A configuration built when its part is first loaded: those of the
    light tunnel need the files of the recording, which a figure without
    them should not."""

    build: object


# The fitting environment supplied the recorded settings. Its tables
# are optional because the parts contain the outcomes of every run.
RECORDED = "recorded"
TABLES = "tables"


def recorded_config(record):
    """The configuration that the record of a part states, as
    ``experiment.load_part`` checks the part against it: a frozen
    dataclass of its fields with the sources the record hashed, so that
    the fingerprint changes with the code and the library versions."""
    configuration = record["configuration"]
    recorded = make_dataclass(
        "Recorded",
        list(configuration),
        namespace={"sources": tuple(record["sources"])},
        frozen=True,
    )
    return recorded(**configuration)


def _chambers_config(part):
    """The configuration of a part of the light tunnel as
    scripts/run_q1_chambers.py builds it."""
    configs = {
        name: config
        for name, config, _ in run_q1_chambers.parts(
            False, data_directory(None), None
        )
    }
    return configs[part]


def trace_config(criteria):
    """Return the configuration for the wave drawn in graph_examples.

    The selected collection row and its digest pin the choice. A missing
    wave raises ValueError before any chain starts.
    """
    arrays, config = criteria
    i, *_ = plots_graphs._wave(
        (arrays, {"part": "equations_criteria"}, config)
    )
    return TraceConfig(
        row=int(arrays["row"][i]),
        rows_digest=str(arrays["rows_digest"][i]),
        collection=config.collection,
        collection_sha256=config.collection_sha256,
    )


def family_parts():
    """Return the parts of the four families with their build commands."""
    found = {}
    baselines = "scripts/run_q1_baselines.py"
    equations = "scripts/run_q1_equations.py"
    for cell in price_cells():
        for part in (
            run_q1_chambers.price_part(cell, False),
            shift_part(cell),
        ):
            found[part] = Part(
                Later(partial(_chambers_config, part)),
                "scripts/run_q1_chambers.py",
            )
        found[f"baselines_chambers_{cell.key}"] = Part(
            RECORDED, f"{baselines} --family chambers"
        )
    found["equations_criteria"] = Part(
        Later(partial(equations_criteria_config, bases=None)), equations
    )
    found["chain_trace"] = Part(
        Deferred("equations_criteria", trace_config),
        "scripts/run_q1_examples.py --trace-only",
    )
    found["equations"] = Part(
        Later(partial(equations_config, per_stratum=EQUATIONS_PER_STRATUM)),
        equations,
    )
    for name, config, _, _ in run_q1_lumped.parts(False):
        found[f"{LUMPED}/{name}"] = Part(
            Later(config) if callable(config) else config,
            "scripts/run_q1_lumped.py",
        )
    for part in ("baselines_e1", "baselines_e3_n8", "baselines_e3_n10"):
        found[part] = Part(RECORDED, baselines)
    found["baselines_equations"] = Part(
        RECORDED, f"{baselines} --family equations"
    )
    found["baselines_tables"] = Part(TABLES, f"{baselines} --tables")
    found["baselines_equations_tables"] = Part(
        TABLES, f"{baselines} --family equations --tables"
    )
    return found


def _tunnel(cell):
    """The parts of F11 on one cell: its prices, its shifts and the
    literature baselines."""
    return (
        run_q1_chambers.price_part(cell, False),
        shift_part(cell),
        f"baselines_chambers_{cell.key}",
    )


# Each figure: the function that draws it and the parts it takes, in
# the order of its arguments.
SETTINGS = (
    "e3p_n{}_known",
    "e3p_n{}_hidden",
    "e3p_n{}_single",
    "e3p_n{}_observational",
    "e3v2_n{}_known",
    "e3v2_n{}_hidden",
)
FIGURES = {
    "graph_examples": (
        plots_graphs.graph_examples,
        (
            "equations_criteria",
            f"{LUMPED}/lumped_collection",
            "e3p_n10_known",
            "chambers_prices_main",
        ),
    ),
    "chain_trace": (plots_graphs.chain_trace, ("chain_trace",)),
    "sampled_graphs": (
        plots_graphs.sampled_graphs,
        ("e3p_n10_known", "e3p_n10_single"),
    ),
    "highlight": (plots.highlight, ("e3p_n10_known", "e3p_n10_single")),
    "search_budget_n10": (
        plots.search_budget,
        tuple(part.format(10) for part in SETTINGS),
    ),
    "search_budget_n8": (
        plots.search_budget,
        tuple(part.format(8) for part in SETTINGS),
    ),
    "population_diversity": (
        plots.population_diversity,
        ("e3p_n10_known", "e3p_n10_single"),
    ),
    "criteria_conditions": (plots.criteria_conditions, ("e1",)),
    "price_curve": (plots.price_curve, ("e4_n5", "e4_n8", "e4_n10")),
    "sampler_exact": (plots.sampler_exact, ("e2", "e2_priced", "e2_hidden")),
    "edge_reliability": (
        plots.edge_reliability,
        ("e2", "e3v2_n8_known", "e3v2_n8_hidden"),
    ),
    "chambers_graph": (
        plots_graphs.chambers_graph,
        ("chambers_prices_main", "chambers_prices_channels"),
    ),
    "chambers_price": (
        plots_families.chambers_price,
        tuple(part for cell in price_cells() for part in _tunnel(cell)),
    ),
    "baselines": (
        plots_families.baselines,
        (
            "baselines_e1",
            "baselines_e3_n8",
            "baselines_e3_n10",
            "e4_n5",
            "e4_n8",
            "e4_n10",
            "baselines_tables",
        ),
    ),
    "equations": (
        plots_families.equations,
        (
            "equations_criteria",
            "equations",
            "baselines_equations",
            "baselines_equations_tables",
        ),
    ),
    "lumped_selection": (
        plots_families.lumped_selection,
        (f"{LUMPED}/lumped_exact", f"{LUMPED}/lumped_criteria"),
    ),
    "lumped_prior": (plots_families.lumped_prior, (f"{LUMPED}/lumped_prior",)),
}


class Parts:
    """Load each part once and return its arrays, named record and config.

    The literature baselines take settings and package versions from
    their records. SINDy takes only the package versions. A missing
    optional table returns None. A missing part, incomplete archive or
    mismatch with its digest or fingerprint raises SystemExit.
    """

    def __init__(self, directory):
        self.directory = Path(directory)
        available = {}
        every = [
            (part, Part(config))
            for experiment in EXPERIMENTS.values()
            for part, config, _ in experiment["full"]
        ]
        for part, description in every + list(family_parts().items()):
            if available.setdefault(part, description) != description:
                raise ValueError(f"{part} is configured twice")
        # A figure also needs the tuning datasets of a deferred part.
        self.declared = {}
        pending = [name for _, names in FIGURES.values() for name in names]
        while pending:
            name = pending.pop()
            if name in self.declared:
                continue
            self.declared[name] = available[name]
            config = available[name].config
            if isinstance(config, Deferred):
                pending.append(config.needs)
        self.loaded = {}

    def __getitem__(self, part):
        if part not in self.loaded:
            self.loaded[part] = self._load(part)
        return self.loaded[part]

    def _config(self, part, record):
        config = self.declared[part].config
        if isinstance(config, Deferred):
            arrays, _, needed = self[config.needs]
            config = config.build((arrays, needed))
        elif isinstance(config, Later):
            config = config.build()
        elif part == "baselines_equations":
            # Only the fitting environment knows the package versions.
            packages = record["configuration"]["packages"]
            config = baselines_equations.sindy_config(
                packages=tuple(map(tuple, packages))
            )
        elif config is RECORDED:
            config = recorded_config(record)
        return config

    def _load(self, part):
        if part not in self.declared:
            raise SystemExit(f"{part}: no such part of the experiments")
        arrays_path = self.directory / f"{part}.npz"
        record_path = self.directory / f"{part}.json"
        description = self.declared[part]
        if description.config is TABLES:
            if not record_path.exists():
                return None
            return json.loads(record_path.read_text(encoding="utf-8"))
        if not (arrays_path.exists() and record_path.exists()):
            raise SystemExit(
                f"{part}: not saved in {self.directory}; "
                f"run {description.runner}"
            )
        record = json.loads(record_path.read_text(encoding="utf-8"))
        config = self._config(part, record)
        stamp = fingerprint(config)
        fields = ("configuration", "versions", "sources")
        # A package version copied from the record agrees with itself
        # even when the fingerprint no longer matches.
        if (
            part == "baselines_equations"
            and record.get("fingerprint") != stamp.digest
            and all(record.get(key) == getattr(stamp, key) for key in fields)
        ):
            raise SystemExit(
                f"{part}: stale fingerprint with recorded "
                f"configuration.packages {config.packages}"
            )
        # A damaged archive takes precedence over a stale configuration.
        if record.get("fingerprint") != stamp.digest and record.get(
            "archive_sha256"
        ) == _file_sha256(arrays_path):
            changed = ", ".join(_changes(record, stamp)) or "the code"
            raise SystemExit(
                f"{part}: {arrays_path} is stale: {changed} changed since "
                f"the run. Rerun {description.runner}"
            )
        try:
            arrays, record = load_part(self.directory, part, config)
        except ValueError as problem:
            raise SystemExit(f"{part}: {problem}") from None
        # The digest pins the configuration used to load the archive.
        # Its readable copy must describe the same columns and sources.
        for key in fields:
            if record.get(key) != getattr(stamp, key):
                raise SystemExit(
                    f"{part}: {key} disagrees with the fingerprint"
                )
        return arrays, {**record, "part": part}, config


@contextmanager
def report_labels():
    """Restore the caller's labels after rendering the Russian report."""
    previous = plots.LABELS.copy()
    try:
        plots.set_language("ru")
        for method in ("MH lab 3 informed", "MH lab 3 informed, reversal 1"):
            plots.LABELS[method] = "цепь, взвешенные ходы"
        plots.LABELS["group lab"] = "ещё 9 моделей ({})"
        yield
    finally:
        # The plotting modules share this dictionary by reference.
        plots.LABELS.clear()
        plots.LABELS.update(previous)


def draw_figure(name, parts):
    """Return the figure and caption, propagating errors from its parts."""
    draw, needed = FIGURES[name]
    return draw(*(parts[part] for part in needed))


def _shorten(items, limit):
    """Keep both ends of a long series, counting the omitted entries."""
    if limit is None or len(items) <= limit:
        return items
    return [
        *items[: limit - 2],
        f"… ({len(items) - limit} omitted)",
        *items[-2:],
    ]


def _text(value, limit=None):
    if isinstance(value, float):
        return f"{value:.3f}"
    if isinstance(value, (list, tuple)):
        items = _shorten(value, limit)
        return "[" + ", ".join(_text(item, limit) for item in items) + "]"
    return str(value)


def print_caption(name, paths, caption, *, limit=None, report=False):
    """Print the caption fields and optional output paths, one row per line."""

    def render(value):
        text = _text(value, limit)
        if report:
            return text.replace("MH lab 3 informed", "MH informed")
        return text

    print(
        f"{name}: {', '.join(str(path) for path in paths)}" if paths else name
    )
    for key, value in caption.items():
        key = render(key)
        rows = (
            isinstance(value, list)
            and value
            and all(isinstance(item, list) for item in value)
        )
        if rows:
            print(f"  {key}:")
            for item in _shorten(value, limit):
                if isinstance(item, list):
                    item = " | ".join(render(entry) for entry in item)
                line = f"    {item}"
                print(
                    fill(line, 88, subsequent_indent="      ")
                    if limit
                    else line
                )
        else:
            line = f"  {key}: {render(value)}"
            print(fill(line, 88, subsequent_indent="    ") if limit else line)


def show_figure(name, parts):
    """Display a fresh drawing and a compact caption in a notebook cell."""
    from IPython.display import Image, display

    with report_labels():
        figure, caption = draw_figure(name, parts)
        try:
            # Agg has no inline hook. Render the same pixels as the PNG.
            with BytesIO() as data:
                figure.savefig(data, format="png", dpi=200)
                display(Image(data=data.getvalue(), retina=True))
        finally:
            plt.close(figure)
    print_caption(name, (), caption, limit=8, report=True)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--only", choices=sorted(FIGURES))
    parser.add_argument("--language", choices=plots.LANGUAGES, default="ru")
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    if args.report:
        if args.language != "ru" or (
            args.only and args.only not in REPORT_FIGURES
        ):
            parser.error("--report supports only Russian report figures")
        output = RESULTS / "report_figures"
        names = REPORT_FIGURES
    else:
        plots.set_language(args.language)
        output = OUTPUT if args.language == "ru" else OUTPUT / args.language
        names = FIGURES
    if args.only:
        names = (args.only,)
    parts = Parts(RESULTS)
    # Every part is loaded before the first figure is drawn: a missing
    # one stops the run before it leaves a half-updated set of figures.
    for name in names:
        for part in FIGURES[name][1]:
            parts[part]
    with report_labels() if args.report else nullcontext():
        for name in names:
            figure, caption = draw_figure(name, parts)
            if args.report:
                output.mkdir(parents=True, exist_ok=True)
                paths = [output / f"{name}.png"]
                figure.savefig(paths[0], dpi=200)
            else:
                paths = plots.save(figure, output, name)
            plt.close(figure)
            print_caption(
                name,
                [path.relative_to(ROOT) for path in paths],
                caption,
                report=args.report,
            )


if __name__ == "__main__":
    main()
