"""Run one experiment of the paper and print its tables.

    .venv/bin/python scripts/run_q1_experiment.py e1 [--quick]
        [--workers N] [--rerun] [--tables] [--part NAME ...]

e1: criteria without search; e2: samplers against the exact
distribution, on the criteria with W (part e2) and on those with the
doubled price of an edge, targets known (e2_priced) and hidden
(e2_hidden); e3: search at equal cost, one part per size of graph and
target; e3v2: its second version, with the genetic algorithms tuned on
datasets of their own (parts e3tune_*) and the samplers run with four
times the budget on 10 nodes with hidden targets; e3p: the second
version on the criteria with the doubled price in four settings, every
node intervened on with its place known or hidden, one random target,
and the observational score (tuning parts e3ptune_n<nodes>_<setting>,
evaluation parts e3p_n<nodes>_<setting>); e4: the price of an edge,
exact minima on the datasets of e1 (e4_n5) and of e3 (e4_n8, e4_n10),
with the multiplier tuned on the datasets of the literature baselines
(parts e4tune_*).
Every part of experiment 3 is measured against the exact landscape of
its criterion. Results go to results/q1 (results/q1/quick
with --quick) as <part>.npz and <part>.json; a part saved with the
current configuration and code is kept unless --rerun is given, and
--part runs only the named parts. A part whose configuration is read
from an earlier part runs only when that part is saved and current. The
tables are then computed from the saved parts and written to
<experiment>_tables.md and <experiment>_tables.json; a part not yet run
is left out and named. The tables of e4 also check it against e1 when e1
is saved and current. --tables only recomputes the tables.
"""

import argparse
import json
import time
from dataclasses import dataclass
from functools import partial
from pathlib import Path

from dagselect.experiment import MAX_WORKERS, is_current, load_part, run_part
from dagselect.experiment_criteria import CriteriaConfig, run_criteria
from dagselect.experiment_prices import (
    TUNING_DATASETS,
    do_version,
    prices_config,
    prices_tuning_config,
    run_prices,
)
from dagselect.experiment_prices_tables import prices_tables
from dagselect.experiment_sampling import (
    SamplingConfig,
    priced_sampling_config,
    run_sampling,
)
from dagselect.experiment_search import (
    PRICED_SETTINGS,
    evaluation_config,
    longer_config,
    priced_evaluation_config,
    priced_tuning_config,
    search_config,
    tuning_config,
)
from dagselect.experiment_search_task import run_search_experiment
from dagselect.experiment_tables import (
    as_dicts,
    criteria_tables,
    markdown,
    sampling_tables,
    search_tables,
    second_search_tables,
)

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "q1"
# Experiment 3: (nodes, budget of distinct graphs, datasets) per size.
SEARCH_SIZES = ((5, 1024, 100), (8, 4096, 100), (10, 8192, 100))
# The second version runs the samplers once more on this size, with hidden
# targets, where the truth beat everything found most often.
LONGER_SIZE = SEARCH_SIZES[-1]


@dataclass(frozen=True)
class Deferred:
    """A configuration built from the saved part ``needs``:
    ``build((arrays, config))``."""

    needs: str
    build: object


def _target(hidden):
    return "hidden" if hidden else "known"


def search_parts(sizes, **settings):
    """One part per size of graph and per target: targets known and
    hidden (noise interventions), the same datasets for both."""
    return [
        (
            f"e3_n{nodes}_{_target(hidden)}",
            search_config(
                nodes, budget, hidden, datasets=datasets, **settings
            ),
            run_search_experiment,
        )
        for nodes, budget, datasets in sizes
        for hidden in (False, True)
    ]


def second_parts(sizes, longer, tuning_datasets=None, **settings):
    """The tuning parts (e3tune_*), then the evaluation parts (e3v2_*),
    each configured with the setting its tuning part chose, then the
    samplers with four times the budget on the size ``longer``, hidden
    targets (e3v2_*_4x)."""
    tuning = {} if tuning_datasets is None else {"datasets": tuning_datasets}
    parts = []
    for nodes, budget, _ in sizes:
        for hidden in (False, True):
            parts.append(
                (
                    f"e3tune_n{nodes}_{_target(hidden)}",
                    tuning_config(nodes, budget, hidden, **tuning, **settings),
                    run_search_experiment,
                )
            )
    for nodes, budget, datasets in sizes:
        for hidden in (False, True):
            build = partial(
                evaluation_config,
                nodes,
                budget,
                hidden,
                datasets=datasets,
                **settings,
            )
            parts.append(
                (
                    f"e3v2_n{nodes}_{_target(hidden)}",
                    Deferred(f"e3tune_n{nodes}_{_target(hidden)}", build),
                    run_search_experiment,
                )
            )
    nodes, budget, datasets = longer
    parts.append(
        (
            f"e3v2_n{nodes}_hidden_4x",
            longer_config(nodes, budget, True, datasets=datasets, **settings),
            run_search_experiment,
        )
    )
    return parts


