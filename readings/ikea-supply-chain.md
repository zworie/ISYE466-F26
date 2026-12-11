# IKEA — a supply chain that works

ISYE 466/566. Fall 2026.

> **Learning objective.** After this reading you should be able to describe how IKEA makes and moves its product; explain why its deliberately **narrow** range is the *precondition* for make-to-stock rather than a sacrifice; explain how **flat-pack** works as a freight (cube-utilization) decision and why customer assembly follows from it; and locate IKEA's push/pull boundary opposite Ethan Allen's.
>
> **Maps to Chopra (8th ed.).** Chapter 1 (push/pull view), Chapter 2 (strategic fit), Chapter 3 (the six drivers). Forward links: Chapter 6 (demand forecasting: the variety-and-uncertainty link), Chapter 13 (transportation), Chapter 4 (network design).
>
> **AI use.** Background reading. Use AI freely.
>
> **A note on sources and on IKEA's opacity.** IKEA is *not one company*, and it publishes no single consolidated "IKEA" income statement or clean global store count. It is a franchise system: **Inter IKEA Group** owns the brand, designs the range, and runs supply (franchisor and wholesaler), while **Ingka Group** is the largest of thirteen franchisee groups and operates most stores (retailer). Where a figure is not disclosed cleanly, this reading says so. Figures dated; originals marked. Current as of **August 2026**.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. Why IKEA is worth studying

IKEA is the make-to-stock answer to the question Ethan Allen answered with make-to-order. Both sell furniture (bulky, low value-to-weight ratio, delivery-intensive, bought rarely) and build almost opposite supply chains to do it. Ethan Allen waits for the order, then manufactures. IKEA manufactures to a forecast, stacks the product in the store, and waits for the customer to carry it home and assemble it. The IKEA bookcase was made months ago in a long run; the Ethan Allen piece did not exist until it was ordered.

The model works only because of two design choices that look like limitations and are in fact the load-bearing structure: a **deliberately narrow range** (about 9,500 products held roughly stable, where a retailer its size could sell far more) and furniture that ships and stores **flat**. The narrow range makes demand forecastable enough to stock against; flat-pack makes it economic to source that stock from far away and hold it in every store. Remove either and the model stops closing.

---

## 2. The business in brief

Because of the franchise structure, "how big is IKEA" has three honest answers, and naming the entity matters. For the financial year ended August 31, 2025 (FY25): **Inter IKEA Group** reported total revenue of about **€26.3 billion** (wholesale sales to franchisees plus royalties); **total IKEA retail sales** across all franchisees, the sell-through to consumers, were about **€44.6 billion**; and **Ingka Group**, the dominant retailer, reported revenue of about **€41.5 billion**, operating in 31 markets and accounting for roughly 88% of all IKEA retail sales. The system recorded about **915 million store visits**, with online at about **28% of sales**, and employed around **222,000** co-workers across franchisees.

The structural fact everything rests on: **IKEA designs the range and controls supply but outsources most of the manufacturing.** It works with roughly **2,100 direct suppliers, of which about 800 are home-furnishing (product) suppliers**, across 54 countries, with about two-thirds of production in Europe. It is not a factory owner but a design-and-sourcing organization, pushing a small, stable, flat-packed range through a wholesale-to-retail franchise system. (IKEA publishes the ~9,500 range size and ~800 supplier count as standing round numbers, not audited annual disclosures; treat them as order-of-magnitude, current for 2024-25.)

---

## 3. IKEA's competitive strategy

IKEA competes on **low price**, treating price as the first design input rather than an outcome. In its own words, "the first thing we design is the price tag": a target retail price is set, then the product, materials, packaging, and sourcing are engineered to come in under it at an acceptable margin. This is target costing at catalogue scale.

In Chopra's terms these are **functional products with low implied demand uncertainty.** Demand for a basic bookcase next quarter looks much like demand last quarter. That low uncertainty is what a make-to-stock, efficiency-first chain needs, and it is no accident of the category: IKEA *manufactures* it by keeping the range narrow.

---

## 4. The supply chain, described

**Make versus buy.** IKEA mostly buys. It designs every product but contracts production to its ~800 home-furnishing suppliers, keeping design, specification, and supply-planning in-house. This inverts Ethan Allen's vertical integration, for a different goal: cost reduction on a stable, high-volume range rather than control of manufacturing.

**The flow.** A product is designed to a price and a flat package, produced in large runs by suppliers (mostly in Europe), and shipped flat and densely stacked to distribution centers and stores, where it is shown in a showroom and held in bulk in a self-serve warehouse. From there the customer carries it home and assembles it: transport and assembly fall to the customer, not to IKEA.

**The network and the shift.** The classic IKEA node is the large edge-of-town store that doubles as its own warehouse. That is still the backbone, but the model is loosening: online reached about 28% of sales in FY25, and Ingka has added smaller city-center formats, plan-and-order points, home delivery, and an IKEA Pre-owned resale marketplace. IKEA publishes no store-format breakdown and no home-delivery volume series, so treat the shift as real and directional but **not cleanly quantified.**

