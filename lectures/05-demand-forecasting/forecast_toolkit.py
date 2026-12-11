"""
forecast_toolkit.py -- reusable functions for time-series demand forecasting
ISYE 466/566, Analysis and Design of Supply Chain Systems, NIU, Fall 2026

Implements the standard procedure in "Forecasting-Standard-Procedure.md":
the static model, moving average, simple exponential smoothing,
trend-corrected exponential smoothing (Holt's model), and trend- and
seasonality-corrected exponential smoothing (Winters' model; the textbook
writes "Winter's model"), with Chopra's Chapter 6 update equations, plus
helpers for data windows, selecting the smoothing constants, error measures,
period-by-period tables of intermediate results, verification, plots, and an
Excel export with live formulas.

Terminology (Chopra, Chapter 6)
-------------------------------
D_t   actual demand observed in period t
F_t   forecast of demand for period t
E_t   forecast error in period t, E_t = F_t - D_t;  A_t = |E_t| (absolute error)
L_t   estimate of level at the end of period t   (static model: L = level at t = 0)
T_t   estimate of trend at the end of period t
S_t   estimate of seasonal factor for period t
alpha smoothing constant for level
beta  smoothing constant for trend
gamma smoothing constant for seasonal factor
N     number of periods in the moving average

Conventions used throughout
---------------------------
* D is a 1-D NumPy array of demand; D[t-1] is the demand in period t (t = 1..n).
* Forecast arrays have length n + 1 and are indexed by period: F[t] is the
  forecast for period t. F[0] is unused; periods without a forecast are NaN.
* A window is a tuple (first period, last period), both inclusive.
* p is the periodicity (12 for monthly data with a yearly cycle, 4 for quarterly).
* Errors follow Chopra: E_t = F_t - D_t (positive = over-forecast).

This code was prepared with the assistance of Claude (Anthropic). The instructor is
responsible for all content and any errors. License: MIT (see LICENSE at the repository root).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize

__all__ = [
    "make_windows", "deseasonalize", "ols", "static_estimates", "static_forecast",
    "init_ses", "init_holt", "init_winters",
    "run_moving_average", "run_ses", "run_holt", "run_winters",
    "tune_moving_average", "tune_ses", "tune_holt", "tune_winters",
    "error_measures", "compare", "fixed_origin", "verify_with_statsmodels",
    "plot_series", "plot_seasonal_profile", "plot_windows", "plot_forecasts", "COLORS",
    "add_error_columns", "trace_moving_average", "trace_ses", "trace_holt", "trace_winters",
    "static_tables", "show_ses_steps", "show_holt_steps", "show_winters_steps",
    "forecast_future", "export_workbook", "pretty",
    "init_full_training", "fit_joint", "frozen_forecasts",
]

INK, MUTED = "#0b0b0b", "#8a8984"
COLORS = {"Static": "#2a78d6", "Moving average": "#eb6834", "Simple ES": "#1baf7a",
          "Holt": "#eda100", "Winters": "#e87ba4"}


# =============================================================================
# 1. Data windows
# =============================================================================
def make_windows(n, p, init_cycles=2, test_periods=None):
    """Split periods 1..n into initialization, tuning (selection of the smoothing
    constants), and test windows.

    init_cycles  : number of whole seasonal cycles used for initialization (>= 2
                   is required by the centered moving average used in Winters').
    test_periods : length of the test window (default: one cycle, p periods).
    Returns (INIT, TUNE, TEST) as (first, last) tuples.
    """
    n_init = init_cycles * p
    n_test = p if test_periods is None else test_periods
    if n_init + n_test >= n:
        raise ValueError("Not enough data: initialization + test windows leave no tuning periods.")
    return (1, n_init), (n_init + 1, n - n_test), (n - n_test + 1, n)


# =============================================================================
# 2. Static model (deseasonalize -> regression -> seasonal factors)
# =============================================================================
def deseasonalize(D, p):
    """Centered moving average over one cycle (Chopra's deseasonalizing formula).
    Returns a dict {period t: deseasonalized demand} for the interior periods."""
    D = np.asarray(D, float)
    out = {}
    for t in range(p // 2 + 1, len(D) - p // 2 + 1):
        if p % 2 == 0:
            s = D[t - 1 - p // 2] + D[t - 1 + p // 2] + 2 * D[t - p // 2: t - 1 + p // 2].sum()
            out[t] = s / (2 * p)
        else:
            out[t] = D[t - 1 - p // 2: t + p // 2].mean()
    return out


def ols(x, y):
    """Least-squares intercept and slope of y on x."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    slope = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
    return y.mean() - slope * x.mean(), slope


def static_estimates(D, p):
    """Level L (at t = 0), trend T, and seasonal factors S[0..p-1] from all of D.
    S[m] is the factor for periods t with (t - 1) % p == m."""
    D = np.asarray(D, float)
    ds = deseasonalize(D, p)
    L, T = ols(list(ds.keys()), list(ds.values()))
    t = np.arange(1, len(D) + 1)
    ratio = D / (L + T * t)
    S = np.array([ratio[m::p].mean() for m in range(p)])
    return L, T, S


def static_forecast(D, p, fit_window, n_total=None):
    """Fit the static model on fit_window (must start at period 1) and forecast
    every period 1..n_total with F_t = (L + T t) S_t."""
    n_total = len(D) if n_total is None else n_total
    L, T, S = static_estimates(np.asarray(D, float)[: fit_window[1]], p)
    F = np.full(n_total + 1, np.nan)
    t = np.arange(1, n_total + 1)
    F[1:] = (L + T * t) * S[(t - 1) % p]
    return F, (L, T, S)


# =============================================================================
# 3. Initial estimates for adaptive methods (initialization window only)
# =============================================================================
def init_ses(D, init_window):
    """Initial level = mean demand over the initialization window."""
    lo, hi = init_window
    return np.asarray(D, float)[lo - 1: hi].mean()


def init_holt(D, init_window):
    """Regression of raw demand on t over the initialization window.
    Returns (level, trend) at the END of the window."""
    lo, hi = init_window
    a, b = ols(np.arange(lo, hi + 1), np.asarray(D, float)[lo - 1: hi])
    return a + hi * b, b


def init_winters(D, p, init_window):
    """Static procedure applied to the initialization window (which must start
    at period 1 and contain at least 2 cycles). Returns (level at end of window,
    trend, seasonal factors S[0..p-1] indexed by (t - 1) % p)."""
    lo, hi = init_window
    if lo != 1 or hi < 2 * p:
        raise ValueError("Winters' initialization needs a window starting at 1 with >= 2 cycles.")
    L0, T0, S = static_estimates(np.asarray(D, float)[:hi], p)
    return L0 + hi * T0, T0, S


# =============================================================================
# 4. Adaptive methods: one-step-ahead forecasts from the end of the init window
#    start = last period of the initialization window; end = last period to run
# =============================================================================
def run_moving_average(D, N, start, end=None):
    """F_t = average of the N most recent observations. Returns (F, final level)."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    F = np.full(len(D) + 1, np.nan)
    for t in range(start + 1, end + 1):
        F[t] = D[t - 1 - N: t - 1].mean()
    return F, D[end - N: end].mean()


def run_ses(D, alpha, L, start, end=None):
    """Simple exponential smoothing. L = level at the end of period `start`.
    L_t = alpha D_t + (1 - alpha) L_{t-1};  F_{t+1} = L_t. Returns (F, final L)."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    F = np.full(len(D) + 1, np.nan)
    for t in range(start + 1, end + 1):
        F[t] = L
        L = alpha * D[t - 1] + (1 - alpha) * L
    return F, L


def run_holt(D, alpha, beta, L, T, start, end=None):
    """Holt's model. L_t = alpha D_t + (1-alpha)(L_{t-1} + T_{t-1});
    T_t = beta (L_t - L_{t-1}) + (1-beta) T_{t-1};  F_{t+1} = L_t + T_t.
    Returns (F, (final L, final T))."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    F = np.full(len(D) + 1, np.nan)
    for t in range(start + 1, end + 1):
        F[t] = L + T
        L_new = alpha * D[t - 1] + (1 - alpha) * (L + T)
        T = beta * (L_new - L) + (1 - beta) * T
        L = L_new
    return F, (L, T)


def run_winters(D, alpha, beta, gamma, L, T, S0, p, start, end=None):
    """Winters' model (Chopra's form).
    F_t = (L_{t-1} + T_{t-1}) S_t
    L_t = alpha D_t / S_t + (1 - alpha)(L_{t-1} + T_{t-1})
    T_t = beta (L_t - L_{t-1}) + (1 - beta) T_{t-1}
    S_{t+p} = gamma D_t / L_t + (1 - gamma) S_t
    S0[m] is the initial factor for periods with (t - 1) % p == m.
    Returns (F, (final L, final T, dict of seasonal factors by period))."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    S = {start + 1 + k: S0[(start + k) % p] for k in range(p)}
    F = np.full(len(D) + 1, np.nan)
    for t in range(start + 1, end + 1):
        F[t] = (L + T) * S[t]
        L_new = alpha * D[t - 1] / S[t] + (1 - alpha) * (L + T)
        T = beta * (L_new - L) + (1 - beta) * T
        L = L_new
        S[t + p] = gamma * D[t - 1] / L + (1 - gamma) * S[t]
    return F, (L, T, S)


# =============================================================================
# 5. Error measures
# =============================================================================
def error_measures(D, F, window):
    """Chopra's error measures over window: MSE, MAD, MAPE (%), bias, and the
    minimum and maximum tracking signal (TS_t = sum of errors / MAD_t)."""
    D = np.asarray(D, float)
    lo, hi = window
    t = np.arange(lo, hi + 1)
    E = F[t] - D[t - 1]
    mad_t = np.cumsum(np.abs(E)) / np.arange(1, len(E) + 1)
    ts = np.cumsum(E) / mad_t
    return {"MSE": np.mean(E ** 2), "MAD": np.mean(np.abs(E)),
            "MAPE (%)": 100 * np.mean(np.abs(E) / D[t - 1]), "Bias": np.mean(E),
            "TS min": ts.min(), "TS max": ts.max()}


def _mse(D, F, window):
    lo, hi = window
    t = np.arange(lo, hi + 1)
    return np.mean((F[t] - np.asarray(D, float)[t - 1]) ** 2)


def compare(D, forecasts, window, decimals=1):
    """Table of error measures for several forecast arrays {name: F} over window."""
    return pd.DataFrame({k: error_measures(D, F, window) for k, F in forecasts.items()}).T.round(decimals)


# =============================================================================
# 6. Selecting the smoothing constants ("tuning"): minimize MSE over the tuning window
# =============================================================================
def tune_moving_average(D, start, tune_window, N_max=None):
    """Select the number of periods N in 1..N_max (default: start) for the moving
    average. Returns (N, tuning MSE)."""
    N_max = start if N_max is None else N_max
    scores = {N: _mse(D, run_moving_average(D, N, start)[0], tune_window) for N in range(1, N_max + 1)}
    N = min(scores, key=scores.get)
    return N, scores[N]


def tune_ses(D, L0, start, tune_window, step=0.01):
    """Select the smoothing constant for level, alpha, by grid search.
    Returns (alpha, tuning MSE)."""
    grid = np.round(np.arange(0, 1 + 1e-9, step), 4)
    scores = {a: _mse(D, run_ses(D, a, L0, start)[0], tune_window) for a in grid}
    a = min(scores, key=scores.get)
    return a, scores[a]


def tune_holt(D, L0, T0, start, tune_window, step=0.02):
    """Select the smoothing constants (alpha, beta) by grid search.
    Returns ((alpha, beta), tuning MSE)."""
    grid = np.round(np.arange(0, 1 + 1e-9, step), 4)
    best = min((_mse(D, run_holt(D, a, b, L0, T0, start)[0], tune_window), a, b) for a in grid for b in grid)
    return (best[1], best[2]), best[0]


def tune_winters(D, L0, T0, S0, p, start, tune_window, step=0.05, refine=True):
    """Select the smoothing constants (alpha, beta, gamma) by grid search, then L-BFGS-B refinement started
    from the best grid point. Returns ((alpha, beta, gamma), tuning MSE)."""
    grid = np.round(np.arange(0, 1 + 1e-9, step), 4)
    f = lambda x: _mse(D, run_winters(D, *x, L0, T0, S0, p, start)[0], tune_window)
    best = min((f((a, b, g)), a, b, g) for a in grid for b in grid for g in grid)
    if not refine:
        return tuple(best[1:]), best[0]
    res = minimize(f, x0=best[1:], bounds=[(0, 1)] * 3, method="L-BFGS-B")
    if res.fun <= best[0]:
        return tuple(float(v) for v in res.x), float(res.fun)
    return tuple(best[1:]), best[0]


# =============================================================================
# 7. Fixed-origin (multi-step) forecasts from the end of period `origin`
# =============================================================================
def fixed_origin(state, method, origin, horizon, p=None, n_total=None):
    """Forecasts for periods origin+1 .. origin+horizon from a final state,
    with no further updating.
    method: "level" (state = L; moving average or simple ES),
            "holt" (state = (L, T)), or "winters" (state = (L, T, S dict)).
    Returns a forecast array indexed by period (length n_total + 1)."""
    n_total = origin + horizon if n_total is None else n_total
    F = np.full(n_total + 1, np.nan)
    h = np.arange(1, horizon + 1)
    if method == "level":
        F[origin + h] = state
    elif method == "holt":
        L, T = state
        F[origin + h] = L + h * T
    elif method == "winters":
        L, T, S = state
        F[origin + h] = [(L + k * T) * S[origin + 1 + (k - 1) % p] for k in h]
    else:
        raise ValueError("method must be 'level', 'holt', or 'winters'")
    return F


# =============================================================================
# 8. Verification against statsmodels
# =============================================================================
def verify_with_statsmodels(D, start, alpha_ses, L_ses, holt_params, L_holt, T_holt):
    """Maximum absolute difference between the hand-coded simple ES and Holt's
    forecasts and the statsmodels forecasts with identical inputs. Values near
    zero (rounding error) confirm the hand-coded functions."""
    from statsmodels.tsa.holtwinters import SimpleExpSmoothing, Holt
    D = np.asarray(D, float)
    y = D[start:]
    m1 = SimpleExpSmoothing(y, initialization_method="known", initial_level=L_ses).fit(
        smoothing_level=alpha_ses, optimized=False)
    m2 = Holt(y, initialization_method="known", initial_level=L_holt, initial_trend=T_holt).fit(
        smoothing_level=holt_params[0], smoothing_trend=holt_params[1], optimized=False)
    d1 = np.max(np.abs(run_ses(D, alpha_ses, L_ses, start)[0][start + 1:] - m1.fittedvalues))
    d2 = np.max(np.abs(run_holt(D, *holt_params, L_holt, T_holt, start)[0][start + 1:] - m2.fittedvalues))
    return {"Simple ES": d1, "Holt": d2}


# =============================================================================
# 9. Plots
# =============================================================================
def _style(ax, title, ylabel):
    ax.set_title(title); ax.set_ylabel(ylabel)
    ax.grid(True, color="#e5e4df"); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)


