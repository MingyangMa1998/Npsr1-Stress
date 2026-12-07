# Figure 1: Human sleep and resilience

Run from the repository root:

```sh
python -m figures.figure_01.analyze --config figures/figure_01/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `participants` | `data/figure01_participants.csv` | `human` | `unit_id`, `group`, `sleep_duration_free_h`, `ess`, `cd_risc_10`, `phq_8` |

Panel b uses complete sleep-duration/ESS pairs; c uses complete CD-RISC-10/PHQ-8 pairs. Panel d uses four-variable complete cases, four first-root permutation tests and fixed pooled CCA coordinates. Human fitting, resampling and bounded-density functions come from the preserved human-code snapshot. Marginal densities are exported as numerical tables; artwork rendering is not included.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
