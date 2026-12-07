# Supplementary Figure S6: POA Npsr1 cell identity

Run from the repository root:

```sh
python -m figures.figure_s6.analyze --config figures/figure_s6/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `identity` | `data/figure_s6_typed_counts.csv` | `identity_proportions` | `unit_id`, `excitatory`, `inhibitory` |

Use final animal-level typed Npsr1-positive counts from GSE243489. The denominator is excitatory plus inhibitory nuclei within each animal, and animals receive equal weight. Upstream UMI detection/classification is described in METHODS.md; raw sequencing data are not bundled. This is final S6, although older source code calls this S5b and older Slides call it S7.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
