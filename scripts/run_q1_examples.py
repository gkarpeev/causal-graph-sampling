"""Print worked equations and tabulate the four MH paths on the damped wave.

    python scripts/run_q1_examples.py [--examples eq08 eq05] [--skip-missing]
        [--tables] [--trace-only] [--rerun]

By default the script builds both tables. Use --trace-only to build just
the trace table. In either case the chains run if the trace is missing or
stale, or if --rerun is given.

With --tables the script rebuilds only the worked examples from the
criteria and SINDy parts, leaving the trace unread and unchanged. With
--tables --trace-only it builds only the trace table from its saved archive
and record. Neither command runs chains.

Use --examples to select models. A missing source stops the build unless
--skip-missing is given, in which case the table lists the omitted models
and files. The criteria and SINDy parts are read only.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from make_q1_figures import RESULTS, Parts, trace_config  # noqa: E402

from dagselect.experiment import (  # noqa: E402
    _write_whole,
    is_current,
    load_part,
    run_part,
)
from dagselect.experiment_examples import (  # noqa: E402
    TraceConfig,
    run_chain_trace,
)
from dagselect.experiment_examples_tables import (  # noqa: E402
    EXAMPLES,
    equations_examples,
    trace_tables,
)
from dagselect.experiment_tables import markdown  # noqa: E402


def _write(name, tables, record):
    """Write the Markdown and JSON, rejecting nonfinite record values."""
    text = "\n".join(markdown(table) for table in tables)
    data = json.dumps(record, indent=1, ensure_ascii=False, allow_nan=False)
    for suffix, content in (("md", text), ("json", data + "\n")):
        path = RESULTS / f"{name}.{suffix}"
        _write_whole(path, lambda file: file.write(content.encode("utf-8")))
    print(text, end="")


def _stored_trace():
    """Read the selected row from the trace itself for a standalone table.

    Check the fixed chain settings and sources as for the figure. A stale
    or incomplete part stops the build.
    """
    path = RESULTS / "chain_trace.json"
    settings = json.loads(path.read_text(encoding="utf-8"))["configuration"]
    keys = ("row", "rows_digest", "collection", "collection_sha256")
    config = TraceConfig(**{key: settings[key] for key in keys})
    arrays, record = load_part(RESULTS, "chain_trace", config)
    return arrays, dict(record, part="chain_trace"), config


def _write_trace(loaded):
    """Add the table to the part record without replacing its provenance."""
    tables, table = trace_tables(loaded)
    record = loaded[1].copy()
    name = record.pop("part")
    # The table and archive have the same stem, hence one JSON record.
    _write(name, tables, dict(record, table=table))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples", nargs="+", default=EXAMPLES)
    parser.add_argument("--skip-missing", action="store_true")
    parser.add_argument("--tables", action="store_true")
    parser.add_argument("--trace-only", action="store_true")
    parser.add_argument("--rerun", action="store_true")
    args = parser.parse_args()
    if args.tables and args.trace_only:
        _write_trace(_stored_trace())
        return
    parts = Parts(RESULTS)
    criteria = parts["equations_criteria"]
    if not args.tables:
        config = trace_config((criteria[0], criteria[2]))
        if args.rerun or not is_current(RESULTS, "chain_trace", config):
            run_part(RESULTS, "chain_trace", config, run_chain_trace, 1)
            print(f"chain_trace saved with {config.steps} steps per chain")
        else:
            print("chain_trace is up to date. Use --rerun to run it again.")
    if not args.trace_only:
        table, record = equations_examples(
            criteria,
            parts["baselines_equations"],
            args.examples,
            skip_missing=args.skip_missing,
        )
        _write("equations_examples", [table], record)
    if not args.tables:
        _write_trace(parts["chain_trace"])


if __name__ == "__main__":
    main()
