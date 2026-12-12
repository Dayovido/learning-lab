import numpy as np
import pandas as pd
import pytest

from agritools import classify_vigour, evi, ndvi, plot_summary, savi, soc_stock


def test_ndvi_values():
    assert ndvi(0.5, 0.1) == pytest.approx(0.6667, abs=1e-4)
    out = ndvi(np.array([0.4, 0.0]), np.array([0.1, 0.0]))
    assert out[0] == pytest.approx(0.6)
    assert np.isnan(out[1])


def test_savi():
    assert savi(0.5, 0.1) == pytest.approx(1.5 * 0.4 / 1.1)
    assert savi(0.5, 0.1, L=0) == pytest.approx(ndvi(0.5, 0.1))


def test_evi():
    assert evi(0.5, 0.1, 0.05) == pytest.approx(2.5 * 0.4 / (0.5 + 0.6 - 0.375 + 1.0))
    arr = evi(np.array([0.5, 0.3]), np.array([0.1, 0.1]), np.array([0.05, 0.04]))
    assert arr.shape == (2,)


def test_soc_stock():
    # 2 % SOC, BD 1.2, 30 cm -> 72 t C/ha
    assert soc_stock(2.0, 1.2, 30) == pytest.approx(72.0)
    assert soc_stock(2.0, 1.2, 30, coarse_fraction=0.25) == pytest.approx(54.0)


def test_plot_summary():
    df = pd.DataFrame({"plot": ["B", "A", "A", "B", "B"],
                       "soc_percent": [2.0, 1.0, 3.0, 2.0, 2.0]})
    s = plot_summary(df)
    assert list(s.index) == ["A", "B"]
    assert list(s.columns) == ["mean", "std", "n"]
    assert s.loc["A", "mean"] == pytest.approx(2.0)
    assert s.loc["B", "std"] == pytest.approx(0.0)
    assert s.loc["B", "n"] == 3


def test_classify_vigour():
    out = classify_vigour(np.array([0.1, 0.2, 0.49, 0.5, np.nan]))
    assert list(out) == ["bare/sparse", "moderate", "moderate", "vigorous", "no data"]
