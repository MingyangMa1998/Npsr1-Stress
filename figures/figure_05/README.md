# Figure 5: POA projections and LHb-related endpoints

Summarizes POA projection signals by region, calculates animal-level LHb c-Fos counts and compares projection-defined EPM responses. Regional signals are corrected for background and exposure time, consolidated by region and ranked. Bilateral c-Fos counts are summed within section and averaged within mouse. c-Fos and EPM group comparisons use Welch’s t-tests.

## Run

```sh
python -m figures.figure_05.analyze --config figures/figure_05/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `tracing` | data/figure05_tracing.csv | `tracing_summary` | `region`, `corrected_signal`, `exposure_seconds` |
| `cfos` | data/figure05_cfos_sections.csv | `cfos_animal_means` | `unit_id`, `group`, `section_id`, `left_count`, `right_count` |
| `projection_epm` | data/figure05_projection_epm.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
