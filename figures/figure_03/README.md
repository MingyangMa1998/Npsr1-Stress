# Figure 3: Regional screen and baseline POA manipulations

Run from the repository root:

```sh
python -m figures.figure_03.analyze --config figures/figure_03/job.json
```

Supply the listed final-analysis tables separately. The job JSON contains no observations. Paths are relative to the current working directory. Choose a new results directory for each run.

| Task | Separate input | Operation | Required columns |
| --- | --- | --- | --- |
| `screen` | `data/figure03_screen.csv` | `region_normalize` | `unit_id`, `group`, `endpoint`, `value`, `region` |
| `tent` | `data/figure03_tent.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value` |
| `chemogenetics` | `data/figure03_chemogenetics.csv` | `long_table` | `unit_id`, `group`, `endpoint`, `value`, `condition` |

Screen input values are unnormalized per-mouse open/closed ratios, with final 13-region names. The adapter divides each region by its WT mean. Tests follow the final per-region method mapping; exact no-tie rank tests stop on tied inputs rather than changing methods. TeNT values remain unnormalized. Paired chemogenetic unit IDs must match across Saline and CNO.

See `METHODS.md` for units, missingness, pairing, exact-test assumptions and validation limits. Histological images, raw recordings, video tracking and artwork assembly are outside these numerical entry points.
