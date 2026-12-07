# Npsr1-Stress

Data-free numerical analysis code organized against the author-designated final
**Npsr1-Stress Paper Manuscript**, read on 7 December 2026. Main Figures 1–6 and
Supplementary Figures S1–S8 have separate entry points and job files.

## Install and run

Use Python 3.10 or later in a dedicated environment, then run from this repository:

```sh
python -m pip install -r requirements.txt
python -m figures.figure_02.analyze --config figures/figure_02/job.json
```

Supply the documented final-analysis CSV tables separately under local `data/`.
Those files are intentionally absent and ignored by Git. Choose a new `output`
directory for each run. Each job writes derived values, actual n, summaries,
explicit test results, the executed job and input/module hashes into `results/`.
No script downloads data, scans recording folders, or modifies a manuscript.

The job files specify comparison methods, sample sizes where verified, and
multiplicity families. They contain no experimental measurements, original
recordings, microscopy, participant/animal lists, selection ledgers or embedded
P values. EEG and behavior upstream repositories remain null as requested.

## What this release does

These are cleaned numerical adapters and selected unchanged utility functions.
Machine-specific historical scripts are not copied wholesale. Runtime numerical
checks do not establish that all manuscript values have been independently
reproduced. See `VALIDATION.md` for completed checks and their scope.
Final per-figure comparison against separately supplied verified tables remains
necessary before calling an individual workflow an exact reproduction.

Raw EEG scoring, video tracking, image registration, raw-image quantification,
waveform extraction, and artwork/Slides editing are outside this release. The
tracing adapter starts with already background-corrected regional signals;
sleep adapters start with final scored-bin summaries. Existing shared plotting
dependencies remain external; no second plotting implementation is introduced.

`FIGURE_MAP.json` is the final-numbering index; `SOURCE_MAP.json` identifies
unchanged extracted functions by source hash; `manuscript_reference.json`
records the manuscript revision. `ADAPTER_PROVENANCE.json` records historical
calculation-reference hashes without bundling their record lists or run snapshots.
`MANIFEST_SHA256.json` lists every permitted
release file except itself. Run `python check_release.py` before packaging.

## Figure entry points


- [Figure 1: Human sleep and resilience](figures/figure_01/README.md)
- [Figure 2: Chronic-stress behavior](figures/figure_02/README.md)
- [Figure 3: Regional screen and baseline POA manipulations](figures/figure_03/README.md)
- [Figure 4: POA signaling, behavior, sleep and firing](figures/figure_04/README.md)
- [Figure 5: POA projections and LHb-related endpoints](figures/figure_05/README.md)
- [Figure 6: Post-stress recovery endpoints and sleep](figures/figure_06/README.md)
- [Supplementary Figure S1: Baseline behavior](figures/figure_s1/README.md)
- [Supplementary Figure S2: Regional TeNT EPM controls](figures/figure_s2/README.md)
- [Supplementary Figure S3: Baseline chemogenetic EPM controls](figures/figure_s3/README.md)
- [Supplementary Figure S4: NREM and REM after restraint](figures/figure_s4/README.md)
- [Supplementary Figure S5: Post-SDS sleep and within-mouse baseline contrasts](figures/figure_s5/README.md)
- [Supplementary Figure S6: POA Npsr1 cell identity](figures/figure_s6/README.md)
- [Supplementary Figure S7: Sleep after local WT or Y206H expression](figures/figure_s7/README.md)
- [Supplementary Figure S8: Additional electrophysiological responses](figures/figure_s8/README.md)