<!-- FIGURE: original. Narrow variety → low CoV → make-to-stock, plus flat-pack cube utilization -->
![Two mechanisms that carry IKEA: narrow variety makes demand forecastable; flat-pack makes distant sourcing and store stocking economic](img/ikea-two-mechanisms.png)

*Figure 1 (original). Left: fewer SKUs concentrate demand into each one, lowering its coefficient of variation and making forecasts accurate enough for make-to-stock. Right: flat packaging raises the number of units per truck or container, converting furniture from low-density to high-density freight.*

---

## 5. Strategic fit (Chopra Ch. 2)

IKEA sits at the **efficient** end of Chopra's responsiveness spectrum, matched to the **low** implied uncertainty of a narrow, functional range: long production runs, made to forecast, held as finished goods, moved cheaply. The fit is clean; the question is *how* IKEA made the uncertainty low enough for an efficient chain to fit.

**Narrow variety is the precondition, not a sacrifice.** The reasoning is a theorem, not a story about IKEA. Spread a fixed total demand across *fewer* products, and each absorbs *more* of it. A higher-volume item has a lower **coefficient of variation** (its demand is proportionally steadier), because randomness in individual purchases averages out more at higher volume. Lower coefficient of variation means a more accurate forecast, which is what make-to-stock needs to avoid stockouts and markdowns. So a *narrow* range is what makes a *forecast-driven, stock-everything* model viable at all. *(derived result: this is the statistics of aggregation; it is true regardless of whether IKEA exists. The same fact reappears in the inventory unit as the basis for risk pooling and the square-root law.)*

This reframes IKEA's most-criticized trait. "IKEA doesn't sell what I want" reads as a customer sacrifice, but the narrow range is what makes the low prices possible: the same lever LEGO pulled in Reading 1, reached from a different starting point.

---

## 6. The six drivers (Chopra Ch. 3)

One pattern runs across the six: **every IKEA driver is set to drive cost out of a stable, standardized range, and the two that do the most work are inventory-through-variety and transportation-through-flat-pack.**

### 6.1 Facilities
IKEA's signature facility is the **store that is also a warehouse.** The classic store holds its own sellable inventory in a self-serve warehouse the customer walks into, decentralizing finished goods to every store, a choice that appears to violate a rule students meet later. *Net: facilities serve efficiency and self-service.*

