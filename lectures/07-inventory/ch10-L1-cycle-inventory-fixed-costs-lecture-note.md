# Cycle Inventory I: Lot Sizing Under Fixed Costs

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Lecture note · S20, Mon Nov 2*

> **Learning objective.** Explain why cycle inventory exists, derive and apply the economic
> order quantity, state how the optimal lot size responds to demand and to fixed cost, and
> show how aggregating orders across products reduces lot size without raising cost.
>
> **Maps to Chopra (8th ed.).** Ch. 10, Learning Objectives 10.1–10.3. Continues in the
> S21 note (10.4–10.8). Forward link: Ch. 11 (safety inventory).
>
> **AI use.** Permitted without restriction for this note. Graded work states its own rule.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Public edition.** The Excel workbooks named in this lecture note are not part of this public edition. Workbooks for textbook examples are distributed by the publisher with the textbook; the course workbooks were distributed to enrolled students.

---

## 0. Where Chapter 10 sits

Inventory in a supply chain is held for two distinct reasons. **Cycle inventory** exists
because product is bought or made in lots larger than what is needed at the moment; it is
the price of economies of scale. **Safety inventory** exists because demand and supply are
uncertain; it is the price of protection. Chapter 10 treats the first under the assumption
that demand is known and steady. Chapter 11 removes that assumption.

The whole of Chapter 10 can be read as one question asked three times: *what economy of
scale is pushing the lot size up, and what does that cost in inventory?* Chopra identifies
three such economies:

| Source of scale economy | Effect on lot size | Treated in |
|---|---|---|
| A fixed cost incurred per order or setup | Larger lots spread the fixed cost | This note |
| A lot-size-based quantity discount | Larger lots earn a lower unit price | S21 note |
| A short-term trade promotion | A temporary price cut induces a forward buy | S21 note |

Every model in the chapter is a variation on the same total-cost structure, introduced in §2.

## 1. Cycle inventory and why it matters

The **lot size** Q is the quantity a stage produces or purchases at one time. With steady
demand D, inventory falls from Q to zero, is replenished, and repeats (the saw-tooth profile
of Chopra Fig. 10-1). Two quantities follow directly:

