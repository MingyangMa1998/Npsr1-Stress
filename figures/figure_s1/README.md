# Supplementary Figure S1: Baseline behavior

Run from the repository root:

```sh
python -m figures.figure_s1.analyze --config figures/figure_s1/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `baseline` | `data/figure_s1_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

EPM open/closed component times and all open-field measures are descriptive. Only epm_ratio, social_time, corner_time and social_ratio receive the final-manuscript Welch comparisons.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
