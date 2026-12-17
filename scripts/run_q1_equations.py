"""Run the experiment on the laboratory 4 equations, print tables.

    .venv/bin/python scripts/run_q1_equations.py [--quick] [--workers N]
        [--rerun] [--tables]

Two parts, both rebuilt from the seeds of the laboratory 4 collection
(results/lab4/collection.npz). "equations_criteria": every sample with a
true graph scored exactly by J with and without the stability term and
with a doubled price of an edge. "equations": a stratified subset searched
by the methods of experiment 3 under the same criteria. The results go to
results/q1 as <part>.npz and <part>.json, the tables of both to
equations_tables.md and equations_tables.json; --quick takes one base
sample per model for the first part and one sample per model and level
for the second, into results/q1/quick. A part saved with the current
configuration, code and collection is kept unless --rerun is given;
--tables only recomputes the tables.
"""

import argparse
import json
import time
from pathlib import Path

from dagselect.experiment import is_current, load_part, run_part
from dagselect.experiment_equations import equations_config, run_equations
from dagselect.experiment_equations_criteria import (
    criteria_config,
    run_criteria,
)
from dagselect.experiment_equations_tables import (
    criteria_tables,
    equations_tables,
)
from dagselect.experiment_tables import as_dicts, markdown

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "q1"
CRITERIA_PART, SEARCH_PART = "equations_criteria", "equations"
# Other jobs share the machine; more processes have cost a memory page.
WORKERS = 4


def run(directory, part, config, function, args, say):
    if is_current(directory, part, config) and not args.rerun:
        say(f"{part} is up to date; use --rerun to run it again")
        return
    say(f"running {part} with {args.workers} workers")
    _, record = run_part(directory, part, config, function, args.workers, say)
    say(
        f"{part}: {record['wall_seconds']:.0f} s, "
        f"{len(record['failures'])} failures"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--workers", type=int, default=WORKERS, choices=range(1, WORKERS + 1)
    )
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables", action="store_true")
    args = parser.parse_args()
    parts = (
        (
            CRITERIA_PART,
            criteria_config(bases=1 if args.quick else None),
            run_criteria,
        ),
        (
            SEARCH_PART,
            equations_config(per_stratum=1 if args.quick else 8),
            run_equations,
        ),
    )
    directory = RESULTS / "quick" if args.quick else RESULTS
    start = time.perf_counter()

    def say(message):
        print(f"[{time.perf_counter() - start:6.0f} s] {message}", flush=True)

    tables, failures = [], 0
    for part, config, function in parts:
        if not args.tables:
            run(directory, part, config, function, args, say)
        arrays, record = load_part(directory, part, config)
        if part == CRITERIA_PART:
            tables += criteria_tables(arrays, record)
        else:
            tables += equations_tables(arrays, record, config)
        failures += len(record["failures"])
    text = "\n".join(markdown(table) for table in tables)
    (directory / f"{SEARCH_PART}_tables.md").write_text(text, encoding="utf-8")
    (directory / f"{SEARCH_PART}_tables.json").write_text(
        json.dumps(as_dicts(tables), indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(text)
    if failures:
        raise SystemExit(f"{failures} failures; see the tables of failures")


if __name__ == "__main__":
    main()
