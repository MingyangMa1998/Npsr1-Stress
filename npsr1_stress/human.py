"""Human sleep and resilience comparisons, CCA and confidence bands."""
import numpy as np
import pandas as pd
from scipy import stats
from .cca import fit_cca, permutation_test, holm, ols, fixed_coordinate_band
from .density import common_bandwidth, reflected_density
from .transforms import require_columns

XCOLS = ['sleep_duration_free_h', 'ess']
YCOLS = ['cd_risc_10', 'phq_8']
GROUPS = ['Unaffected', 'FNSS']


def analyze(data, cfg):
    require_columns(data, ['unit_id', 'group'])
    if data.unit_id.duplicated().any() or set(data.group) != set(GROUPS):
        raise ValueError('Participant IDs must be unique, with FNSS and Unaffected groups')
    records, descriptive, trends, densities = [], [], [], []
    for panel, columns in [('b', XCOLS), ('c', YCOLS)]:
        subset = data.dropna(subset=columns)
        if subset.groupby('group').size().to_dict() != cfg['expected_n'][panel]:
            raise ValueError('Unexpected complete-case counts')
        if not np.isfinite(subset[columns]).all().all():
            raise ValueError('Nonfinite participant measurements')
        for column in columns:
            a = subset.loc[subset.group.eq('FNSS'), column].to_numpy(float)
            b = subset.loc[subset.group.eq('Unaffected'), column].to_numpy(float)
            test = stats.mannwhitneyu(a, b, method='asymptotic', use_continuity=True, alternative='two-sided')
            records.append(dict(panel=panel, variable=column, U_FNSS=float(test.statistic), p_raw=float(test.pvalue)))
            bounds = (0, 40) if column == 'cd_risc_10' else (0, 24)
            if np.any(np.r_[a, b] < bounds[0]) or np.any(np.r_[a, b] > bounds[1]):
                raise ValueError('Participant measurement is outside its declared scale')
            bandwidth = common_bandwidth([b, a])
            if not np.isfinite(bandwidth) or bandwidth <= 0:
                raise ValueError('Degenerate density bandwidth')
            for group, v in [('FNSS', a), ('Unaffected', b)]:
                grid, density = reflected_density(v, bounds, bandwidth)
                densities.append(pd.DataFrame(dict(panel=panel, variable=column, group=group,
                    x=grid, density=density, bandwidth=bandwidth)))
                margin = stats.t.ppf(.975, len(v)-1)*stats.sem(v)
                descriptive.append(dict(panel=panel, variable=column, group=group, n=len(v),
                    mean=v.mean(), sd=v.std(ddof=1), ci95_low=v.mean()-margin, ci95_high=v.mean()+margin))
        for group in GROUPS:
            part = subset[subset.group.eq(group)]
            intercept, slope = ols(part[columns[0]].to_numpy(float), part[columns[1]].to_numpy(float))
            trends.append(dict(panel=panel, group=group, intercept=intercept, slope=slope,
                x_min=part[columns[0]].min(), x_max=part[columns[0]].max()))
    tests = pd.DataFrame(records)
    tests['p_holm_4'] = holm(tests.p_raw)
    result = {'group_tests': tests, 'descriptive': pd.DataFrame(descriptive), 'ols': pd.DataFrame(trends),
        'bounded_densities': pd.concat(densities, ignore_index=True)}
    if not cfg['run_cca']:
        return result
    data = data.dropna(subset=XCOLS+YCOLS).reset_index(drop=True)
    if data.groupby('group').size().to_dict() != cfg['expected_n']['d']:
        raise ValueError('Unexpected CCA complete-case counts')
    x, y = data[XCOLS].to_numpy(float), data[YCOLS].to_numpy(float)
    if not np.isfinite(np.c_[x, y]).all():
        raise ValueError('Nonfinite CCA input')
    groups = data.group.to_numpy()
    xc, yc = x.copy(), y.copy()
    for group in GROUPS:
        mask = groups == group
        xc[mask] -= xc[mask].mean(0)
        yc[mask] -= yc[mask].mean(0)
    cases = [('Pooled', x, y, None), ('Group-centered', xc, yc, groups),
        ('FNSS', x[groups == 'FNSS'], y[groups == 'FNSS'], None),
        ('Unaffected', x[groups == 'Unaffected'], y[groups == 'Unaffected'], None)]
    if cfg['permutations'] < 1 or cfg['bootstraps'] < 1:
        raise ValueError('Resampling counts must be positive')
    streams = np.random.SeedSequence(cfg['seed']).spawn(7)
    records, model = [], None
    for i, (name, xx, yy, blocks) in enumerate(cases):
        fit = fit_cca(xx, yy)
        test, _ = permutation_test(xx, yy, cfg['permutations'], np.random.default_rng(streams[i]), blocks)
        if not np.isclose(fit['rc'], test['rc_qr'], atol=1e-10):
            raise ValueError('CCA covariance/QR verification failed')
        records.append(dict(analysis=name, n=len(xx), rc=fit['rc'], **test))
        if name == 'Pooled':
            model = fit
    tests = pd.DataFrame(records)
    tests['p_holm_4'] = holm(tests.p_raw)
    result['cca_tests'] = tests
    scores = data[['unit_id', 'group']].copy()
    scores['sleep_score'], scores['resilience_score'] = model['x_score'], model['y_score']
    result['cca_scores'] = scores
    weights = []
    for block, columns in [('x', XCOLS), ('y', YCOLS)]:
        for i, column in enumerate(columns):
            weights.append(dict(block=block, variable=column, weight=model[f'{block}_weights'][i],
                mean=model[f'{block}_mean'][i], sd=model[f'{block}_sd'][i]))
    result['cca_weights'] = pd.DataFrame(weights)
    bands = []
    for i, name in enumerate(['Pooled']+GROUPS):
        part = scores if name == 'Pooled' else scores[scores.group.eq(name)]
        sx, sy = part.sleep_score.to_numpy(), part.resilience_score.to_numpy()
        grid = np.linspace(sx.min(), sx.max(), 200)
        intercept, slope = ols(sx, sy)
        low, high = fixed_coordinate_band(sx, sy, grid, part.group.to_numpy(),
            cfg['bootstraps'], np.random.default_rng(streams[4+i]))
        bands.append(pd.DataFrame(dict(fit=name, x=grid, fitted_mean=intercept+slope*grid,
            ci95_low=low, ci95_high=high)))
    result['cca_fixed_coordinate_bands'] = pd.concat(bands, ignore_index=True)
    return result
