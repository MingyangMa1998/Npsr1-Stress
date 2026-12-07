"""Reviewed source definitions, unchanged; see SOURCE_MAP.json."""
import numpy as np
import pandas as pd

def normalize_state_series(df: pd.DataFrame) -> pd.Series:
    if "rawstate" not in df.columns:
        raise ValueError("This version requires 'rawstate' in every CSV (we ignore 'state').")
    s = df["rawstate"].astype(str).str.strip().str.lower()
    mapping = {
        "w": "W", "wake": "W",
        "n": "N", "nrem": "N", "nr": "N",
        "r": "R", "rem": "R",
    }
    out = s.map(mapping).fillna("UNK").rename("state_norm")
    # Memory/perf friendly:
    return pd.Categorical(out, categories=["W","N","R","UNK"])

def minutes_in_state_series(states: pd.Series, sps: float, target: str) -> float:
    return float((states == target).sum() * sps / 60.0)

def safe_div(a: float, b: float) -> float:
    return float(a / b) if (b and not np.isnan(b) and b != 0) else np.nan

def count_transitions(states: pd.Series) -> int:
    ser = pd.Series(states, dtype="category")
    valid = ser[ser != "UNK"]
    if valid.empty:
        return 0
    return int((valid != valid.shift()).sum() - 1) if len(valid) > 1 else 0

def count_bouts(states: pd.Series, target: str) -> int:
    if len(states) == 0:
        return 0
    s = pd.Series(states, dtype="category")
    run_starts = (s == target) & (s.shift(fill_value=None) != target)
    return int(run_starts.sum())

def summarize_interval(states: pd.Series, sps: float) -> dict:
    W_min = minutes_in_state_series(states, sps, "W")
    N_min = minutes_in_state_series(states, sps, "N")
    R_min = minutes_in_state_series(states, sps, "R")
    total_min = W_min + N_min + R_min

    W_pct = safe_div(W_min * 100.0, total_min)
    N_pct = safe_div(N_min * 100.0, total_min)
    R_pct = safe_div(R_min * 100.0, total_min)

    transitions = count_transitions(states)

    bouts_W = count_bouts(states, "W")
    bouts_N = count_bouts(states, "N")
    bouts_R = count_bouts(states, "R")
    bouts_Sleep = bouts_N + bouts_R

    boutlen_W = safe_div(W_min, bouts_W)
    boutlen_N = safe_div(N_min, bouts_N)
    boutlen_R = safe_div(R_min, bouts_R)
    boutlen_Sleep = safe_div(N_min + R_min, bouts_Sleep)

    return {
        "W_min": W_min, "N_min": N_min, "R_min": R_min,
        "total_min": total_min,
        "W_pct": W_pct, "N_pct": N_pct, "R_pct": R_pct,
        "transitions": transitions,
        "bouts_W": bouts_W, "bouts_N": bouts_N, "bouts_R": bouts_R, "bouts_Sleep": bouts_Sleep,
        "boutlen_W": boutlen_W, "boutlen_N": boutlen_N, "boutlen_R": boutlen_R, "boutlen_Sleep": boutlen_Sleep,
    }
