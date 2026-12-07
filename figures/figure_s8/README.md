# Supplementary Figure S8: Additional electrophysiological responses

Run from the repository root:

```sh
python -m figures.figure_s8.analyze --config figures/figure_s8/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `cell_endpoints` | `data/figure_s8_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `correlation` | `data/figure_s8_cell_pairs.csv` | `correlation` | `unit_id`, `x`, `y` |

sAHP is percent of pre-drug baseline; membrane change is mV. Correlation x is membrane change and y is firing percent of baseline. These are cell-level summaries from shared mice; no animal-cluster model is fitted, matching the stated manuscript analysis. The fitted band is a nominal pointwise confidence interval for the mean, not a prediction interval.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