def priced_parts(sizes, tuning_datasets=None, **settings):
    """The second version on the criteria with the doubled price, in each
    setting of ``PRICED_SETTINGS``: the tuning parts
    (e3ptune_n<nodes>_<setting>), then the evaluation parts
    (e3p_n<nodes>_<setting>), each configured with the genetic algorithms
    its own tuning part chose."""
    tuning = {} if tuning_datasets is None else {"datasets": tuning_datasets}
    parts = []
    for nodes, budget, _ in sizes:
        for setting in PRICED_SETTINGS:
            parts.append(
                (
                    f"e3ptune_n{nodes}_{setting.name}",
                    priced_tuning_config(
                        nodes, budget, setting.name, **tuning, **settings
                    ),
                    run_search_experiment,
                )
            )
    for nodes, budget, datasets in sizes:
        for setting in PRICED_SETTINGS:
            build = partial(
                priced_evaluation_config,
                nodes,
                budget,
                setting.name,
                datasets=datasets,
                **settings,
            )
            parts.append(
                (
                    f"e3p_n{nodes}_{setting.name}",
                    Deferred(f"e3ptune_n{nodes}_{setting.name}", build),
                    run_search_experiment,
                )
            )
    return parts


def _priced_tables(loaded):
    """Split the parts of e3p by their role."""
    return second_search_tables(
        tuning={k: v for k, v in loaded.items() if k.startswith("e3ptune_")},
        evaluation={k: v for k, v in loaded.items() if k.startswith("e3p_")},
        longer={},
        settings=True,
    )


def sampling_parts(**settings):
    """Experiment 2: the criteria with W, then those with the doubled
    price with the targets known and hidden."""
    return [
        ("e2", SamplingConfig(**settings), run_sampling),
        ("e2_priced", priced_sampling_config(False, **settings), run_sampling),
        ("e2_hidden", priced_sampling_config(True, **settings), run_sampling),
    ]


def _sampling_tables(loaded):
    return [
        table
        for part, _, _ in sampling_parts()
        if part in loaded
        for table in sampling_tables(*loaded[part])
    ]


def _second_tables(loaded):
    """Split the parts of the second version by their role."""
    return second_search_tables(
        tuning={k: v for k, v in loaded.items() if k.startswith("e3tune_")},
        evaluation={
            k: v
            for k, v in loaded.items()
            if k.startswith("e3v2_") and not k.endswith("_4x")
        },
        longer={k: v for k, v in loaded.items() if k.endswith("_4x")},
    )


def price_parts(criteria, searches, tuning_datasets=TUNING_DATASETS):
    """Experiment 4: a tuning part per size (e4tune_n*) on the datasets of
    the literature baselines, then a part per size (e4_n*). Five nodes
    take the datasets and conditions of experiment 1, configured by
    ``criteria``; a larger size takes those of experiment 3, configured
    by the parts of ``searches`` with targets known and hidden, with noise
    and with do interventions."""
    base = criteria.conditions[0]
    known = tuple(c for c in criteria.conditions if not c.hidden)
    plans = [
        (base, criteria.seed, known, criteria.conditions, criteria.datasets)
    ]
    for _, config, _ in searches:
        noise = config.condition
        if noise.hidden or noise.nodes == base.nodes:
            continue
        (hidden,) = [
            other
            for _, other, _ in searches
            if other.condition.nodes == noise.nodes and other.condition.hidden
        ]
        if (config.seed, config.datasets) != (hidden.seed, hidden.datasets):
            raise ValueError("Known and hidden parts of E3 differ in data")
        plans.append(
            (
                noise,
                config.seed,
                (noise, do_version(noise)),
                (hidden.condition,),
                config.datasets,
            )
        )
    tuning, evaluation = [], []
    for first, seed, conditions, named, datasets in plans:
        tuning.append(
            (
                f"e4tune_n{first.nodes}",
                prices_tuning_config(first, tuning_datasets, named),
                run_prices,
            )
        )
        evaluation.append(
            (
                f"e4_n{first.nodes}",
                prices_config(seed, conditions, datasets, named),
                run_prices,
            )
        )
    return tuning + evaluation


def _price_tables(loaded):
    """Split the parts of experiment 4 by their role; the part of
    experiment 1, when loaded, is compared with it."""
    return prices_tables(
        tuning={k: v for k, v in loaded.items() if k.startswith("e4tune_")},
        evaluation={k: v for k, v in loaded.items() if k.startswith("e4_")},
        criteria=loaded.get("e1"),
    )


