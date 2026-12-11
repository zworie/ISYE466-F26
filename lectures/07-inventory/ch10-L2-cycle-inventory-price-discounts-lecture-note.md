# Cycle Inventory II: Quantity Discounts, Trade Promotions, and Managerial Levers

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Lecture note · S21, Wed Nov 4*

> **Learning objective.** Determine the optimal lot size under an all-unit quantity
> discount, explain why lot-size-based discounts and trade promotions raise cycle inventory,
> and match each cause of cycle inventory to the managerial lever that reduces it.
>
> **Maps to Chopra (8th ed.).** Ch. 10, Learning Objectives 10.4–10.8. Builds on the S20
> note (EOQ and aggregation).
>
> **AI use.** Permitted without restriction for this note. Graded work states its own rule.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

**Public edition.** The Excel workbooks named in this lecture note are not part of this public edition. Workbooks for textbook examples are distributed by the publisher with the textbook; the course workbooks were distributed to enrolled students.

---

## 0. What changes from the previous note

The S20 note held the unit price C fixed and let the fixed cost S drive the lot size. This
note lets C depend on the buyer's decision. The total-cost function is unchanged in form,

$$TC(Q) = C(Q)\,D \;+\; \frac{D}{Q}\,S \;+\; \frac{Q}{2}\,h\,C(Q),$$

but the material-cost term, which was a constant, now enters the optimization. Because
annual material cost is typically far larger than ordering and holding cost, even a small
price reduction can justify a much larger lot. That is the mechanism behind both topics in
this note.

## 1. All-unit quantity discounts

**Structure.** The supplier sets break points q<sub>0</sub> = 0 < q<sub>1</sub> < … < q<sub>r</sub>.
An order of size Q with q<sub>i</sub> ≤ Q < q<sub>i+1</sub> is charged C<sub>i</sub> on *every*
unit, with C<sub>0</sub> > C<sub>1</sub> > … . The cost curve therefore drops discontinuously
at each break point (Chopra Fig. 10-3).

**Procedure.** For each price band i:

1. Compute the EOQ at that price: Q<sub>i</sub> = √(2DS / hC<sub>i</sub>).
2. Locate it relative to the band:
   - if q<sub>i</sub> ≤ Q<sub>i</sub> < q<sub>i+1</sub>, use Q<sub>i</sub>;
   - if Q<sub>i</sub> < q<sub>i</sub>, raise the lot to q<sub>i</sub> (the smallest lot that earns the price);
   - if Q<sub>i</sub> ≥ q<sub>i+1</sub>, discard the band — a lower price is available at that quantity, so this band cannot be optimal.
3. Compute TC for each candidate, including material cost.
4. Choose the candidate with the lowest TC.

**Chopra Example 10-7 (Drugs Online, vitamins).** D = 120,000 bottles/yr (10,000/month);
S = $100; h = 0.2. Prices: $3.00 below 5,000; $2.96 from 5,000 to 10,000; $2.92 at 10,000
and above.

| Band | Price | EOQ at that price | Candidate lot | Annual total cost |
|---|---|---|---|---|
| 0 | $3.00 | 6,325 | ≥ q<sub>1</sub> → discard | — |
| 1 | $2.96 | 6,367 | 6,367 (in band) | $358,969 |
| 2 | $2.92 | 6,411 | raise to 10,000 | $354,520 |

The optimal lot is 10,000 bottles at $2.92. Compared with the no-discount EOQ of 6,325, the
lot size and cycle inventory rise by about 58%. A 2.7% price reduction more than pays for
the extra holding cost because it applies to $350,000 of annual purchases.

Chopra also treats **marginal-unit (incremental) discounts**, in which only the units
beyond each break point receive the lower price. The procedure has the same four steps with
a modified cost expression; it is not developed here. Chopra's companion spreadsheet
(`Chapter 10-examples 7-8.xlsx`) contains both cases.

## 2. Why suppliers offer lot-size discounts — and what they cost the chain

A lot-size discount is rational for the supplier when the supplier itself has a large fixed
cost per order. In Chopra's Example 10-9, Drugs Online's own EOQ is 6,325 bottles, but the
manufacturer incurs $250 per order to set up and ship. A lot of about 9,165 bottles
minimizes the *combined* ordering and holding cost of the two firms, saving about $640 per
year, even though it raises Drugs Online's own cost by about $264. A discount that pays the
retailer at least that $264 induces the larger lot. In this case the discount coordinates the
two stages.

Chopra's broader conclusion is the one to retain:

- When the supplier has significant fixed cost per lot, a **lot-size-based** discount can
  improve total supply chain profit, at the price of larger lots and more cycle inventory.
- When it does not, a **volume-based** discount (on total purchases over a period, such as
  a quarter) achieves the supplier's pricing goals without inflating lot sizes.

