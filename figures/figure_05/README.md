# Figure 5: POA projections and LHb-related endpoints

Run from the repository root:

```sh
python -m figures.figure_05.analyze --config figures/figure_05/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `tracing` | `data/figure05_tracing.csv` | `tracing_summary` | `region`, `corrected_signal`, `exposure_seconds` |
| `cfos` | `data/figure05_cfos_sections.csv` | `cfos_animal_means` | `unit_id`, `group`, `section_id`, `left_count`, `right_count` |
| `projection_epm` | `data/figure05_projection_epm.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

Tracing accepts already background-corrected regional signal contributions with exposure time, consolidates exposure-normalized signal by region and lists the top 20. It is descriptive from one traced mouse. The image registration and background-correction pipeline is not reconstructed here. For c-Fos, left+right counts are summed within section and averaged within mouse. This final saline/NPS cohort is separate from historical Gq/mCherry VGLUT2/c-Fos counting utilities.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
