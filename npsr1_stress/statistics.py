"""Two-sided statistical comparisons and Holm correction."""
from itertools import combinations, product
from math import comb
import numpy as np
import pandas as pd
from scipy import stats


def adjust_pvalues(values, method):
    p = np.asarray(values, float)
    if not np.isfinite(p).all() or np.any((p < 0) | (p > 1)):
        raise ValueError('Undefined P value; inspect constant or insufficient inputs')
    if method == 'none':
        return p.copy()
    order = np.argsort(p)
    adjusted = np.empty(len(p))
    if method == 'holm':
        adjusted[order] = np.minimum(1, np.maximum.accumulate(p[order] * np.arange(len(p), 0, -1)))
    else:
        raise ValueError('Supported multiplicity policies: none, holm')
    return adjusted


def exact_mean_permutation(a, b, max_allocations=1000000):
    """Enumerate independent group labels; statistic is mean(a) - mean(b)."""
    pooled = np.r_[a, b]
    allocations = comb(len(pooled), len(a))
    if allocations > max_allocations:
        raise ValueError('Exact enumeration exceeds the declared computation limit')
    observed = float(np.mean(a) - np.mean(b))
    total = pooled.sum()
    extreme = 0
    for ix in combinations(range(len(pooled)), len(a)):
        selected = pooled[list(ix)].sum()
        statistic = selected / len(a) - (total-selected) / len(b)
        extreme += abs(statistic) >= abs(observed)-1e-12
    return dict(statistic=observed, p_raw=extreme/allocations, allocations=allocations)


def batch_permutation(frame, group_a, group_b, max_allocations=1000000):
    """Within-batch label enumeration of an OLS group coefficient.

    Within-batch centering removes batch intercepts. Group counts remain fixed
    within every batch, following the POA TeNT arm-time analysis.
    """
    frame = frame.reset_index(drop=True)
    z = frame.group.eq(group_a).to_numpy(float)
    y = frame.value.to_numpy(float)
    blocks = [np.flatnonzero(frame.batch.eq(b)) for b in sorted(frame.batch.unique())]
    allocations = 1
    for ix in blocks:
        allocations *= comb(len(ix), int(z[ix].sum()))
    if allocations > max_allocations:
        raise ValueError('Exact batch enumeration exceeds the declared computation limit')
    choices = [list(combinations(ix, int(z[ix].sum()))) for ix in blocks]
    centered = z.copy()
    for ix in blocks:
        centered[ix] -= z[ix].mean()
    denominator = centered @ centered
    if denominator <= 0:
        raise ValueError('Group and batch are confounded')
    observed = float(centered @ y / denominator)
    extreme = 0
    for chosen in product(*choices):
        labels = np.zeros(len(frame))
        for ix in chosen:
            labels[list(ix)] = 1
        for ix in blocks:
            labels[ix] -= z[ix].mean()
        extreme += abs(labels @ y / denominator) >= abs(observed)-1e-10
    return dict(statistic=observed, p_raw=extreme/allocations, allocations=allocations)


def compare(frame, job):
    """Compare groups or match paired measurements by ID."""
    d = frame.copy()
    for key, value in job.get('where', {}).items():
        d = d[d[key].eq(value)]
    method = job['method']
    factor = job.get('factor', 'group')
    a_name, b_name = job['a'], job['b']
    if a_name == b_name:
        raise ValueError('Two distinct comparison levels are required')
    d = d[d[factor].isin([a_name, b_name])]
    if d.value.isna().any() or not np.isfinite(d.value).all():
        raise ValueError('Comparison values must be finite')
    paired = method in ('paired_t', 'wilcoxon_exact')
    if d.duplicated(['unit_id', factor]).any():
        raise ValueError('More than one value per experimental unit and comparison level')
    if paired:
        table = d.pivot(index='unit_id', columns=factor, values='value')
        if a_name not in table or b_name not in table or table.isna().any().any():
            raise ValueError('Incomplete pairs; no automatic complete-case filtering')
        a, b = table[a_name].to_numpy(), table[b_name].to_numpy()
    else:
        # Independent groups must have distinct experimental units.
        if d.unit_id.duplicated().any():
            raise ValueError('Independent comparison reuses an experimental unit')
        a = d.loc[d[factor].eq(a_name), 'value'].to_numpy()
        b = d.loc[d[factor].eq(b_name), 'value'].to_numpy()
    if min(len(a), len(b)) < 2:
        raise ValueError('At least two experimental units per level are required')
    expected = job.get('expected_n')
    if expected and [len(a), len(b)] != expected:
        raise ValueError(f'Sample-size mismatch for {job["id"]}')
    if method in ('welch', 'student'):
        test = stats.ttest_ind(a, b, equal_var=method == 'student', nan_policy='raise')
    elif method == 'paired_t':
        test = stats.ttest_rel(a, b, nan_policy='raise')
    elif method in ('mannwhitney_exact', 'mannwhitney_asymptotic'):
        if method == 'mannwhitney_exact' and len(np.unique(np.r_[a, b])) != len(a)+len(b):
            raise ValueError('Exact no-tie Mann–Whitney workflow requires distinct values')
        test = stats.mannwhitneyu(a, b, alternative='two-sided',
            method='exact' if method.endswith('_exact') else 'asymptotic', use_continuity=True)
    elif method == 'wilcoxon_exact':
        difference = a-b
        if np.any(difference == 0) or len(np.unique(abs(difference))) != len(difference):
            raise ValueError('Exact signed-rank workflow requires nonzero untied differences')
        test = stats.wilcoxon(a, b, alternative='two-sided', method='exact')
    elif method == 'permutation_exact_mean':
        test = exact_mean_permutation(a, b, job.get('max_allocations', 1000000))
    elif method == 'permutation_within_batch':
        if factor != 'group' or 'batch' not in d or d.batch.isna().any():
            raise ValueError('Batch permutation requires group and complete batch labels')
        test = batch_permutation(d, a_name, b_name, job.get('max_allocations', 1000000))
    else:
        raise ValueError(f'Unsupported method: {method}')
    result = dict(id=job['id'], method=method, factor=factor, a=a_name, b=b_name,
        n_a=len(a), n_b=len(b), mean_a=float(a.mean()), mean_b=float(b.mean()),
        sem_a=float(stats.sem(a)), sem_b=float(stats.sem(b)),
        mean_difference_a_minus_b=float(a.mean()-b.mean()), family=job['family'],
        correction=job['correction'], experimental_unit=job['experimental_unit'])
    if isinstance(test, dict):
        result.update(test)
    else:
        result.update(statistic=float(test.statistic), p_raw=float(test.pvalue))
        if hasattr(test, 'df'):
            ci = test.confidence_interval()
            result.update(df=float(test.df), ci95_low=float(ci.low), ci95_high=float(ci.high))
    return result


def run_comparisons(frame, jobs):
    if len({j['id'] for j in jobs}) != len(jobs):
        raise ValueError('Comparison IDs must be unique')
    rows = [compare(frame, job) for job in jobs]
    if not rows:
        return pd.DataFrame(columns=['id', 'method', 'p_raw', 'p_adjusted', 'family', 'correction'])
    result = pd.DataFrame(rows)
    for family, block in result.groupby('family', sort=False):
        if block.correction.nunique() != 1:
            raise ValueError(f'Inconsistent correction within {family}')
        result.loc[block.index, 'p_adjusted'] = adjust_pvalues(block.p_raw, block.correction.iloc[0])
    return result
