# One Network, Four Models: Tallgrass Pump Company

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · In-class exercise, S11–S12*

> **Learning objective.** Carry a single network design study from baseline to final
> configuration, using the output of each model as the input of the next: demand allocation
> (baseline), capacitated plant location on regional data (Phase II), gravity location and
> site screening (Phase III), and capacitated plant location on site data (Phase IV).
>
> **Maps to Chopra (8th ed.).** Ch. 4, Learning Objectives 4.3 and 4.5–4.7. Companion note:
> `network-design-procedure-lecture-note.md`.
>
> **AI use.** Permitted for building the spreadsheet models and the code. Each prompt marked
> **Predict** is answered on paper, without AI and before the corresponding model is run; the
> predictions are the basis of the in-class discussion.
>
> **Tools.** Either path, with identical part numbering: `Tallgrass-Linked-Network-Design.xlsx`
> (Excel with Solver) or `ISYE466-566_S11_Lab_AMPL_Tallgrass_LinkedNetworkDesign.ipynb`
> (AMPL in Colab).
>
> **Sessions.** Parts A–C in S11; Parts D–E in S12.

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Public edition.** The Excel workbooks named in this handout are not part of this public edition. Workbooks for textbook examples are distributed by the publisher with the textbook; the course workbooks were distributed to enrolled students.

---

## The company

Tallgrass Pump Company is a fictional manufacturer of residential and light-commercial water
pumps. It operates two plants, in Allentown, Pennsylvania, and Dayton, Ohio, each with an annual
capacity of 500 thousand units, and serves eight U.S. demand zones. Demand has been moving
south and west for a decade. The five-year forecast exceeds the capacity of the existing
plants, and management has commissioned a network design study.

All data are invented for this exercise. City names fix geography only; the site attributes in
Table 5 are illustrative and are not assessments of the actual cities.

**Units throughout.** Quantities in thousand units per year; unit costs in dollars per unit;
annual costs in thousand dollars. A unit cost multiplied by a quantity is therefore directly in
thousand dollars.

## Data

**Table 1. Demand zones** (coordinates in miles on a planar grid)

| Zone | Census region | x | y | Demand now | Demand, 5-year forecast |
|---|---|---:|---:|---:|---:|
| New York | Northeast | 2770 | 1089 | 140 | 140 |
| Philadelphia | Northeast | 2716 | 1035 | 70 | 70 |
| Chicago | Midwest | 2037 | 1168 | 170 | 170 |
| Columbus | Midwest | 2289 | 1035 | 90 | 90 |
| Atlanta | South | 2213 | 606 | 120 | 170 |
| Dallas | South | 1537 | 538 | 140 | 200 |
| Los Angeles | West | 368 | 626 | 120 | 160 |
| Denver | West | 1091 | 1020 | 50 | 70 |
| **Total** | | | | **900** | **1,070** |

**Table 2. Transportation rates**

| Flow | Rate ($ per unit per mile) |
|---|---:|
| Outbound, plant to demand zone | 0.012 |
| Inbound castings, from the supplier in Gary, IN (2052, 1148) | 0.004 |
| Inbound motors, from the supplier in Toledo, OH (2260, 1152) | 0.002 |

Distances are straight-line (Euclidean) distances on the grid. The unit cost of supplying zone
$j$ from site $i$ is

$$c_{ij} = p_i + 0.004\,d(i,\text{Gary}) + 0.002\,d(i,\text{Toledo}) + 0.012\,d(i,j),$$

where $p_i$ is the conversion cost at site $i$ (Table 4).

**Table 3. Regional data for Phase II.** Aggregate estimates prepared before any site data
exist: each region is represented by the demand-weighted centroid of its zones, and unit cost
$c_{ij}$ ($ per unit) combines a regional average production cost, including inbound
materials, with outbound freight between centroids at the Table 2 rate.

| From \ To | Northeast | Midwest | South | West | Small plant: fixed / capacity | Large plant: fixed / capacity |
|---|---:|---:|---:|---:|---:|---:|
| Northeast | 118 | 126 | 130 | 144 | 4,000 / 300 | 6,000 / 600 |
| Midwest | 113 | 107 | 112 | 124 | 3,500 / 300 | 5,250 / 600 |
| South | 112 | 107 | 104 | 115 | 3,200 / 300 | 4,800 / 600 |
| West | 138 | 131 | 127 | 116 | 4,200 / 300 | 6,300 / 600 |
| **Forecast demand** | 210 | 260 | 370 | 230 | | |

At most one plant per region. Fixed costs are in thousand dollars per year.

**Table 4. Sites for Phase IV**

