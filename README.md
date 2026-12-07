# Npsr1-Stress

Python analysis workflows accompanying the Npsr1-Stress study, organized by
main Figures 1–6 and Supplementary Figures S1–S8.

## Setup

Use Python 3.10 or later. Install the dependencies from the repository root:

```sh
python -m pip install -r requirements.txt
```

## Run an analysis

Each Figure directory contains an `analyze.py` entry point, a `job.json`
configuration and a README describing the analysis and input columns.
Set the input paths and output directory in the job file, then run, for example:

```sh
python -m figures.figure_02.analyze --config figures/figure_02/job.json
```

Results include derived measurements, group means and SEM, statistical
comparisons, the executed configuration and software/input hashes.

## Analyses by Figure

| Figure | Analysis |
| --- | --- |
| [Figure 1](figures/figure_01/README.md) | Human sleep and resilience |
| [Figure 2](figures/figure_02/README.md) | Chronic-stress behavior |
| [Figure 3](figures/figure_03/README.md) | Regional screen and baseline POA manipulations |
| [Figure 4](figures/figure_04/README.md) | POA signaling, behavior, sleep and firing |
| [Figure 5](figures/figure_05/README.md) | POA projections and LHb-related endpoints |
| [Figure 6](figures/figure_06/README.md) | Post-stress recovery endpoints and sleep |
| [Supplementary Figure S1](figures/figure_s1/README.md) | Baseline behavior |
| [Supplementary Figure S2](figures/figure_s2/README.md) | Regional TeNT EPM controls |
| [Supplementary Figure S3](figures/figure_s3/README.md) | Baseline chemogenetic EPM controls |
| [Supplementary Figure S4](figures/figure_s4/README.md) | NREM and REM after restraint |
| [Supplementary Figure S5](figures/figure_s5/README.md) | Post-SDS sleep and within-mouse baseline contrasts |
| [Supplementary Figure S6](figures/figure_s6/README.md) | POA Npsr1 cell identity |
| [Supplementary Figure S7](figures/figure_s7/README.md) | Sleep after local WT or Y206H expression |
| [Supplementary Figure S8](figures/figure_s8/README.md) | Additional electrophysiological responses |

## Shared functions

`npsr1_stress/` contains statistical tests, interval and paired-change calculations,
human CCA and density estimation, sleep-stage summaries, photometry window
metrics and histology count utilities. See [METHODS.md](METHODS.md) for calculation
definitions and experimental-unit conventions.

## Tests

```sh
python -B -m unittest discover -s tests -v
```
