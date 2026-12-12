# 03 · Python for agricultural data

**Goal:** write clean, tested Python for the everyday maths of remote sensing and field data.

## How this works

`agritools.py` has functions with docstrings. Some are done (to show the style), some say `raise NotImplementedError`. Your job is to implement them until all tests pass.

```bash
cd 03-python-for-agri-data
pytest -v              # red = still to do, green = done
```

## Tasks

| Function | Status at start | What you practise |
|---|---|---|
| `ndvi` | done (example) | NumPy arrays, safe division |
| `savi` | **TODO** | translating a formula from a paper into code |
| `evi` | **TODO** | same, more terms |
| `soc_stock` | **TODO** | unit conversion (% → t C/ha) |
| `plot_summary` | **TODO** | pandas `groupby` |
| `classify_vigour` | **TODO** | `np.select` / conditions |

Then, in `explore.ipynb` (create it yourself):

1. Load `practice/soil_samples.csv` from track 01 with pandas, compute SOC stock per sample (assume bulk density 1.2 g/cm³, depth 30 cm), and plot mean ± SD per plot with matplotlib.
2. Download one Sentinel-2 L2A tile for your study area from the Copernicus Data Space Ecosystem, read bands B04 and B08 with `rasterio`, compute NDVI with **your** `ndvi()` function, and save a PNG map.
3. Write one paragraph on what you would check before trusting the map (clouds, scaling factor, date).

## Done when

`pytest` shows all green and the notebook is committed with outputs cleared of anything private.
