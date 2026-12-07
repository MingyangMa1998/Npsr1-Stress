"""Reviewed source definitions, unchanged; see SOURCE_MAP.json."""
import numpy as np
from scipy.stats import beta

def invsqrt(a):
    vals, vecs = np.linalg.eigh(a)
    if vals.min() <= np.finfo(float).eps * vals.max() * len(vals):
        raise ValueError("CCA requires full-rank within-block covariance matrices")
    return (vecs / np.sqrt(vals)) @ vecs.T

def fit_cca(x, y):
    """First canonical mode via symmetric covariance whitening and SVD."""
    xm, ym = x.mean(0), y.mean(0)
    xs, ys = x.std(0, ddof=1), y.std(0, ddof=1)
    if np.any(xs == 0) or np.any(ys == 0):
        raise ValueError("Constant variable")
    zx, zy = (x-xm)/xs, (y-ym)/ys
    n = len(x)
    wx, wy = invsqrt(zx.T @ zx/(n-1)), invsqrt(zy.T @ zy/(n-1))
    u, roots, vt = np.linalg.svd(wx @ (zx.T @ zy/(n-1)) @ wy)
    ax, ay = wx @ u[:, 0], wy @ vt.T[:, 0]
    # Independent signs give interpretable axes; the displayed slope is negative.
    if np.corrcoef(zx[:, 0], zx @ ax)[0, 1] < 0: ax = -ax
    if np.corrcoef(zy[:, 0], zy @ ay)[0, 1] < 0: ay = -ay
    sx, sy = zx @ ax, zy @ ay
    return dict(rc=float(roots[0]), second_root=float(roots[1]),
                x_weights=ax, y_weights=ay, x_mean=xm, y_mean=ym,
                x_sd=xs, y_sd=ys, x_score=sx, y_score=sy,
                signed_score_r=float(np.corrcoef(sx, sy)[0, 1]))

def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    result = np.empty(len(p))
    result[order] = np.minimum(1., np.maximum.accumulate(p[order] * np.arange(len(p), 0, -1)))
    return result

def permutation_test(x, y, draws, rng, blocks=None):
    """Reoptimize the largest CCA root for each joint row permutation of Y.

    A permutation preserves within-block covariance, so permuting the orthonormal
    Y basis and recomputing singular values is exactly equivalent to refitting.
    Group-centered data use within-group permutations only: these commute with
    group demeaning. This is not a generic residual-permutation procedure.
    """
    qx = np.linalg.qr(x-x.mean(0), mode="reduced")[0]
    qy = np.linalg.qr(y-y.mean(0), mode="reduced")[0]
    observed = float(np.linalg.svd(qx.T @ qy, compute_uv=False)[0])
    n = len(x)
    block_indices = ([np.arange(n)] if blocks is None else
                     [np.flatnonzero(blocks == g) for g in np.unique(blocks)])
    exceed = 0
    null = np.empty(draws)
    for start in range(0, draws, 1000):
        size = min(1000, draws-start)
        idx = np.tile(np.arange(n), (size, 1))
        for members in block_indices:
            idx[:, members] = rng.permuted(np.tile(members, (size, 1)), axis=1)
        cross = np.einsum("ni,bnj->bij", qx, qy[idx], optimize=True)
        roots = np.linalg.svd(cross, compute_uv=False)[:, 0]
        null[start:start+size] = roots
        exceed += int(np.count_nonzero(roots >= observed-1e-12))
    p = (exceed+1)/(draws+1)
    low = 0. if exceed == 0 else float(beta.ppf(.025, exceed, draws-exceed+1))
    high = 1. if exceed == draws else float(beta.ppf(.975, exceed+1, draws-exceed))
    return dict(rc_qr=observed, permutations=draws, exceedances=exceed,
                p_raw=p, null_tail_ci95_low=low, null_tail_ci95_high=high,
                permutation_scheme="unrestricted" if blocks is None else "within group"), null

def ols(x, y):
    dx, dy = x-x.mean(), y-y.mean()
    slope = float(dx @ dy/(dx @ dx))
    return float(y.mean()-slope*x.mean()), slope

def fixed_coordinate_band(x, y, grid, groups, draws, rng):
    """Paired participant resampling; pooled samples are stratified by group."""
    members = [np.flatnonzero(groups == g) for g in np.unique(groups)]
    predictions = np.empty((draws, len(grid)))
    for start in range(0, draws, 1000):
        size = min(1000, draws-start)
        indices = np.concatenate([rng.choice(g, (size, len(g)), replace=True) for g in members], 1)
        xb, yb = x[indices], y[indices]
        mx, my = xb.mean(1), yb.mean(1)
        dx, dy = xb-mx[:, None], yb-my[:, None]
        ss = (dx*dx).sum(1)
        if np.any(ss == 0): raise ValueError("Degenerate bootstrap sample")
        slopes = (dx*dy).sum(1)/ss
        predictions[start:start+size] = (my-slopes*mx)[:, None] + slopes[:, None]*grid
    return np.quantile(predictions, [.025, .975], axis=0)
