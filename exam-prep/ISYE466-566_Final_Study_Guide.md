# ISYE 466/566 · Final Exam Study Guide · Fall 2026

**When and where:** Monday, December 7, 12:00–1:50 pm, Logistics Lab.

**Scope:** Chopra Chapters 7 (aggregate planning), 10 (cycle inventory) and 11 (safety inventory). Demand forecasting, Chapter 8 and Chapter 12 are not covered. The midterm material (Chapters 1–4) is not covered.

**Materials:** open book; you may use any material related to this course including textbook, homework, solution keys, Excel files, Colab notebooks, etc.

**Tools:** Problem 1 must be solved in Excel with Solver. Problem 2 may be done in Excel or with a calculator.

**Use of AI:** allowed and must be disclosed.

| Problem | What it is | Points |
|:--:|:--|:--:|
| 1 | Aggregate planning: build and solve an LP in Excel, then two variants | 50 |
| 2 | Cycle and safety inventory: four computational parts, each with a short explanation | 50 |

*This guide was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Public edition.** The exams, the practice exams and their answer keys were distributed to enrolled students and are not part of this public edition. The homework, the lecture notes and the lab notebooks provide practice on the same material.

---

## Problem 1: aggregate planning

You must be able to **build and solve the Red Tomato aggregate planning model yourself, in Excel with Solver**, starting from a data table. The decision variables for each month $t = 1, \dots, 6$ follow Chopra's notation: workforce $W_t$, hired $H_t$, laid off $L_t$, overtime hours $O_t$, inventory $I_t$, backlog $S_t$, subcontracted units $C_t$ and production $P_t$.

$$
\begin{aligned}
\min \; & \sum_{t} \big( w\, r\, W_t + o\, O_t + c_H H_t + c_L L_t + h\, I_t + b\, S_t + m\, P_t + s\, C_t \big) \\
\text{s.t. } & W_t = W_{t-1} + H_t - L_t && \text{(workforce balance)} \\
& a\, P_t \le r\, W_t + O_t && \text{(labor capacity)} \\
& O_t \le \bar{o}\, W_t && \text{(overtime limit)} \\
& I_{t-1} - S_{t-1} + P_t + C_t = D_t + I_t - S_t && \text{(inventory balance)} \\
& W_t \le W^{\max} && \text{(floor space)} \\
& I_6 \ge I^{\text{end}}, \;\; S_6 = 0, \;\; W_6 \ge W^{\text{end}} && \text{(end of horizon)} \\
& \text{all variables} \ge 0
\end{aligned}
$$

Here $a$ is labor hours per unit, $r$ is regular hours per worker per month, $\bar{o}$ is the overtime limit in hours per worker, $w$ and $o$ are the regular and overtime wages per hour, and $m$ is material cost per unit. Solve as a linear program (Simplex LP, no integer constraints).

**What to report for any plan:**

- the monthly plan and the total cost by component;
- the binding constraints (floor space, overtime limit, end-of-horizon conditions);
- which levers absorb the seasonal peak, and in which order.

**Variants.** Expect a baseline and two variants drawn from this list:

| Variant | Example | How it changes the model |
|---|---|---|
| A cost change | Overtime wage, subcontracting price, hiring or layoff cost, holding or backlog cost | New cost coefficient |
| An ending-inventory or no-backlog rule | Higher ending inventory; no backlog in any month | New right-hand side, or $S_t = 0$ for every $t$ |
| A capacity change | Floor space for more or fewer workers; a new overtime limit | New $W^{\max}$ or $\bar{o}$ |

For each variant, report the new plan and its cost, and explain *why* the plan changed: which lever took up the change, which constraint became binding or slack, and how the actual change in cost compares with the change if the old plan were kept.

## Problem 2: cycle and safety inventory

**Chapter 10.**

- EOQ: $Q^* = \sqrt{2DS/(hC)}$. Total annual cost: $(D/Q)S + (Q/2)hC + DC$. Cycle inventory is $Q/2$.
- All-unit quantity discounts: for each price, compute the EOQ, move it up to the break point if it falls below, skip the price if the EOQ is above the next break point, and compare total annual cost including material.
- Explain why lot-size-based discounts raise cycle inventory, and why suppliers offer them.

