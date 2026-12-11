# Homework: Forecasting Demand for a Plastics Product
**ISYE 466/566 · Analysis and Design of Supply Chain Systems · Fall 2026**

**Learning objective.** Apply the standard forecasting procedure to a new demand series in Colab: identify its components, initialize and tune five time-series methods on a training window, diagnose the selected smoothing constants, evaluate the methods on a separate test window, and forecast the next twelve months with the selected method.\
**Textbook.** Chopra, *Supply Chain Management*, 8th ed., Chapter 6 (Demand Forecasting).\
**AI use.** Permitted throughout, under the course AI policy. Disclose every use and attach the complete chat and prompt history (see *Submission*). Every submitted answer is the student's responsibility, and any part of it may be discussed briefly in class; the explanation of a result counts as much as the result.\
**Due.** As announced on the course site. Individual work; no late submissions.

*This assignment was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## The data

A plastics manufacturer records monthly sales of one product (product A) for five years: 60 months, periods 1–60, in `plastics_product_A.csv` (columns `period`, `year`, `month`, `sales`; month 1 is the first month of each year). The task is to forecast the next twelve months (periods 61–72).

*Source:* Makridakis, Wheelwright and Hyndman (1998), *Forecasting: Methods and Applications*, 3rd ed., John Wiley & Sons, Exercise 3.5, as distributed in the R package `fma`.

## Materials

- `Forecasting-Standard-Procedure.md`: the ten-step procedure and the function reference.
- `forecast_toolkit.py`: the functions. Upload it to the Colab session or load it from Google Drive (procedure note, Section 5).
- `Forecasting-Template.ipynb`: the notebook skeleton. Its default settings reproduce the champagne case; change the settings cell for this data set.

Work from a copy of the template. Use the toolkit's functions unless a question asks otherwise. Use a test window of the last 12 months and, within the training window, an initialization window of two whole cycles. Use the separate initialization and tuning windows (approach A of the procedure, Steps 5–6) for every question; Steps 7 and 8 of the template are not part of this homework.

---

## Questions

**1. Data and components.**
Plot the series and its seasonal profile. Identify the level, trend, and seasonality, with approximate values read from the data (for example, average monthly sales in the first and last years). State the periodicity $p$ and the months with the lowest and highest sales.

**2. Windows.**
(a) Report the training window (with its initialization and tuning windows) and the test window.
(b) Explain why an initialization window of one cycle (12 months) cannot be used for Winters' model with these data.
(c) A seasonal factor revised in period $t$ is first used in period $t + p$. In which tuning periods can the value of $\gamma$ change the forecast, and therefore the tuning MSE?

**3. Estimates and tuning.**
Report, in one table each: the static model's $L$, $T$, and twelve seasonal factors; the initial estimates of simple exponential smoothing, Holt's model, and Winters' model; and the selected smoothing constants and tuning MSE of all four adaptive methods.

**4. Diagnosing the tuning.**
(a) Two of the methods produce identical forecasts. Identify them and explain why, from their selected smoothing constants.
(b) Rerun the Winters' tuning with `scipy.optimize.minimize` (method `"L-BFGS-B"`, bounds $[0, 1]$) from at least three different starting points, and report the smoothing constants and tuning MSE reached from each. Then compute the tuning MSE at the selected $\alpha$ and $\beta$ with $\gamma = 0$ and with $\gamma = 1$. What do these results say about how well the data determine $\gamma$? Connect the answer to Question 2(c).

**5. Test-window evaluation.**
(a) Fix every method at the end of the training window and forecast all test periods from its final estimates. Report the error table and plot actual demand against the forecasts of at least three methods.
(b) Report the alternative evaluation, in which the adaptive methods keep updating through the test window so that every forecast is one period ahead. Which method is best in each evaluation? Explain why the ranking changes, referring to the selected smoothing constants of the methods involved.
(c) For the best method in each evaluation, interpret the bias and the tracking-signal range.

**6. Forecast.**
Select a method and justify the choice in two or three sentences, stating which evaluation in Question 5 the choice rests on. Run the selected method through period 60 with its selected smoothing constants and forecast periods 61–72 from the estimates at the end of period 60. Report the twelve forecasts and a plot of the history and the forecast.

---

## Submission

1. The completed notebook (`.ipynb`), run from top to bottom so every output is visible, and a PDF export of it.
2. **AI disclosure**, in the notebook's final section: which tools were used, for which questions, and how their output was checked.
3. **Chat and prompt history**, as the course AI policy requires: a shareable link for tools that provide one; otherwise a transcript (copied text or screenshots) appended to the PDF. This applies to Colab's built-in AI assistant, which does not produce a shareable link.

A submission without the disclosure and history is incomplete.
