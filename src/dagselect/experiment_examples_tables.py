"""Worked equations, SINDy supports and MH paths on individual samples."""

from dataclasses import asdict
from pathlib import Path

import numpy as np

from eqgraph.collection import graph_fit
from eqgraph.library import CHILDREN, EDGES, child_edges
from graphmh import gibbs_distribution, mask_index

from . import baselines_equations as sindy
from .experiment_equations import (
    DOUBLED,
    ROOT,
    check_minimiser,
    checked_exact,
    read_collection,
    rebuild,
    rows_digest,
    sample_task,
)
from .experiment_examples import SHOWN, check_truth_fit, collection_weights
from .experiment_metrics import minimisers
from .experiment_tables import Table
from .plots import _reject

EXAMPLES = (
    "eq08",
    "eq05",
    "lab06-rlc",
    "lab01-navier-stokes",
    "lab09-heat",
    "lab02-turbine",
)
LIBRARY_EDGES = tuple((edge.term, f"{edge.child}_t") for edge in EDGES)


def read_examples(config):
    """Return sample keys and weights, rejecting a changed collection."""
    return read_collection(config) | collection_weights(config)


def checked_fit(sample, graph, task, stored):
    """Return weights and R² by child. Reject a generating graph whose
    fit differs from the one stored in the collection.
    """
    weights, r2, _ = graph_fit(sample.scorer, graph)
    if np.array_equal(graph, task.truth):
        check_truth_fit(weights, task, stored)
    return weights, r2


def equation(child, weights):
    """Return an equation in library order, or raise ValueError for
    unknown terms or nonfinite coefficients. An empty support gives zero.
    """
    terms = [EDGES[k].term for k in child_edges(child)]
    if not weights.keys() <= set(terms):
        raise ValueError(f"Unknown term for {child}_t")
    rhs = ""
    for term in terms:
        if term not in weights:
            continue
        value = weights[term]
        if not np.isfinite(value):
            raise ValueError(f"Invalid coefficient of {term} for {child}_t")
        value = round(float(value), 3)
        sign = "-" if value < 0 else ""
        if rhs:
            sign = " - " if value < 0 else " + "
        rhs += f"{sign}{abs(value):.3f} {term}"
    return f"{child}_t = {rhs or '0'}"


def _first(stored, model):
    """Return the first base sample at level zero, or fail if absent."""
    rows = np.flatnonzero((stored["model"] == model) & (stored["level"] == 0))
    if not len(rows):
        raise ValueError(f"{model}: no sample at level 0")
    return sample_task(stored, rows[np.argmin(stored["base"][rows])])


def _match(loaded, task, digest):
    """Return the part's row for the sample, rejecting a missing,
    ambiguous or inconsistent record.
    """
    arrays, record, _ = loaded
    part = record["part"]
    rows = np.flatnonzero(arrays["row"] == task.row)
    if len(rows) != 1 or arrays["sample_failed"][rows[0]]:
        raise ValueError(f"{part}: expected one rebuilt sample")
    i = rows[0]
    for key, value in (
        ("model", task.model),
        ("kind", task.kind),
        ("base", task.key[2]),
        ("level", task.level),
        ("available", task.available),
        ("truth", task.truth),
        ("rows_digest", digest),
    ):
        if not np.array_equal(arrays[key][i], value):
            if key == "rows_digest":
                raise ValueError(
                    f"{part}: different rows_digest for row {task.row}, "
                    f"stored {arrays[key][i]}, rebuilt {digest}"
                )
            raise ValueError(f"{part}: different {key} for row {task.row}")
    return i


def _terms(child, graph):
    return [EDGES[k].term for k in child_edges(child) if graph[k]]


def _weights(child, graph, weights, edges=LIBRARY_EDGES):
    """Return present terms and coefficients, rejecting unequal lengths."""
    return {
        term: float(value)
        for (term, target), on, value in zip(
            edges, graph, weights, strict=True
        )
        if on and target == f"{child}_t"
    }


