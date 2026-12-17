"""Run the experiment on the lumped-element family and write its tables.

    python scripts/run_q1_lumped.py [--quick] [--workers N] [--rerun]
                                    [--tables] [--part NAME ...]

A part whose saved result is current is not run again unless --rerun is
given; --tables only rebuilds the tables from the saved parts. --quick runs
every part on a few systems into results/q1/lumped_quick: it checks the
whole path and says nothing about the methods.

The search parts take the genetic settings that the tuning of experiment 3
chose on 8 nodes (known targets for condition A, hidden for B): the parts
e3tune_n8_* of scripts/run_q1_experiment.py must be saved with the current
code. Until they are, a search part neither runs nor enters the tables;
the tables then list it with the reason and the script ends with an error.
"""

import argparse
import json
import time
from dataclasses import dataclass
from pathlib import Path

from dagselect.experiment import MAX_WORKERS, is_current, load_part, run_part
from dagselect.experiment_lumped import (
    CONDITIONS,
    Collection,
    CollectionConfig,
    ExactConfig,
    LumpedCondition,
    PriorConfig,
    SelectionConfig,
    run_collection,
    run_exact,
    run_prior,
    run_selection,
)
from dagselect.experiment_lumped_search import (
    SearchConfig,
    run_search_part,
    search_methods,
)
from dagselect.experiment_lumped_tables import (
    collection_tables,
    exact_tables,
    prior_tables,
    search_tables,
    selection_tables,
)
from dagselect.experiment_search import tuned_methods, tuning_config
from dagselect.experiment_tables import Table, as_dicts, markdown

RESULTS = Path(__file__).resolve().parents[1] / "results" / "q1"
# Nodes and budget of the tuning part of experiment 3 whose choice the
# search parts take.
TUNING_SIZE = (8, 4096)


@dataclass(frozen=True)
class SearchPart:
    """The configuration of the search part of one condition, built when
    it is needed: it reads the tuning part of experiment 3."""

    condition: LumpedCondition
    quick: bool

    @property
    def tuning(self):
        kind = "hidden" if self.condition.hidden else "known"
        return f"e3tune_n{TUNING_SIZE[0]}_{kind}"

    def blocker(self):
        """Why the configuration cannot be built, or None."""
        tuning = tuning_config(*TUNING_SIZE, self.condition.hidden)
        if is_current(RESULTS, self.tuning, tuning):
            return None
        return (
            f"{self.tuning} is not saved with the current code; run "
            "scripts/run_q1_experiment.py e3v2 first"
        )

    def __call__(self):
        reason = self.blocker()
        if reason is not None:
            raise SystemExit(reason)
        tuning = tuning_config(*TUNING_SIZE, self.condition.hidden)
        arrays, _ = load_part(RESULTS, self.tuning, tuning)
        methods, aliases = search_methods(tuned_methods(arrays, tuning))
        settings = {
            "methods": methods,
            "condition": self.condition,
            "tuning": self.tuning,
            "aliases": aliases,
        }
        if self.quick:
            settings.update(
                collection=Collection(systems=((2, 1),)),
                budgets=((2, 256),),
                checkpoints=3,
            )
        return SearchConfig(**settings)


def parts(quick):
    """(name, configuration, compute, tables) of every part."""
    if quick:
        return [
            (
                "lumped_collection",
                CollectionConfig(Collection(systems=((1, 2), (2, 2), (3, 1)))),
                run_collection,
                collection_tables,
            ),
            (
                "lumped_exact",
                ExactConfig(
                    Collection(systems=((1, 2),)), checkpoints=(100, 400)
                ),
                run_exact,
                exact_tables,
            ),
            (
                "lumped_criteria",
                SelectionConfig(Collection(systems=((2, 2),))),
                run_selection,
                selection_tables,
            ),
            (
                "lumped_prior",
                PriorConfig(Collection(systems=((1, 4), (2, 4)))),
                run_prior,
                prior_tables,
            ),
        ] + _search_parts(quick)
    return [
        (
            "lumped_collection",
            CollectionConfig(),
            run_collection,
            collection_tables,
        ),
        ("lumped_exact", ExactConfig(), run_exact, exact_tables),
        (
            "lumped_criteria",
            SelectionConfig(),
            run_selection,
            selection_tables,
        ),
        ("lumped_prior", PriorConfig(), run_prior, prior_tables),
    ] + _search_parts(quick)


def _blocker(config):
    return config.blocker() if isinstance(config, SearchPart) else None


def _search_parts(quick):
    return [
        (
            f"lumped_search_{condition.name[:1]}",
            SearchPart(condition, quick),
            run_search_part,
            search_tables,
        )
        for condition in CONDITIONS[:2]
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--workers", type=int, default=MAX_WORKERS)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables", action="store_true")
    parser.add_argument("--part", action="append", default=[])
    args = parser.parse_args()
    directory = RESULTS / ("lumped_quick" if args.quick else "lumped")
    directory.mkdir(parents=True, exist_ok=True)
    chosen = parts(args.quick)
    unknown = set(args.part) - {name for name, *_ in chosen}
    if unknown:
        parser.error(f"no such part: {', '.join(sorted(unknown))}")
    start = time.perf_counter()

    def say(text):
        print(f"[{time.perf_counter() - start:6.0f} s] {text}", flush=True)

    blocked = {}
    if not args.tables:
        for name, config, compute, _ in chosen:
            if args.part and name not in args.part:
                continue
            reason = _blocker(config)
            if reason is not None:
                say(f"{name} is not run: {reason}")
                blocked[name] = reason
                continue
            config = config() if callable(config) else config
            if is_current(directory, name, config) and not args.rerun:
                say(f"{name} is up to date; use --rerun to run it again")
                continue
            say(f"running {name}")
            _, record = run_part(
                directory, name, config, compute, args.workers, say
            )
            say(
                f"{name}: {record['wall_seconds']:.0f} s, "
                f"{len(record['failures'])} failures"
            )
    tables, failures = [], 0
    for name, config, _, build in chosen:
        reason = _blocker(config)
        if reason is not None:
            say(f"{name} is not in the tables: {reason}")
            blocked[name] = reason
            continue
        if not (directory / f"{name}.json").exists():
            say(f"{name} has not been run")
            continue
        config = config() if callable(config) else config
        arrays, record = load_part(directory, name, config)
        tables += build(arrays, record)
        failures += len(record["failures"])
    if blocked:
        tables.insert(
            0,
            Table(
                "Parts not in these tables",
                ["part", "reason"],
                [[name, reason] for name, reason in blocked.items()],
            ),
        )
    text = "\n".join(markdown(table) for table in tables)
    (directory / "lumped_tables.md").write_text(text, encoding="utf-8")
    (directory / "lumped_tables.json").write_text(
        json.dumps(as_dicts(tables), indent=1, ensure_ascii=False),
        encoding="utf-8",
    )
    print(text)
    if blocked:
        raise SystemExit(f"{len(blocked)} parts are not in the tables")
    if failures:
        raise SystemExit(f"{failures} failures; see the tables of failures")


if __name__ == "__main__":
    main()
