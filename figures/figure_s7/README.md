# Supplementary Figure S7: Sleep after local WT or Y206H expression

Analyzes sleep after local WT or Y206H NPSR1 expression. Summarizes observed stage durations over ZT6–12 and ZT12–24, pairs Day 1 and baseline dark-phase measurements and compares within-mouse changes between receptor-expression groups.

## Run

```sh
python -m figures.figure_s7.analyze --config figures/figure_s7/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `figure_s7` | data/figure_s7_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `paired_dark` | data/figure_s7_paired_dark.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `dark_changes` | Calculated from `paired_dark` | `paired_change` | `unit_id`, `group`, `endpoint`, `value`, `condition` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
