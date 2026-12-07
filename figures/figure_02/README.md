# Figure 2: Chronic-stress behavior

Summarizes body-weight change and EPM and social-interaction endpoints after chronic restraint or social defeat stress. Compares WT and Y206H mice using Welch’s t-tests. EPM and social-zone times are in seconds; open/closed and social/corner ratios are dimensionless. Body-weight changes are relative to each mouse’s initial weight; digitized day-14 estimates retain their approximate precision.

## Run

```sh
python -m figures.figure_02.analyze --config figures/figure_02/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `endpoints` | data/figure02_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `body_weight` | data/figure02_weight.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `day` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
