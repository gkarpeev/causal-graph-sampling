"""Run family IV, the light tunnel of the causal chambers, print tables.

    .venv/bin/python -I scripts/run_q1_chambers.py [--data DIR] [--quick]
        [--workers N] [--rerun] [--tables] [--part NAME ...]

DIR is the directory of the extracted files that
scripts/fetch_q1_chambers.py wrote (TARGET/lt_interventions_standard_v1),
by default the one that DAGSELECT_CHAMBERS_DIR names. The files stay
outside the repository; a part pins the sha256 of their list in the
manifest. Part 1, a part per cell (chambers_main, chambers_colours,
chambers_large, chambers_channels): the exact minimum of every criterion
on every subsample. Part 4, two parts per cell of
``experiment_chambers.PRICE_CELLS`` (chambers_prices_tune_<cell> on the
tuning subsamples, chambers_prices_<cell> on the subsamples of part 1):
the exact minimum of every likelihood at every price of an edge and with
W. Part 5, a part per cell of ``PRICE_CELLS`` (chambers_shift_<cell>, on
the subsamples of part 1): the regime likelihood with the targets hidden
under the shared and the own shift of each regime, its local scores and
its exact minimum at every price, and the moments of every regime; its
shared shift must repeat part 4 of the cell, which the tables check.
Part 2 (chambers_search): the search methods on the first subsamples
of the main cell, the genetic algorithms with the settings that the
second version of experiment 3 tuned at five nodes
(results/q1/e3tune_n5_known and _hidden, which must be current to run
parts 2 and 3; otherwise both are left out of the tables). Part 3
(chambers_gibbs): on the subsamples of part 2, the distribution pi that
its samplers target, weighed over every DAG, and the samplers once more
with each chain kept apart. The results go to results/q1 as <part>.npz
and <part>.json, the tables to chambers_tables.md and
chambers_tables.json; --quick takes two subsamples per part and a budget
of 256 graphs, into results/q1/quick. A part saved with the current
configuration, code and files is kept unless --rerun is given; --part
runs only the named parts; a part not yet run is left out of the tables
and named, and a part saved with other code stops the tables. --tables
only recomputes the tables.
"""

import argparse
import json
import sys
import time
from functools import partial
from pathlib import Path

# The environment installs the package of the repository; a copy of the
# tree must run its own code and write its own results.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import dagselect  # noqa: E402
from dagselect.experiment import is_current, load_part, run_part  # noqa: E402
from dagselect.experiment_chambers import (  # noqa: E402
    CELLS,
    criteria_config,
    data_directory,
    price_cells,
    price_config,
    run_criteria,
    run_prices,
    run_search,
    search_config,
    search_plans,
)
from dagselect.experiment_chambers_gibbs import (  # noqa: E402
    GibbsConfig,
    run_gibbs,
)
from dagselect.experiment_chambers_shift import (  # noqa: E402
    run_shifts,
    shift_config,
    shift_part,
)
from dagselect.experiment_chambers_tables import chambers_tables  # noqa: E402
from dagselect.experiment_search import (  # noqa: E402
    tuned_methods,
    tuning_config,
)
from dagselect.experiment_tables import as_dicts, markdown  # noqa: E402

if Path(dagselect.__file__).resolve().parent != ROOT / "src" / "dagselect":
    raise SystemExit(f"dagselect is imported from {dagselect.__file__}")
RESULTS = ROOT / "results" / "q1"
SEARCH_PART = "chambers_search"
GIBBS_PART = "chambers_gibbs"
# The tuning parts of the second version of experiment 3 at five nodes,
# as scripts/run_q1_experiment.py names and configures them.
TUNING_NODES, TUNING_BUDGET = 5, 1024
# Other jobs share the machine; more processes have cost a memory page.
WORKERS = 3
QUICK_SUBSAMPLES, QUICK_BUDGET = 2, 256


def genetic_tuning():
    """(part, configuration, hidden) of the tuning parts of experiment 3
    that give the genetic algorithms of part 2."""
    return [
        (
            f"e3tune_n{TUNING_NODES}_{'hidden' if hidden else 'known'}",
            tuning_config(TUNING_NODES, TUNING_BUDGET, hidden),
            hidden,
        )
        for hidden in (False, True)
    ]


def tuned_genetic():
    """The tuned genetic algorithms for known (False) and hidden (True)
    targets."""
    tuned = {}
    for part, config, hidden in genetic_tuning():
        arrays, _ = load_part(RESULTS, part, config)
        tuned[hidden] = tuned_methods(arrays, config)
    return tuned


def price_part(cell, tuning):
    return f"chambers_prices_{'tune_' if tuning else ''}{cell.key}"