def graph_equations(edges, graph, weights):
    """Return unrounded coefficients by child and equations in library order.

    Reject inconsistent lengths, unknown terms and nonfinite coefficients.
    """
    targets = {target for _, target in edges}
    coefficients = {
        child: _weights(child, graph, weights, edges)
        for child in CHILDREN
        if f"{child}_t" in targets
    }
    return coefficients, [
        equation(child, terms) for child, terms in coefficients.items()
    ]


def _rows(task, sample, stored, criteria, baseline, tuned):
    """Return one row per child, rejecting failed fits, different samples
    and a stored minimum or tie count that the enumeration cannot reproduce.
    """
    digest = rows_digest(sample)
    i = _match(criteria, task, digest)
    j = _match(baseline, task, digest)
    arrays, record, _ = criteria
    column = record["criteria"].index(DOUBLED.name)
    if arrays["failed"][i, column]:
        raise ValueError(f"{DOUBLED.name} failed")
    graph = arrays["minimiser"][i, column]
    exact = checked_exact(sample, DOUBLED, task)
    check_minimiser(sample, exact, graph)
    count = arrays["minimisers"][i, column]
    expected = int(exact.best.sum())
    if count != expected:
        raise ValueError(
            f"Different number of minimisers, stored {count:g}, "
            f"rebuilt {expected}"
        )
    fitted, r2 = checked_fit(sample, graph, task, stored)

    answers, _, config = baseline
    scaling = config.scalings.index(sindy.AS_THEY_ARE)
    default = config.settings.index(sindy.DEFAULT)
    if (
        tuned == sindy.NO_SETTING
        or answers["failed"][j, scaling, [tuned, default]].any()
    ):
        raise ValueError("No SINDy answer at the tuned or default setting")
    graphs = answers["graphs"][j, scaling, [tuned, default]]
    if np.any(graphs & ~task.available):
        raise ValueError("Unavailable edge in a SINDy answer")

    rows = []
    for child, part in sample.scorer.rows.items():
        rows.append(
            dict(
                model=task.model,
                row=task.row,
                base=task.key[2],
                level=task.level,
                rows_digest=digest,
                child=child,
                n=len(part.y),
                generating=_weights(
                    child, task.truth, stored["weights"][task.row]
                ),
                fitted=_weights(child, graph, fitted),
                r2=float(r2[CHILDREN.index(child)]),
                equals_truth=np.array_equal(graph, task.truth),
                minimisers=int(count),
                tuned_setting=dict(config.settings[tuned]),
                sindy_tuned=_terms(child, graphs[0]),
                sindy_default=_terms(child, graphs[1]),
            )
        )
    return rows


def _table(rows, omitted):
    """Return the printed equations and supports, naming missing sources."""
    table = Table(
        "Family I. Equations on the first base sample at level 0",
        [
            "model",
            "generating",
            DOUBLED.name,
            "R²",
            "same graph",
            "minimisers",
            "SINDy tuned",
            "SINDy default",
            "rows",
        ],
        [],
        [
            "The selected graph is the first minimiser in enumeration "
            "order. Equality and the number of minimisers refer to the "
            "whole graph. R² is 1 − RSS / (yᵀy) for this child.",
            "SINDy uses the original columns and reports terms only "
            "(0 for none). Tuning uses all other models. The default "
            "uses threshold 0.1 and ridge weight 0.05.",
        ],
    )
    for row in rows:
        table.rows.append(
            [
                row["model"],
                equation(row["child"], row["generating"]),
                equation(row["child"], row["fitted"]),
                f"{row['r2']:.4f}",
                "yes" if row["equals_truth"] else "no",
                row["minimisers"],
                ", ".join(row["sindy_tuned"]) or "0",
                ", ".join(row["sindy_default"]) or "0",
                row["n"],
            ]
        )
    for missing in omitted:
        table.notes.append(
            f"Could not rebuild {missing['model']} because "
            f"`{missing['file']}` is missing."
        )
    return table


