# A Standard Procedure for Time-Series Demand Forecasting in Colab
**ISYE 466/566 · Analysis and Design of Supply Chain Systems · Fall 2026**

**Learning objective.** Apply a fixed, reusable procedure to forecast a demand series with static and adaptive time-series methods: identify the components of demand, separate training data from test data, obtain initial estimates and smoothing constants from the training data, compare methods on test-window accuracy, and forecast future periods.\
**Textbook.** Chopra, *Supply Chain Management*, 8th ed., Chapter 6 (Demand Forecasting).\
**AI use.** Permitted under the course AI policy, with disclosure and documentation as the policy requires.\
**Companion files.** `forecast_toolkit.py` (functions), `Forecasting-Template.ipynb` (notebook skeleton), `Forecasting-Champagne-Lecture.ipynb` (worked case).

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. What carries over from the champagne case

The champagne notebook mixes two kinds of content. Some of it is specific to that series: the sales figures, the choice of an 84-month training window and a 21-month test window, and the interpretation of the August trough and December peak. The rest is a procedure that applies unchanged to any demand series with a level, a trend, and a repeating seasonal pattern. The reusable part consists of:

- **A sequence of steps** (Section 3), each with a decision rule.
- **A set of functions** (Section 4), collected in `forecast_toolkit.py`. Each function implements one equation or one step, so a new analysis consists of calls to these functions rather than new code.
- **A notebook layout** (`Forecasting-Template.ipynb`) whose sections follow the steps in order.

The toolkit reproduces every number in the champagne notebook exactly; the champagne analysis is therefore also a worked example of the toolkit.

---

## 2. Terminology

The names follow Chopra, Chapter 6.

| Symbol | Name | Meaning |
|---|---|---|
| $D_t$ | actual demand observed in period $t$ | |
| $F_t$ | forecast of demand for period $t$ | made at the end of period $t-1$ or earlier |
| $E_t = F_t - D_t$; $A_t = \lvert E_t \rvert$ | forecast error; absolute error | positive error = over-forecast |
| $L_t$ | estimate of level at the end of period $t$ | static model: $L$ = level at $t = 0$ |
| $T_t$ | estimate of trend at the end of period $t$ | change in level per period |
| $S_t$ | estimate of seasonal factor for period $t$ | |
| $\bar D_t$ | deseasonalized demand | |
| $\alpha$, $\beta$, $\gamma$ | smoothing constants for level, trend, and seasonal factor | |
| $N$ | number of periods in the moving average | |

**Estimates and smoothing constants.** $L_t$, $T_t$, and $S_t$ are estimates, revised every period by the update equations. $\alpha$, $\beta$, $\gamma$, and $N$ are smoothing constants, chosen once from the training data and then fixed; they determine how strongly the estimates react to each new observation.

**Three operations.** *Updating* is the revision of the estimates after each observation. *Tuning* is the selection of the smoothing constants by minimizing the MSE of the one-period-ahead forecasts produced during updating. *Training* comprises everything done before the test window: obtaining the initial estimates and tuning.

**Method names.** Static model; moving average; simple exponential smoothing; trend-corrected exponential smoothing (Holt's model); trend- and seasonality-corrected exponential smoothing (Winters' model; the textbook writes "Winter's model").

---

## 3. The procedure

| Step | Task | Decision rule | Toolkit functions |
|---|---|---|---|
| 1 | Load the data | One value per period, in time order, no gaps. Record the period length. | `pandas.read_csv` |
| 2 | Plot and identify components | Name the level, trend, and seasonality that are visible; set the periodicity $p$. | `plot_series`, `plot_seasonal_profile` |
| 3 | Define the windows | Training window first, test window last (at least one cycle). Within training: an initialization window of at least 2 whole cycles, then a tuning window. | `make_windows`, `plot_windows` |
| 4 | Fit the static model | Estimate on the training window; never on the test window. | `static_forecast` |
| 5 | Initialize the adaptive methods | Initialization window only. | `init_ses`, `init_holt`, `init_winters` |
| 6 | Select the smoothing constants | Minimize one-period-ahead MSE on the tuning window. Grid search, then local refinement. | `tune_moving_average`, `tune_ses`, `tune_holt`, `tune_winters` |
| 7 | *Optional.* Compare other ways to obtain initial estimates and constants | Chopra's procedure and joint estimation, both on the whole training window. | `init_full_training`, `tune_*`, `fit_joint` |
| 8 | *Optional.* Verify the code | Hand-coded forecasts must match a library to rounding error. | `verify_with_statsmodels` |
| 9 | Evaluate on the test window | Fix each method at the end of the training window and forecast every test period from its final estimates; compare MSE, MAD, MAPE, bias, and tracking signal. | `frozen_forecasts`, `compare`, `plot_forecasts` |
| 10 | Forecast future periods | Run the selected method through the last observation with its smoothing constants, then forecast from the final estimates. | `frozen_forecasts`, `forecast_future` |

