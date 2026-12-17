"""Drawing a report figure leaves the caller's plotting language intact."""

import matplotlib.pyplot as plt
import pytest

from dagselect import plots
from scripts import make_q1_figures as figures


@pytest.mark.parametrize("language", ["ru", "en"])
def test_notebook_restores_labels(monkeypatch, language):
    original = plots.LANGUAGES[language].copy()
    monkeypatch.setattr(plots, "LABELS", original)
    monkeypatch.setattr("IPython.display.display", lambda image: None)

    def draw(name, parts):
        assert plots.LABELS["group lab"] == "ещё 9 моделей ({})"
        assert plots.LABELS["MH lab 3 informed"] == "цепь, взвешенные ходы"
        if name == "missing":
            raise ValueError("missing part")
        return plt.figure(figsize=(1, 1)), {}

    monkeypatch.setattr(figures, "draw_figure", draw)
    figures.show_figure("equations", {})
    assert plots.LABELS is original
    assert original == plots.LANGUAGES[language]
    with pytest.raises(ValueError, match="missing part"):
        figures.show_figure("missing", {})
    assert plots.LABELS is original
    assert original == plots.LANGUAGES[language]
