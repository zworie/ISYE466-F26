# ISYE 466/566 · Midterm Preparation Guide · Fall 2026

**When and where:** Wednesday, October 14, in class, EB 211. 60 minutes, 100 points.

**Scope:** Chopra Chapters 1–4. Demand forecasting and Chapter 5 are not covered.

**Materials:** open book.

**AI:** allowed only for building the Problem 2 model. Every written answer must be your own.

| Problem | What it is | Points |
|:--:|:--|:--:|
| 1 | Case study of a real company, with three short essay questions | 45 |
| 2 | Network design: build and solve a capacitated plant location model, then two variants | 55 |

*This guide was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Public edition.** The exams, the practice exams and their answer keys were distributed to enrolled students and are not part of this public edition. The homework, the lecture notes and the lab notebooks provide practice on the same material.

---

## Problem 1: case study

Three questions, one per topic:

- **Implied demand uncertainty (Ch. 2).** Customer needs and how each raises or lowers implied uncertainty. The needs are quantity per purchase, response time, variety, service level, price and rate of innovation. Know how *implied* demand uncertainty differs from plain demand uncertainty.
- **Strategic fit (Ch. 2).** The efficiency–responsiveness spectrum and the zone of strategic fit. One firm can sit at different points for different product groups.
- **Distribution network design (Ch. 4).** Chopra describes three designs:
  - retail storage with customer pickup;
  - distributor storage with package carrier delivery;
  - manufacturer storage with direct shipping.

  Know how cost and service change as inventory moves closer to the customer.

Support every answer with facts from the case.

## Problem 2: network design

You must be able to **build and solve the capacitated plant location model yourself, in Excel with Solver or in AMPL on Colab**, starting from a data table:

$$\min \sum_i f_i y_i + \sum_{i,j} c_{ij}x_{ij} \quad \text{s.t.} \quad \sum_i x_{ij} = D_j, \;\; \sum_j x_{ij} \le K_i y_i, \;\; y_i \in \{0,1\}, \;\; x_{ij} \ge 0.$$

Expect a baseline and two variants drawn from the SunOil exercises:

| SunOil exercise | Variant | How it changes the model |
|---|---|---|
| 2 | One plant per region | Add a constraint limiting the number of plants opened in each region |
| 3 | Change in a fixed cost | New $f_i$ |
| 4 | Demand growth | New $D_j$ |
| 5 | A plant required in a given location | Fix $y_i = 1$ for that site |
| 6 | Cost shock (e.g., tariff or labor cost) | Higher $c_{ij}$ on the affected lanes |
| 7 | Single sourcing | Binary $z_{ij}$ with $\sum_i z_{ij} = 1$ and $x_{ij} = D_j z_{ij}$ |

For each variant, report the new solution and its cost, and explain *why* the network changed: which site opened or closed, which zones moved, and which capacity is full.
