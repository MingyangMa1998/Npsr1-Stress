# Supplementary Figure S3: Baseline chemogenetic EPM controls

Compares post-CNO EPM arm times between hM4Di and mCherry and between hM3Dq and mCherry. The four endpoint-by-construct Welch comparisons form one Holm correction family. Arm times are measured in seconds.

## Run

```sh
python -m figures.figure_s3.analyze --config figures/figure_s3/job.json
```

Run from the repository root. Set input paths and the output directory in the job file.

## Inputs and tasks

| Task | Input | Operation | Columns |
| --- | --- | --- | --- |
| `arm_times` | data/figure_s3_endpoints.csv | `long_table` | `unit_id`, `group`, `endpoint`, `value` |

## Outputs

The workflow writes derived values, group summaries and statistical comparisons to the configured output directory. See [analysis methods](../../METHODS.md) for units, pairing and statistical details.
