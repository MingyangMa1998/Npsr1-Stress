"""Group summaries, sleep intervals and paired changes."""
import numpy as np
import pandas as pd


def require_columns(frame, columns):
    if set(columns)-set(frame):
        raise ValueError(f'Missing columns: {sorted(set(columns)-set(frame))}')
    if frame.empty:
        raise ValueError('Input table is empty')
    if frame[list(columns)].isna().any().any():
        raise ValueError('Required identifiers or measurements are missing')


def summary(frame, by):
    require_columns(frame, ['unit_id', 'value'] + by)
    if frame.duplicated(by+['unit_id']).any():
        raise ValueError('Summaries require one value per experimental unit and endpoint')
    if not np.isfinite(frame.value).all():
        raise ValueError('Infinite measurements are unsupported')
    result = frame.groupby(by, sort=False, dropna=False).value.agg(n='count', mean='mean', sd='std').reset_index()
    result['sem'] = result.sd/np.sqrt(result.n)
    return result


def ratios(frame, job):
    require_columns(frame, ['unit_id', 'group', job['numerator'], job['denominator']])
    out = frame.copy()
    a, b = out[job['numerator']].to_numpy(float), out[job['denominator']].to_numpy(float)
    if not np.isfinite(np.r_[a, b]).all() or np.any(np.r_[a, b] < 0):
        raise ValueError('Time measures must be finite and nonnegative')
    out['value'] = np.divide(a, b, out=np.full(len(a), np.nan), where=b != 0)
    if 'endpoint' in job:
        out['endpoint'] = job['endpoint']
    return out


def region_normalize(frame, control='WT'):
    require_columns(frame, ['unit_id', 'group', 'region', 'value'])
    out = frame.copy()
    references = out[out.group.eq(control)].groupby('region').value.mean()
    denominator = out.region.map(references)
    if denominator.isna().any() or (denominator <= 0).any():
        raise ValueError('Every region needs a positive control mean')
    out['raw_value'] = out.value
    out['value'] = out.value/denominator
    return out


def paired_change(frame, job):
    keys = job['keys']
    require_columns(frame, keys+['condition', 'value'])
    if frame.duplicated(keys+['condition']).any():
        raise ValueError('Duplicate paired observations')
    a, b = job['a'], job['b']
    d = frame[frame.condition.isin([a, b])].pivot(index=keys, columns='condition', values='value')
    if a not in d or b not in d or d.isna().any().any():
        raise ValueError('Each ID must have both paired measurements')
    out = d.reset_index()
    out['value'] = out[a]-out[b]
    if 'endpoint' in job:
        out['endpoint'] = job['endpoint']
    return out


def sleep_intervals(frame, job):
    """Calculate stage duration, percentage and coverage for each interval.

    Source bins must align with the requested interval boundaries.
    """
    keys = ['unit_id', 'group', 'condition', 'stage']
    require_columns(frame, keys+['start_min', 'end_min', 'stage_minutes', 'observed_minutes'])
    if set(frame.stage) != set(job['stages']) or set(frame.condition) != {'D1'}:
        raise ValueError('Supply precisely the declared stages and D1 condition')
    if frame.duplicated(keys+['start_min']).any():
        raise ValueError('Duplicate sleep bins')
    numeric = frame[['start_min', 'end_min', 'stage_minutes', 'observed_minutes']].to_numpy(float)
    if not np.isfinite(numeric).all():
        raise ValueError('Nonfinite sleep bin')
    if ((frame.end_min <= frame.start_min) | (frame.stage_minutes < 0) |
        (frame.observed_minutes < frame.stage_minutes) |
        (frame.observed_minutes > frame.end_min-frame.start_min+1e-8)).any():
        raise ValueError('Invalid bin durations')
    for _, part in frame.groupby(keys):
        part = part.sort_values('start_min')
        if np.any(part.start_min.to_numpy()[1:] < part.end_min.to_numpy()[:-1]-1e-8):
            raise ValueError('Overlapping sleep bins')
    rows = []
    for window in job['windows']:
        lo, hi = window['start_min'], window['end_min']
        if hi <= lo:
            raise ValueError('Window end must exceed start')
        intersects = frame[(frame.start_min < hi) & (frame.end_min > lo)]
        if ((intersects.start_min < lo) | (intersects.end_min > hi)).any():
            raise ValueError('A requested boundary cuts through a source bin')
        groups = {k: p for k, p in intersects.groupby(keys, sort=False)}
        for key in frame[keys].drop_duplicates().itertuples(index=False, name=None):
            part = groups.get(key)
            observed = 0. if part is None else float(part.observed_minutes.sum())
            stage = 0. if part is None else float(part.stage_minutes.sum())
            if job['coverage'] == 'complete' and not np.isclose(observed, hi-lo, atol=1e-8, rtol=0):
                raise ValueError('Observed duration does not cover the full interval')
            if job['coverage'] not in ('complete', 'observed'):
                raise ValueError('Coverage must be explicitly complete or observed')
            rows.append(dict(zip(keys, key)) | dict(window=window['name'], observed_minutes=observed,
                stage_minutes=stage if observed else np.nan, stage_hours=stage/60 if observed else np.nan,
                stage_percent=100*stage/observed if observed else np.nan, coverage=observed/(hi-lo)))
    out = pd.DataFrame(rows)
    out['value'] = out[job['measure']]
    out['endpoint'] = job['endpoint_prefix'] + ':' + out.stage + ':' + out.window
    return out


