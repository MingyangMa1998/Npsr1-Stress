# Supplementary Figure S5: Post-SDS sleep and within-mouse baseline contrasts

Analyzes NREM and REM intervals after social defeat in saline and CNO groups. Pairs each mouse’s Day 1 and baseline dark-phase durations, calculates D1-minus-BL changes in minutes, applies paired t-tests within treatment and Welch’s t-tests between treatments.

## Run

```sh
python -m figures.figure_s5.analyze --config figures/figure_s5/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `figure_s5` | data/figure_s5_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `paired_dark` | data/figure_s5_paired_dark.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `dark_changes` | Calculated from `paired_dark` | `paired_change` | `unit_id`, `group`, `endpoint`, `value`, `condition` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
