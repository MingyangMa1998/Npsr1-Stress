"""Common-bandwidth reflected density estimates on bounded scales."""
import numpy as np
from scipy.stats import norm

def common_bandwidth(groups):
    # One absolute bandwidth per metric and panel; same smoothing in both groups.
    total_n = sum(len(v) for v in groups)
    pooled_sd = np.sqrt(sum((len(v)-1)*np.var(v,ddof=1) for v in groups)/(total_n-len(groups)))
    return float(pooled_sd*total_n**(-1/5))

def reflected_density(values, bounds, bandwidth):
    lo, hi = bounds
    grid = np.linspace(lo,hi,1001)
    v = np.asarray(values,float)
    density = np.zeros_like(grid)
    # Reflect at physical/scale boundaries so smoothed mass does not leak out.
    for centers in [v,2*lo-v,2*hi-v]:
        density += norm.pdf((grid[:,None]-centers[None,:])/bandwidth).mean(axis=1)/bandwidth
    density /= np.trapezoid(density,grid)
    return grid,density
