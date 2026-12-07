# Supplementary Figure S6: POA Npsr1 cell identity

Calculates animal-level excitatory and inhibitory proportions among typed Npsr1-positive POA nuclei from GSE243489. Each animal’s denominator is its excitatory-plus-inhibitory count. Group summaries give equal weight to animals.

## Run

```sh
python -m figures.figure_s6.analyze --config figures/figure_s6/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `identity` | data/figure_s6_typed_counts.csv | `identity_proportions` | `unit_id`, `excitatory`, `inhibitory` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
