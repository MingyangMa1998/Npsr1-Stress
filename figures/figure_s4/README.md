# Supplementary Figure S4: NREM and REM after restraint

Run from the repository root:

```sh
python -m figures.figure_s4.analyze --config figures/figure_s4/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `figure_s4` | `data/figure_s4_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |

Final four-per-group cohort only. Durations are observed minutes, not percentages scaled to full windows. The four stage-by-window Welch comparisons are unadjusted.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