### Step 1. Load the data

The functions take a one-dimensional array `D` in which `D[t-1]` is demand in period $t$, for $t = 1, \dots, n$. Missing periods must be filled or explained before any method is applied, because every method assumes equally spaced observations. Calendar dates are kept separately for labelling plots.

### Step 2. Identify the components

Chopra decomposes demand into a systematic component (level, trend, seasonality) and a random component. The time plot shows level and trend; the seasonal-profile plot, with one line per cycle, shows whether a seasonal pattern repeats. The periodicity $p$ is the number of periods in one cycle: 12 for monthly data with a yearly pattern, 4 for quarterly data, 7 for daily data with a weekly pattern.

The components present determine which methods are candidates:

| Method | Level | Trend | Seasonality | Updated |
|---|:-:|:-:|:-:|:-:|
| Static model | ✓ | ✓ | ✓ | No |
| Moving average | ✓ | | | Yes |
| Simple exponential smoothing | ✓ | | | Yes |
| Holt's model | ✓ | ✓ | | Yes |
| Winters' model | ✓ | ✓ | ✓ | Yes |

All five are fitted in the standard procedure, because the comparison itself is informative: a method that omits a component present in the data leaves that component in its errors.

### Step 3. Define the windows

The data are divided into a **training window** (periods $1$ to $n_1$) and a **test window** (periods $n_1 + 1$ to $n$).

- **Training.** Every forecast is one period ahead: $F_{t+1}$ is made from the estimates at the end of period $t$, $D_{t+1}$ is observed, the error is recorded, and the estimates are updated. The initial estimates and the smoothing constants come from this window.
- **Test.** At the end of period $n_1$ each method is fixed: its smoothing constants and its estimates no longer change, and every test period is forecast from the estimates at the end of period $n_1$. The test window is used for nothing except measuring error. A test window of one full cycle includes every season once.

In Steps 5–6 the training window is further divided into an **initialization window** (periods $1$ to $n_0$) and a **tuning window** (periods $n_0 + 1$ to $n_1$). The initialization window must contain a whole number of cycles, at least two, because the centered moving average used to deseasonalize loses $p/2$ periods at each end. This division reproduces the textbook's sequence of steps; it is a modeling choice, not a requirement (Step 7). The essential separation is between training and test data.

The tuning window should be as long as the data allow. A seasonal factor revised in period $t$ is first used in period $t + p$, so $\gamma$ influences the tuning error only through tuning periods more than $p$ periods after the start of the tuning window.

```python
INIT, TUNE, TEST = make_windows(n=len(D), p=12, init_cycles=2, test_periods=12)
TRAIN = (1, TUNE[1])
ORIGIN, H = TRAIN[1], TEST[1] - TRAIN[1]     # test forecasts are made at the end of the training window
```

### Step 4. Fit the static model

The static model is estimated once from the training window: deseasonalize with a centered moving average, regress the deseasonalized demand on $t$ to obtain $L$ and $T$, and average the ratios $D_t / (L + Tt)$ over the same season of each cycle to obtain the seasonal factors. The forecast is $F_t = (L + Tt)\,S_t$.

```python
F_static, (L, T, S) = static_forecast(D, p, fit_window=TRAIN)
```

### Step 5. Initialize the adaptive methods

Every adaptive method starts from estimates formed at the end of the initialization window ($t = n_0$), using no later data.

```python
start = INIT[1]
L_ses = init_ses(D, INIT)                    # mean of the initialization window
L_holt, T_holt = init_holt(D, INIT)          # regression of raw demand on t
L_w, T_w, S_w = init_winters(D, p, INIT)     # static procedure on the initialization window
```