### 6.2 Inventory
IKEA is **make-to-stock**: finished goods are produced to forecast and held, decentralized, in stores. What makes this affordable rather than ruinous is the narrow range from §5: high demand per SKU, low coefficient of variation, forecastable. Ethan Allen centralizes production and holds *inputs*; IKEA **decentralizes finished goods to hundreds of stores.** Students who have just met the square-root law will expect centralization to win on inventory cost. It does not, and the reason is a boundary condition on that law: the gains from aggregation are largest when per-SKU demand is *low and variable*, smallest when it is *high and stable*, the regime IKEA engineered itself into. *(derived result meeting its boundary condition: the square-root law is a theorem; whether its savings are large enough to force centralization depends on the demand regime, and IKEA's regime makes them small. The synthesis reading develops this.)* *Net: inventory serves efficiency; decentralization is affordable because variety is narrow.*

### 6.3 Transportation
This is IKEA's second mechanism: **flat-pack as cube utilization.** Furniture is normally poor freight: mostly air, low value per cubic metre. Designed to ship flat and stack densely, IKEA products fit far more units into every truck, container, and railcar. IKEA states the logic plainly ("we genuinely dislike wasting resources by transporting air"), though it publishes no fill-rate numbers. Dense freight is what makes it economic to **source from low-cost suppliers far from the market and still hold finished goods in every store.** Flat-pack is not a packaging detail; it is the transportation decision that unlocks sourcing and inventory. *(mechanism with boundary conditions: it converts furniture to high-density freight; the boundary is that it only works for products that *can* be sold flat and assembled later, which is why it shapes the product design, not just the box.)* *Net: transportation serves efficiency and is the hinge the rest of the model swings on.*

### 6.4 Information
IKEA plans a stable range through forecast-driven replenishment, wholesaling to franchisees who order ahead of demand. The task is easy *because* the range is narrow and demand steady: complexity sits at the design gate, not downstream. *Net: information serves efficiency.*

### 6.5 Sourcing
IKEA **buys rather than makes**, designing in-house and contracting production to ~800 home-furnishing suppliers, chosen for cost at volume. Sourcing is organized around the price target: suppliers are selected and products re-engineered until the price tag set first can be met. *Net: sourcing serves cost.*

### 6.6 Pricing
Low price is the organizing principle, "the welcome committee," designed in from the start rather than discounted later. Stable low prices keep demand steady and high-volume, holding the coefficient of variation low: pricing and the forecasting advantage reinforce each other. *Net: pricing serves efficiency, and stabilizes the very demand the rest of the chain depends on.*

---

## 7. Putting it together

| Driver | IKEA's choice | Leans… | Serves |
|---|---|---|---|
| Facilities | Store-as-warehouse; finished goods decentralized to every store | Efficient | Self-service, low handling |
| Inventory | Make-to-stock on a narrow range; high demand per SKU | Efficient | Forecastable stock; affordable decentralization |
| Transportation | Flat-pack; dense freight; customer does the last mile | Efficient | Distant sourcing and store stocking made economic |
| Information | Forecast-driven wholesale replenishment | Efficient | Simple planning on a stable range |
| Sourcing | Design in-house, buy production from ~800 suppliers | Efficient | Cost at volume |
| Pricing | Low price designed in first | Efficient | Steady, high-volume, forecastable demand |

**The through-line.** Narrow variety and flat-pack are the two hinges: the first lowers each SKU's coefficient of variation until make-to-stock is forecastable, the second turns furniture into dense freight cheap to source far away and hold in every store, with the customer taking the last mile and the assembly. Customer assembly is best understood not as an independent decision to shift labor onto the customer but as a **consequence** of flat-pack: once a product must ship flat to be cheap freight, it must be assembled somewhere, and the cheapest place is the customer's living room. The rest follows.

---

## 8. Historical note

IKEA's model is old and remarkably stable. Flat-pack dates to the early 1950s: the origin story is that a co-worker removed the legs from a table to fit it into a car, and the packaging idea followed. The point is not the anecdote but its durability: a chain built on narrow variety, flat-pack freight, store-as-warehouse stocking, and customer self-service has held its shape for seventy years while the company grew to tens of billions in sales. *(The table-legs origin is an **anecdote**: a single illustrative instance, not evidence for anything; the durability of the model is the substantive point.)*

The classic model assumed the customer would drive to a large edge-of-town store and load the car. E-commerce, city living, and home delivery pull against all of those: online is now about 28% of sales, city-format stores are multiplying, and home delivery of flat boxes reintroduces the last-mile cost IKEA had designed onto the customer. How it absorbs the last mile without surrendering the cost advantage self-service bought is the open question, and a good one to hold against Wayfair in Reading 5, which never had the option of pushing the last mile onto the customer at all.

---

## 9. Questions to think about

1. "IKEA doesn't sell enough variety." Using the coefficient-of-variation reasoning in §5, argue that IKEA's narrow range is the *cause* of its low prices, not a *cost* of them. Then name a condition under which widening it would be worth it anyway.
2. The square-root law seems to say centralization should win on inventory cost, yet IKEA decentralizes finished goods to hundreds of stores. Explain why the law does not force it to centralize: what about IKEA's demand makes the gains from aggregation small?
3. Is customer assembly an independent cost-shifting choice, or a consequence of flat-pack? Defend your answer, and say what would have to be true for IKEA to keep flat-pack freight economics *and* assemble the product for the customer.
4. Flat-pack lets IKEA source far from its markets and still stock every store. If ocean freight costs doubled permanently, which parts of the model would bend first, and would narrow variety help or hurt?
5. As online sales grow, IKEA increasingly delivers flat boxes to homes, paying a last-mile cost it had designed onto the customer. Which driver would you adjust to protect the cost advantage, and what would you give up?

---

## 10. Sources & verification

**Well-sourced (with dates).** FY25 (ended August 31, 2025) figures come from Inter IKEA Group's and Ingka Group's FY25 results (October-November 2025) and IKEA's FY25 retail-sales summary: Inter IKEA Group revenue ~€26.3 bn, total IKEA retail sales ~€44.6 bn, Ingka Group revenue ~€41.5 bn across 31 markets (~88% of retail sales), ~915 million store visits, online ~28% of sales, ~222,000 co-workers, 13 franchisee groups. Supplier base (~2,100 direct suppliers, ~800 home-furnishing, 54 countries, ~two-thirds of production in Europe) and the ~9,500-product range from IKEA's published supplier and company-information pages. "Design the price tag first," "transporting air," low price as "the welcome committee," and the flat-pack freight logic are direct from IKEA's value-chain and museum materials. Flat-pack's early-1950s origin from IKEA Museum.

**Generated for this course (analysis and framing).** The "narrow variety is the precondition" argument via coefficient of variation; the reading of decentralized store inventory as the square-root law meeting its boundary condition; the "flat-pack as cube utilization, assembly as consequence" framing; the driver-by-driver interpretation and through-line; and the original figure (`ikea-two-mechanisms`).

**Thinner or contested.** IKEA does **not** publish: a single consolidated income statement (the three revenue figures measure different entities and must not be added); a clean total worldwide store or market count (third-party trackers cite ~480 stores / ~60+ markets, unverified against a primary source); specific truck or container **fill-rate** numbers for flat-pack (the freight logic is stated qualitatively only; any hard fill-rate figure is third-party or estimated); or a store-format breakdown or home-delivery volume series (the shift toward online and city formats is directional, not cleanly quantified). The ~9,500 range size and ~800 supplier count are standing round numbers, not audited annual disclosures.

**Further reading.**
- Inter IKEA Group and Ingka Group FY25 results (corporate newsrooms, 2025): https://www.inter.ikea.com and https://www.ingka.com
- IKEA, "The IKEA value chain" and "For suppliers": https://www.ikea.com/global/en/our-business/
- IKEA Museum, "Flatpacks": https://ikeamuseum.com/en/explore/the-story-of-ikea/flatpacks/

---

