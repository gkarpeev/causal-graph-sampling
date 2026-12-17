"""Build and execute notebooks/q1_experiment.ipynb from its Markdown.

Run with --no-execute to write the cells without loading any results.
"""

import argparse
import os
import re
import sys
from contextlib import chdir, redirect_stderr, redirect_stdout
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from make_q1_figures import FIGURES  # noqa: E402

TEXT = ROOT / "notebooks" / "q1_experiment_text.md"
NOTEBOOK = TEXT.with_name("q1_experiment.ipynb")
MARKER = re.compile(r"<!-- (?:text|figure: (.+?)) -->")

SETUP = """\
import sys
from pathlib import Path

sys.path.insert(
    0, "../scripts" if Path.cwd().name == "notebooks" else "scripts"
)

from make_q1_figures import RESULTS, Parts, show_figure

from dagselect.plots import configure

configure()
parts = Parts(RESULTS)"""


def build_notebook(text, figures=FIGURES, *, source=TEXT.name):
    """Return an unexecuted notebook with one cell per Markdown block.

    Raise ValueError with the source location for an empty block, an
    unexpected or repeated figure, or an incomplete set of figures.
    """
    lines = text.splitlines()
    markers = [
        (i, match[1])
        for i, line in enumerate(lines, start=1)
        if (match := MARKER.fullmatch(line.strip()))
    ]
    if not markers or any(line.strip() for line in lines[: markers[0][0] - 1]):
        raise ValueError(f"{source}:1: expected a text or figure marker")
    cells, seen = [], {}
    for (line, name), (stop, _) in zip(
        markers, markers[1:] + [(len(lines) + 1, None)]
    ):
        where = f"{source}:{line}"
        markdown = "\n".join(lines[line : stop - 1]).strip("\n")
        if not markdown.strip():
            raise ValueError(
                f"{where}: empty Markdown block ({name or 'text'})"
            )
        cells.append(nbformat.v4.new_markdown_cell(markdown))
        if name is None:
            continue
        if name not in figures:
            raise ValueError(f"{where}: unknown figure {name!r}")
        if name in seen:
            raise ValueError(
                f"{where}: repeated figure {name!r}, "
                f"first at line {seen[name]}"
            )
        seen[name] = line
        cells.append(
            nbformat.v4.new_code_cell(f'show_figure("{name}", parts)')
        )
    missing = sorted(set(figures) - seen.keys())
    if missing:
        raise ValueError(f"{source}: missing figures: {', '.join(missing)}")
    # Keep an introductory heading first and each figure with its text.
    setup = 1 if markers[0][1] is None else 0
    cells.insert(setup, nbformat.v4.new_code_cell(SETUP))
    # Keep a rebuild with the same text and parts reproducible.
    for number, cell in enumerate(cells):
        cell.id = f"q1-{number}"
    return nbformat.v4.new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            }
        },
    )


def execute_notebook(notebook, directory=NOTEBOOK.parent):
    """Execute with this interpreter and return the notebook with outputs.

    A cell error stops execution. An in-process IPython kernel needs no
    listening ports or separate installation of a kernel specification.
    """
    os.environ.setdefault("IPYTHONDIR", str(ROOT / "scratch" / "ipython"))
    from ipykernel.inprocess import InProcessKernelManager

    manager = InProcessKernelManager()
    manager.config.HistoryManager.hist_file = ":memory:"
    initial_path = sys.path.copy()
    manager.start_kernel()
    kernel = manager.kernel
    client = NotebookClient(notebook, km=manager, record_timing=False)
    client.kc = manager.client()
    client.kc.start_channels()
    try:
        # Set the streams before dispatch so IPython associates printed
        # output with the request for the cell that produced it.
        with (
            chdir(directory),
            redirect_stdout(kernel.stdout),
            redirect_stderr(kernel.stderr),
        ):
            return client.execute()
    finally:
        sys.path[:] = initial_path
        client.kc.stop_channels()
        kernel.shell.clear_instance()
        # Some ipykernel versions cancel the periodic cleanup after its
        # loop has stopped. Let the output thread process it before exit.
        cleanup = getattr(kernel.iopub_thread, "_event_pipe_gc_task", None)
        if cleanup is not None:
            cleanup.get_loop().call_soon_threadsafe(cleanup.cancel)
            kernel.stdout.flush()
        manager.shutdown_kernel()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-execute", action="store_true")
    args = parser.parse_args()
    notebook = build_notebook(TEXT.read_text(encoding="utf-8"))
    if not args.no_execute:
        execute_notebook(notebook)
    nbformat.write(notebook, NOTEBOOK)
    print(NOTEBOOK.relative_to(ROOT))


if __name__ == "__main__":
    main()
