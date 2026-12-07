# Input and analysis conventions

## Common final-analysis tables

Every job lists its exact columns. `unit_id` is a separately supplied stable
participant, animal or cell identifier; the experimental unit is explicitly
recorded per comparison. `group` values must match the job JSON exactly.
`endpoint` distinguishes measures and acquisition contexts. `value` has the
unit described by the Figure README. Table preparation must preserve group,
batch and pairing metadata. When short animal names recur across acquisition
rounds, combine round and animal into a globally unique ID before analysis.
No animal-selection procedure is inferred here.

Only final-analysis tables are accepted. No duplicate unit/endpoint records
are treated as replicates. Incomplete pairs, missing inferential measurements,
sample-size mismatches and unexpected columns stop the job. Undefined ratios
remain NaN in the ratio helper; they must not be replaced by zero. Inference
does not silently drop those rows. Group summaries use arithmetic means,
sample SD and SEM; SEM is undefined for n < 2.

## Statistical methods

Tests are two-sided. `welch` uses unequal variances; `student` uses pooled
variances; `paired_t` aligns exact unit IDs. Exact Mann–Whitney comparisons
require no ties; exact Wilcoxon comparisons require nonzero untied absolute
paired differences. The adapters stop when these assumptions fail, rather
than silently switching to an asymptotic method. Human group comparisons use
asymptotic Mann–Whitney with tie and continuity corrections. Test direction
and mean differences are a minus b as declared by each comparison.

Independent exact permutation tests enumerate all allocations and compare
absolute differences in means. POA arm-time tests enumerate labels within
acquisition batches, preserving batch-specific group sizes, and use a group
coefficient after within-batch centering. Conditional exchangeability is an
assumption. Exact enumeration has an explicit computation limit; no automatic
Monte Carlo replacement is made. All raw P values remain separate from
adjusted P values. Holm adjustment acts only within each declared family.
Most final mouse comparisons are unadjusted; the four S3 comparisons form one
Holm family. No interaction test is inferred from separate endpoint tests.

## Sleep and paired changes

Scored-bin inputs provide observed stage minutes and valid observed minutes,
explicit interval bounds in minutes and verified condition/stage labels.
There is no automatic scoring, padding, smoothing, interpolation, origin shift
or baseline-day selection. Bins cannot overlap or straddle requested interval
boundaries. Stage percentages equal 100 × sum(stage minutes)/sum(observed
minutes), and hours equal summed stage minutes/60. Partial coverage is reported;
it is never extrapolated to a full interval. Figure 6 requests complete coverage.
Input stages and conditions must be restricted to the described workflow.
Do not concatenate cohorts with overlapping local IDs.

For S5/S7, baseline references are mouse-specific. Dark changes are D1 minus BL
in minutes. The reusable `paired_change` function uses declared keys (normally
unit_id, group and stage), validates one observation per condition and preserves
exact pairing. Do not pair independent treatment groups or sort observations
by value to manufacture pairs. Time-course inference is not performed.

The unchanged historical `sleep_metrics` utility normalizes W/N/R aliases and
maps unrecognized stages to UNK. Percentages use W+N+R as denominator. Its
transition function removes UNK first and can therefore bridge unknown epochs;
it does not check timestamp gaps. Sleep bout count is NREM bouts plus REM bouts,
not merged continuous-sleep bouts. This utility is not the default bin adapter.

## Human Figure 1

Complete-case definitions differ between b, c and d, matching the final Methods.
Four group comparisons form one Holm family. CCA standardizes by sample SD,
whitens block covariance and fits the first mode by SVD. Pooled parameters set
all displayed canonical coordinates. The four first-root tests (pooled,
group-centered, FNSS, unaffected) use 99,999 psychological-block row permutations
and a (b+1)/(draws+1) P value; group-centered permutations remain within groups.
They form a second Holm family. Fixed-coordinate bands use 10,000 paired
participant bootstrap fits stratified by group, with seed 20260923. Unchanged
historical fitting/resampling functions are extracted without their historical
reference results. Human participant records are treated as independent.

## Histology, tracing and cell identity

Figure 5f sums bilateral c-Fos counts within each section and averages retained
final-analysis sections within mouse; mice receive equal weight. Section counts
are not independent animals. The historical `histology_counts` utility instead
supports VGLUT2/c-Fos annotation ledgers and is not a substitute for this endpoint.
The ratio-of-sums utility from the previous draft is not silently substituted
for the final NPS/saline comparison.

Figure 5a consolidates already background-corrected signal/exposure contributions
by region and reports the top 20. The separately prepared input must preserve
the verified anatomical consolidation, background and exposure corrections.
Saturated signals are lower bounds; this is not an animal-population comparison.

Final S6 accepts per-animal excitatory/inhibitory Npsr1-positive nucleus counts.
Npsr1 detection is at least one UMI. Inhibitory typing detects Gad1, Gad2 or
Slc32a1 without Slc17a6/Slc17a8; excitatory typing uses the converse. The adapter
starts after typing and uses E+I as each animal’s denominator, then computes
unweighted animal-level percentages and SEM. No nucleus is treated as a mouse.

## Electrophysiology

Figure 4o and S8 use final cell-level baseline-normalized or membrane-change
measurements. Student tests and Pearson correlation match the stated manuscript
analysis. Cells originate from shared mice; animal clustering is not modeled.
The S8 band is the nominal 95% confidence interval for the fitted OLS mean,
not for individual cell predictions. Baseline values and waveform extraction
remain upstream. No raw electrophysiology file is included.

## Scope of reproducibility

This curation does not rerun historical source scripts or change their results.
Selected pure functions are unchanged; numerical adapters refactor calculations
into explicit file-driven interfaces and validate assumptions. Portability,
pairing, exact-permutation logic and selected retained-table comparisons are
checked separately. The complete manuscript, local inventory, raw inputs,
historical reconciliation records and unpublished output snapshots stay outside
the release. No claim of full manuscript reproduction is made without the
necessary separately supplied final-analysis inputs and per-workflow validation.
