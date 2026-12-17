"""Reproducible experiments on datasets with a known generating graph.

An experiment is a frozen configuration and a task function. A task is
one dataset (in some experiments one dataset and one target), and it runs
every variant of the experiment on that dataset, so variants are compared
on paired data. Each random stream of a dataset is seeded by (seed,
family, index, purpose) and by nothing else: any dataset can be rebuilt
on its own, and results depend neither on the order of the tasks nor on
the number of worker processes.

A family of datasets is a function ``build(seed, index, condition)``;
experiments name their family, and ``FAMILIES`` maps the name to the
function and to the number that enters every seed of the family.

A variant that fails on a dataset does not stop the experiment and does
not vanish from a table: ``attempt`` keeps the cause, the task marks the
variant as failed, and the tables count failures next to every value.

A part of an experiment is saved as arrays (``<part>.npz``) and a JSON
record (``<part>.json``). Both carry a fingerprint of the configuration,
the numpy and scipy versions and the source files that compute results;
the record also carries the SHA-256 of the archive and the shape of every
array. Loading a part whose fingerprint differs from the current one, or
whose archive is not the one its record was written with, is an error
that names what is wrong.
"""

import hashlib
import json
import os
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np
import scipy

from .data import NOISE, hide_targets
from .graphs import EdgeSpace
from .scm import make_dataset, random_scm

# Purposes of the random streams of one dataset.
STRUCTURE, TARGETS, SAMPLES, SCORING, STARTS, SEARCH = range(6)
# The machine has 14 cores and 24 GB; more processes than this, each with
# its own numpy, have cost a memory page of a live array before.
MAX_WORKERS = 6
# Sources of this module and of ``experiment_metrics``, with what they
# import; each experiment adds its own module and what that imports.
COMMON_SOURCES = (
    "dagselect/data.py",
    "dagselect/experiment.py",
    "dagselect/experiment_metrics.py",
    "dagselect/graphs.py",
    "dagselect/scm.py",
    "graphmh/sampler.py",
)
SOURCE_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Condition:
    """How the datasets of one condition are generated.

    A random linear SCM on ``nodes`` nodes, each edge of a random order
    present with ``edge_probability``; ``observational`` rows of regime 0
    and one regime of ``interventional`` rows per intervened node. The
    intervened nodes are ``targets`` nodes drawn at random (every node
    when None); each intervention is of ``kind`` with the deviation
    alpha sd(x_k) (``scm.make_dataset``), and all regimes are
    standardised by regime 0. ``hidden`` relabels every experiment as an
    unknown regime (``data.hide_targets``). ``factor`` names the factor of
    the design that the condition changes from the base condition.
    """

    name: str = "base"
    factor: str = "base"
    nodes: int = 5
    edge_probability: float = 0.35
    observational: int = 300
    interventional: int = 100
    targets: int | None = None
    alpha: float = 1.0
    kind: str = NOISE
    hidden: bool = False


def stream(seed, family, index, purpose):
    """The random generator of one purpose for dataset ``index``."""
    code = FAMILIES[family].code
    return np.random.default_rng([seed, code, index, purpose])


def random_dataset(seed, index, condition):
    """Dataset ``index`` of the family "random" under ``condition``.

    The SCM depends only on (seed, index) and the size of the graph, so
    every condition with the same ``nodes`` and ``edge_probability`` sees
    the same SCMs. The intervened nodes are the first ``targets`` of one
    random order of the nodes, so one random target is one of the two.
    The samples come from one stream for every condition: conditions that
    differ only in alpha or in the kind of intervention share the noise
    draws, and a hidden condition has exactly the rows of the known one.
    """
    scm = random_scm(
        condition.nodes,
        condition.edge_probability,
        stream(seed, "random", index, STRUCTURE),
    )
    order = stream(seed, "random", index, TARGETS).permutation(condition.nodes)
    count = condition.nodes if condition.targets is None else condition.targets
    dataset = make_dataset(
        scm,
        stream(seed, "random", index, SAMPLES),
        observational=condition.observational,
        interventional=condition.interventional,
        targets=sorted(int(node) for node in order[:count]),
        kind=condition.kind,
        alpha=condition.alpha,
    )
    return hide_targets(dataset) if condition.hidden else dataset


def complete_space(condition):
    """Every ordered pair of distinct nodes is a candidate edge."""
    return EdgeSpace.from_admissible(~np.eye(condition.nodes, dtype=bool))


@dataclass(frozen=True)
class Family:
    """A family of datasets: the number in its seeds, the builder
    ``build(seed, index, condition)`` and ``space(condition)``, the
    candidate edges of its datasets, which fix the shapes of the stored
    arrays before any dataset is built."""

    code: int
    build: object
    space: object


FAMILIES = {"random": Family(1, random_dataset, complete_space)}


def build_dataset(family, seed, index, condition):
    """The one place where an experiment gets a dataset."""
    dataset = FAMILIES[family].build(seed, index, condition)
    if dataset.space != FAMILIES[family].space(condition):
        raise ValueError(f"A {family} dataset has unexpected candidates")
    return dataset


