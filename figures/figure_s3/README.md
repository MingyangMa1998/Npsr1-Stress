# Supplementary Figure S3: Baseline chemogenetic EPM controls

Run from the repository root:

```sh
python -m figures.figure_s3.analyze --config figures/figure_s3/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `arm_times` | `data/figure_s3_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

All supplied times are post-CNO values in seconds. The four endpoint-by-construct comparisons form one Holm family; they are distinct from paired Saline/CNO ratio tests in Figure 3.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