def plot_series(D, title="Demand", ylabel="Demand", x=None):
    """Time plot of the series."""
    fig, ax = plt.subplots(figsize=(10, 4))
    x = np.arange(1, len(D) + 1) if x is None else x
    ax.plot(x, D, color=INK, linewidth=1.8)
    _style(ax, title, ylabel); plt.show()


def plot_seasonal_profile(D, p, title="Seasonal profile", ylabel="Demand", labels=None):
    """One gray line per complete cycle and the mean across cycles (black)."""
    D = np.asarray(D, float)
    k = len(D) // p
    fig, ax = plt.subplots(figsize=(8, 4))
    pos = np.arange(1, p + 1)
    for c in range(k):
        ax.plot(pos, D[c * p:(c + 1) * p], color=MUTED, linewidth=1)
    ax.plot(pos, D[:k * p].reshape(k, p).mean(axis=0), color=INK, linewidth=2.5, label="Mean across cycles")
    if labels is not None:
        ax.set_xticks(pos, labels)
    ax.legend(frameon=False); _style(ax, title, ylabel); plt.show()


def plot_windows(D, windows, names=("Initialization", "Tuning", "Test"), ylabel="Demand"):
    """Time plot with the data windows shaded."""
    fig, ax = plt.subplots(figsize=(10, 4))
    t = np.arange(1, len(D) + 1)
    ax.plot(t, D, color=INK, linewidth=1.8)
    for (lo, hi), lab, shade in zip(windows, names, ["#f0efea", "#ffffff", "#e3eefa"]):
        ax.axvspan(lo - 0.5, hi + 0.5, color=shade, zorder=0)
        ax.text((lo + hi) / 2, max(D) * 1.02, lab, ha="center", color="#52514e")
    _style(ax, "Data windows", ylabel); ax.set_xlabel("Period t"); plt.show()