def dataset_digest(dataset):
    """Short hash of everything a method sees in a dataset, and its truth:
    two variants saw the same data exactly when their digests agree."""
    digest = hashlib.sha256(json.dumps(dataset.names).encode())
    digest.update(np.ascontiguousarray(dataset.admissible).tobytes())
    for regime in dataset.regimes:
        digest.update(f"{regime.kind} {regime.targets}".encode())
        digest.update(np.ascontiguousarray(regime.samples).tobytes())
    if dataset.true_adjacency is not None:
        digest.update(np.ascontiguousarray(dataset.true_adjacency).tobytes())
    return digest.hexdigest()[:16]


@dataclass(frozen=True)
class Failure:
    """A variant that raised on one task, with the cause."""

    task: tuple
    variant: str
    cause: str


def describe(error):
    """Type and message of an exception and the line that raised it."""
    frame = traceback.extract_tb(error.__traceback__)[-1]
    place = f"{Path(frame.filename).name}:{frame.lineno}"
    return f"{type(error).__name__}: {error} [{place}]"


def attempt(function, *args):
    """``(function(*args), None)``, or ``(None, cause)`` if it raises.

    This is the only place that catches an exception of a variant. The
    cause is kept word for word and reported with the results, so a
    failure is counted, never dropped or replaced.
    """
    try:
        return function(*args), None
    except Exception as error:
        return None, describe(error)


@dataclass
class TaskResult:
    """Arrays of one task (shapes fixed by the experiment), the variants
    that failed on it and those skipped because the method refused the
    design of the dataset, each with the cause."""

    task: tuple
    values: dict
    failures: list = field(default_factory=list)
    refusals: list = field(default_factory=list)


def stack(results):
    """Arrays of all tasks, one row per task in the order given."""
    names = results[0].values.keys()
    for result in results:
        if result.values.keys() != names:
            raise ValueError(f"Task {result.task} returned other arrays")
    return {
        name: np.stack([np.asarray(r.values[name]) for r in results])
        for name in names
    }


def failure_records(results, kind="failures"):
    """Failures (or refusals) of all tasks as JSON-ready dictionaries."""
    return [
        {"task": list(f.task), "variant": f.variant, "cause": f.cause}
        for result in results
        for f in getattr(result, kind)
    ]


def run_tasks(function, tasks, workers, say=None):
    """``function(task)`` for every task, results in the order of tasks.

    One worker runs in this process; more run in a pool of at most
    ``MAX_WORKERS`` processes. A task reads nothing but its arguments, so
    the two give the same results.
    """
    if not 1 <= workers <= MAX_WORKERS:
        raise ValueError(f"Use between 1 and {MAX_WORKERS} workers")
    start = time.perf_counter()
    step = max(1, len(tasks) // 10)

    def report(done):
        if say is not None and (done % step == 0 or done == len(tasks)):
            elapsed = time.perf_counter() - start
            say(f"{done} of {len(tasks)} tasks, {elapsed:.0f} s")

    results = []
    if workers == 1:
        for task in tasks:
            results.append(function(task))
            report(len(results))
        return results
    with ProcessPoolExecutor(workers) as pool:
        for future in [pool.submit(function, task) for task in tasks]:
            results.append(future.result())
            report(len(results))
    return results


@dataclass(frozen=True)
class Fingerprint:
    """Hash of what determines the results, with its parts kept so that
    a mismatch can be explained."""

    digest: str
    configuration: dict
    versions: dict
    sources: dict


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(config):
    """Fingerprint of a configuration with the current code and versions.

    ``config.sources`` lists every module whose code can change a number
    of the experiment, relative to ``src``: the modules it imports, and
    theirs. A test checks each list against the imports. The tables
    module is never on it, so a new table needs no rerun.
    """
    configuration = json.loads(json.dumps(asdict(config)))
    versions = {"numpy": np.__version__, "scipy": scipy.__version__}
    sources = {
        name: _sha256((SOURCE_ROOT / name).read_bytes())
        for name in config.sources
    }
    whole = {
        "configuration": configuration,
        "versions": versions,
        "sources": sources,
    }
    digest = _sha256(json.dumps(whole, sort_keys=True).encode())
    return Fingerprint(digest, configuration, versions, sources)


def _paths(directory, part):
    directory = Path(directory)
    return directory / f"{part}.npz", directory / f"{part}.json"


def _plain(value):
    """JSON cannot hold NaN: a missing number is written as null."""
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.bool_):
        return bool(value)
    return value