def equations_examples(
    criteria, baseline, examples=EXAMPLES, *, skip_missing=False
):
    """Return the table and unrounded record for the requested models.

    A missing source raises FileNotFoundError unless skip_missing is set.
    Inconsistent samples, minimisers and fits raise ValueError naming the
    model even when missing files are allowed.
    """
    stored = read_examples(criteria[2])
    arrays, _, config = baseline
    # Subsetting before tuning would change the comparison with SINDy.
    models, chosen = sindy.leave_one_model_out(arrays, config)
    tuned = dict(zip(models, chosen[config.scalings.index(sindy.AS_THEY_ARE)]))
    rows, omitted = [], []
    for model in examples:
        task = _first(stored, model)
        try:
            sample = rebuild(task)
            setting = tuned.get(model, sindy.NO_SETTING)
            rows.extend(
                _rows(task, sample, stored, criteria, baseline, setting)
            )
        except FileNotFoundError as error:
            if not skip_missing:
                raise
            path = Path(error.filename or str(error))
            if path.is_relative_to(ROOT):
                path = path.relative_to(ROOT)
            omitted.append({"model": model, "file": str(path)})
        except ValueError as error:
            if str(error).startswith(f"{model}:"):
                raise
            raise ValueError(f"{model}: {error}") from error
    table = _table(rows, omitted)
    return table, {
        "parts": {
            record["part"]: record["fingerprint"]
            for _, record, _ in (criteria, baseline)
        },
        "collection": criteria[2].collection,
        "collection_sha256": criteria[2].collection_sha256,
        "examples": list(examples),
        "omitted": omitted,
        "criterion": DOUBLED.name,
        "scaling": sindy.AS_THEY_ARE,
        "default_setting": dict(sindy.DEFAULT),
        "rows": rows,
        "table": asdict(table),
    }


def _binary(mask, part, rows=None, axes=("edge",)):
    """Return a boolean mask or name the first invalid archive entry."""
    _reject((mask != 0) & (mask != 1), part, "expected 0 or 1", rows, axes)
    return mask.astype(bool, copy=False)


def _trace_rows(arrays, part):
    """Return the index of each state in the full ordered graph space.

    Raise ValueError for invalid masks or losses, an incomplete or
    disordered enumeration, or disagreement with the stored optima.
    Chain numbers match the figure and step zero is the starting graph.
    """
    graphs, values = arrays["graphs"], arrays["graph_losses"]
    states, losses = arrays["states"], arrays["losses"]
    edges, accepted = arrays["edges"], arrays["accepted"]
    if edges.ndim != 2 or edges.shape[1] != 2:
        raise ValueError(f"{part}: expected pairs of candidate nodes")
    size = len(edges)
    if (
        states.ndim != 3
        or states.shape[:2] != losses.shape
        or states.shape[0] != 4
        or states.shape[1] < 2
        or states.shape[2] != size
        or accepted.shape != (4, states.shape[1] - 1)
        or values.ndim != 1
        or graphs.shape != (len(values), size)
        or np.shape(arrays["truth"]) != (size,)
        or np.shape(arrays["best"]) != (size,)
        or arrays["minimisers"].shape[1:] != (size,)
    ):
        raise ValueError(f"{part}: inconsistent trace dimensions")
    for name in ("row", "base", "level", "minimum"):
        if np.shape(arrays[name]) or not np.isfinite(arrays[name]):
            raise ValueError(f"{part}: invalid {name}")

    chains = np.arange(1, len(states) + 1)
    states = _binary(states, part, chains, ("chain", "step", "edge"))
    _binary(accepted, part, chains, ("chain", "proposal"))
    for name in ("truth", "best"):
        _binary(arrays[name], f"{part}, {name}")
    for name in ("graphs", "minimisers"):
        _binary(arrays[name], f"{part}, {name}", axes=("graph", "edge"))
    for name in ("weights", "truth_weights", "best_weights"):
        if arrays[name].shape != (size,):
            raise ValueError(f"{part}: expected {size} entries in {name}")
        _reject(
            ~np.isfinite(arrays[name]),
            part,
            f"nonfinite {name}",
            axes=("edge",),
        )
    _reject(
        ~np.isfinite(values), part, "nonfinite graph loss", axes=("graph",)
    )
    _reject(
        ~np.isfinite(losses), part, "nonfinite loss", chains, ("chain", "step")
    )

    # Every subset of this bipartite library is acyclic. Its binary code
    # must be its row even for states none of the chains ever visited.
    if (
        len(set(map(tuple, edges))) != size
        or len(graphs) != 1 << size
        or not np.array_equal(mask_index(graphs), np.arange(len(graphs)))
    ):
        raise ValueError(
            f"{part}: expected the full graph space in binary order"
        )
    rows = mask_index(states)
    _reject(
        losses != values[rows],
        part,
        "state loss disagrees with enumeration",
        chains,
        ("chain", "step"),
    )
    if arrays["minimum"] != values.min() or not np.array_equal(
        arrays["minimisers"], graphs[minimisers(values)]
    ):
        raise ValueError(f"{part}: inconsistent minimum")
    best = states[SHOWN, np.argmin(losses[SHOWN])]
    if not np.array_equal(arrays["best"], best):
        raise ValueError(f"{part}: inconsistent lowest-loss state")
    return rows