def plot_forecasts(D, forecasts, window, title="Actual demand and forecasts", ylabel="Demand"):
    """Actual demand and selected forecast arrays over window."""
    lo, hi = window
    t = np.arange(lo, hi + 1)
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(t, np.asarray(D, float)[t - 1], color=INK, linewidth=2.5, label="Actual")
    for name, F in forecasts.items():
        ax.plot(t, F[t], color=COLORS.get(name), linewidth=1.8, label=name)
    ax.set_xlabel("Period t")
    ax.legend(frameon=False, ncol=len(forecasts) + 1, loc="upper center", bbox_to_anchor=(0.5, -0.15))
    _style(ax, title, ylabel); plt.show()


# =============================================================================
# 10. Period-by-period tables of intermediate results (as in Chopra's Excel figures)
# =============================================================================
def add_error_columns(df):
    """Add Chopra's error columns to a table with columns 'D_t' and 'F_t'.
    Running measures (MSE_t, MAD_t, MAPE_t, TS_t) accumulate from the first row
    that has a forecast."""
    df = df.copy()
    has_f = df["F_t"].notna()
    E = (df["F_t"] - df["D_t"]).where(has_f)
    A = E.abs()
    k = has_f.cumsum().where(has_f)
    df["E_t"] = E
    df["A_t"] = A
    df["MSE_t"] = (E ** 2).fillna(0).cumsum().where(has_f) / k
    df["MAD_t"] = A.fillna(0).cumsum().where(has_f) / k
    df["% error"] = 100 * A / df["D_t"]
    df["MAPE_t"] = df["% error"].fillna(0).cumsum().where(has_f) / k
    df["TS_t"] = E.fillna(0).cumsum().where(has_f) / df["MAD_t"]
    return df


def _finish(rows, labels, window):
    df = pd.DataFrame(rows).set_index("t")
    if labels is not None:
        df.insert(0, "Month", [labels[t - 1] if 1 <= t <= len(labels) else "" for t in df.index])
    if window is not None:
        lo, hi = window
        first = lo - 1 if (lo - 1) in df.index else lo
        df = df.loc[first:hi].copy()
        df.loc[df.index < lo, "F_t"] = np.nan   # the row before the window shows estimates only
    return add_error_columns(df)


