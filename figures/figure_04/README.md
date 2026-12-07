# Figure 4: POA signaling, behavior, sleep and firing

Run from the repository root:

```sh
python -m figures.figure_04.analyze --config figures/figure_04/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `photometry` | `data/figure04_photometry.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `epm` | `data/figure04_epm.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `figure04_rs` | `data/figure04_rs_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `figure04_sds` | `data/figure04_sds_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `figure04_receptor` | `data/figure04_receptor_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `firing` | `data/figure04_firing.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

Photometry inputs contain one fixed-window phase mean per mouse; ΔF/F scaling must match the source. Window fitting, artifact handling and raw-channel processing are upstream. For sleep, bin times are minutes on the verified ZT axis and condition is D1. Treatment labels remain distinct from genotype labels. Firing is baseline-normalized percent per cell; the final manuscript uses cell-level Student tests despite shared mice, without animal-cluster modeling.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
