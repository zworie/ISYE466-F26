# Chapter 12 at a Glance: Product Availability

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Handout*

> **Learning objective.** Relate each concept and model in Chopra Ch. 12 to the single trade-off
> that underlies the chapter, the cost of a leftover unit against the margin lost on a missed
> sale, and identify the depth at which each is expected.
>
> **Maps to Chopra (8th ed.).** Ch. 12, Learning Objectives 12.1–12.6.
>
> **AI use.** Permitted without restriction.

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. The logic of the chapter

![Chapter 12 concept map](ch12-concept-map.svg)

Two unit costs frame the chapter (LO 12.1). The cost of overstocking, C<sub>o</sub>, is the
loss on a unit left unsold; the cost of understocking, C<sub>u</sub>, is the margin lost on
a unit of demand turned away. Raising the order by one unit pays as long as the expected
margin it earns exceeds the expected loss it risks. For a seasonal item ordered once, this
marginal argument gives the optimal cycle service level CSL\* = C<sub>u</sub>/(C<sub>u</sub> +
C<sub>o</sub>), the critical fractile of the newsvendor model, and demand uncertainty
converts CSL\* into an order quantity (LO 12.2). The same argument extends to one-time
orders with a quantity discount and to continuously stocked items whose shortages are
either backlogged or lost. Demand uncertainty is the factor most open to redesign: better
forecasts, quick response (LO 12.4), and postponement (LO 12.5) all reduce it. When several
products share limited supply capacity, units go to the product with the highest expected
marginal contribution (LO 12.6). The managerial levers (LO 12.3) act on the three factors
directly. Orange boxes mark the three factors, blue boxes the core models, white boxes
supporting results, and the green box the levers.

## 2. Concepts and models: what each answers, and at what depth

**Depth key.** *Compute*: set up and solve a numerical problem. *Explain*: state the
result, its direction, and its reason. *Recognize*: know the term and what it addresses.

| LO | Concept or model | Question it answers | Depth |
|---|---|---|---|
| 12.1 | C<sub>o</sub>, C<sub>u</sub>, marginal analysis | What does one more unit earn if it sells, and lose if it does not? | Compute |
| 12.1 | Availability trade-off | Why does higher availability raise both revenue and inventory cost? | Explain |
| 12.2 | Seasonal item, single order | What CSL\* and order quantity maximize expected profit? | Compute |
| 12.2 | Expected profit, overstock, understock | What profit and leftover stock does a given order quantity produce? | Compute |
| 12.2 | One-time order with quantity discount | Is ordering up to the discount quantity worth the extra leftover risk? | Compute |
| 12.2 | Continuously stocked item, backlogged vs. lost | What CSL\* balances holding cost per cycle against stockout cost? | Compute |
| 12.2 | Implied cost of understocking | What stockout cost does a given reorder point assume? | Compute |
| 12.3 | Managerial levers | Which lever changes C<sub>o</sub>, which changes C<sub>u</sub>, and which changes σ? | Explain |
| 12.3 | Better forecasts | How do profit and leftover stock change as forecast error falls? | Explain |
| 12.4 | Quick response | Why do several orders per season beat one order of the same total? | Explain |
| 12.5 | Postponement | When does differentiating late pay for its higher unit cost? | Explain |
| 12.5 | Tailored postponement | Why postpone only the uncertain part of demand? | Recognize |
| 12.6 | Capacity allocation | How should limited capacity be divided among products? | Compute |

## 3. Directional checks

Each statement follows from the models above. Figures in parentheses are from the Chopra
slides and companion spreadsheets for the example named.

| If … | then … | because … |
|---|---|---|
| the salvage value falls, all else equal | CSL\* and the order quantity fall | C<sub>o</sub> = c − s rises |
| the retail price rises, all else equal | CSL\* and the order quantity rise | C<sub>u</sub> = p − c rises |
| C<sub>u</sub> exceeds C<sub>o</sub> | CSL\* exceeds 0.5 and the order exceeds mean demand | the critical fractile lies above the median |
| C<sub>o</sub> = $20 and C<sub>u</sub> = $150 (Ex. 12-1) | CSL\* = 0.88 and O\* ≈ 469 for mean demand 350 | the order sits 1.18 standard deviations above the mean |
| the order is cut from 469 to 450 (Ex. 12-2) | expected overstock falls (124 → 108), expected understock rises (5.8 → 8.3), and profit falls slightly | the order moves away from the critical fractile |
| the unit price drops from $50 to $45 for orders of 200 or more (Ex. 12-3) | the order rises from 177 to 200 and expected profit rises ($19,958 → $20,595) | the saving on every unit outweighs the added leftover risk |
| a reorder point of 300 gallons is used with backlogged demand (Ex. 12-4) | the implied stockout cost exceeds $200 per gallon | CSL near 0.9998 is justified only by a very large C<sub>u</sub> |
| unmet demand is lost rather than backlogged (Ex. 12-5) | CSL\* rises slightly (0.9769 → 0.9774) | the lost-sales formula adds HQ to the denominator; with HQ small next to D·C<sub>u</sub>, the two policies nearly coincide |
| the forecast error falls from 150 to 0 (Ex. 12-6, Table 12-3) | the order falls (526 → 350) and profit rises ($47,469 → $52,500) | CSL\* is unchanged but less buffer is needed to reach it |
| a second in-season order is allowed for shawls | expected profit rises ($29,767 → $30,070) and leftover stock falls | the second order uses demand observed early in the season |
| the second order also gets a sharper forecast | profit rises further, to $30,654 | quick response pays more when it improves the forecast |
| four colors with independent demand are dyed after knitting (Benetton, Table 12-4) | profit rises ($94,578 → $98,902) despite a $2 higher unit cost | the aggregate forecast is more accurate than four separate ones |
| demand across colors is positively correlated (ρ = 0.20, Table 12-4) | postponement lowers profit ($94,578 → $94,408) | correlation erodes the value of aggregation |
| one color carries most of the demand (Benetton) | complete postponement lowers profit, while tailored postponement raises it ($102,205 → $103,213) | the dominant color gains little from pooling and pays the higher cost |
| capacity of 3,000 units is below the unconstrained total of about 3,674 (Sec. 12.6 example) | the high-end style gets 1,089 units and the mid-range style 1,911 | capacity goes where the expected marginal contribution is highest until the two are equal |

## 4. Worked examples used in class

All are Chopra (8th ed.) examples; companion spreadsheets are in the Chapter 12 example files.

| Example | Topic |
|---|---|
| Tables 12-1, 12-2 | Marginal analysis of parka orders (L.L. Bean) |
| 12-1 | Optimal CSL and order quantity for a seasonal item |
| 12-2 | Expected profit, overstock, and understock for a given order |
| 12-3 | One-time order with a quantity discount |
| 12-4, 12-5 | Continuously stocked items: backlogged and lost demand |
| 12-6, Table 12-3 | Value of a better forecast (Bloomingdale's) |
| Shawls | Quick response: one order vs. two orders per season |
| Benetton, Tables 12-4, 12-5 | Postponement, correlated demand, a dominant product, tailored postponement |
| Two sweater styles | Allocating limited supplier capacity across products |