def trace_moving_average(D, N, start, end=None, window=None, labels=None):
    """Table of the moving average: level L_t (mean of the last N demands) and
    forecast F_{t+1} = L_t, from period `start` to `end`. `window` = (first, last)
    period whose rows (and running error measures) are shown."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    rows = []
    for t in range(start, end + 1):
        rows.append({"t": t, "D_t": D[t - 1],
                     "L_t": D[t - N: t].mean(),
                     "F_t": D[t - 1 - N: t - 1].mean() if t > start else np.nan})
    return _finish(rows, labels, window)


def trace_ses(D, alpha, L, start, end=None, window=None, labels=None):
    """Table of simple exponential smoothing: F_t = L_{t-1};
    L_t = alpha D_t + (1 - alpha) L_{t-1}. The first row (t = start) shows the
    initial level."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    rows = [{"t": start, "D_t": D[start - 1], "L_t": L, "F_t": np.nan}]
    for t in range(start + 1, end + 1):
        F = L
        L = alpha * D[t - 1] + (1 - alpha) * L
        rows.append({"t": t, "D_t": D[t - 1], "L_t": L, "F_t": F})
    return _finish(rows, labels, window)


def trace_holt(D, alpha, beta, L, T, start, end=None, window=None, labels=None):
    """Table of Holt's model: F_t = L_{t-1} + T_{t-1};
    L_t = alpha D_t + (1 - alpha)(L_{t-1} + T_{t-1});
    T_t = beta (L_t - L_{t-1}) + (1 - beta) T_{t-1}."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    rows = [{"t": start, "D_t": D[start - 1], "L_t": L, "T_t": T, "F_t": np.nan}]
    for t in range(start + 1, end + 1):
        F = L + T
        L_new = alpha * D[t - 1] + (1 - alpha) * (L + T)
        T = beta * (L_new - L) + (1 - beta) * T
        L = L_new
        rows.append({"t": t, "D_t": D[t - 1], "L_t": L, "T_t": T, "F_t": F})
    return _finish(rows, labels, window)


def trace_winters(D, alpha, beta, gamma, L, T, S0, p, start, end=None, window=None, labels=None):
    """Table of Winters' model (Chopra's form):
    F_t = (L_{t-1} + T_{t-1}) S_t;  L_t = alpha D_t/S_t + (1 - alpha)(L_{t-1} + T_{t-1});
    T_t = beta (L_t - L_{t-1}) + (1 - beta) T_{t-1};  S_{t+p} = gamma D_t/L_t + (1 - gamma) S_t.
    Column S_t is the seasonal factor used for period t; column 'S_t+p (revised)' is the
    factor computed in period t for the same season one cycle later."""
    D = np.asarray(D, float); end = len(D) if end is None else end
    S = {start + 1 + k: S0[(start + k) % p] for k in range(p)}
    rows = [{"t": start, "D_t": D[start - 1], "L_t": L, "T_t": T, "S_t": np.nan,
             "S_t+p (revised)": np.nan, "F_t": np.nan}]
    for t in range(start + 1, end + 1):
        F = (L + T) * S[t]
        L_new = alpha * D[t - 1] / S[t] + (1 - alpha) * (L + T)
        T = beta * (L_new - L) + (1 - beta) * T
        L = L_new
        S[t + p] = gamma * D[t - 1] / L + (1 - gamma) * S[t]
        rows.append({"t": t, "D_t": D[t - 1], "L_t": L, "T_t": T, "S_t": S[t],
                     "S_t+p (revised)": S[t + p], "F_t": F})
    return _finish(rows, labels, window)


# =============================================================================
# 11. Static model: intermediate tables
# =============================================================================
def static_tables(D, p, fit_window, labels=None):
    """Intermediate results of the static model fitted on fit_window = (1, n1).
    Returns (period table, seasonal-factor table, (L, T, S)).
    Period table: D_t, deseasonalized demand Dbar_t (centered moving average),
    regression line L + T t, seasonal factor of period t Sbar_t = D_t / (L + T t).
    Seasonal-factor table: Sbar_t arranged by season (rows) and cycle (columns),
    with the average S over cycles, which is the seasonal factor used to forecast."""
    D = np.asarray(D, float)
    n1 = fit_window[1]
    ds = deseasonalize(D[:n1], p)
    L, T = ols(list(ds.keys()), list(ds.values()))
    t = np.arange(1, n1 + 1)
    tab = pd.DataFrame({"t": t, "D_t": D[:n1]}).set_index("t")
    if labels is not None:
        tab.insert(0, "Month", labels[:n1])
    tab["Deseasonalized Dbar_t"] = [ds.get(k, np.nan) for k in t]
    tab["L + T t"] = L + T * t
    tab["Sbar_t = D_t/(L+Tt)"] = D[:n1] / (L + T * t)
    k = n1 // p + (1 if n1 % p else 0)
    grid = np.full((p, k), np.nan)
    for i, v in enumerate(tab["Sbar_t = D_t/(L+Tt)"].values):
        grid[i % p, i // p] = v
    cols = [f"Cycle {c + 1}" for c in range(k)] if labels is None else [str(labels[c * p]).split()[-1] for c in range(k)]
    st = pd.DataFrame(grid, columns=cols)
    st.index = [f"Season {m + 1}" for m in range(p)] if labels is None else [labels[m] .split()[0] for m in range(p)]
    S = np.nanmean(grid, axis=1)
    st["Seasonal factor S (average)"] = S
    return tab, st, (L, T, S)


# =============================================================================
# 12. Worked arithmetic for the first periods (printed, as on the textbook slides)
# =============================================================================
def show_ses_steps(D, alpha, L, start, k=2):
    """Print the arithmetic of simple exponential smoothing for the first k periods."""
    D = np.asarray(D, float)
    for t in range(start + 1, start + k + 1):
        F = L
        L_new = alpha * D[t - 1] + (1 - alpha) * L
        print(f"Period {t}:  F_{t} = L_{t-1} = {F:,.1f}")
        print(f"   observe D_{t} = {D[t-1]:,.0f};  E_{t} = F_{t} - D_{t} = {F - D[t-1]:,.1f}")
        print(f"   L_{t} = alpha D_{t} + (1 - alpha) L_{t-1} = {alpha} x {D[t-1]:,.0f} + {1-alpha:.2f} x {L:,.1f} = {L_new:,.1f}\n")
        L = L_new


def show_holt_steps(D, alpha, beta, L, T, start, k=2):
    """Print the arithmetic of Holt's model for the first k periods."""
    D = np.asarray(D, float)
    for t in range(start + 1, start + k + 1):
        F = L + T
        L_new = alpha * D[t - 1] + (1 - alpha) * (L + T)
        T_new = beta * (L_new - L) + (1 - beta) * T
        print(f"Period {t}:  F_{t} = L_{t-1} + T_{t-1} = {L:,.1f} + {T:,.1f} = {F:,.1f}")
        print(f"   observe D_{t} = {D[t-1]:,.0f};  E_{t} = {F - D[t-1]:,.1f}")
        print(f"   L_{t} = alpha D_{t} + (1 - alpha)(L_{t-1} + T_{t-1}) = {alpha} x {D[t-1]:,.0f} + {1-alpha:.2f} x {F:,.1f} = {L_new:,.1f}")
        print(f"   T_{t} = beta (L_{t} - L_{t-1}) + (1 - beta) T_{t-1} = {beta} x ({L_new:,.1f} - {L:,.1f}) + {1-beta:.2f} x {T:,.1f} = {T_new:,.2f}\n")
        L, T = L_new, T_new