def _records(losses):
    """Return all record steps and the subset drawn, in time order."""
    records = np.r_[
        0, 1 + np.flatnonzero(losses[1:] < np.minimum.accumulate(losses)[:-1])
    ]
    if len(records) <= 6:
        return records.tolist(), records.tolist()
    # Rank the interior records before thinning. A stable sort gives
    # equal drops to the earlier step.
    drops = losses[records[:-2]] - losses[records[1:-1]]
    largest = np.argsort(-drops, kind="stable")[:4]
    shown = [0, *records[1:-1][np.sort(largest)].tolist(), int(records[-1])]
    return records.tolist(), shown


def trace_summary(loaded):
    """Return the loss gaps and unrounded facts for the figure and tables.

    Reject inconsistent paths or an incomplete landscape. Visits count
    all tied minima. The lowest state visited by the illustrated chain
    need not be a global minimiser.
    """
    arrays, record, _ = loaded
    rows = _trace_rows(arrays, record["part"])
    values, losses = arrays["graph_losses"], arrays["losses"]
    states = arrays["states"]
    steps = losses.shape[1] - 1
    gaps = losses - arrays["minimum"]
    minimum = minimisers(values)
    chains = []
    for i, hits in enumerate(minimum[rows]):
        chains.append(
            dict(
                chain=i + 1,
                start="empty" if i == 0 else "random",
                edges=int(states[i, 0].sum()),
                initial_gap=float(gaps[i, 0]),
                first=int(np.argmax(hits)) if hits.any() else None,
                share=float(hits[1 + steps // 4 :].mean()),
                accepted=int(arrays["accepted"][i].sum()),
                departures=int(np.count_nonzero(hits[:-1] & ~hits[1:])),
                drawn=i == SHOWN,
            )
        )
    edges = [tuple(edge) for edge in arrays["edges"].tolist()]
    names = [f"{source} -> {target}" for source, target in edges]
    truth = arrays["truth"].astype(bool)
    records, shown = _records(losses[SHOWN])
    path = []
    for step in records:
        state = states[SHOWN, step].astype(bool)
        path.append(
            dict(
                step=step,
                gap=float(gaps[SHOWN, step]),
                extra=[names[i] for i in np.flatnonzero(state & ~truth)],
                missing=[names[i] for i in np.flatnonzero(truth & ~state)],
                drawn=step in shown,
            )
        )

    probabilities = gibbs_distribution(values)
    first = int(np.argmin(values))
    best = rows[SHOWN, np.argmin(losses[SHOWN])]
    generating_weights, generating = graph_equations(
        edges, truth, arrays["weights"]
    )
    fitted_weights, fitted = graph_equations(
        edges, arrays["best"], arrays["best_weights"]
    )
    return gaps, dict(
        model=str(arrays["model"]),
        row=int(arrays["row"]),
        base=int(arrays["base"]),
        level=int(arrays["level"]),
        edges=len(edges),
        graphs=len(values),
        minimum=float(arrays["minimum"]),
        minimisers=int(minimum.sum()),
        minimiser_is_truth=np.array_equal(arrays["graphs"][first], truth),
        minimiser_probability=float(probabilities[first]),
        lowest_is_truth=np.array_equal(arrays["best"], truth),
        lowest_probability=float(probabilities[best]),
        steps=steps,
        step_threshold=5,
        gap_threshold=10,
        chains=chains,
        records=path,
        generating_weights=generating_weights,
        fitted_weights=fitted_weights,
        generating=generating,
        fitted=fitted,
    )


def trace_tables(loaded):
    """Return the sample, chains, records and equations with unrounded data.

    Use only the trace part. Reject inconsistent traces and missing or
    nonpositive regression lengths.
    """
    _, record, _ = loaded
    _, data = trace_summary(loaded)
    part = record["part"]
    n = record.get("regression_rows")
    if type(n) is not int or n <= 0:
        raise ValueError(f"{part}: expected a positive regression length")

    def yes(value):
        return "yes" if value else "no"

    sample = Table(
        "Family I. Metropolis–Hastings on the damped wave",
        [
            "model",
            "row",
            "base",
            "level",
            "regression rows",
            "candidate edges",
            "graphs",
            "minimum loss",
            "minimisers",
            "minimiser is generating",
            "π of minimiser",
            "steps per chain",
        ],
        [
            [
                data["model"],
                data["row"],
                data["base"],
                data["level"],
                n,
                data["edges"],
                data["graphs"],
                f"{data['minimum']:.6f}",
                data["minimisers"],
                yes(data["minimiser_is_truth"]),
                f"{data['minimiser_probability']:.6f}",
                data["steps"],
            ]
        ],
    )
    if data["minimisers"] > 1:
        sample.notes.append(
            "Identity and probability refer to the first graph of least "
            "loss in enumeration order. Visits count all tied minimisers."
        )

    chains = Table(
        "Chains",
        [
            "chain",
            "start",
            "edges at start",
            "initial loss gap",
            "first step at minimum",
            "share after first quarter",
            "accepted",
            "departures from minimum",
            "drawn",
        ],
        [
            [
                row["chain"],
                row["start"],
                row["edges"],
                f"{row['initial_gap']:.1f}",
                row["first"] if row["first"] is not None else "not reached",
                f"{row['share']:.3f}",
                row["accepted"],
                row["departures"],
                yes(row["drawn"]),
            ]
            for row in data["chains"]
        ],
        [
            "Step 0 is the start. The loss gap is the loss above the exact "
            f"minimum. The share counts steps {data['steps'] // 4 + 1} "
            f"through {data['steps']} at the minimum, including repeats."
        ],
    )
    (shown,) = [row for row in data["chains"] if row["drawn"]]
    records = Table(
        f"Successive lowest losses of chain {shown['chain']}",
        [
            "step",
            "loss gap",
            "extra edges",
            "missing generating edges",
            "drawn",
        ],
        [
            [
                row["step"],
                f"{row['gap']:.1f}",
                ", ".join(row["extra"]) or "—",
                ", ".join(row["missing"]) or "—",
                yes(row["drawn"]),
            ]
            for row in data["records"]
        ],
        [
            "The figure keeps the start, the last record and up to four "
            "other records with the largest drops from the preceding record. "
            "Earlier steps win ties.",
            "The axes are linear up to step "
            f"{data['step_threshold']} and loss gap {data['gap_threshold']}, "
            "then logarithmic.",
        ],
    )
    equations = Table(
        f"Generating equations and lowest-loss fit of chain {shown['chain']}",
        ["generating", "lowest loss, fitted"],
        [
            list(pair)
            for pair in zip(data["generating"], data["fitted"], strict=True)
        ],
    )
    tables = [sample, chains, records, equations]
    return tables, {
        "parts": {part: record["fingerprint"]},
        "regression_rows": n,
        **data,
        "tables": [asdict(table) for table in tables],
    }
