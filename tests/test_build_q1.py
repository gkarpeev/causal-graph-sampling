"""The Markdown, code and stored outputs of the Q1 notebook."""

import ast
from base64 import b64decode
from collections import Counter

import matplotlib.pyplot as plt
import nbformat
import pytest
from nbclient.exceptions import CellExecutionError

from scripts import build_q1 as build


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


def test_each_figure_follows_its_markdown_in_text_order():
    text = """\
<!-- text -->
# Title

A paragraph with <!-- figure: beta --> inside it.
<!-- figure: beta -->
Second result first.

Another paragraph.

<!-- text -->
Transition
<!-- figure: alpha -->
First result last.
"""
    notebook = build.build_notebook(text, {"alpha", "beta"})
    nbformat.validate(notebook)
    assert [(cell.cell_type, cell.source) for cell in notebook.cells] == [
        (
            "markdown",
            "# Title\n\nA paragraph with <!-- figure: beta --> inside it.",
        ),
        ("code", build.SETUP),
        ("markdown", "Second result first.\n\nAnother paragraph."),
        ("code", 'show_figure("beta", parts)'),
        ("markdown", "Transition"),
        ("markdown", "First result last."),
        ("code", 'show_figure("alpha", parts)'),
    ]
    assert "configure()" in notebook.cells[1].source
    assert all(not c.outputs for c in notebook.cells if c.cell_type == "code")


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (
            "Intro\n<!-- figure: alpha -->\nA",
            "1: expected a text or figure marker",
        ),
        (
            "<!-- text -->\nIntro\n<!-- figure: bad -->\nA",
            "3: unknown figure 'bad'",
        ),
        ("<!-- text -->\nIntro", " missing figures: alpha"),
        (
            "<!-- figure: alpha -->\nA\n<!-- figure: alpha -->\nB",
            "3: repeated figure 'alpha', first at line 1",
        ),
        (
            "<!-- text -->\nIntro\n<!-- figure: alpha -->\n  \n",
            "3: empty Markdown block (alpha)",
        ),
    ],
)
def test_bad_blocks_name_the_source_and_the_problem(text, message):
    with pytest.raises(ValueError) as error:
        build.build_notebook(text, {"alpha"}, source="chapter.md")
    assert str(error.value) == f"chapter.md:{message}"


def test_the_paper_shows_every_figure_once():
    text = build.TEXT.read_text(encoding="utf-8")
    notebook = build.build_notebook(text)
    code = [c for c in notebook.cells if c.cell_type == "code"]
    names = []
    for cell in code[1:]:
        (statement,) = ast.parse(cell.source).body
        assert statement.value.func.id == "show_figure"
        names.append(statement.value.args[0].value)
    assert Counter(names) == Counter(build.FIGURES.keys())


def _one_figure():
    name = "criteria_conditions"
    return build.build_notebook(f"<!-- figure: {name} -->\nCriteria", {name})


def test_one_figure_executes_from_the_root_with_picture_and_caption():
    path = build.ROOT / "results" / "q1" / "e1"
    if not all(path.with_suffix(s).exists() for s in (".npz", ".json")):
        pytest.skip("e1 is not stored")
    notebook = build.execute_notebook(_one_figure(), build.ROOT)
    nbformat.validate(notebook)
    setup, description, figure = notebook.cells
    assert setup.execution_count == 1
    assert description.cell_type == "markdown"
    assert figure.execution_count == 2
    picture, caption = figure.outputs
    assert b64decode(picture.data["image/png"]).startswith(
        b"\x89PNG\r\n\x1a\n"
    )
    assert caption.name == "stdout"
    assert "conditions:" in caption.text and "datasets:" in caption.text
    assert "omitted" in caption.text


@pytest.mark.filterwarnings("ignore:To exit:UserWarning:IPython")
def test_the_notebook_stops_at_a_missing_part(tmp_path):
    notebook = _one_figure()
    notebook.cells[0].source += f"\nparts.directory = Path({str(tmp_path)!r})"
    with pytest.raises(CellExecutionError, match="e1: not saved"):
        build.execute_notebook(notebook)