def show_winters_steps(D, alpha, beta, gamma, L, T, S0, p, start, k=2):
    """Print the arithmetic of Winters' model for the first k periods."""
    D = np.asarray(D, float)
    S = {start + 1 + j: S0[(start + j) % p] for j in range(p)}
    for t in range(start + 1, start + k + 1):
        F = (L + T) * S[t]
        L_new = alpha * D[t - 1] / S[t] + (1 - alpha) * (L + T)
        T_new = beta * (L_new - L) + (1 - beta) * T
        S_new = gamma * D[t - 1] / L_new + (1 - gamma) * S[t]
        print(f"Period {t}:  F_{t} = (L_{t-1} + T_{t-1}) S_{t} = ({L:,.1f} + {T:,.1f}) x {S[t]:.3f} = {F:,.1f}")
        print(f"   observe D_{t} = {D[t-1]:,.0f};  E_{t} = {F - D[t-1]:,.1f}")
        print(f"   L_{t} = alpha (D_{t}/S_{t}) + (1 - alpha)(L_{t-1} + T_{t-1}) = {alpha} x ({D[t-1]:,.0f}/{S[t]:.3f}) + {1-alpha:.2f} x {L + T:,.1f} = {L_new:,.1f}")
        print(f"   T_{t} = beta (L_{t} - L_{t-1}) + (1 - beta) T_{t-1} = {beta} x ({L_new:,.1f} - {L:,.1f}) + {1-beta:.2f} x {T:,.2f} = {T_new:,.2f}")
        print(f"   S_{t+p} = gamma (D_{t}/L_{t}) + (1 - gamma) S_{t} = {gamma} x ({D[t-1]:,.0f}/{L_new:,.1f}) + {1-gamma:.2f} x {S[t]:.3f} = {S_new:.3f}\n")
        S[t + p] = S_new
        L, T = L_new, T_new


# =============================================================================
# 13. Forecasts of future periods
# =============================================================================
def forecast_future(state, method, last_period, horizon, p=None, labels=None):
    """Forecasts for periods last_period+1 .. last_period+horizon from the estimates
    at the end of the last observed period (smoothing constants already selected;
    estimates updated through last_period). Returns a DataFrame with the forecast
    and, for Winters' model, the level, trend, and seasonal factor used."""
    h = np.arange(1, horizon + 1)
    out = pd.DataFrame({"t": last_period + h, "l (periods ahead)": h}).set_index("t")
    if labels is not None:
        out.insert(0, "Month", list(labels))
    if method == "level":
        out["F"] = state
    elif method == "holt":
        L, T = state
        out["L + l T"] = L + h * T
        out["F"] = L + h * T
    elif method == "winters":
        L, T, S = state
        Sv = np.array([S[last_period + 1 + (k - 1) % p] for k in h])
        out["L + l T"] = L + h * T
        out["S"] = Sv
        out["F = (L + l T) S"] = (L + h * T) * Sv
    else:
        raise ValueError("method must be 'level', 'holt', or 'winters'")
    return out