- **Cycle inventory** = Q/2 (average inventory held because of lot sizing).
- **Average flow time** = Q/(2D) (average time a unit waits in inventory, by Little's law).

Both are proportional to Q. Large lots therefore mean more working capital tied up, more
holding cost, longer flow times, and slower response to a change in demand. Cycle inventory
is held for one reason only: to reduce some other cost. The rest of the chapter quantifies
that trade.

## 2. The three costs of a lot-sizing decision

| Symbol | Cost | How it behaves in Q |
|---|---|---|
| C | Material cost per unit | Constant in Chapter 10's basic model; depends on Q under quantity discounts |
| S | Fixed ordering (or setup) cost per lot — buyer time, transportation, receiving | Annual cost D·S/Q falls as Q rises |
| H = hC | Holding cost per unit per year; h is a fraction of unit cost (capital, obsolescence, handling, occupancy, shrinkage) | Annual cost (Q/2)·hC rises as Q rises |

Annual total cost:

$$TC(Q) = C\,D \;+\; \frac{D}{Q}\,S \;+\; \frac{Q}{2}\,hC$$

The right lot size balances the second and third terms. Holding cost h in practice is
typically estimated as a percentage of product value; this course takes it as given.

## 3. The economic order quantity (EOQ)

**Assumptions.** Demand is steady at D per year; no shortages; lead time fixed (taken as
zero); price independent of Q.

Setting dTC/dQ = 0 gives

$$Q^* = \sqrt{\frac{2DS}{hC}}, \qquad n^* = \frac{D}{Q^*} = \sqrt{\frac{DhC}{2S}}$$

At Q\*, annual ordering cost equals annual holding cost.

**Chopra Example 10-1 (Best Buy, computers).** D = 12,000/yr, S = $4,000, C = $500, h = 0.2.

| Quantity | Value |
|---|---|
| Q\* | 980 units |
| Orders per year n\* | 12.25 |
| Cycle inventory | 490 units |
| Annual ordering + holding cost | $97,980 (split equally) |
| Average flow time | 490/12,000 yr ≈ 0.49 month |

Chopra's companion spreadsheet (`Chapter 10-examples 1-6.xlsx`, sheet Example 10-1)
tabulates TC over a grid of Q values and is the recommended in-class demonstration.

## 4. Three properties of the EOQ that carry the chapter

**(a) The cost curve is flat near the optimum.** Total cost is insensitive to moderate
deviations from Q\*. In Example 10-1, Q = 800 costs $100,000 against $97,980 at Q\* — a lot size
about 18% below optimal raises cost by about 2%. A convenient lot size near the EOQ (a full pallet,
a full truck) is usually the right practical choice.

**(b) Q\* grows with the square root of demand.** If D rises by a factor k, Q\* rises by
√k, the number of orders rises by √k, and flow time *falls* by √k. Larger operations hold
proportionally less cycle inventory per unit of demand — a direct source of the advantage of
scale and of aggregation (§6).

**(c) To cut the lot size, cut the fixed cost.** Reducing Q\* by a factor k without raising
cost requires reducing S by a factor k². In Chopra Example 10-2, a target lot of 200 units
at Best Buy requires S to fall from $4,000 to $166.67. This is the analytical basis for
setup-time reduction and lean small-lot production: small lots are economical only after the
fixed cost is driven down.

## 5. Two extensions of the single-product model

**Production lot sizing (EPQ).** When a lot is produced at finite rate P > D rather than
arriving all at once, inventory builds at rate P − D during production. Maximum inventory is
Q(1 − D/P), and

$$Q_P^* = \sqrt{\frac{2DS}{hC\,(1 - D/P)}}$$

The lot is larger than the EOQ because less inventory is held per unit produced. As P → ∞,
the EPQ returns to the EOQ.

**Capacity limit.** If a lot cannot exceed K (truck, machine, storage), and Q\* > K, the
optimal lot is K. Because TC is convex in Q, the constrained optimum is min(Q\*, K).

## 6. Aggregation: sharing the fixed cost

When several products are ordered from the same supplier, part of the fixed cost — the
truck, the receiving dock — is common to the order and part is specific to each product
included. Chopra models this with

- S = common order cost, incurred once per order regardless of how many products it contains;
- s<sub>i</sub> = product-specific cost, incurred when product i is included.

The question is how to group products into orders. Three policies, in increasing
sophistication:

| Policy | Logic | Result |
|---|---|---|
| **Independent ordering** | Each product is ordered on its own EOQ, bearing the full S + s<sub>i</sub> | Ignores the shared fixed cost |
| **Complete aggregation** | Every order contains every product; the order cost is S\* = S + Σ s<sub>i</sub> | Spreads S across all products |
| **Tailored aggregation** | High-demand products are in every order; low-demand products are included every m<sub>i</sub>-th order | Avoids paying s<sub>i</sub> for slow movers on every order |

For complete aggregation, all products share one order frequency:

$$n^* = \sqrt{\frac{\sum_i D_i\, h C_i}{2S^*}}$$

**Chopra Examples 10-3, 10-4, 10-6 (Best Buy, three computer models).** Litepro, Medpro,
Heavypro with D = 12,000, 1,200, 120 per year; C = $500 each; h = 0.2; S = $4,000;
s<sub>i</sub> = $1,000 each. Values below are computed from these parameters.

| Policy | Orders per year | Annual ordering + holding cost |
|---|---|---|
| Independent (each on its own EOQ) | 10.95 / 3.46 / 1.10 | $155,140 |
| Complete aggregation (S\* = $7,000) | 9.75 for all three | $136,558 |
| Tailored aggregation (m = 1, 2, 5) | 11.47 / 5.74 / 2.29 | $130,767 |

Chopra prints $136,528 for complete aggregation; the difference is intermediate rounding.

Two observations organize the comparison. First, complete aggregation lowers cost by 12%
because the $4,000 common cost is paid about 10 times a year instead of about 15.5 times.
Second, complete aggregation forces Heavypro — 120 units a year — into every order and pays
its $1,000 specific cost about 10 times a year. Tailored aggregation recovers that waste by
ordering the slow mover less often. The general principle: **aggregate on the common fixed
cost, but do not let low-volume items inherit the high-volume order frequency.** Chopra
gives a five-step heuristic for choosing the m<sub>i</sub>; the policy result matters more
here than the procedure.

**Aggregation under a truck capacity (Chopra Example 10-5, W.W. Grainger).** When the
aggregated order exceeds truck capacity, the capacity binds and the order frequency rises.
In Grainger's case (four suppliers, S = $500, s<sub>i</sub> = $100, 2,500-unit truck), the
unconstrained aggregated order of about 2,683 units is cut to 2,500, raising order frequency
from 14.9 to 16 per year and annual cost from $26,833 to $26,900. The same min(Q\*, K) logic
of §5 applies.

## 7. Summary

- Cycle inventory = Q/2 and flow time = Q/(2D); both scale with the lot size.
- The lot size balances fixed ordering cost against holding cost; the EOQ is the balance point.
- The cost curve is flat, so near-EOQ lots are acceptable in practice.
- Q\* ∝ √D: scale reduces cycle inventory per unit of demand.
- Q\* ∝ √S: lot size falls only when the fixed cost falls, and a k-fold cut in Q requires a k²-fold cut in S.
- Aggregating orders spreads the common fixed cost; tailoring the frequency by product
  prevents slow movers from carrying the fast movers' order cost.

The next note keeps the same total-cost structure but lets the unit price C depend on the
purchase decision, through quantity discounts and trade promotions.

---

## Sources and References

**Origin.** Written for this course by the instructor, with the assistance of Claude (Anthropic), from the instructor's own prior course materials, re-leveled for ISYE 466/566. No passage is copied from a textbook.

**Textbook.** Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026. Ch. 10 (Managing Economies of Scale in a Supply Chain: Cycle Inventory), Learning Objectives 10.1–10.3. The numerical illustrations use the data of the textbook's Examples 10-1, 10-2 and 10-5 and are recomputed in the instructor's own presentation.

**Named result.**

- Harris, F. W. (1913). How many parts to make at once. *Factory, The Magazine of Management*, 10(2), 135–136, 152. (The economic order quantity.)