**Chapter 11.**

- Safety inventory: $ss = ROP - D_L$, with $D_L = D\,L$ and $\sigma_L = \sqrt{L}\,\sigma_D$.
- Cycle service level: $CSL = F(ROP, D_L, \sigma_L)$. In Excel: `NORMDIST(ROP, D_L, sigma_L, 1)`.
- Safety inventory for a target CSL: $ss = F_S^{-1}(CSL)\,\sigma_L$. In Excel: `NORMSINV(CSL)*sigma_L`, or equivalently `NORMINV(CSL, D_L, sigma_L) - D_L`.
- Fill rate: $fr = 1 - ESC/Q$, with $ESC = -ss\,[1 - F_S(ss/\sigma_L)] + \sigma_L\, f_S(ss/\sigma_L)$. In Excel: `-ss*(1-NORMDIST(ss/sigma_L,0,1,1)) + sigma_L*NORMDIST(ss/sigma_L,0,1,0)`.
- These are the function names used in Chopra's slides and spreadsheets. Current Excel keeps them for compatibility. The newer `NORM.DIST`, `NORM.INV`, `NORM.S.INV` and `NORM.S.DIST` return the same values, and either form is accepted.
- Uncertain lead time: $\sigma_L = \sqrt{L\,\sigma_D^2 + D^2 s_L^2}$.
- Aggregation of $k$ regions with equal $\sigma_L$ and pairwise correlation $\rho$: central $\sigma = \sigma_L\sqrt{k + k(k-1)\rho}$. With $\rho = 0$, safety inventory falls by the factor $\sqrt{k}$.
- Explain the difference between CSL and fill rate, the effect of $Q$ on each, the effect of lead-time variability, and the trade-offs of centralization (response time, transportation cost, correlation).

Show the formula and the inputs for every calculation.

## Excel normal-distribution functions: textbook and current names

| Textbook function (Chopra) | Use in Ch. 11 | Excel versions | Current function | Equivalent in current Excel |
|---|---|---|---|---|
| `NORMDIST(x, mean, sd, 1)` | CSL from a reorder point: `NORMDIST(ROP, D_L, sigma_L, 1)` | Kept for backward compatibility in Excel 2010 and later. Microsoft lists it for Excel for Microsoft 365, 2024, 2021, 2019 and 2016 (Windows and Mac). | `NORM.DIST` (Excel 2010 and later) | `NORM.DIST(ROP, D_L, sigma_L, TRUE)` |
| `NORMDIST(z, 0, 1, 1)` | Standard normal CDF $F_S$ in ESC | Same as above | `NORM.S.DIST` (Excel 2010 and later) | `NORM.S.DIST(ss/sigma_L, TRUE)` |
| `NORMDIST(z, 0, 1, 0)` | Standard normal density $f_S$ in ESC | Same as above | `NORM.S.DIST` (Excel 2010 and later) | `NORM.S.DIST(ss/sigma_L, FALSE)` |
| `NORMSDIST(z)` | Standard normal CDF (cumulative only) | Same as above | `NORM.S.DIST` (Excel 2010 and later) | `NORM.S.DIST(z, TRUE)` |
| `NORMSINV(p)` | Safety inventory for a target CSL: `NORMSINV(CSL)*sigma_L` | Same as above | `NORM.S.INV` (Excel 2010 and later) | `NORM.S.INV(CSL)*sigma_L` |
| `NORMINV(p, mean, sd)` | Reorder point for a target CSL: `NORMINV(CSL, D_L, sigma_L)` | Same as above | `NORM.INV` (Excel 2010 and later) | `NORM.INV(CSL, D_L, sigma_L)` |

Both forms return the same values in current Excel, and both are accepted on the exam. In the newer functions, the last argument is `TRUE` for the cumulative distribution and `FALSE` for the density. The textbook writes the same choice as `1` or `0`. Microsoft notes that the older functions may not be available in future versions of Excel.