# =============================================================================
# 14. Excel export with live formulas
# =============================================================================
def export_workbook(path, D, p, windows, constants, labels=None, horizon=12, test_forecasts="updated"):
    """Write an Excel workbook in which every intermediate result is a live
    formula, in the layout of Chopra's Excel figures: one sheet each for the
    data, the static model, Winters' initialization, the moving average, simple
    exponential smoothing, Holt's model, and Winters' model, plus a summary of
    error measures on the tuning and test windows. Smoothing constants sit in
    input cells, so they can be changed by hand or selected with Excel Solver
    (minimize the tuning-window MSE cell).
    windows        : (INIT, TUNE, TEST)
    constants      : dict with keys N, alpha_ses, alpha_holt, beta_holt,
                     alpha_w, beta_w, gamma_w
    test_forecasts : "updated" (default) -- estimates keep being updated through
                     the test window (one-period-ahead forecasts);
                     "frozen" -- every period after the tuning window is forecast
                     from the estimates at the end of the tuning window, without
                     updating (rows after period n continue the same forecasts).
    """
    frozen = test_forecasts == "frozen"
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    D = np.asarray(D, float)
    n = len(D)
    INIT, TUNE, TEST = windows
    n0, n1 = INIT[1], TUNE[1]
    h = p // 2
    labels = labels if labels is not None else [""] * n
    bold = Font(bold=True)
    inp = PatternFill("solid", fgColor="FFF2CC")
    wb = Workbook()

    # ---- Data
    ws = wb.active; ws.title = "Data"
    ws.append(["t", "Month", "D_t"])
    for t in range(1, n + 1):
        ws.append([t, labels[t - 1], float(D[t - 1])])
    Dref = lambda t: f"Data!$C${t + 1}"

    def header(ws, cols):
        ws.append(cols)
        for c in ws[1]:
            c.font = bold

    # ---- Static model (fit on periods 1..n1)
    ws = wb.create_sheet("Static")
    header(ws, ["t", "Month", "D_t", "Deseasonalized Dbar_t", "L + T t", "Sbar_t", "Season", "S (seasonal factor)", "F_t", "E_t"])
    first_ds, last_ds = h + 1, n1 - h
    for t in range(1, n + horizon + 1):
        r = t + 1
        row = [t, labels[t - 1] if t <= n else "", f"={Dref(t)}" if t <= n else None]
        if first_ds <= t <= last_ds:
            if p % 2 == 0:
                row.append(f"=(C{r - h}+C{r + h}+2*SUM(C{r - h + 1}:C{r + h - 1}))/{2 * p}")
            else:
                row.append(f"=AVERAGE(C{r - h}:C{r + h})")
        else:
            row.append(None)
        row.append(f"=$M$2+$M$3*A{r}")
        row.append(f"=C{r}/E{r}" if t <= n1 else None)
        row.append(f"=MOD(A{r}-1,{p})+1")
        row.append(f"=AVERAGEIFS($F$2:$F${n1 + 1},$G$2:$G${n1 + 1},G{r})")
        row.append(f"=E{r}*H{r}")
        row.append(f"=I{r}-C{r}" if t <= n else None)
        ws.append(row)
    ws["L1"], ws["M1"] = "Static estimates", None
    ws["L2"], ws["M2"] = "L (level at t = 0)", f"=INTERCEPT(D{first_ds + 1}:D{last_ds + 1},A{first_ds + 1}:A{last_ds + 1})"
    ws["L3"], ws["M3"] = "T (trend)", f"=SLOPE(D{first_ds + 1}:D{last_ds + 1},A{first_ds + 1}:A{last_ds + 1})"
    ws["L4"], ws["M4"] = "Fit window ends at period", n1
    ws["L1"].font = bold

    # ---- Winters' initialization (static procedure on periods 1..n0)
    wi = wb.create_sheet("Winters init")
    header(wi, ["t", "D_t", "Deseasonalized Dbar_t", "L0 + T0 t", "Sbar_t", "Season", "Initial S"])
    for t in range(1, n0 + 1):
        r = t + 1
        ds = (f"=(B{r - h}+B{r + h}+2*SUM(B{r - h + 1}:B{r + h - 1}))/{2 * p}" if (p % 2 == 0 and h + 1 <= t <= n0 - h) else None)
        wi.append([t, f"={Dref(t)}", ds, f"=$J$2+$J$3*A{r}", f"=B{r}/D{r}", f"=MOD(A{r}-1,{p})+1",
                   f"=AVERAGEIFS($E$2:$E${n0 + 1},$F$2:$F${n0 + 1},F{r})"])
    wi["I2"], wi["J2"] = "L0 (level at t = 0)", f"=INTERCEPT(C{h + 2}:C{n0 - h + 1},A{h + 2}:A{n0 - h + 1})"
    wi["I3"], wi["J3"] = "T0 (trend)", f"=SLOPE(C{h + 2}:C{n0 - h + 1},A{h + 2}:A{n0 - h + 1})"
    wi["I4"], wi["J4"] = f"L_{n0} = L0 + {n0} T0", f"=J2+{n0}*J3"

    def method_sheet(name, cols, params):
        ws = wb.create_sheet(name)
        header(ws, cols)
        col0 = len(cols) + 2
        from openpyxl.utils import get_column_letter as gl
        refs = {}
        for i, (lab, val) in enumerate(params):
            refs[lab] = f"${gl(col0 + 1)}${2 + i}"
        pending.append((ws, params, col0))      # written after the table rows
        return ws, refs, col0

    pending = []
    R = lambda t: t - n0 + 2          # sheet row of period t in method sheets
    err_cols = ["E_t", "A_t", "% error", "MSE_t", "MAD_t", "MAPE_t", "TS_t"]

    def error_formulas(colF, colD, r, t, c0):
        # c0: letter of E_t column; running measures start at period n0+1
        from openpyxl.utils import column_index_from_string as ci, get_column_letter as gl
        E, A, P, MSE, MAD = c0, gl(ci(c0) + 1), gl(ci(c0) + 2), gl(ci(c0) + 3), gl(ci(c0) + 4)
        f = R(n0 + 1)
        return [f"={colF}{r}-{colD}{r}", f"=ABS({E}{r})", f"=100*{A}{r}/{colD}{r}",
                f"=SUMSQ({E}${f}:{E}{r})/COUNT({E}${f}:{E}{r})", f"=AVERAGE({A}${f}:{A}{r})",
                f"=AVERAGE({P}${f}:{P}{r})", f"=SUM({E}${f}:{E}{r})/{MAD}{r}"]

    # ---- Moving average
    ws, ref, _ = method_sheet("Moving average", ["t", "Month", "D_t", "L_t", "F_t"] + err_cols, [("N", int(constants["N"]))])
    N = ref["N"]
    for t in range(n0, n + horizon + 1):
        r = R(t)
        if frozen and t > n1:
            row = [t, labels[t - 1] if t <= n else "", f"={Dref(t)}" if t <= n else None, None, f"=$D${R(n1)}"]
            row += error_formulas("E", "C", r, t, "F") if t <= n else []
        elif t <= n:
            row = [t, labels[t - 1], f"={Dref(t)}", f"=AVERAGE(OFFSET(Data!$C${t + 1},1-{N},0,{N},1))"]
            row.append(f"=D{r - 1}" if t > n0 else None)
            row += error_formulas("E", "C", r, t, "F") if t > n0 else []
        else:
            row = [t, "", None, None, f"=$D${R(n)}"]
        ws.append(row)

    # ---- Simple exponential smoothing
    ws, ref, _ = method_sheet("Simple ES", ["t", "Month", "D_t", "L_t", "F_t"] + err_cols,
                              [("alpha", float(constants["alpha_ses"])), (f"L_{n0} (initial level)", f"=AVERAGE(Data!$C$2:$C${n0 + 1})")])
    a = ref["alpha"]
    for t in range(n0, n + horizon + 1):
        r = R(t)
        if t == n0:
            row = [t, labels[t - 1], f"={Dref(t)}", f"={ref[f'L_{n0} (initial level)']}", None]
        elif frozen and t > n1:
            row = [t, labels[t - 1] if t <= n else "", f"={Dref(t)}" if t <= n else None, None, f"=$D${R(n1)}"]
            row += error_formulas("E", "C", r, t, "F") if t <= n else []
        elif t <= n:
            row = [t, labels[t - 1], f"={Dref(t)}", f"={a}*C{r}+(1-{a})*D{r - 1}", f"=D{r - 1}"] + error_formulas("E", "C", r, t, "F")
        else:
            row = [t, "", None, None, f"=$D${R(n)}"]
        ws.append(row)

    # ---- Holt's model
    ws, ref, _ = method_sheet("Holt", ["t", "Month", "D_t", "L_t", "T_t", "F_t"] + err_cols,
                              [("alpha", float(constants["alpha_holt"])), ("beta", float(constants["beta_holt"])),
                               ("a (intercept)", f"=INTERCEPT(Data!$C$2:$C${n0 + 1},Data!$A$2:$A${n0 + 1})"),
                               ("b (slope)", f"=SLOPE(Data!$C$2:$C${n0 + 1},Data!$A$2:$A${n0 + 1})")])
    a, b = ref["alpha"], ref["beta"]
    for t in range(n0, n + horizon + 1):
        r = R(t)
        if t == n0:
            row = [t, labels[t - 1], f"={Dref(t)}", f"={ref['a (intercept)']}+{n0}*{ref['b (slope)']}", f"={ref['b (slope)']}", None]
        elif frozen and t > n1:
            row = [t, labels[t - 1] if t <= n else "", f"={Dref(t)}" if t <= n else None, None, None,
                   f"=$D${R(n1)}+{t - n1}*$E${R(n1)}"]
            row += error_formulas("F", "C", r, t, "G") if t <= n else []
        elif t <= n:
            row = [t, labels[t - 1], f"={Dref(t)}", f"={a}*C{r}+(1-{a})*(D{r - 1}+E{r - 1})",
                   f"={b}*(D{r}-D{r - 1})+(1-{b})*E{r - 1}", f"=D{r - 1}+E{r - 1}"] + error_formulas("F", "C", r, t, "G")
        else:
            row = [t, "", None, None, None, f"=$D${R(n)}+{t - n}*$E${R(n)}"]
        ws.append(row)

    # ---- Winters' model
    ws, ref, _ = method_sheet("Winters", ["t", "Month", "D_t", "L_t", "T_t", "S_t", "S_t+p (revised)", "F_t"] + err_cols,
                              [("alpha", float(constants["alpha_w"])), ("beta", float(constants["beta_w"])),
                               ("gamma", float(constants["gamma_w"])), ("p", p)])
    a, b, g = ref["alpha"], ref["beta"], ref["gamma"]
    for t in range(n0, n + horizon + 1):
        r = R(t)
        if t == n0:
            row = [t, labels[t - 1], f"={Dref(t)}", "='Winters init'!$J$4", "='Winters init'!$J$3", None, None, None]
        else:
            if t <= n0 + p:
                S = f"='Winters init'!G{((t - 1) % p) + 2}"
            elif frozen and t - p > n1:
                S = f"=F{r - p}"          # factor not revised after the tuning window: reuse it
            else:
                S = f"=G{r - p}"
            if frozen and t > n1:
                row = [t, labels[t - 1] if t <= n else "", f"={Dref(t)}" if t <= n else None, None, None, S, None,
                       f"=($D${R(n1)}+{t - n1}*$E${R(n1)})*F{r}"]
                row += error_formulas("H", "C", r, t, "I") if t <= n else []
            elif t <= n:
                row = [t, labels[t - 1], f"={Dref(t)}", f"={a}*C{r}/F{r}+(1-{a})*(D{r - 1}+E{r - 1})",
                       f"={b}*(D{r}-D{r - 1})+(1-{b})*E{r - 1}", S, f"={g}*C{r}/D{r}+(1-{g})*F{r}",
                       f"=(D{r - 1}+E{r - 1})*F{r}"] + error_formulas("H", "C", r, t, "I")
            else:
                row = [t, "", None, None, None, S, None, f"=($D${R(n)}+{t - n}*$E${R(n)})*F{r}"]
        ws.append(row)

    for ws_, params_, col0_ in pending:
        for i, (lab, val) in enumerate(params_):
            ws_.cell(row=2 + i, column=col0_, value=lab).font = bold
            c = ws_.cell(row=2 + i, column=col0_ + 1, value=val)
            if not (isinstance(val, str) and val.startswith("=")):
                c.fill = inp

    # ---- Summary of error measures
    sm = wb.create_sheet("Summary", 1)
    header(sm, ["Method", "Tuning MSE", "Test MSE", "Test MAD", "Test MAPE (%)", "Test bias"])
    specs = [("Moving average", "E", "F", "H"), ("Simple ES", "E", "F", "H"), ("Holt", "F", "G", "I"), ("Winters", "H", "I", "K")]
    for name, Fc, Ec, Pc in specs:
        q = f"'{name}'!"
        tu = f"{q}{Ec}{R(TUNE[0])}:{Ec}{R(TUNE[1])}"
        te = f"{q}{Ec}{R(TEST[0])}:{Ec}{R(TEST[1])}"
        from openpyxl.utils import column_index_from_string as ci, get_column_letter as gl
        Ac = gl(ci(Ec) + 1)
        sm.append([name, f"=SUMSQ({tu})/COUNT({tu})", f"=SUMSQ({te})/COUNT({te})",
                   f"=AVERAGE({q}{Ac}{R(TEST[0])}:{Ac}{R(TEST[1])})",
                   f"=AVERAGE({q}{Pc}{R(TEST[0])}:{Pc}{R(TEST[1])})", f"=AVERAGE({te})"])
    st = "Static!"
    te = f"{st}J{TEST[0] + 1}:J{TEST[1] + 1}"
    sm.append(["Static", None, f"=SUMSQ({te})/COUNT({te})", f"=SUMPRODUCT(ABS({te}))/COUNT({te})",
               f"=100*SUMPRODUCT(ABS({te})/{st}C{TEST[0] + 1}:C{TEST[1] + 1})/COUNT({te})", f"=AVERAGE({te})"])
    sm["H1"] = "Notes"
    sm["H2"] = f"Windows: initialization {INIT[0]}-{INIT[1]}, tuning {TUNE[0]}-{TUNE[1]}, test {TEST[0]}-{TEST[1]}."
    sm["H3"] = "Smoothing constants are the yellow input cells on each method sheet."
    sm["H4"] = "Excel Solver: set the Tuning MSE cell as the objective (Min), change the constants, bounds 0 to 1."
    if frozen:
        sm["H5"] = (f"Every period after {n1} is forecast from the estimates at the end of period {n1}, "
                    f"without updating: F = L_{n1} (+ l T_{n1}) (x S).")
    else:
        sm["H5"] = f"Rows after period {n} are forecasts of future periods from the estimates at the end of period {n}."
    wb.save(path)
    return path