Holt's initial trend comes from a regression on raw demand. When demand is seasonal, the seasonal pattern can be correlated with time inside each cycle and inflate that trend; Winters' initialization removes seasonality first and does not have this problem.

### Step 6. Select the smoothing constants

Each method's smoothing constants are chosen to minimize the MSE of its one-period-ahead forecasts over the tuning window. A grid search evaluates every combination on a fixed grid and cannot miss the best grid point; for Winters' model, a bounded local optimizer (L-BFGS-B) then refines the best grid point. The error surface is not necessarily convex, so a local optimizer alone can stop at a poor local minimum.

```python
N, _        = tune_moving_average(D, start, TUNE)
a_ses, _    = tune_ses(D, L_ses, start, TUNE)
(a_h, b_h), _ = tune_holt(D, L_holt, T_holt, start, TUNE)
(a_w, b_w, g_w), _ = tune_winters(D, L_w, T_w, S_w, p, start, TUNE)
```

A selected value at the boundary (0 or 1), or nearly equal tuning errors at very different values of a constant, indicates that the tuning window does not contain enough information to determine that constant.

### Step 7. Other ways to obtain initial estimates and smoothing constants (optional)

Steps 8–10 do not depend on this step, so it can be omitted.


Steps 5–6 (approach A) are one of three accepted ways to turn the training window into initial estimates and smoothing constants. All three use only the training window.

| | A. Separate initialization and tuning | B. Chopra's procedure | C. Joint estimation |
|---|---|---|---|
| Initial estimates | initialization window, at $t = n_0$ | whole training window, by the same rules, at $t = 0$ | chosen by the optimizer, at $t = 0$ |
| Smoothing constants | minimize MSE over the tuning window | minimize MSE over the training window, initial estimates fixed | minimize MSE over the training window, together with the initial estimates |

Joint estimation corresponds to the statistical (state-space) formulation of exponential smoothing. In Winters' model the toolkit rescales the seasonal factors to sum to $p$, because the factors are determined only up to a common scale.

```python
ini = init_full_training(D, p, TRAIN)                                   # B: initial estimates at t = 0
a_B, _ = tune_ses(D, ini["ses"], 0, TRAIN)
(aw_B, bw_B, gw_B), _ = tune_winters(D, *ini["winters"], p, 0, TRAIN)
const_C, init_C, mse_C = fit_joint("winters", D, TRAIN, (aw_B, bw_B, gw_B) + ini["winters"], p=p)   # C
```

The approaches can select different smoothing constants and give different test errors. One series and one test window do not establish that one approach is better in general.

### Step 8. Verify the code (optional)

Steps 9–10 do not depend on this step, so it can be omitted unless an assignment requires it. It is recommended whenever the toolkit functions have been modified or new code has been written.


Hand-written code, including code produced with AI assistance, is verified against an independent implementation before its results are used. `verify_with_statsmodels` runs simple exponential smoothing and Holt's model in `statsmodels` with identical inputs and returns the largest absolute difference, which should be of the order of rounding error. For Winters' model, `statsmodels` uses a different but legitimate seasonal update, $S_{t+p} = \gamma D_t/(L_{t-1}+T_{t-1}) + (1-\gamma) S_t$, so the two agree exactly only when $\gamma = 0$ (Section 14 of the champagne notebook, which also checks joint estimation against the library).

```python
verify_with_statsmodels(D, start, a_ses, L_ses, (a_h, b_h), L_holt, T_holt)
```

### Step 9. Evaluate on the test window

Each method is fixed at the end of the training window and forecasts all test periods from its final estimates, as Chopra forecasts future periods:

| Method | Forecast for period $n_1 + l$ |
|---|---|
| Static model | $(L + (n_1 + l)\,T)\,S_{n_1+l}$ |
| Moving average, simple exponential smoothing | $L_{n_1}$ |
| Holt's model | $L_{n_1} + l\,T_{n_1}$ |
| Winters' model | $(L_{n_1} + l\,T_{n_1})\,S_{n_1+l}$ |

