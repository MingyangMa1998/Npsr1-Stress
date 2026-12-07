# Figure 4: POA signaling, behavior, sleep and firing

Analyzes restraint-photometry phase means, stress-related EPM ratios, sleep–wake intervals and NPS-evoked firing. Photometry comparisons are paired within mouse. Sleep durations are aggregated from scored bins over the configured light and dark intervals. Firing measurements are expressed as a percentage of baseline and analyzed at the cell level.

## Run

```sh
python -m figures.figure_04.analyze --config figures/figure_04/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `photometry` | data/figure04_photometry.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `epm` | data/figure04_epm.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `figure04_rs` | data/figure04_rs_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `figure04_sds` | data/figure04_sds_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `figure04_receptor` | data/figure04_receptor_bins.csv | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `firing` | data/figure04_firing.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