# =============================================================================
# 15. Display helper
# =============================================================================
_DEC = {"L + T t": 1, "Deseasonalized Dbar_t": 1, "Sbar_t = D_t/(L+Tt)": 3, "D_t": 0, "L_t": 1, "T_t": 2, "S_t": 3, "S_t+p (revised)": 3, "F_t": 1, "E_t": 1, "A_t": 1,
        "MSE_t": 0, "MAD_t": 1, "% error": 1, "MAPE_t": 1, "TS_t": 2}

def pretty(df, head=None, tail=None):
    """Round a table of intermediate results for display (and optionally show only
    the first `head` and last `tail` rows)."""
    out = df.copy()
    for c in out.columns:
        if c == "D_t" and out[c].notna().all():
            out[c] = out[c].round(0).astype(int)
        elif c in _DEC:
            out[c] = out[c].round(_DEC[c])
        elif out[c].dtype.kind == "f":
            out[c] = out[c].round(3)
    if head is not None or tail is not None:
        parts = [out.head(head or 0), out.tail(tail or 0)]
        out = pd.concat([x for x in parts if len(x)])
        out = out[~out.index.duplicated()]
    return out.fillna("")


# =============================================================================
# 16. Initial estimates and smoothing constants: Chopra's procedure and joint
#     estimation (both use the whole training window and start at t = 0)
# =============================================================================
def init_full_training(D, p, train_window):
    """Chopra's initialization: initial estimates at t = 0 from the whole training
    window (which must start at period 1).
      "ses"     : L_0 = mean demand
      "holt"    : (L_0, T_0) from the regression of D_t on t
      "winters" : (L_0, T_0, S) from the static procedure
    Returns a dict with these three entries."""
    lo, hi = train_window
    if lo != 1:
        raise ValueError("The training window must start at period 1.")
    D = np.asarray(D, float)[:hi]
    return {"ses": D.mean(),
            "holt": ols(np.arange(1, hi + 1), D),
            "winters": static_estimates(D, p)}