```python
FZ = {"Static": F_static,
      "Moving average": frozen_forecasts("moving average", D, (N,), (), start, ORIGIN, H)[1],
      "Simple ES": frozen_forecasts("ses", D, (a_ses,), (L_ses,), start, ORIGIN, H)[1],
      "Holt": frozen_forecasts("holt", D, (a_h, b_h), (L_holt, T_holt), start, ORIGIN, H)[1],
      "Winters": frozen_forecasts("winters", D, (a_w, b_w, g_w), (L_w, T_w, S_w), start, ORIGIN, H, p)[1]}
compare(D, FZ, TEST)
```

The error measures follow Chopra, with $E_t = F_t - D_t$: MSE, MAD, MAPE, bias, and the tracking signal $\text{TS}_t = \sum_{i \le t} E_i / \text{MAD}_t$. A positive bias indicates over-forecasting. A common rule of thumb treats a tracking signal outside roughly $\pm 6$ as evidence of bias.

**An alternative evaluation.** The adaptive methods can instead continue to update through the test window with their smoothing constants fixed, so that every test forecast is one period ahead (`run_*` functions over the whole series, then `compare`). This matches the criterion used for tuning, whereas the evaluation above extends up to $n - n_1$ periods ahead from fixed estimates. The two coincide only for the first test period or when the smoothing constants are zero.

### Step 10. Forecast future periods

The selected method is run through the last observation with its selected smoothing constants, and the future periods are forecast from the estimates at the end of period $n$ by the same forecast equations as in Step 9. The smoothing constants are not selected again; only the estimates are updated with the test-window observations.

```python
_, F_future = frozen_forecasts("winters", D, (a_w, b_w, g_w), (L_w, T_w, S_w), start, len(D), 12, p)
state = run_winters(D, a_w, b_w, g_w, L_w, T_w, S_w, p, start)[1]   # estimates at the end of period n
forecast_future(state, "winters", len(D), 12, p)                    # same forecasts, with L + l T and S listed
```

---

## 4. Function reference

| Function | Purpose | Returns |
|---|---|---|
| `make_windows(n, p, init_cycles, test_periods)` | Initialization, tuning, and test windows | `(INIT, TUNE, TEST)` |
| `deseasonalize(D, p)` | Centered moving average over one cycle | `{t: value}` |
| `ols(x, y)` | Least-squares intercept and slope | `(a, b)` |
| `static_estimates(D, p)` | Level, trend, seasonal factors from all of `D` | `(L, T, S)` |
| `static_forecast(D, p, fit_window)` | Static model fitted on `fit_window` | `(F, (L, T, S))` |
| `init_ses`, `init_holt`, `init_winters` | Initial estimates at the end of the initialization window | level; `(L, T)`; `(L, T, S)` |
| `init_full_training(D, p, train_window)` | Chopra's initial estimates at $t = 0$ from the whole training window | dict |
| `run_moving_average(D, N, start, end)` | One-period-ahead forecasts | `(F, level)` |
| `run_ses(D, alpha, L, start, end)` | One-period-ahead forecasts | `(F, L)` |
| `run_holt(D, alpha, beta, L, T, start, end)` | One-period-ahead forecasts | `(F, (L, T))` |
| `run_winters(D, alpha, beta, gamma, L, T, S0, p, start, end)` | One-period-ahead forecasts | `(F, (L, T, S))` |
| `tune_*` | Smoothing constants minimizing MSE over a window | `(constants, MSE)` |
| `fit_joint(method, D, train_window, start_values, p)` | Joint estimation of smoothing constants and initial estimates | `(constants, initial estimates, MSE)` |
| `frozen_forecasts(method, D, constants, init, start, origin, horizon, p)` | One-period-ahead forecasts through `origin`, then forecasts from the estimates at `origin` | `(F, F_frozen)` |
| `fixed_origin(state, method, origin, horizon, p)` | Forecasts from a given set of final estimates | `F` |
| `error_measures(D, F, window)` | MSE, MAD, MAPE, bias, TS range | dict |
| `compare(D, {name: F}, window)` | Error table for several methods | DataFrame |
| `verify_with_statsmodels(...)` | Hand-coded vs library | dict of max differences |
| `plot_series`, `plot_seasonal_profile`, `plot_windows`, `plot_forecasts` | Standard plots | — |
| `static_tables(D, p, fit_window)` | Intermediate results of the static model | `(period table, seasonal table, (L, T, S))` |
| `trace_moving_average`, `trace_ses`, `trace_holt`, `trace_winters` | Period-by-period table of estimates, forecasts, errors, and running MSE, MAD, MAPE, TS, as in the textbook's Excel figures | DataFrame |
| `show_ses_steps`, `show_holt_steps`, `show_winters_steps` | Printed arithmetic of the first periods | — |
| `forecast_future(state, method, last_period, horizon, p)` | Forecasts of future periods with the level, trend, and seasonal factor used | DataFrame |
| `export_workbook(path, D, p, windows, constants, test_forecasts="frozen")` | Excel workbook of all intermediate calculations as live formulas (approach A) | file path |
| `pretty(df, head, tail)` | Rounded display of a table | DataFrame |