def _file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_whole(path, write):
    """``write(file)`` into a temporary file beside ``path``, renamed over
    it once complete: an interrupted write leaves ``path`` as it was."""
    temporary = path.with_name(f".{path.name}.partial")
    try:
        with open(temporary, "wb") as file:
            write(file)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def save_part(directory, part, arrays, record, stamp):
    """``<part>.npz`` with the arrays and ``<part>.json`` with the record,
    both under the fingerprint ``stamp``. The archive is written first
    and the record, with the archive's digest, after it, each whole or
    not at all: a run stopped between the two leaves a record that does
    not match the archive, and the part is not current."""
    described = {
        "fingerprint": stamp.digest,
        "archive_sha256": None,
        "shapes": {
            name: list(np.shape(value)) for name, value in arrays.items()
        },
        "configuration": stamp.configuration,
        "versions": stamp.versions,
        "sources": stamp.sources,
    }
    # The record of the run must not hide what identifies the archive.
    clash = sorted(described.keys() & record.keys())
    if clash:
        raise ValueError(f"The record of {part} may not set {clash}")
    described.update(record)
    arrays_path, record_path = _paths(directory, part)
    arrays_path.parent.mkdir(parents=True, exist_ok=True)
    _write_whole(
        arrays_path,
        lambda file: np.savez_compressed(
            file, fingerprint=stamp.digest, **arrays
        ),
    )
    described["archive_sha256"] = _file_sha256(arrays_path)
    text = json.dumps(_plain(described), indent=1, allow_nan=False) + "\n"
    _write_whole(record_path, lambda file: file.write(text.encode("utf-8")))


def _changes(record, current):
    """What differs between a stored record and the current fingerprint."""
    changed = []
    if record["configuration"] != current.configuration:
        changed.append("the configuration")
    if record["versions"] != current.versions:
        changed.append(f"library versions {record['versions']}")
    for name, digest in current.sources.items():
        if record["sources"].get(name) != digest:
            changed.append(name)
    return changed


def _problem(arrays_path, record_path, config):
    """The record of a stored part, and why the part is not the whole
    result of ``config`` with the current code (None when it is).

    The archive must be the one the record was written with, by its
    digest; a part stored without the digest is not current either. A
    configuration that states its number of tasks, ``stored_rows``, must
    find one row per task in every array.
    """
    record = json.loads(record_path.read_text(encoding="utf-8"))
    if "archive_sha256" not in record:
        return record, (
            f"{record_path} has no digest of its archive, as parts stored "
            "before the digest was kept. Rerun the part"
        )
    if _file_sha256(arrays_path) != record["archive_sha256"]:
        return record, (
            f"{arrays_path} is not the archive {record_path} was written "
            "with: a run stopped while saving, or a damaged file. Rerun "
            "the part"
        )
    current = fingerprint(config)
    if record["fingerprint"] != current.digest:
        changed = ", ".join(_changes(record, current)) or "the code"
        return record, (
            f"{arrays_path} is stale: {changed} changed since the run. "
            "Rerun scripts/run_q1_experiment.py"
        )
    # The configurations of other experiments do not state it; their
    # parts are checked by the digest and the fingerprint alone.
    rows = getattr(config, "stored_rows", None)
    if rows is not None:
        wrong = [
            name
            for name, shape in record["shapes"].items()
            if not shape or shape[0] != rows
        ]
        if wrong:
            return record, (
                f"{arrays_path} does not hold one row for each of the "
                f"{rows} tasks of its configuration in {', '.join(wrong)}"
            )
    return record, None


def is_current(directory, part, config):
    """Is the part saved whole under the current fingerprint?"""
    arrays_path, record_path = _paths(directory, part)
    if not (arrays_path.exists() and record_path.exists()):
        return False
    return _problem(arrays_path, record_path, config)[1] is None


def run_part(directory, part, config, compute, workers, say=None):
    """Compute a part with ``compute(config, workers, say)``, which
    returns (arrays, record), and save it under the fingerprint taken
    before the run.

    Workers import the code when the pool starts. If a hashed source
    changes during the run, the saved part keeps the fingerprint from
    before, so loading it fails as stale; the error here names the files.
    """
    stamp = fingerprint(config)
    start = time.perf_counter()
    arrays, record = compute(config, workers, say)
    record = {
        **record,
        "workers": workers,
        "wall_seconds": time.perf_counter() - start,
        "finished": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    save_part(directory, part, arrays, record, stamp)
    after = fingerprint(config)
    if after.digest != stamp.digest:
        changed = ", ".join(_changes(asdict(stamp), after))
        raise RuntimeError(
            f"{changed} changed while {part} was running; the results were "
            "saved but are stale. Rerun the part."
        )
    return arrays, record


def load_part(directory, part, config):
    """Arrays and record of a saved part; an error if the part is stale or
    not whole (``is_current``)."""
    arrays_path, record_path = _paths(directory, part)
    record, problem = _problem(arrays_path, record_path, config)
    if problem is not None:
        raise ValueError(problem)
    with np.load(arrays_path) as stored:
        arrays = {name: stored[name] for name in stored.files}
    if str(arrays.pop("fingerprint")) != record["fingerprint"]:
        raise ValueError(f"{arrays_path} and {record_path} do not match")
    return arrays, record
