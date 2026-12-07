# Supplementary Figure S8: Additional electrophysiological responses

Analyzes sAHP amplitude relative to baseline, membrane-potential change and their relationship to normalized firing. Uses cell-level Student’s t-tests and Pearson correlation, with an OLS fitted line and pointwise 95% confidence interval for its mean.

## Run

```sh
python -m figures.figure_s8.analyze --config figures/figure_s8/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `cell_endpoints` | data/figure_s8_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `correlation` | data/figure_s8_cell_pairs.csv | `correlation` | `unit_id`, `x`, `y` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