def parts(quick, directory, tuned):
    """(part, configuration, compute) of every part, in order; parts 2
    and 3 only with the ``tuned`` genetic algorithms."""
    found = []
    settings = {"subsamples": QUICK_SUBSAMPLES} if quick else {}
    for cell in CELLS:
        config = criteria_config(cell, directory, **settings)
        found.append((f"chambers_{cell.key}", config, run_criteria))
    for cell in price_cells():
        for tuning in (True, False):
            config = price_config(cell, directory, tuning=tuning, **settings)
            found.append((price_part(cell, tuning), config, run_prices))
    # Part 5 needs no tuning of the genetic algorithms.
    for cell in price_cells():
        config = shift_config(cell, directory, **settings)
        found.append((shift_part(cell), config, run_shifts))
    if tuned is None:
        return found
    settings = (
        {"subsamples": QUICK_SUBSAMPLES, "budget": QUICK_BUDGET}
        if quick
        else {}
    )
    config = search_config(search_plans(tuned), directory, **settings)
    found.append((SEARCH_PART, config, run_search))
    found.append((GIBBS_PART, GibbsConfig(config), run_gibbs))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=None)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--workers", type=int, default=WORKERS, choices=range(1, WORKERS + 1)
    )
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables", action="store_true")
    parser.add_argument("--part", action="append", default=[])
    args = parser.parse_args()
    data = data_directory(args.data)
    directory = RESULTS / "quick" if args.quick else RESULTS
    start = time.perf_counter()

    def say(message):
        print(f"[{time.perf_counter() - start:6.0f} s] {message}", flush=True)

    # Parts 2 and 3 take the genetic algorithms that experiment 3 tuned;
    # the other parts do not, and run without that tuning.
    stale = [
        part
        for part, config, _ in genetic_tuning()
        if not is_current(RESULTS, part, config)
    ]
    later = {SEARCH_PART, GIBBS_PART}
    if stale and not args.tables and (not args.part or later & set(args.part)):
        raise SystemExit(
            f"{', '.join(stale)} in {RESULTS} missing or stale: run "
            "scripts/run_q1_experiment.py e3v2 first"
        )
    if stale:
        say(
            f"{SEARCH_PART} and {GIBBS_PART} left out of the tables: their "
            f"genetic algorithms are tuned in {', '.join(stale)}, missing "
            "or stale"
        )
    planned = parts(args.quick, data, None if stale else tuned_genetic())
    unknown = set(args.part) - {part for part, _, _ in planned}
    if unknown:
        parser.error(f"no such part: {', '.join(sorted(unknown))}")
    loaded, missing, failures = {}, [], 0
    for part, config, compute in planned:
        chosen = not args.tables and (not args.part or part in args.part)
        if chosen and (args.rerun or not is_current(directory, part, config)):
            say(f"running {part} with {args.workers} workers")
            _, record = run_part(
                directory,
                part,
                config,
                partial(compute, data=data),
                args.workers,
                say,
            )
            say(
                f"{part}: {record['wall_seconds']:.0f} s, "
                f"{len(record['failures'])} failures"
            )
        elif chosen:
            say(f"{part} is up to date; use --rerun to run it again")
        if not (directory / f"{part}.json").exists():
            missing.append(part)
            continue
        arrays, record = load_part(directory, part, config)
        failures += len(record["failures"])
        loaded[part] = (arrays, record, config)
    if missing:
        say(f"not run yet, left out of the tables: {', '.join(missing)}")
    criteria = [
        (part, *loaded[part][:2])
        for part in (f"chambers_{cell.key}" for cell in CELLS)
        if part in loaded
    ]
    prices = [
        (
            cell.key,
            loaded[price_part(cell, False)],
            loaded[price_part(cell, True)],
        )
        for cell in price_cells()
        if {price_part(cell, False), price_part(cell, True)} <= set(loaded)
    ]
    shifts = [
        (
            shift_part(cell),
            *loaded[shift_part(cell)][:2],
            price_part(cell, False),
            loaded[price_part(cell, False)][:2]
            if price_part(cell, False) in loaded
            else None,
        )
        for cell in price_cells()
        if shift_part(cell) in loaded
    ]
    gibbs = loaded[GIBBS_PART][:2] if GIBBS_PART in loaded else None
    tables = chambers_tables(
        criteria, loaded.get(SEARCH_PART), gibbs, prices, shifts
    )
    text = "\n".join(markdown(table) for table in tables)
    (directory / "chambers_tables.md").write_text(text, encoding="utf-8")
    (directory / "chambers_tables.json").write_text(
        json.dumps(as_dicts(tables), indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(text)
    if failures:
        raise SystemExit(f"{failures} failures; see the tables of failures")


if __name__ == "__main__":
    main()
