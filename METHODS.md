# Analysis methods and input formats

## Table conventions

Each Figure job lists the expected columns, input paths and comparison settings.
`unit_id` identifies the participant, mouse or cell used as the experimental unit.
Use a unique identifier across acquisition rounds; preserve the same identifier
for repeated measurements. `group`, `condition` and `endpoint` identify the
comparison levels and outcome. Measurement units are specified in each Figure
README. Paths in job files are relative to the repository root.

Summaries use arithmetic means, sample SD and SEM. Each experimental unit
contributes one value per endpoint. SEM is undefined for a single observation.
Ratios use the specified numerator and denominator; a zero denominator produces
an undefined value. Inference checks that observations are finite, pairs are
complete and experimental units are unique within each comparison.

## Statistical comparisons

Tests are two-sided. `welch` uses unequal group variances and `student` uses
pooled variances. `paired_t` aligns observations by experimental-unit ID.
Exact Mann–Whitney comparisons require untied observations. Exact Wilcoxon
comparisons require nonzero, untied absolute paired differences. Human group
comparisons use asymptotic Mann–Whitney tests with tie and continuity corrections.
Effects are reported as level a minus level b, as defined in each comparison.

Independent exact permutation tests enumerate group-label allocations and use
the absolute difference in group means. POA arm-time tests preserve group sizes
within acquisition batches and use the group coefficient after within-batch
centering. Their interpretation assumes conditional exchangeability within batch.
Job files specify the enumeration limit and the comparison family.

Holm correction is applied within declared families: four human group comparisons,
four CCA first-root tests and the four Supplementary Figure S3 comparisons.
Other configured mouse comparisons report unadjusted P values. Raw and adjusted
P values have distinct output columns.

## Sleep–wake analysis

Scored-bin tables contain `start_min`, `end_min`, `stage_minutes` and
`observed_minutes`, together with mouse, group, condition and stage labels.
Bin times use the recording’s verified time origin. Bins must be non-overlapping
and align with requested interval boundaries. Interval duration is the sum of
observed stage minutes; hours equal minutes divided by 60. Stage percentage is
100 × summed stage minutes / summed observed minutes. Coverage is reported for
each interval, and Figure 6 jobs check complete interval coverage.

For paired baseline contrasts, BL is each mouse’s reference recording. Dark-phase
change is D1 minus BL in minutes. The `paired_change` function matches declared
identifier keys and validates one measurement per condition.

The `sleep_metrics` utility normalizes W/N/R stage aliases and represents
unrecognized stages as UNK. Stage percentages use W+N+R time as the denominator.
Transition counts are calculated after removing UNK epochs, so transitions can
span unknown intervals. Sleep bout count is the sum of NREM and REM bout counts.

## Human sleep and resilience

Figure 1b uses complete sleep-duration/ESS pairs; c uses complete CD-RISC-10/PHQ-8
pairs; d uses complete cases across all four variables. Group summaries include
means, SD and unadjusted 95% Student-t confidence intervals. Bounded marginal
densities use a common pooled within-group bandwidth, reflected Gaussian kernels
and unit-integral normalization over each scale.

CCA standardizes variables using sample SD, whitens block covariance and fits
the first canonical mode by SVD. All displayed scores use pooled means, scales
and weights. First-root significance uses 99,999 psychological-block row
permutations for pooled, group-centered, FNSS and unaffected analyses. Group-centered
permutations remain within groups. Permutation P values are (b+1)/(draws+1).
Fixed-coordinate confidence bands use 10,000 paired participant bootstrap fits,
stratified by group, with seed 20260923. Participant records are the analysis unit.

## Histology, projection signals and cell identity

Figure 5f sums left and right LHb c-Fos counts within section, then averages
sections within mouse. Mice receive equal weight in group summaries. The
`histology_counts` utility manages VGLUT2/c-Fos ROI annotations and count ledgers.

Figure 5a divides background-corrected regional signal contributions by exposure
time, consolidates them by region and reports the 20 highest signals. This is a
descriptive summary from one traced mouse; saturated signals are lower bounds.

Supplementary Figure S6 calculates excitatory and inhibitory percentages among
typed Npsr1-positive nuclei within each animal, then summarizes animals with
equal weights. Npsr1 detection requires at least one UMI. Inhibitory typing detects
Gad1, Gad2 or Slc32a1 without Slc17a6/Slc17a8; excitatory typing uses the converse.

## Electrophysiology

Figure 4o and Supplementary Figure S8 use cell-level normalized firing, sAHP and
membrane-potential measurements. Group comparisons use Student’s t-tests.
Association analysis uses Pearson correlation and an OLS fit with a nominal
pointwise 95% confidence interval for the fitted mean. Cells originate from
shared mice; these calculations use the cell as the unit and do not model
animal-level clustering.

## Output files

Each run writes derived values, group summaries and comparison results as CSV
tables. `executed_job.json` records the configuration; `provenance.json` records
input and code hashes, software versions and method references.
