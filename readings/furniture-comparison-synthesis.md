# Four furniture chains, five design variables — a synthesis

ISYE 466/566. Fall 2026.

> **Learning objective.** After this reading you should be able to compare four firms that sell the *same product category* **variable by variable** rather than ranking them on one line; locate each firm's push/pull boundary and defend the placement; avoid three errors that reliably trap students; and state which claims are theorems and which are practices.
>
> **Read first.** This synthesis assumes you have read the four profiles: **Ethan Allen**, **IKEA**, **Macy's**, and **Wayfair**.
>
> **Maps to Chopra (8th ed.).** Chapter 1 (the cycle and push/pull views, the spine of this reading), Chapter 2 (strategic fit), Chapter 3 (the six drivers). Forward links: Chapter 4 (network design), Chapter 12 (product availability, the Macy's backorder question), Chapter 18 (segmentation and tailoring).
>
> **AI use.** Background reading. Use AI freely to check a term or test your answer to the closing questions.
>
> **A note on sources.** Load-bearing facts are dated and cited in each firm's profile (§10 of Readings 2-5); this synthesis cites the profiles rather than repeating every figure. Original figures marked. Current as of **August 2026**.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. Why hold the product constant

Most comparisons in a supply chain course change two things at once: a fast-fashion chain versus a grocery chain differs in its *product* as much as in its *design*, and it is hard to say which difference explains the outcome. This set removes the confound. All four firms sell **furniture**, an unusually good control variable: bulky, low value-to-weight ratio, high potential variety, bought infrequently, delivery-intensive. Those properties are the same for all four, so when their supply chains come out structurally opposite, and they do, the difference cannot be blamed on the product. The supply chain is the only thing that varies, so the supply chain is what we study.

One firm manufactures only after you order; another manufactures months ahead and lets you carry it home; a third never touches half of what it sells; a fourth barely touches any of it. The trap this reading defuses is the urge to line the four up on a single **efficiency-versus-responsiveness** axis, as if there were one dial set differently at each firm. They differ on **at least five independent design variables**, and two of them can sit at the same point on the responsiveness spectrum while differing completely on who owns the factory, who owns the inventory, and who carries the couch up the stairs.

---

## 2. The five design variables

Five axes carry the real differences. They are *independent*: a firm's setting on one does not predict its setting on the next.

1. **Where the push/pull boundary sits:** how far from the customer "made to forecast" gives way to "made or moved in response to a real order."
2. **Variety offered:** from a deliberately narrow range to an essentially unbounded long tail.
3. **Who owns production:** whether the firm manufactures, designs only, or sells only.
4. **Who owns inventory, and where:** who bears finished-goods risk, and whether the stock is centralized or decentralized.
5. **Who performs the last mile and final assembly:** the firm, a carrier, or the customer.

<!-- FIGURE: original, five-variable comparison matrix -->
![The four firms compared on the five independent design variables](img/five-variable-matrix.png)

| Design variable | **Ethan Allen** | **IKEA** | **Macy's** | **Wayfair** |
|---|---|---|---|---|
| **1. Push/pull boundary** | Upstream of manufacturing; only component/fabric procurement is push | At finished-goods stock in the store (make-to-stock) | **Two**: at Macy's DC (stocked) and at the vendor's stock (vendor-direct) | At the supplier's finished-goods stock, for almost the whole catalogue |
| **2. Variety offered** | High, but built to order (not stocked) | Deliberately **narrow** (~9,500 articles) | Broad; core stocked + long tail vendor-held | **Unbounded** (~40M items) |
| **3. Who owns production** | The firm; ~75% made in North America | No (designs; buys from ~800 suppliers) | No (buys from a diversified vendor base) | No (sells; ~20,000 suppliers) |
| **4. Who owns inventory, where** | Inputs/components, centralized at production | Finished goods, **decentralized to every store** | Finished goods for core (own DCs); vendor holds the tail | Almost none (~0.6% of sales); suppliers hold it |
| **5. Last mile & final assembly** | Firm; white-glove delivery of an assembled piece | **Customer** transports and assembles | Firm delivers stocked; vendor ships the rest | Carrier/Wayfair network; **customer assembles** |

Read the table by **columns** and you get four coherent, opposite designs. Read it by **rows** and no single ranking survives: Ethan Allen is the most vertically integrated (variable 3) but not the most responsive; IKEA is the most efficient (variables 1 and 5) but decentralizes inventory in a way that looks inefficient until you see why; Wayfair owns the least yet is the least profitable. The five-variable view lets all of that be true at once. The sections below walk down the variables and spring the traps hidden in the table.

---

## 3. Variable 1: the push/pull boundary marches downstream

Order the four by where the boundary sits and you get the spine of the set. This is Chopra's Chapter 1 push/pull view, and the four firms are four positions of the boundary on one diagram: Ethan Allen farthest upstream (only procurement is push, so the factory is on the pull side); IKEA at store finished-goods stock (the customer pulls only the act of picking the box off the shelf); Wayfair at the supplier's stock for essentially the whole catalogue; and Macy's holding **two** boundaries at once, its own DC for stocked items and the vendor's stock, one echelon upstream, for vendor-direct.

<!-- FIGURE: original, four firms' push/pull boundaries on one axis -->
![The push/pull boundary in four positions: Ethan Allen, IKEA, Macy's (two), Wayfair](img/four-firm-pushpull.png)

*Figure 1 (original). A single supply-chain axis runs from raw material through manufacturing, finished-goods stock, distribution, and the customer. Each firm's boundary, the point where push (speculative, made to forecast) becomes pull (reactive, triggered by a real order), sits in a different place. The boundary marches downstream, away from the customer's leverage over what gets made, as you move across the set.*

Two traps live in this variable.

**Trap 1: lead time does not locate the boundary.** Students read "long wait" as "pull." A customer waiting six weeks for an Ethan Allen sofa waits on the **pull** side: the wait *is* the manufacturing their order triggered. A customer waiting six weeks for an item from a pure retailer may wait entirely on the **push** side, for transit and for the vendor to replenish stock it made speculatively. Same wait, opposite meaning. Only *what the customer is waiting for* locates the boundary. *(definitional: a point about what "push" and "pull" mean, not an empirical one.)*

**Trap 2: skipping an echelon is not the same as pulling.** On Macy's vendor-direct path, removing Macy's own DC from the flow looks like a move toward pull. It is not. The vendor still made the goods to a forecast and holds them speculatively, so the chain is still **push**. Removing the DC made the push chain *shorter* and moved the *inventory risk* onto the vendor; it did not convert speculation into response. A shorter push chain is still a push chain. *(mechanism with boundary conditions: relocating who holds the speculative stock changes who bears the risk and how many echelons sit between speculation and customer; it does not change the speculative nature of the stock.)*

---

## 4. Variable 2: variety, and IKEA's precondition

The four span the whole variety range: IKEA narrow (~9,500 articles); Ethan Allen high but *built* rather than *stocked*; Macy's a stocked core plus a vendor-held tail; Wayfair unbounded (~40 million items). The content is not the ranking but one mechanism the IKEA profile established.

**Narrow variety is a precondition, not a sacrifice, and this is a derived result.** Spread a fixed total demand across *fewer* products and each absorbs more of it; a higher-volume item has a lower **coefficient of variation**; lower coefficient of variation means a more accurate forecast; and an accurate forecast is what make-to-stock needs. So IKEA's narrow range is what makes its stock-everything model possible. This is the statistics of aggregation, **true regardless of whether IKEA exists**, which earns the derived-result tag.

The generalization: **variety choice and push/pull boundary are locked together by this one piece of statistics.** IKEA can make to stock *because* it narrowed variety enough to forecast. Wayfair cannot, *because* unbounded variety leaves per-item demand too thin to forecast, so it pushes the boundary to the supplier and holds nothing. Ethan Allen escapes from a third direction: high variety, but refuses to *stock* it, converting an unforecastable finished-goods problem into a forecastable *components* problem by making to order. Three variety choices, three boundary placements, one theorem underneath.

---

## 5. Variables 3 and 4: ownership, and a theorem meeting its boundary

**Who owns production** (variable 3) sorts the four cleanly: Ethan Allen makes (~75% North American); the other three make nothing. That is the reason Ethan Allen's boundary can sit upstream of manufacturing at all, since you cannot trigger production from a customer order unless you control the production.

**Who owns inventory, and where** (variable 4) hides the most rewarding result, and it is about *where* the stock sits, not how much. **Ethan Allen centralizes production; IKEA decentralizes finished goods to hundreds of stores.** A student who has just met the **square-root law**, that pooling inventory in fewer locations cuts the safety stock needed for a given service level, will expect centralization to dominate and IKEA's decentralization to be a costly mistake. It is not, and the reason is a derived result meeting its boundary condition. The law holds, but the *size* of the pooling benefit depends on the demand regime: gains from aggregation are large when per-SKU demand is **low and variable** and shrink toward nothing when it is **high and stable**. IKEA engineered itself into the high-and-stable regime (that is what narrow variety does), so the pooling prize is small and decentralizing to every store costs little. The theorem is applied at the edge of its range, where its savings are tiny. *(derived result + boundary condition: the square-root law holds; whether it *forces* centralization depends on a demand regime the firm can shape.)*

The transferable idea is that **theorems have domains.** "Pooling reduces safety stock" is true, but "therefore centralize" depends on conditions a firm can engineer around. Watch for the same move everywhere: a correct theorem, applied where its assumptions barely hold, yielding advice the data then contradict.

---

## 6. Variable 5: the last mile, and flat-pack as the hinge

**Ethan Allen** delivers an assembled piece to your room; **Macy's** delivers stocked items and lets the vendor ship the rest; **Wayfair** hands a large-parcel shipment to its delivery network and leaves assembly to you; **IKEA** hands you the entire last mile *and* the assembly.

The general form of the IKEA point: **customer assembly is a consequence of flat-pack, not an independent decision to shift labor onto the customer.** Flat-pack is a *transportation* choice that converts furniture from low-density freight into dense, stackable freight, which makes it economic to source cheaply from far away and stock every store. But once a product must ship flat to be cheap freight, it must be assembled *somewhere*, and the cheapest somewhere is the customer's living room. *(mechanism with boundary conditions: the cube-utilization benefit holds for products that can be sold flat and assembled later; that same "assembled later" forces assembly onto whoever unpacks it.)*

This is also why Wayfair cannot copy IKEA's best cost move. With 40 million heterogeneous items from 20,000 suppliers, no standardized flat-pack system, and no store to visit, it cannot push the last mile onto the customer. It must ship bulky goods to doorsteps, the expensive path, which connects variable 5 to Wayfair's losses.

---

## 7. The counterexample that matters: Wayfair and "asset-light wins"

Read the first six sections quickly and you might conclude that owning less is better, so the asset-light firm should be the best-designed of the four. Wayfair is in this set to stop that conclusion.

**"Asset-light wins" is a codified practice, not a derived result,** and confusing the two is the error the epistemic labels exist to prevent. Asset-light removes **inventory** risk, and Wayfair removed almost all of it (inventory about 0.6% of sales). But it does nothing about the **transportation and returns** economics, which are set by the *physics of the product*: furniture has a low value-to-weight ratio (freight is a big share of price), it is bulky and fragile, and a return can cost more than the item's margin. None of that is fixed by owning less. So the firm that owns the least is the least profitable: a single profitable year against sustained losses (a 2022 loss of about $1.33 billion, narrowing to about $313 million in 2025) and three rounds of layoffs. *(codified practice meeting its boundary condition: the asset-light advantage is real for high value-to-weight ratio goods and evaporates as value-to-weight falls and fragility rises; furniture sits at the wrong end of both.)*

Keep Reading 5's honesty flag in view: Wayfair discloses **no** furniture return or damage rate, so the argument rests on its disclosed loss record and its own risk language, never an invented percentage. The general lesson: **being well-fit on Chopra's responsiveness spectrum is necessary but not sufficient.** Strategic fit measures the *match* between responsiveness and implied uncertainty; it does not measure whether the physical unit economics can ever be profitable. Wayfair is arguably well-fit and still loses money, because the axis it fits on is not the axis its losses live on.

---

## 8. The through-line: there is no dominant design

Put the five variables back together and the conclusion is not "one of these firms is right." It is that **the same product supports at least four internally coherent, mutually opposite supply chains, each fit to a different competitive strategy, and none dominates.** Ethan Allen's upstream boundary fits customization; IKEA's make-to-stock fits low price; Macy's two paths fit a broad-assortment retailer tailoring to a split demand profile; Wayfair's asset-light limit fits unbounded selection and pays for it where the physics is unkind. Strategic fit is **contingent**: a design is good *relative to a strategy and a set of conditions*, and the right question is never "which chain is best" but "best for what, and for how long."

That last clause is where Ethan Allen earns a final word. The course repeats that **strategic fit expires**: a design tuned to yesterday's conditions can become tomorrow's liability (the LEGO crisis of Reading 1 is the canonical case). Ethan Allen is the corrective. Its North American, vertically integrated design looked like an expensive handicap for decades; then the tariff environment shifted through 2025 and the same design became *more* valuable, a partial buffer against import costs (partial, as Reading 2 is careful to say: "North American" is not "U.S.," and imported inputs are still exposed). The point is not that Ethan Allen is safe; it is that **fit moves in both directions.** "Strategic fit expires" and "strategic fit can appreciate" are the same law read forward and backward. Hold both, or you will mistake a temporary advantage for a permanent one, and a temporary handicap for a permanent one.

---

## 9. Questions to think about

These force judgment, not recall. Several have no single right answer, which is deliberate.

1. **The ambiguous boundary.** A customer orders a Macy's furniture item that is out of stock at Macy's own DC *and* backordered from the vendor. Where is the push/pull boundary now? Make the strongest case for one answer, then against it, and say what the difficulty reveals about the push/pull view itself.
2. **Two firms, same axis point, opposite chains.** Find two of the four you could place at nearly the same spot on a single efficiency-responsiveness line, then show how completely they differ on the other four variables. Use this to argue for or against the one-line view.
3. **Theorems have domains.** The square-root law says centralize; IKEA decentralizes and is not punished. State the boundary condition that makes this consistent, and name one other place in this comparison where a correct theorem gives bad advice if you ignore its domain.
4. **Label the claims.** Assign each an epistemic label, with one sentence of justification: (a) "pooling inventory reduces required safety stock"; (b) "flat-pack lets IKEA source from far away"; (c) "asset-light beats owning inventory"; (d) "a co-worker once removed a table's legs to fit it in a car, and flat-pack was born."
5. **Move a boundary.** Pick one firm and move its push/pull boundary one step toward or away from the customer. Trace what would have to change in at least three of the six drivers to make the new boundary viable, and say what it would cost.
6. **The counterexample's limit.** Wayfair shows asset-light does not guarantee profit for bulky goods. Does it show asset-light is *wrong*? Specify the product characteristics under which Wayfair's model would be clearly *right*, and explain why furniture is not that product.
7. **Fit in both directions.** Ethan Allen's design became more valuable as tariffs rose; LEGO's became a near-fatal liability as variety exploded. Are these the same phenomenon or two different ones? What single early-warning signal would tell you whether a firm's fit is currently *appreciating* or *expiring*?

---

## 10. Sources & verification

**Well-sourced (with dates).** All firm-level facts are dated and cited in §10 of the respective profiles (Readings 2-5): Ethan Allen's ~75% North American manufacturing and upstream boundary (fiscal 2025 filings; Chopra Figure 1-7); IKEA's ~9,500-article range, ~800 suppliers, and make-to-stock model (FY25 IKEA/Inter IKEA/Ingka disclosures); Macy's two fulfillment paths and the ~$3.4 billion Home line (fiscal 2024-2025 filings and program materials); Wayfair's ~$71 million inventory (~0.6% of sales), ~40 million products / ~20,000 suppliers, and multi-year loss record (fiscal 2025 10-K and EDGAR data). The push/pull view and the L.L. Bean / Ethan Allen figures are from the publisher's Chopra 8th-edition Chapter 1 deck.

**Generated for this course (analysis and framing).** The five-variable framework and the choice to compare by row rather than column; the "boundary marches downstream" ordering; the two traps as explicit teaching devices; the narrow-variety-as-precondition generalization via coefficient of variation; the "square-root law meeting its boundary condition" reading of IKEA's decentralization; "flat-pack as the hinge, assembly as consequence"; the "asset-light is a practice, not a theorem" argument and its role as the counterexample; the "no dominant design / fit is contingent / fit moves both directions" through-line; and both original figures (`four-firm-pushpull`, `five-variable-matrix`).

**Thinner or contested.** Carried forward from the profiles: Ethan Allen publishes no made-to-order-versus-stocked share (the 75% is manufacturing origin) and holds some production buffer, so its upstream boundary is a well-supported *model*, not a measured fact; the "odd sizes / unique colors" rationale for Macy's vendor-direct is industry-typical language, not a Macy's quote; the claim that Macy's store closures are shifting furniture toward vendor-direct is instructor inference; Wayfair discloses **no** return or damage rate, and the drop-ship-versus-CastleGate split is undisclosed; IKEA's figures are round numbers across separately reporting entities, not a consolidated audited set. The epistemic labels themselves are a course convention, applied by the instructor.

**Further reading.**
- Readings 2-5 of this set (the four firm profiles), each with its own dated sources.
- Chopra, *Supply Chain Management*, 8th ed., Chapters 1-3 (push/pull and cycle views; strategic fit; the six drivers), with Figures 1-5 through 1-7.

---

