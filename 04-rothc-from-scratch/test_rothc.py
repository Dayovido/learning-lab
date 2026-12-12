import math

import pandas as pd
import pytest

import rothc as r


def test_temperature_modifier():
    assert r.temperature_modifier(-10) == 0
    assert r.temperature_modifier(9.25) == pytest.approx(
        47.91 / (1 + math.exp(106.06 / (9.25 + 18.27))))
    # warmer soil decomposes faster
    assert r.temperature_modifier(20) > r.temperature_modifier(10) > r.temperature_modifier(0)


def test_max_tsmd():
    assert r.max_tsmd(20) == pytest.approx(-(20 + 26 - 4))      # -42 mm
    assert r.max_tsmd(20, depth_cm=46) == pytest.approx(-84)
    assert r.max_tsmd(20, bare=True) == pytest.approx(-42 / 1.8)


def test_moisture_modifier():
    m = -42.0
    assert r.moisture_modifier(0.0, m) == 1.0
    assert r.moisture_modifier(-10.0, m) == 1.0
    assert r.moisture_modifier(m, m) == pytest.approx(0.2)        # driest possible
    mid = 0.444 * m
    assert r.moisture_modifier(mid - 1e-9, m) == pytest.approx(1.0, abs=1e-6)


def test_partition_ratio():
    x = r.partition_ratio(23.4)
    assert x == pytest.approx(1.67 * (1.85 + 1.60 * math.exp(-0.0786 * 23.4)))
    # more clay keeps more carbon in the soil
    assert r.partition_ratio(40) < r.partition_ratio(10)


def test_iom():
    assert r.iom_falloon(50) == pytest.approx(0.049 * 50 ** 1.139)


def _pools(dpm=0.5, rpm=5.0, bio=1.0, hum=40.0, iom=3.0):
    return {"DPM": dpm, "RPM": rpm, "BIO": bio, "HUM": hum, "IOM": iom}


def test_step_month_mass_balance():
    p0 = _pools()
    p1, co2 = r.step_month(p0, a=1.0, b=1.0, c=0.6, clay_percent=25, plant_input=0.3)
    before = sum(p0.values()) + 0.3
    after = sum(p1.values()) + co2
    assert after == pytest.approx(before)          # carbon is conserved
    assert co2 > 0
    assert p1["IOM"] == p0["IOM"]
    assert all(v >= 0 for v in p1.values())


def test_step_month_no_decomposition_when_frozen():
    p0 = _pools()
    p1, co2 = r.step_month(p0, a=0.0, b=1.0, c=1.0, clay_percent=25, plant_input=0.0)
    assert co2 == pytest.approx(0.0)
    assert p1 == pytest.approx(p0)


def test_step_month_input_split():
    p0 = _pools(0, 0, 0, 0, 0)
    p1, _ = r.step_month(p0, a=0.0, b=1.0, c=1.0, clay_percent=25, plant_input=2.44)
    assert p1["DPM"] == pytest.approx(1.44)
    assert p1["RPM"] == pytest.approx(1.0)


def test_run_approaches_equilibrium():
    months = 12 * 300
    climate = pd.DataFrame({
        "temp_c": [10.0] * months, "rain_mm": [100.0] * months,
        "evap_mm": [60.0] * months, "plant_input": [0.25] * months,
        "covered": [True] * months,
    })
    out = r.run(_pools(0, 0, 0, 0, 3.0), climate, clay_percent=25)
    assert len(out) == months
    assert {"DPM", "RPM", "BIO", "HUM", "IOM", "total", "co2"} <= set(out.columns)
    early = out["total"].iloc[12 * 50] - out["total"].iloc[12 * 49]
    late = out["total"].iloc[-1] - out["total"].iloc[-13]
    assert late < early            # SOC gain slows down as pools fill
    assert out["total"].iloc[-1] > 3.0
