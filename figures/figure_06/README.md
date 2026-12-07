# Figure 6: Post-stress recovery endpoints and sleep

Analyzes recovery-related EPM ratios, corticosterone concentrations and scored sleep–wake intervals. EPM comparisons enumerate group-label permutations using mean differences; corticosterone and sleep comparisons use Welch’s t-tests. EPM ratios are dimensionless, corticosterone is measured in ng/mL and sleep outcomes are percentages of scored time. Immediate and recovery endpoints use independent groups.

## Run

```sh
python -m figures.figure_06.analyze --config figures/figure_06/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `endpoints` | data/figure06_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `figure06_sleep` | data/figure06_sleep_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
