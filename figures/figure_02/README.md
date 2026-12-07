# Figure 2: Chronic-stress behavior

Run from the repository root:

```sh
python -m figures.figure_02.analyze --config figures/figure_02/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `endpoints` | `data/figure02_endpoints.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `body_weight` | `data/figure02_weight.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `day` |

Endpoint names: epm_crs_open/closed/ratio, epm_sds_open/closed/ratio, social_sds_social/corner/ratio. Time measures are seconds; ratios are dimensionless. Body-weight values must be the verified change relative to each mouse’s initial weight. Digitized historical day-14 values remain approximate; no image digitization is repeated. Baseline/chronic cohorts are independent. Original mouse-behavior scripts under Figure1 belong here, not to final Figure 1.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
