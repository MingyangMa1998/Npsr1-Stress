# Figure 3: Regional screen and baseline POA manipulations

Analyzes regional caspase screening, POA TeNT EPM ratios and paired saline/CNO responses. Regional ratios are normalized to the corresponding WT mean. Regional comparisons use the specified Student or Mann–Whitney tests. Chemogenetic comparisons pair mice by ID and use paired t-tests or Wilcoxon signed-rank tests.

## Run

```sh
python -m figures.figure_03.analyze --config figures/figure_03/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `screen` | data/figure03_screen.csv | `region_normalize` | `unit_id`, `group`, `endpoint`, `value`, `region` |
| `tent` | data/figure03_tent.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `chemogenetics` | data/figure03_chemogenetics.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
