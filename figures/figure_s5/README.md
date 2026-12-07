# Supplementary Figure S5: Post-SDS sleep and within-mouse baseline contrasts

Run from the repository root:

```sh
python -m figures.figure_s5.analyze --config figures/figure_s5/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `figure_s5` | `data/figure_s5_bins.csv` | `sleep_intervals` | `unit_id`, `group`, `condition`, `stage`, `start_min`, `end_min`, `stage_minutes`, `observed_minutes` |
| `paired_dark` | `data/figure_s5_paired_dark.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |
| `dark_changes` | `derived from paired_dark` | `paired_change` | `unit_id`, `group`, `endpoint`, `value`, `condition` |

The paired-dark table contains one D1 and one BL value per mouse and stage over ZT12–24, in observed minutes. The dark-changes task computes one D1-minus-BL value per mouse and stage directly from the paired-dark input, preserving exact IDs. BL is the mouse-specific verified reference, not an automatically chosen day. Independent treatment/genotype groups remain separate. All comparisons are unadjusted.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