**Indexing convention.** All forecast arrays are indexed by period: `F[t]` is the forecast for period $t$, and periods without a forecast hold `NaN`. The argument `start` is the period at whose end the initial estimates are formed (the end of the initialization window for approach A, 0 for approaches B and C); `end` or `origin` is the last period processed with updating.

---

## 5. Using the toolkit in Colab

`forecast_toolkit.py` is an ordinary Python file. In a Colab session it is made importable in one of two ways:

1. **Upload for the session.** Open the Files panel, upload `forecast_toolkit.py`, and run `from forecast_toolkit import *`. Uploaded files are deleted when the session ends.
2. **Keep it in Google Drive.** Place the file in a Drive folder, mount Drive, and add that folder to the import path:

```python
from google.colab import drive
drive.mount("/content/drive")
import sys; sys.path.append("/content/drive/MyDrive/ISYE466")   # folder that holds the file
from forecast_toolkit import *
```

The first code cell of `Forecasting-Template.ipynb` tries the import and, if the file is missing, opens an upload dialog.

---

## 6. Checklist

Before results are reported:

- [ ] The periodicity $p$ matches the seasonal pattern in the seasonal-profile plot.
- [ ] The initialization window contains at least two whole cycles.
- [ ] No test-window observation was used to fit the static model, initialize, or tune any method.
- [ ] Selected smoothing constants at 0 or 1 have been examined, and their meaning stated.
- [ ] Hand-coded and library forecasts agree to rounding error, or the difference is explained.
- [ ] Test forecasts are made from the estimates at the end of the training window.
- [ ] Bias and tracking signal have been checked, not only MAD or MAPE.
- [ ] Future forecasts come from the selected method run through the last observation.

## 7. Common errors

| Error | Consequence |
|---|---|
| Reporting training-window errors as forecast accuracy | Error measures of fit, not of accuracy on new periods; the Tahoe Salt workbook reports only these |
| Using test-window observations to initialize, tune, or deseasonalize | Test errors that are no longer measured on unseen data |
| Comparing methods evaluated on different windows | Error tables that cannot be compared |
| Initialization window of a fraction of a cycle | Seasonality leaks into the initial trend |
| Accepting a local optimizer's result without a grid search | Smoothing constants at a poor local minimum |
| Reading a low MAPE as an unbiased forecast | Systematic over- or under-forecasting goes unnoticed; check bias and TS |
| Off-by-one indexing (`D[t]` instead of `D[t-1]`) | Forecasts that use the demand they are meant to predict |

---

## Sources and References

**Origin.** Written for this course by the instructor, with the assistance of Claude (Anthropic), from the instructor's own prior course materials, re-leveled for ISYE 466/566. No passage is copied from a textbook.

**Textbook.** Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026. Ch. 6 (Demand Forecasting in a Supply Chain): the static model, moving average, simple exponential smoothing, Holt's model, Winters' model, and the error measures. The notation and update equations follow that chapter.

**Named methods.**

- Brown, R. G. (1959). *Statistical Forecasting for Inventory Control*. McGraw-Hill.
- Holt, C. C. (2004). Forecasting seasonals and trends by exponentially weighted moving averages. *International Journal of Forecasting*, 20(1), 5–10. (Reprint of a 1957 Office of Naval Research memorandum.)
- Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. *Management Science*, 6(3), 324–342.

**Data.** The champagne series is a standard teaching series; its provenance is stated in `Forecasting-Champagne-Lecture.ipynb`.

**Software.**

- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
