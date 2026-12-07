# Figure 1: Human sleep and resilience

Analyzes sleep duration, ESS, CD-RISC-10 and PHQ-8 scores. Computes group comparisons with Holm correction, ordinary least-squares trends, bounded marginal densities and canonical correlation analysis (CCA) with permutation tests and bootstrap confidence bands.

## Run

```sh
python -m figures.figure_01.analyze --config figures/figure_01/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `participants` | data/figure01_participants.csv | `human` | `unit_id`, `group`, `sleep_duration_free_h`, `ess`, `cd_risc_10`, `phq_8` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
