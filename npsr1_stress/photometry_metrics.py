"""Photometry time-window mean, peak and area-under-curve calculations."""
import numpy as np

def parse_time(hhmmss):
    """Convert HHMMSS string to minutes."""
    h = int(hhmmss[0:2])
    m = int(hhmmss[2:4])
    s = int(hhmmss[4:6])
    return h * 60 + m + s / 60

def compute_metrics(df, start_min, end_min):
    """Compute mean, peak, and AUC for a specific time window."""
    mask = (df['Elapsed_Time_Minutes'] >= start_min) & (df['Elapsed_Time_Minutes'] <= end_min)
    sub_df = df[mask]
    
    if len(sub_df) == 0:
        return {'mean': np.nan, 'peak': np.nan, 'auc': np.nan}
        
    mean_val = sub_df['dFF'].mean()
    peak_val = sub_df['dFF'].max()
    auc_val = np.trapezoid(y=sub_df['dFF'], x=sub_df['Elapsed_Time_Minutes'])
    
    return {'mean': mean_val, 'peak': peak_val, 'auc': auc_val}
