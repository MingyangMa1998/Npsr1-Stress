# Supplementary Figure S2: Regional TeNT EPM controls

Run from the repository root:

```sh
python -m figures.figure_s2.analyze --config figures/figure_s2/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `regional_controls` | `data/figure_s2_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `region`, `batch` |

Time units are seconds; distance units must match the verified final table; ratios are dimensionless. ACC/BLA use Student tests, POA arm times use exact within-batch coefficient permutations, and POA distance uses an exact Mann–Whitney test. All are unadjusted in the final manuscript.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
