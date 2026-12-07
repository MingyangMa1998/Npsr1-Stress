# Supplementary Figure S4: NREM and REM after restraint

Aggregates NREM and REM sleep after restraint stress into ZT8–12 and ZT12–24 intervals. Calculates observed stage durations in minutes and compares mCherry and hM3Dq groups with unadjusted Welch’s t-tests.

## Run

```sh
python -m figures.figure_s4.analyze --config figures/figure_s4/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `figure_s4` | data/figure_s4_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