Chopra also shows that discounts can address **double marginalization** — the loss of
total profit that arises when two independently pricing firms each add a margin. This topic
belongs to pricing and coordination and is not developed in this course's treatment of
Chapter 10.

## 3. Trade promotions and forward buying

A **trade promotion** is a temporary price reduction offered by a manufacturer to a
retailer. The manufacturer hopes the retailer will pass the discount on to consumers and
increase sales. The retailer has a second option: buy a large quantity at the discounted
price and hold it to cover future demand — a **forward buy**.

**Optimal response to a one-time discount d** (Chopra eq. 10.16, assuming no future
promotions and no change in consumer demand):

$$Q^d = \frac{dD}{(C - d)\,h} + \frac{C\,Q^*}{C - d}$$

**Chopra Example 10-11 (Drugs Online).** C = $3.00, d = $0.15 (5%), D = 120,000/yr,
S = $100, h = 0.2.

| | Normal | During promotion |
|---|---|---|
| Lot size | 6,325 | 38,236 |
| Cycle inventory | 3,162 | 19,118 |
| Average flow time | 0.32 month | 1.91 months |
| Forward buy (Q<sup>d</sup> − Q\*) | — | 31,912 |

A 5% discount induces a lot six times the normal size. Most of it is forward buying: units
the retailer would have bought anyway at full price, now bought early and held.

**Pass-through (Chopra Example 10-12).** With consumer demand 300,000 − 60,000p, the
retailer's profit-maximizing retail price falls from $4.00 to $3.925 when its cost falls from
$3.00 to $2.85. Only half of the $0.15 discount reaches the consumer, and demand rises from
60,000 to 64,500 units — 7.5%.

**Consequence for the supply chain.** Trade promotions raise cycle inventory and flow time,
create demand spikes at the manufacturer that do not reflect consumption, and transfer
margin to the retailer more than they stimulate sales. Countermeasures in Chopra:

- **Everyday low pricing (EDLP)** — remove the temporary price change altogether;
- **Sell-through (scan-based) promotions** — discount only units sold to consumers during the
  promotion, not units purchased by the retailer;
- **Purchase limits** — cap the quantity eligible for the discount.

Chopra notes that promotions can still make sense when deal elasticity and holding costs are
high, for strong brands, or as a competitive response.

## 4. Synchronizing replenishment across stages

When a retailer and its supplier each choose lot sizes independently, their replenishment
cycles do not align, and inventory accumulates at both stages (Chopra Fig. 10-6). Chopra's
**integer replenishment policy** sets each stage's reorder interval as an integer multiple
(or fraction) of its neighbor's, so that an arriving lot can be cross-docked to the next
stage. The principle is stated here for completeness; it is not examined.

## 5. Managerial levers: cause → lever

The chapter closes by matching each source of cycle inventory to the lever that addresses it
without raising cost.

| Cause of large lots | Lever |
|---|---|
| High fixed cost of production (setup, changeover) | Reduce changeover time |
| High fixed cost of transportation | Aggregate orders across products, suppliers, or customers; use intermediate locations such as cross-docks |
| High fixed cost of ordering and receiving | Electronic ordering, advanced shipping notices, RFID |
| Lot-size-based quantity discounts | Volume-based discounts unless the supplier truly has large lot-related fixed costs |
| Trade promotions | EDLP; sell-through rather than sell-in discounts; purchase limits |

## 6. Summary of Chapter 10

| Economy of scale | Model | Direction of lot size | Key result |
|---|---|---|---|
| Fixed order cost S | EOQ | Up as S rises | Q\* = √(2DS/hC); Q\* ∝ √D, ∝ √S |
| Shared fixed cost across products | Joint / tailored ordering | Down when S is shared | Aggregate the common cost; tailor frequency to volume |
| Lot-size quantity discount | All-unit discount procedure | Up, often to a break point | Small price cuts justify large lots |
| Trade promotion | Forward-buy formula | Up sharply, temporarily | Partial pass-through; mostly inventory, not sales |

In every row the lot size, and therefore cycle inventory, is a response to a cost structure.
Cycle inventory is reduced by changing that structure, not by ordering smaller lots against it.

---

## Sources and References

**Origin.** Written for this course by the instructor, with the assistance of Claude (Anthropic), from the instructor's own prior course materials, re-leveled for ISYE 466/566. No passage is copied from a textbook.

**Textbook.** Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026. Ch. 10 (Managing Economies of Scale in a Supply Chain: Cycle Inventory), Learning Objectives 10.4–10.8. The numerical illustrations use the data of the textbook's Examples 10-7, 10-9, 10-11 and 10-12 and are recomputed in the instructor's own presentation.
