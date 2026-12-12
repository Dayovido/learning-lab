# 04 · RothC from scratch

**Goal:** implement the Rothamsted Carbon model (RothC-26.3) in plain Python, so I understand every line of the model behind my *Agricultural Systems* paper and can defend it in an interview.

Reference: Coleman, K. & Jenkinson, D.S. (1996, updated 2014). *RothC – A model for the turnover of carbon in soil. Model description and users guide.* Rothamsted Research.

## Steps

Implement the functions in `rothc.py` in this order. Run `pytest -v` after each one.

| # | Function | Model idea |
|---|---|---|
| 1 | `temperature_modifier` | rate factor *a* from mean monthly air temperature |
| 2 | `max_tsmd` | maximum topsoil moisture deficit from clay and depth |
| 3 | `moisture_modifier` | rate factor *b* from accumulated deficit |
| 4 | `partition_ratio` | how decomposed carbon splits into CO₂ vs BIO + HUM (depends on clay) |
| 5 | `iom_falloon` | inert organic matter from total SOC (Falloon et al., 1998) |
| 6 | `step_month` | one monthly update of the four active pools |
| 7 | `run` | loop over months; return a table of pools |

## Then use it

1. Spin-up: run 1,000+ years with constant monthly climate and inputs until pools are at equilibrium; compare the total with a measured SOC value and adjust the input rate.
2. Scenario: from equilibrium, increase inputs by 20 % (e.g. cover crop) and plot 50 years of SOC change.
3. Compare your numbers with **SoilR**'s `RothCModel()` in R for the same inputs. Write down any difference and why.
4. Write a short `NOTES.md`: which assumption matters most for a Niigata Andosol? (Hint: the Japanese Andosol and paddy modifications of RothC by Shirato and colleagues.)

## Done when

All tests pass, and the spin-up + scenario plots are in `figures/`.
