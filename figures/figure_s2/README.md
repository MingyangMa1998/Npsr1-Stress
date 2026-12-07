# Supplementary Figure S2: Regional TeNT EPM controls

Analyzes EPM endpoints after regional TeNT expression. ACC/BLA endpoints use Student’s t-tests. POA arm times use exact within-batch label permutations of a batch-adjusted group coefficient; POA distance uses an exact Mann–Whitney test. Comparisons are two-sided and unadjusted.

## Run

```sh
python -m figures.figure_s2.analyze --config figures/figure_s2/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `regional_controls` | data/figure_s2_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `region`, `batch` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
