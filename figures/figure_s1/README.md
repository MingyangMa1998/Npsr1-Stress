# Supplementary Figure S1: Baseline behavior

Summarizes baseline EPM, open-field and social-interaction measures. Welch’s t-tests compare genotypes for the EPM ratio, social-zone time, corner time and social/corner ratio. EPM component times and open-field endpoints are summarized descriptively.

## Run

```sh
python -m figures.figure_s1.analyze --config figures/figure_s1/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `baseline` | data/figure_s1_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
