# Indexing in the Capacitated Plant Location Model

**Learning objective.** State the capacitated plant location model with an unambiguous index set, and read the textbook formulation, the author's spreadsheet, and the course AMPL notebook as three encodings of one model.\
**Chopra 8e.** Chapter 4 (Network Design in the Supply Chain), SunOil example, Figures 4-1 to 4-5.\
**AI use.** Unrestricted; this note carries no assessed work.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

## 1. The ambiguity

The textbook defines the model size as the number of potential plant *locations/capacity* — that is, the subscript $i$ is intended to enumerate location–capacity combinations, of which SunOil has ten (five regions, each small or large). The same subscript then appears in $c_{ij}$ and $x_{ij}$, where the entity that matters is the supply *region*: the cost of producing in North America and shipping to Europe does not depend on whether the North American plant was built small or large. One subscript is therefore carrying two distinct meanings, and the reader is left to infer which is intended at each occurrence.

## 2. Three encodings of the same model

| | Binary variable indexed by | Shipment variable indexed by | Capacity constraint |
|---|---|---|---|
| Textbook, read literally | plant = (region, size), $n = 10$ | the same index, implying ten supply rows | one per plant: $\sum_j x_{ij} \le K_i y_i$ |
| Author's spreadsheet | (region, size), cells `G14:H18` | region only, `B14:F18`, a 5×5 block | one per region, combining both sizes: `B22 = G14*H4 + H14*J4 - SUM(B14:F14)` |
| Course notebook (`..._S7_Lab_AMPL_...`) | $(i,\ell)$ | $(i,j)$ | one per region: $\sum_j x_{ij} \le \sum_\ell K_{i\ell}\, y_{i\ell}$ |

The literal textbook reading is not what any implementation does. It would require the shipment variable to carry the size subscript as well, producing ten supply rows whose cost coefficients are duplicated in pairs — additional variables that cannot change the optimal cost. The spreadsheet avoids this, but silently: nothing in cell `B22` announces that it is summing capacity across two plant sizes in one region. The notebook makes the same resolution explicit by introducing a third index.

## 3. The convention adopted in this course

$$i \in I \ \text{supply regions} \qquad j \in J \ \text{demand markets} \qquad \ell \in L \ \text{plant sizes available within a region}$$

| Symbol | Meaning |
|---|---|
| $D_j$ | annual demand of market $j$ |
| $c_{ij}$ | production plus transportation cost per unit shipped from region $i$ to market $j$ |
| $K_{i\ell}$ | capacity of a size-$\ell$ plant in region $i$ |
| $f_{i\ell}$ | annualized fixed cost of a size-$\ell$ plant in region $i$ |
| $y_{i\ell} \in \{0,1\}$ | 1 if a size-$\ell$ plant is built in region $i$ |
| $x_{ij} \ge 0$ | quantity shipped from region $i$ to market $j$ |

$$\min \ \sum_{i}\sum_{\ell} f_{i\ell}\,y_{i\ell} \ + \ \sum_{i}\sum_{j} c_{ij}\,x_{ij}$$

$$\sum_{i} x_{ij} = D_j \quad \forall j \qquad\qquad \sum_{j} x_{ij} \le \sum_{\ell} K_{i\ell}\,y_{i\ell} \quad \forall i \qquad\qquad \sum_{\ell} y_{i\ell} \le 1 \quad \forall i$$

The decisive line is the capacity constraint. Its right-hand side is the **total capacity of region $i$**, obtained by summing over the sizes built there; it is a variable expression that collapses to zero when the region holds no plant. This is exactly the quantity the spreadsheet computes in `B22:B26`, and it is why the region, not the plant, is the correct index for the shipment variables.

## 4. Reading the spreadsheet against the formulation

| Model object | Spreadsheet range |
|---|---|
| $c_{ij}$ | `B4:F8` |
| $f_{i,\text{small}}$, $f_{i,\text{large}}$ | `G4:G8`, `I4:I8` (the latter computed as $1.5 \times$ the former) |
| $K_{i,\text{small}}$, $K_{i,\text{large}}$ | `H4:H8`, `J4:J8` |
| $D_j$ | `B9:F9` |
| $x_{ij}$ | `B14:F18` |
| $y_{i,\text{small}}$, $y_{i,\text{large}}$ | `G14:G18`, `H14:H18` |
| capacity constraint | `B22:B26` $\ge 0$ |
| demand constraint | `B28:F28` $= 0$ |
| objective | `B31` |

## 5. A second discrepancy: the one-plant-per-region constraint

Column `I` of the spreadsheet, labelled *Total Plants*, computes $y_{i,\text{small}} + y_{i,\text{large}}$, but no Solver constraint references it. The declared Solver constraints are only: adjustable cells $\ge 0$; `B22:B26` $\ge 0$; `B28:F28` $= 0$; and `G14:H18` binary. The spreadsheet therefore permits a region to hold both a small and a large plant, for a regional capacity of 30 million units, whereas the stated problem allows at most one plant per region.

For the SunOil data the omission is harmless. Solving both versions returns the same optimum — \$23,751 thousand, with large plants in South America, Asia and Africa — so $\sum_\ell y_{i\ell} \le 1$ is redundant here. It is not redundant in general: it becomes binding when the fixed costs are such that two co-located plants are cheaper than the alternatives, which the assumed $1.5\times$ cost ratio for double capacity rules out in this data set. The constraint belongs in the formulation because it is part of the stated problem, and the course notebook enforces it.

## 6. Summary

When reading Chopra's chapter 4 formulation, interpret $y_i$ as $y_{i\ell}$ and $K_i$ as $K_{i\ell}$, and read $c_{ij}$ and $x_{ij}$ as indexed by supply region. In coursework, use the three-index convention of §3: $i$ for supply regions, $j$ for demand markets, and $\ell$ for plant sizes within a region.

---

## Sources and References

**Origin.** Written for this course by the instructor, with the assistance of Claude (Anthropic). No passage is copied from a textbook.

**Textbook.** Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026. Ch. 4 (Network Design in the Supply Chain): the capacitated plant location model and the SunOil example, Figures 4-1 to 4-5, and the publisher's companion spreadsheet for those figures. The note discusses the textbook formulation and spreadsheet; it does not reproduce them.

**Generated by the instructor.** The diagnosis of the double-duty subscript, the three-index convention, and the check that the one-plant-per-region constraint is redundant for the SunOil data.