def fit_joint(method, D, train_window, start_values, p=None):
    """Joint estimation: choose the smoothing constants AND the initial estimates
    at t = 0 together, to minimize the MSE of the one-period-ahead forecasts over
    the training window (Chopra's update equations throughout).
    method       : "ses", "holt", or "winters"
    start_values : starting point for the optimizer, e.g. Chopra's estimates:
                   ses     -> (alpha, L0)
                   holt    -> (alpha, beta, L0, T0)
                   winters -> (alpha, beta, gamma, L0, T0, S)
    Winters' seasonal factors are rescaled to sum to p: multiplying every factor
    by a constant and dividing level and trend by it leaves every forecast
    unchanged, so the factors are determined only up to such a scale.
    Returns (constants, initial estimates, training MSE)."""
    D = np.asarray(D, float)
    win = (1, train_window[1])
    sc = D[: win[1]].mean()                      # scale so that all variables are of order 1
    if method == "ses":
        a, L0 = start_values
        f = lambda x: _mse(D, run_ses(D, x[0], x[1] * sc, 0)[0], win)
        x0, bounds = [a, L0 / sc], [(0, 1), (None, None)]
    elif method == "holt":
        a, b, L0, T0 = start_values
        f = lambda x: _mse(D, run_holt(D, x[0], x[1], x[2] * sc, x[3] * sc / 100, 0)[0], win)
        x0, bounds = [a, b, L0 / sc, T0 * 100 / sc], [(0, 1), (0, 1), (None, None), (None, None)]
    elif method == "winters":
        a, b, g, L0, T0, S = start_values
        S = np.asarray(S, float); c = p / S.sum()            # same forecasts, factors summing to p
        def unpack(x):
            s = np.asarray(x[5:]); s = s * p / s.sum()
            return x[0], x[1], x[2], x[3] * sc, x[4] * sc / 100, s
        def f(x):
            a_, b_, g_, L_, T_, s_ = unpack(x)
            return _mse(D, run_winters(D, a_, b_, g_, L_, T_, s_, p, 0)[0], win)
        x0 = [a, b, g, L0 / c / sc, T0 / c * 100 / sc] + list(S * c)
        bounds = [(0, 1)] * 3 + [(None, None)] * 2 + [(0.05, 5)] * p
    else:
        raise ValueError("method must be 'ses', 'holt', or 'winters'")
    res = minimize(f, x0=x0, bounds=bounds, method="L-BFGS-B")
    x = res.x if res.fun <= f(x0) else np.asarray(x0)
    if method == "ses":
        return (float(x[0]),), (float(x[1] * sc),), float(f(x))
    if method == "holt":
        return (float(x[0]), float(x[1])), (float(x[2] * sc), float(x[3] * sc / 100)), float(f(x))
    a_, b_, g_, L_, T_, s_ = unpack(x)
    return (float(a_), float(b_), float(g_)), (float(L_), float(T_), s_), float(f(x))


def frozen_forecasts(method, D, constants, init, start, origin, horizon, p=None):
    """Run a method with fixed smoothing constants from `start` through `origin`
    (one-period-ahead forecasts, estimates updated every period), then forecast
    periods origin+1 .. origin+horizon from the estimates at the end of `origin`
    without further updating.
    method    : "moving average", "ses", "holt", or "winters"
    constants : (N,), (alpha,), (alpha, beta), or (alpha, beta, gamma)
    init      : initial estimates at the end of `start`: (), (L,), (L, T), or (L, T, S)
    Returns (F, F_frozen): one-period-ahead forecasts for start+1..origin and the
    frozen forecasts for origin+1..origin+horizon, both indexed by period."""
    n_total = max(len(D), origin + horizon)
    if method == "moving average":
        F, state = run_moving_average(D, constants[0], start, end=origin); kind = "level"
    elif method == "ses":
        F, state = run_ses(D, constants[0], init[0], start, end=origin); kind = "level"
    elif method == "holt":
        F, state = run_holt(D, *constants, *init, start, end=origin); kind = "holt"
    elif method == "winters":
        F, state = run_winters(D, *constants, *init, p, start, end=origin); kind = "winters"
    else:
        raise ValueError("unknown method")
    return F, fixed_origin(state, kind, origin, horizon, p, n_total=n_total)
