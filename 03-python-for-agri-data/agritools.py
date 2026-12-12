"""Small, tested helpers for agricultural remote sensing and soil data.

Implement every function that raises NotImplementedError, then run `pytest -v`.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def ndvi(nir, red):
    """Normalized Difference Vegetation Index.

    NDVI = (NIR - Red) / (NIR + Red)

    Works on numbers or NumPy arrays. Where NIR + Red == 0 the result is NaN
    instead of a division error.
    """
    nir = np.asarray(nir, dtype=float)
    red = np.asarray(red, dtype=float)
    denom = nir + red
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(denom == 0, np.nan, (nir - red) / denom)
    return out


def savi(nir, red, L=0.5):
    """Soil-Adjusted Vegetation Index (Huete, 1988).

    SAVI = (1 + L) * (NIR - Red) / (NIR + Red + L)

    L = 0.5 is the usual soil-brightness correction. Return NaN where the
    denominator is 0, like ndvi().
    """
    raise NotImplementedError


def evi(nir, red, blue, G=2.5, C1=6.0, C2=7.5, L=1.0):
    """Enhanced Vegetation Index (Huete et al., 2002).

    EVI = G * (NIR - Red) / (NIR + C1*Red - C2*Blue + L)

    Inputs are surface reflectance (0–1). Return NaN where the denominator is 0.
    """
    raise NotImplementedError


def soc_stock(soc_percent, bulk_density_g_cm3, depth_cm, coarse_fraction=0.0):
    """Soil organic carbon stock in t C/ha.

    stock = SOC(%) * BD(g/cm3) * depth(cm) * (1 - coarse_fraction)

    (The units work out: % × g/cm3 × cm gives t/ha. Check this yourself on
    paper and write the reasoning as a comment.)
    """
    raise NotImplementedError


def plot_summary(df: pd.DataFrame, value_col: str = "soc_percent") -> pd.DataFrame:
    """Mean, standard deviation and count of `value_col` for each plot.

    Input columns: 'plot' and `value_col`.
    Return a DataFrame indexed by plot with columns ['mean', 'std', 'n'],
    sorted by plot name.
    """
    raise NotImplementedError


def classify_vigour(ndvi_values):
    """Label crop vigour from NDVI.

    NDVI < 0.2        -> "bare/sparse"
    0.2 <= NDVI < 0.5 -> "moderate"
    NDVI >= 0.5       -> "vigorous"
    NaN               -> "no data"

    Return a NumPy array of strings with the same shape as the input.
    """
    raise NotImplementedError