| Site | Status | x | y | Conversion cost $p_i$ ($/unit) | Options: fixed cost ($K/yr) / capacity |
|---|---|---:|---:|---:|---|
| Allentown, PA | Existing | 2698 | 1080 | 121 | keep: 4,200 / 500 |
| Dayton, OH | Existing | 2224 | 1021 | 105 | keep: 3,000 / 500 |
| Nashville, TN | New | 2083 | 772 | 104 | small 3,400 / 300 · large 5,100 / 600 |
| Memphis, TN | New | 1905 | 702 | 101 | small 3,200 / 300 · large 4,800 / 600 |
| Birmingham, AL | New | 2082 | 590 | 100 | small 3,200 / 300 · large 4,800 / 600 |
| Phoenix, AZ | New | 705 | 585 | 110 | small 4,200 / 300 · large 6,300 / 600 |
| *Midwest shortlist* | New | *from Part C* | | | |

An existing plant is either kept, at the fixed cost shown, or closed, at zero fixed cost.
Closure costs are ignored. The South and West sites have already passed Phase III screening.

**Table 5. Candidate Midwest sites for Phase III** (illustrative attributes)

| Site | x | y | Interstate within 10 mi | Class I rail | Certified site ≥ 60 acres | Manufacturing labor pool | Technical college within 30 mi | Incentive offered | $p_i$ | Small / large fixed |
|---|---:|---:|:-:|:-:|:-:|:-:|:-:|:-:|---:|---|
| Lima, OH | 2229 | 1089 | Y | Y | Y | Y | Y | N | 104 | 3,500 / 5,250 |
| Toledo, OH | 2260 | 1152 | Y | Y | N | Y | Y | Y | 104 | 3,500 / 5,250 |
| Fort Wayne, IN | 2172 | 1113 | Y | Y | Y | Y | Y | Y | 105 | 3,500 / 5,250 |
| Elkhart, IN | 2127 | 1154 | Y | Y | Y | N | N | Y | 104 | 3,500 / 5,250 |
| Muncie, IN | 2159 | 1051 | Y | Y | Y | N | Y | Y | 103 | 3,600 / 5,400 |
| Kokomo, IN | 2118 | 1072 | Y | Y | Y | Y | N | Y | 104 | 3,500 / 5,250 |
| Indianapolis, IN | 2117 | 1022 | Y | Y | Y | Y | Y | N | 106 | 3,700 / 5,550 |

Capacities are 300 (small) and 600 (large) at every candidate site.

---

## Part A — Baseline: the current network

A1. **Predict.** Using current demand, which plant will serve the South and West zones, and
roughly how full will each plant be?

A2. Solve the demand allocation model for the two existing plants and current demand. Report
the total annual cost (fixed plus variable), the cost per unit, and the allocation.

A3. Re-solve with forecast demand. Report what the solver returns and state in one sentence
what that result establishes for the study.

## Part B — Phase II: regional configuration

B1. **Predict.** From Table 3 alone, which region has the lowest production-plus-local-delivery
cost, and which region's demand is most expensive to serve from outside it?

B2. Solve the capacitated plant location model on the regional data. Report the regions and
plant sizes chosen, the regional flows, and the total annual cost.

B3. Which markets does the Midwest plant serve, and in what quantities? These quantities are
the input to Part C.

## Part C — Phase III: from a point to a shortlist

C1. **Predict.** Before computing anything, mark on a sketch of Table 1 and Table 2 where you
expect the Midwest plant's gravity point to fall, and name the flow that will pull it hardest.

C2. Using the Midwest plant's flows from B3 as outbound quantities, and that plant's total
output as the quantity for each inbound flow, compute the gravity location: the point
$(x, y)$ minimizing $\sum_n F_n D_n d_n$ over the six supply and market nodes. Report the
coordinates and the minimum annual transportation cost.

C3. Apply the screening rule to Table 5: a site passes if it meets **all three** hard
requirements and **at least two of the three** soft requirements. List the passing sites.

C4. The shortlist is the three passing sites nearest the gravity point. List them with their
distance from the point.

## Part D — Phase IV: site-level location and allocation

D1. **Predict.** Of the shortlisted sites and Dayton, which will serve the Midwest and
Northeast? State the reason in one sentence.

D2. Solve the capacitated plant location model over Allentown, Dayton, the three shortlisted
sites, and the four sites of Table 4 with forecast demand. Report the sites kept or opened,
their sizes, the allocation, and the total annual cost.

D3. Compare the Part D cost with the Part B estimate and with the Part A baseline cost per
unit. Account for the difference between Parts B and D.

D4. Close Dayton and re-solve. Which new Midwest site is chosen? Is it the site nearest the
gravity point? Explain, using the cost components the gravity model omits.

## Part E — Robustness and iteration

E1. How high could Dayton's annual fixed cost rise before the model prefers to close it?
Locate the breakpoint by re-solving; a shadow price will not give it.

E2. Suppose West demand grows 50 percent above forecast (Los Angeles 240, Denver 105). Solve
again. Which decisions of D2 survive, and which change?

E3. In two or three sentences, state which Part D decision the firm should commit to now and
which it should keep open, and identify the phase to which the study should return if the
West forecast is revised upward.

**Graduate students (ISYE 566).** Add single sourcing to the Part D model, so that each zone is
served by exactly one site, and report whether it changes the D2 or E2 network and what it
costs.