SEARCH_FULL = search_parts(SEARCH_SIZES)
SEARCH_QUICK = search_parts(((5, 64, 1), (6, 64, 1)), checkpoints=3)
# Each experiment lists its parts as (name, configuration, compute). The
# quick size runs every part and variant on the fewest datasets: it
# checks the whole path, as the tests do, and says nothing about the
# methods. "compared" names experiments whose parts the tables read
# besides the experiment's own, when they are saved and current.
EXPERIMENTS = {
    "e1": {
        "full": [("e1", CriteriaConfig(), run_criteria)],
        "quick": [("e1", CriteriaConfig(datasets=1), run_criteria)],
        "tables": lambda loaded: criteria_tables(*loaded["e1"]),
    },
    "e2": {
        "full": sampling_parts(),
        "quick": sampling_parts(datasets=1, checkpoints=(40, 80, 160)),
        "tables": _sampling_tables,
    },
    "e3": {
        "full": SEARCH_FULL,
        "quick": SEARCH_QUICK,
        "tables": search_tables,
    },
    "e3v2": {
        "full": second_parts(SEARCH_SIZES, LONGER_SIZE),
        "quick": second_parts(
            # The largest population of the grids, 100, must fit B.
            ((5, 128, 1), (6, 128, 1)),
            (6, 128, 1),
            tuning_datasets=1,
            checkpoints=3,
        ),
        "tables": _second_tables,
    },
    "e3p": {
        "full": priced_parts(SEARCH_SIZES),
        "quick": priced_parts(
            ((5, 128, 1), (6, 128, 1)), tuning_datasets=1, checkpoints=3
        ),
        "tables": _priced_tables,
    },
    "e4": {
        "full": price_parts(CriteriaConfig(), SEARCH_FULL),
        "quick": price_parts(CriteriaConfig(datasets=1), SEARCH_QUICK, 1),
        "tables": _price_tables,
        "compared": ("e1",),
    },
}


def configured(directory, part, config, configs, say):
    """The configuration of a part: a ``Deferred`` one is built from the
    saved part it needs, which must be current; None when it is not."""
    if not isinstance(config, Deferred):
        return config
    needed = configs.get(config.needs)
    if needed is None or not is_current(directory, config.needs, needed):
        say(f"{part} needs {config.needs} saved with the current code")
        return None
    arrays, _ = load_part(directory, config.needs, needed)
    return config.build((arrays, needed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", choices=sorted(EXPERIMENTS))
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--workers", type=int, default=MAX_WORKERS)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables", action="store_true")
    parser.add_argument("--part", action="append", default=[])
    args = parser.parse_args()
    experiment = EXPERIMENTS[args.experiment]
    parts = experiment["quick" if args.quick else "full"]
    unknown = set(args.part) - {part for part, _, _ in parts}
    if unknown:
        parser.error(f"no such part: {', '.join(sorted(unknown))}")
    directory = RESULTS / "quick" if args.quick else RESULTS
    start = time.perf_counter()

    def say(message):
        print(f"[{time.perf_counter() - start:6.0f} s] {message}", flush=True)

    configs = {}
    for part, config, compute in parts:
        config = configured(directory, part, config, configs, say)
        if config is None:
            continue
        configs[part] = config
        if args.tables or (args.part and part not in args.part):
            continue
        if is_current(directory, part, config) and not args.rerun:
            say(f"{part} is up to date; use --rerun to run it again")
            continue
        say(f"running {part}")
        _, record = run_part(
            directory, part, config, compute, args.workers, say
        )
        say(
            f"{part}: {record['wall_seconds']:.0f} s, "
            f"{len(record['failures'])} failures"
        )
    loaded, missing = {}, []
    for part, _, _ in parts:
        if part in configs and (directory / f"{part}.json").exists():
            config = configs[part]
            loaded[part] = (*load_part(directory, part, config), config)
        else:
            missing.append(part)
    if missing:
        say(f"not run yet, left out of the tables: {', '.join(missing)}")
    if not loaded:
        return
    compared = {}
    for other in experiment.get("compared", ()):
        for part, config, _ in EXPERIMENTS[other][
            "quick" if args.quick else "full"
        ]:
            if is_current(directory, part, config):
                compared[part] = (*load_part(directory, part, config), config)
            else:
                say(
                    f"{part} is not saved with the current code; the tables "
                    "leave out the comparison with it"
                )
    tables = experiment["tables"]({**compared, **loaded})
    text = "\n".join(markdown(table) for table in tables)
    name = args.experiment
    (directory / f"{name}_tables.md").write_text(text, encoding="utf-8")
    (directory / f"{name}_tables.json").write_text(
        json.dumps(as_dicts(tables), indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(text)
    failures = sum(len(record["failures"]) for _, record, _ in loaded.values())
    if failures:
        raise SystemExit(f"{failures} failures; see the table of failures")


if __name__ == "__main__":
    main()