def cfos_animal_means(frame):
    """Sum left and right within section, then average sections within mouse."""
    require_columns(frame, ['unit_id', 'group', 'section_id', 'left_count', 'right_count'])
    if frame.duplicated(['unit_id', 'section_id']).any():
        raise ValueError('Duplicate section')
    counts = frame[['left_count', 'right_count']].to_numpy(float)
    if not np.isfinite(counts).all() or np.any(counts < 0) or not np.equal(counts, np.rint(counts)).all():
        raise ValueError('Cell counts must be nonnegative integers')
    if frame.groupby('unit_id').group.nunique().gt(1).any():
        raise ValueError('An animal belongs to multiple groups')
    d = frame.assign(bilateral=frame.left_count+frame.right_count)
    out = d.groupby(['unit_id', 'group'], sort=False).bilateral.agg(value='mean', n_sections='size').reset_index()
    out['endpoint'] = 'cfos_bilateral_mean_per_section'
    return out


def identity_proportions(frame):
    require_columns(frame, ['unit_id', 'excitatory', 'inhibitory'])
    if frame.unit_id.duplicated().any():
        raise ValueError('One count row per animal is required')
    a = frame[['excitatory', 'inhibitory']].to_numpy(float)
    if not np.isfinite(a).all() or np.any(a < 0) or not np.equal(a, np.rint(a)).all() or np.any(a.sum(axis=1) == 0):
        raise ValueError('Nonnegative typed-nucleus counts and positive denominators are required')
    out = frame.copy()
    denominator = out.excitatory+out.inhibitory
    return pd.concat([out.assign(group=label, value=100*out[label]/denominator,
        endpoint='typed_npsr1_nuclei_percent') for label in ['excitatory', 'inhibitory']], ignore_index=True)


def tracing_summary(frame, top_n=20):
    """Sum exposure-normalized regional signals and rank the highest regions."""
    require_columns(frame, ['region', 'corrected_signal', 'exposure_seconds'])
    if not np.isfinite(frame[['corrected_signal', 'exposure_seconds']].to_numpy(float)).all() or frame.exposure_seconds.le(0).any():
        raise ValueError('Finite signals and positive exposure times are required')
    d = frame.assign(signal_per_second=frame.corrected_signal/frame.exposure_seconds)
    return d.groupby('region', sort=False).signal_per_second.sum().sort_values(ascending=False).head(top_n).rename('value').reset_index()


def correlation(frame):
    """Cell-level Pearson association and nominal fitted-mean confidence band."""
    from scipy import stats
    require_columns(frame, ['unit_id', 'x', 'y'])
    if frame.unit_id.duplicated().any() or not np.isfinite(frame[['x', 'y']]).all().all():
        raise ValueError('Use one finite complete pair per cell')
    x, y = frame.x.to_numpy(float), frame.y.to_numpy(float)
    if len(x) < 3 or np.ptp(x) == 0 or np.ptp(y) == 0:
        raise ValueError('At least three nonconstant complete pairs are required')
    fit = stats.linregress(x, y)
    grid = np.linspace(x.min(), x.max(), 200)
    residual_sd = np.sqrt(np.sum((y-fit.intercept-fit.slope*x)**2)/(len(x)-2))
    margin = stats.t.ppf(.975, len(x)-2)*residual_sd*np.sqrt(1/len(x)+(grid-x.mean())**2/np.sum((x-x.mean())**2))
    fitted = fit.intercept+fit.slope*grid
    return pd.DataFrame([dict(n_cells=len(x), r=fit.rvalue, p_raw=fit.pvalue, slope=fit.slope,
        intercept=fit.intercept, experimental_unit='cell', clustering_modeled=False)]), pd.DataFrame(dict(x=grid, fitted_mean=fitted, ci95_low=fitted-margin, ci95_high=fitted+margin))
