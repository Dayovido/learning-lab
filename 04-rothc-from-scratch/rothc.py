"""RothC-26.3 soil carbon model, written from scratch for learning.

Pools (t C/ha): DPM (decomposable plant material), RPM (resistant plant
material), BIO (microbial biomass), HUM (humified organic matter) and IOM
(inert organic matter, does not change).

Implement each function that raises NotImplementedError, in the order given
in the README, and run `pytest -v` after each.
"""
from __future__ import annotations

import math

import pandas as pd

# Annual decomposition rate constants (per year)
K = {"DPM": 10.0, "RPM": 0.3, "BIO": 0.66, "HUM": 0.02}

# Share of BIO+HUM output that goes to BIO (the rest goes to HUM)
BIO_FRACTION = 0.46

# DPM/RPM ratio of incoming plant material, e.g. 1.44 for most crops and
# improved grassland, 0.67 for unimproved grassland/scrub, 0.25 for woodland.
DPM_RPM_CROP = 1.44


def temperature_modifier(temp_c: float) -> float:
    """Rate modifier a for mean monthly air temperature (°C).

    a = 47.91 / (1 + exp(106.06 / (T + 18.27)))
    For T below -5 °C, a = 0 (no decomposition).
    """
    raise NotImplementedError


def max_tsmd(clay_percent: float, depth_cm: float = 23.0, bare: bool = False) -> float:
    """Maximum topsoil moisture deficit (mm, returned as a NEGATIVE number).

    For a 0–23 cm layer:  max = -(20 + 1.3*clay - 0.01*clay**2)
    Scale linearly for other depths: multiply by depth_cm / 23.
    Bare soil cannot dry as far: divide by 1.8.
    """
    raise NotImplementedError


def moisture_modifier(acc_tsmd: float, max_deficit: float) -> float:
    """Rate modifier b.

    acc_tsmd and max_deficit are both <= 0 (mm).
    If acc_tsmd > 0.444 * max_deficit (i.e. the soil is still fairly wet), b = 1.
    Otherwise b = 0.2 + 0.8 * (max_deficit - acc_tsmd) / (max_deficit - 0.444 * max_deficit)
    """
    raise NotImplementedError


def update_tsmd(acc_tsmd: float, rain_mm: float, evap_mm: float,
                max_deficit: float, bare: bool = False) -> float:
    """Update the accumulated deficit for one month (done for you).

    Open-pan evaporation is converted with a factor 0.75. The deficit
    accumulates when evaporation exceeds rain and can never go below
    max_deficit or above 0.
    """
    acc = acc_tsmd + (rain_mm - 0.75 * evap_mm)
    acc = min(acc, 0.0)
    return max(acc, max_deficit)


def partition_ratio(clay_percent: float) -> float:
    """x = CO2 / (BIO + HUM) for decomposed carbon.

    x = 1.67 * (1.85 + 1.60 * exp(-0.0786 * clay))
    The fraction of decomposed carbon that stays in the soil (as BIO + HUM)
    is then 1 / (1 + x).
    """
    raise NotImplementedError


def iom_falloon(total_soc: float) -> float:
    """Inert organic matter (t C/ha): IOM = 0.049 * SOC ** 1.139."""
    raise NotImplementedError


def step_month(pools: dict, a: float, b: float, c: float, clay_percent: float,
               plant_input: float, fym_input: float = 0.0,
               dpm_rpm: float = DPM_RPM_CROP) -> tuple[dict, float]:
    """Advance the active pools by one month.

    For each active pool i:  remaining = Y_i * exp(-a*b*c*k_i*(1/12))
                             decomposed = Y_i - remaining
    Decomposed carbon from all pools splits into CO2 and (BIO + HUM) with
    partition_ratio(); of the BIO + HUM part, 46 % goes to BIO, 54 % to HUM.

    New plant input splits into DPM and RPM using dpm_rpm
    (DPM share = dpm_rpm / (1 + dpm_rpm)).
    Farmyard manure (fym_input) goes 49 % DPM, 49 % RPM, 2 % HUM.

    c is the plant-cover modifier: 0.6 if soil is vegetated, 1.0 if bare.

    Return (new_pools, co2_released) where new_pools has keys
    DPM, RPM, BIO, HUM, IOM (IOM unchanged).
    """
    raise NotImplementedError


def run(initial: dict, climate: pd.DataFrame, clay_percent: float,
        depth_cm: float = 23.0) -> pd.DataFrame:
    """Run the model month by month.

    climate columns: temp_c, rain_mm, evap_mm, plant_input, covered (bool),
    and optionally fym_input.
    Return a DataFrame with one row per month: DPM, RPM, BIO, HUM, IOM,
    total, co2.
    Remember: the accumulated deficit carries over between months.
    """
    raise NotImplementedError
