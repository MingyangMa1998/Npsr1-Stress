# Figure 6: Post-stress recovery endpoints and sleep

Run from the repository root:

```sh
python -m figures.figure_06.analyze --config figures/figure_06/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `endpoints` | `data/figure06_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `figure06_sleep` | `data/figure06_sleep_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |

EPM is dimensionless and corticosterone is ng/mL. Immediate/Recovery groups are independent, and behavioral, endocrine and EEG cohorts are separate. EPM tests exhaustively enumerate group labels using the difference in means; do not substitute Monte Carlo sampling. Sleep inference uses the same mice in two windows and compares genotypes within each window, using observed scored-time percentages.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
