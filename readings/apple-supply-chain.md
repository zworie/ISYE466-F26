# Apple — a supply chain that works

*ISYE 466/566 · "Supply chains that work" reading series · Reading 6*

> **Learning objective.** After this reading you should be able to distinguish demand uncertainty from implied demand uncertainty; explain how a firm's own product decisions manufacture the uncertainty its supply chain must then absorb; place several products of a single firm at different points on Chopra's implied uncertainty spectrum; and identify which of the five levers of Chapter 2 — capacity, inventory, time, information, price — Apple leans on and which it deliberately refuses.
>
> **Maps to Chopra (8th ed.).** Chapter 2 (achieving strategic fit; Tables 2-1, 2-2, 2-3; Figures 2-2, 2-5, 2-7), Chapter 3 (the six drivers). Forward links: Chapter 13 (transportation and mode choice), Chapter 14 (sourcing), Chapter 18 (segmentation and tailoring), Chapter 19 (resilience).
>
> **AI use.** Background reading, not a graded task. Use AI freely to check a term or push deeper. When Apple appears in a graded assignment, that assignment will state its own AI rule.
>
> **Expected time on task.** About 30–40 minutes.
>
> **A note on sources.** Every load-bearing fact is dated and cited in §10, which separates what Apple discloses from what the press reports and from what was generated for this course. This reading was written on the morning of **September 9, 2026**, hours before Apple's "Surprise and Shine" event, so the sections describing that launch describe *expectations*, clearly labelled as such. Facts about the launch will be settled by the time you read this; the framework will not change.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. Why Apple is worth studying

Every reading in this series so far has examined a firm that repeats itself. LEGO molds the same brick it molded in 1958. IKEA narrows its range so demand becomes forecastable. Ethan Allen builds to order. Macy's and Wayfair distribute goods other people made. All five are, in the end, supply chains built to serve demand that history has something to say about.

Apple's hardest supply chain problem is the one where history has nothing to say. On **September 9, 2026**, Apple is expected to announce its first foldable iPhone. Whatever it costs and whatever it is called, three things about it are already certain. It is a product category Apple has never shipped, so there is no prior-generation sales curve to scale. It will be available for pre-order within days and on sale within weeks, so the quantity decision cannot wait for evidence. And a large fraction of the units sold in its first quarter will have been committed to production before a single customer had the chance to want one.

That is the decision problem Chopra's Chapter 2 exists to describe, and it is worth being precise about whose problem it is. Nobody imposed it on Apple. Apple chose to enter a category seven years after the first competitor, chose to launch on a fixed annual calendar, chose to promise launch-day availability in most of the world simultaneously, and chose to sell several models in several finishes and several storage tiers rather than one phone in one configuration. **Each of those choices raised the uncertainty its own supply chain then had to absorb.** Reading Apple as a firm that is unusually good at forecasting gets the causation backwards. Apple is a firm that is unusually good at *not needing* to forecast well, which is a different and more interesting skill.

The single number that makes the point is on the balance sheet, and §6.2 returns to it: at the end of fiscal 2025, Apple held **9.4 days of inventory**. A company that manufactures and sells hundreds of millions of physical devices a year, into the highest-uncertainty launches in consumer electronics, keeps roughly a week and a half of stock. Something absorbs that uncertainty, and it is not inventory. Working out what does is the point of this reading.

---

## 2. The business in brief

Apple Inc. designs and sells consumer hardware — iPhone, Mac, iPad, Watch, AirPods, Vision Pro — together with the software and services that run on it. In fiscal 2025, the year ended **September 27, 2025**, it reported **net sales of $416,161 million** (up from $391,035 million the prior year), **cost of sales of $220,960 million**, and therefore a gross margin of **46.9 percent**. On the balance sheet at that date, **inventories were $5,718 million** and accounts receivable were $39,777 million.

Two structural facts govern everything that follows.

First, **Apple does not own the factories that make its products.** Final assembly is performed by contract manufacturers, and components come from a large, published supplier base: Apple's supplier list covering fiscal 2023 states that it "represents 98 percent of our direct spend for materials, manufacturing, and assembly of our products worldwide," and runs to roughly two hundred supplier entries. The manufacturing locations in that list are heavily concentrated in **China mainland**, followed by Taiwan, Japan, South Korea, Southeast Asia, and the United States.

But the second fact qualifies the first, and getting the qualification right is essential. **Apple does not merely buy finished parts; it specifies, funds, and co-develops the processes that make them.** Tooling, production lines, and process development at supplier sites are Apple-specified and frequently Apple-financed. The consequence for our framework is that "outsourced manufacturing" is a misleading description. Apple has outsourced the *ownership* of capacity while retaining the *design* of capacity — which, as §6.1 argues, is what lets it treat capacity as a lever it can pull rather than an asset it must live with.

The through-line: Apple owns the product design, the customer relationship, the demand-shaping instruments, and the specification of how things are made. It does not own the buildings.

---

## 3. Apple's competitive strategy

Chopra begins with customer needs, because the needs a firm chooses to serve determine the supply chain it must build. Apple competes on **product innovation**, on **integration** between hardware, software, and services, on **brand**, and — critically for us — on **availability at launch**. It does not compete on price; it charges a premium and earns a 47 percent gross margin doing so.

Table 2-1 lists six customer-need attributes and the direction each pushes implied demand uncertainty. Apple's strategy moves five of the six the wrong way:

| Table 2-1 attribute | Apple's choice | Effect on implied uncertainty |
|---|---|---|
| Range of quantity required | Launch-week demand spikes far above steady state | Increases |
| Response time tolerated | Pre-order Saturday, delivery the following Friday | Increases |
| Variety of products required | Multiple models × finishes × storage tiers | Increases |
| Required service level | Launch-day availability, most markets at once | Increases |
| Rate of innovation | Annual cycle; a new category in 2026 | Increases |
| Channels | Apple retail, apple.com, carriers, third-party retail | Increases |

That is not a firm minimizing its exposure. It is a firm accepting maximum exposure on every axis because the margin available from doing so exceeds the cost of absorbing it. This is Table 2-2's correlation seen from the inside: high implied uncertainty travels with high product margin, and Apple's 46.9 percent gross margin is the compensation for a demand profile it manufactured on purpose.

**Apple's demand is a portfolio, not a point.** At least four profiles coexist:

The **new category** — the foldable in 2026, Vision Pro in 2024 — carries the highest implied demand uncertainty in the company. No history, no established segment size, no reliable read on price elasticity.

The **annual flagship refresh** — the Pro models — carries high but *structured* uncertainty. Total volume is forecastable within a range from prior generations; what is not forecastable is the split across finishes, capacities, and markets. The aggregate is knowable; the mix is not.

The **carry-over lineup** — prior-year models kept in the range at lower prices — is the most forecastable hardware Apple sells. A year of observed demand exists, the process is fully mature, and the price point is stable.

**Accessories and services** sit at the bottom of the spectrum: high volume, stable demand, negligible innovation risk per unit.

A supply chain fitted to the average of those four would serve none of them. §5 is about what Apple does instead.

---

## 4. The supply chain, described

**Make versus buy.** Buy, with control. No owned volume manufacturing; components from a global supplier base; final assembly by contract manufacturers concentrated in China mainland and increasingly in India and Vietnam.

**The flow.** Components are fabricated and sub-assembled across East and Southeast Asia — displays, processors, sensors, casings, batteries — and converge on assembly sites, where finished devices are built, tested, and packed. From there, finished goods move to regional markets and into four channels: Apple's own retail stores, apple.com, carrier partners, and third-party retail. The reverse flow (trade-in, repair, recycling) is real but outside this reading.

**The critical asymmetry: components move slowly, finished goods move fast.** A display panel or a processor is committed months ahead — fabrication capacity is booked, tooling is cut, yields are qualified. The finished device, by contrast, is often **air-freighted**, at a per-unit cost that is a multiple of ocean freight, because a phone's value-to-weight ratio makes that arithmetic work and because the calendar does not permit five weeks at sea. Compare Wayfair from Reading 5, whose low value-to-weight ratio makes fast transport ruinous. Apple sits at the opposite extreme of exactly the same trade-off: a small, light, expensive product is the ideal candidate for buying time with freight.

**Where the push/pull boundary sits, and what moves it.** For most of the lineup the boundary sits at finished goods: devices are built to forecast and pulled from stock. The launch of a new product is the case where that boundary is uncomfortably far forward — units must be built before demand is observed. **Pre-order is the instrument that drags the boundary backwards.** In the window between announcement and availability, orders arrive at configuration level while a substantial share of the quarter's production is still being built or is in transit. Demand becomes *observed* rather than *forecast* before the expensive commitments are locked. §6.4 treats this as the information lever, which is where it belongs.

---

## 5. Strategic fit (Chopra Ch. 2)

Chopra's test is that supply chain responsiveness should match the implied uncertainty the competitive strategy creates, with the additional discipline that responsiveness costs money and should be bought only where uncertainty justifies it. Figure 2-2 is titled the implied uncertainty *(demand **and** supply)* spectrum, and Apple is the case that shows why both words earn their place.

**The demand axis is straightforward**: the four profiles of §3, spread from the foldable at the top to accessories at the bottom.

**The supply axis is where the 2026 foldable becomes instructive.** Table 2-3 lists the supply-source conditions that raise supply uncertainty: frequent breakdowns, unpredictable and low yields, poor quality, limited capacity, inflexible capacity, and an evolving production process. A first-generation foldable scores badly on most of them. Press reporting indicates that Samsung Display, working as Apple's **exclusive** supplier of the foldable panel, was required to clear yields **above 80 percent** before being approved to produce modules, with initial volumes on the order of **three million panels** for 2026 — figures attributed to *The Elec* and reported secondhand, so indicative rather than disclosed.

Two structural readings of those numbers matter more than their precision. First, at an 80 percent yield on the device's most expensive component, **panel capacity is not panel output**: one in five is scrapped, and the gap between what a line can run and what it can ship is itself a source of uncertainty. Second, **a single exclusive supplier is inflexible supply capacity by definition** — there is no second source to shift volume to if yields disappoint or a line goes down.

So the foldable sits in the upper-right region of Figure 2-2: high demand uncertainty *and* high supply uncertainty, the hardest position in the chapter. The Pro models sit high on demand and low on supply — mature processes, multiple qualified suppliers, known yields. Accessories sit low on both.

**The fit argument is therefore a tailoring argument.** Apple does not run one supply chain at one level of responsiveness. It runs a highly responsive chain for new categories and launch quarters — flexible bought capacity, air freight, pre-order information, premium pricing — and a comparatively efficient one for carry-over models and accessories, where ocean freight, longer lead times, and steady replenishment are adequate. The two share nearly all their assets: the same suppliers, the same assembly partners, the same distribution network, the same stores. That shared-asset, differentiated-service pattern is Chapter 2's tailoring section, and it is Chapter 18 in miniature.

---

## 6. The six drivers (Chopra Ch. 3)

Chapter 3 sets out six drivers — three logistical (facilities, inventory, transportation) and three cross-functional (information, sourcing, pricing). Chapter 2 sets out five levers for absorbing uncertainty. They are not two unrelated lists; they are the same machinery described at two levels, and lining them up is the most useful thing this reading can do:

| Ch. 2 lever (Fig. 2-7) | Ch. 3 driver | Apple's setting |
|---|---|---|
| Capacity | Facilities | Heavy — bought and specified, not owned |
| Inventory | Inventory | Deliberately thin — 9.4 days |
| Time | Transportation | Heavy — air freight, both directions of the lever |
| Information | Information | Heaviest — pre-order as a measurement instrument |
| Price | Pricing | Heavy — premium pricing as a supply-management tool |
| *(no lever)* | Sourcing | Arguably Apple's primary instrument — see §6.5 |

The mismatch in the last row is not a defect in the textbook to be papered over. It is the most interesting thing on the table, and §6.5 takes it seriously.

### 6.1 Facilities

Apple's facilities decision is to **buy capacity rather than own it, while specifying how it is built.** Assembly and component capacity sit on other companies' balance sheets, in other companies' buildings, but to Apple's design and often on Apple's money.

The reason this is a *lever* and not merely a cost structure is that excess capacity and flexible capacity are the two things Chapter 2 asks of this lever, and paying a partner to hold both is cheaper than owning both. When a mix forecast is wrong — the darker finish outsells the lighter one two to one — the correction requires capacity that can be redirected, and redirecting a supplier's line under contract is faster than retooling a line you own. The price of this arrangement is paid in §6.5: control over capacity that you do not own is control that must be continuously purchased and negotiated.

*Net: capacity is bought heavily and used as the primary physical buffer, in place of inventory.*

### 6.2 Inventory

The defining number of this reading. Apple's fiscal 2025 inventories of **$5,718 million** against cost of sales of **$220,960 million** work out to:

| Metric | Calculation | Value |
|---|---|---|
| Days of inventory | 365 × 5,718 / 220,960 | **9.45 days** |
| Inventory turns | 220,960 / 5,718 | **38.6× per year** |
| Inventory as share of net sales | 5,718 / 416,161 | **1.37%** |

Set that beside Reading 5. Wayfair's inventory is about 0.6 percent of sales — lower — but Wayfair achieves it by **not owning the goods at all**: suppliers hold the stock and drop-ship it. Apple owns what it sells, manufactures physical hardware in enormous volume, and still holds nine and a half days of it.

This is a refusal to use the most common lever in practice. Chapter 2 is explicit that inventory is the lever firms reach for first, and Apple reaches for it least. The refusal is only viable because the other four levers are pulled hard: capacity flexibility substitutes for buffer stock, air freight substitutes for forward positioning, pre-order information substitutes for a forecast cushion, and premium pricing pays for all three. **Read the nine days as a result, not a policy.** It is what is left over when uncertainty has been absorbed everywhere else.

*Net: inventory is the lever Apple declines to use, which is only possible because it over-invests in the rest.*

### 6.3 Transportation

Transportation is the **time** lever, and Chapter 2 defines that lever as the combination of speedy supply and customers' willingness to wait. Apple works both halves.

On the supply side, finished devices move by **air** from Asian assembly to distant markets. Air freight costs a large multiple of ocean freight per unit, and for a device with a high value-to-weight ratio and a launch date the arithmetic favours it: weeks of commitment lag are converted into days. The best-documented single instance is not a launch at all. In **April 2025**, ahead of anticipated tariffs, Apple airlifted roughly **600 tonnes — more than a million iPhones — out of India**, with March air shipments reported at about **$2 billion**. That was a tariff response rather than a launch ramp, and it should not be presented as one; what it demonstrates is the *magnitude* of the time lever Apple is willing and able to pull when the value of speed spikes.

On the demand side, the lever runs the other way, and this half is easy to miss. A launch-day queue, a pre-order window, and a "ships in 3–4 weeks" estimate are all instances of **the customer supplying tolerance for delay**. Willingness to wait is the cheapest form of the time lever in the chapter, and a strong brand is what makes it available. Apple's ability to sell a device that will arrive in a month is a supply chain asset created by marketing.

*Net: transportation is bought expensively on the supply side and granted freely by customers on the demand side.*

### 6.4 Information

If one driver explains Apple, it is this one, and the argument of this reading is that **pre-order is best understood as a measurement instrument rather than a sales channel.**

Consider what the pre-order window does. Announcement and availability are separated by a few days, and in that interval Apple receives a large, self-selected sample of real demand at **configuration level** — model, finish, capacity, market, channel — expressed by customers who have committed money. This happens *before* the bulk of the quarter's production has been built, and while a large share of what has been built is still in the air. Three consequences follow:

- **The mix decision becomes reversible.** Aggregate volume was always roughly forecastable; the mix never was. Pre-order data arrives precisely on the dimension where forecasting fails, and early enough to redirect capacity (§6.1) and re-route freight (§6.3).
- **The forecast is replaced by an observation.** Chapter 2 says information reduces uncertainty. Pre-order does not improve a forecast; it substitutes measurement for forecasting on the highest-uncertainty items in the range.
- **It makes the thin inventory position survivable.** Nine days of stock is only tolerable if you learn what to build very early. Pre-order is how the learning happens.

Pre-order is also, of course, marketing: it concentrates demand, generates coverage, and secures cash. Both readings are true. The operational reading is the one that explains the balance sheet.

*Net: information is the lever Apple leans on hardest, and it is what finances the restraint on every other lever.*

### 6.5 Sourcing — the driver with no lever

Chapter 2 has five levers; Chapter 3 has six drivers; **sourcing is the driver with no corresponding lever.** For most firms in the textbook the omission is harmless. For Apple it is the omission that matters most, because supplier selection and supplier development are plausibly its primary uncertainty-absorbing activity.

Consider what sits in this driver and nowhere else. The decision to fund and specify a supplier's production process, so that a component that did not previously exist at volume can be manufactured to a yield that makes a product viable — the Samsung Display foldable panel is exactly this. The decision to qualify one supplier exclusively, accepting inflexible capacity in exchange for capability and secrecy. The decision to concentrate assembly in China mainland, and the slower decision to diversify toward India and Vietnam. None of these is capacity, inventory, time, information, or price. All of them determine how much uncertainty exists to be absorbed in the first place.

This is worth stating precisely, because it is a claim about the framework rather than about Apple. **The five levers are instruments for absorbing a given quantity of uncertainty. Sourcing changes the quantity.** A supplier whose yields improve from 60 to 80 percent has not been buffered against; the uncertainty has been reduced at source. That is a different kind of act, and Chapter 2's lever list does not contain it — which is one good reason Chapter 3 adds a sixth driver and Chapter 14 devotes a chapter to it.

The bill for this driver comes due in Chapter 19. A supplier base concentrated in one country, with single-sourced critical components, is efficient, capable, and exposed. The April 2025 airlift is a small, visible instance of paying that bill.

*Net: sourcing is where Apple reduces uncertainty rather than absorbing it — and where its concentration risk lives.*

### 6.6 Pricing

Apple prices new products high and holds premium pricing over the life of the range, discounting through carry-over models rather than markdowns on current ones.

Chapter 2 gives the first reason: Table 2-2 pairs high implied uncertainty with high margin, and 46.9 percent gross margin is what pays for flexible bought capacity, air freight, forecast error, and the occasional write-off. A low-margin firm cannot afford Apple's levers.

The second reason is that **price is a supply-management instrument, not only a revenue one.** A launch price at or above $2,000 for a first-generation foldable rations genuinely scarce early supply toward the customers who value it most, and it does so without a queue, a lottery, or a stockout that damages the brand. The same logic covers Vision Pro's $3,499 launch price. Reported expectations of a $100–$300 increase on the 2026 Pro line, if they prove correct, belong in the same category: a price that both captures margin and shapes the quantity that must be built.

Read this way, price and inventory are substitutes. A firm unwilling to hold stock against uncertain demand can instead set a price that reduces and stabilizes the quantity demanded. Apple does the latter.

*Net: pricing funds the responsive chain and shapes demand into something the thin one can serve.*

---

## 7. Putting it together

| Driver | Apple's choice | Leans… | Serves |
|---|---|---|---|
| Facilities | Buy and specify capacity; own no volume plants | Responsive | Flexibility without fixed assets |
| Inventory | 9.4 days; 38.6 turns; 1.4% of sales | Efficient (extreme) | Low obsolescence on fast-cycling products |
| Transportation | Air freight for finished goods; customer willingness to wait | Responsive (costly) | Buying back commitment lag |
| Information | Pre-order as configuration-level measurement | Responsive (core) | Replacing forecast with observation |
| Sourcing | Fund and specify supplier processes; exclusive critical parts | Both | Reducing uncertainty at source; the concentration risk |
| Pricing | Premium at launch; discount via carry-over models | Responsive | Margin to fund the levers; rationing scarce supply |

**The through-line.** Apple manufactures its own implied demand uncertainty — through variety, innovation, a fixed annual calendar, and a launch-day availability promise — and then absorbs it almost everywhere except inventory. The lever it pulls hardest is information: pre-order converts the launch forecast into a launch measurement early enough that capacity can be redirected and freight re-routed while the product is still in the air. Premium pricing pays for that machinery and shapes demand into something nine days of stock can serve. **The nine days are not the strategy; they are what the strategy leaves behind.**

---

## 8. What kind of claim is "Apple's supply chain is excellent"?

Reading 5 drew a distinction worth applying here. Some results in this course are **derived** — the square-root law, the risk-pooling result — and hold regardless of which firms exist. Others are **codified practices**: observed to work, named afterwards, repeated. "Hold minimal inventory and buy flexibility instead" is the second kind, and Apple is the exemplar rather than the proof.

The boundary conditions are visible in Apple's own design. The pattern requires a **high value-to-weight ratio**, or air freight is not affordable (Wayfair's furniture fails this). It requires **high gross margin**, or the flexible capacity and expedited freight cannot be paid for. It requires a **brand strong enough that customers will wait**, or the time lever loses its cheap half. And it requires **enough scale to fund a supplier's tooling**, or the sourcing driver of §6.5 is unavailable. Remove any one and the design collapses. A mid-market manufacturer that copies Apple's nine days of inventory without Apple's margin, freight economics, brand patience, or supplier leverage has not adopted a best practice; it has removed its only buffer.

The concentration risk is the other half of the honest account. A supplier base heavily concentrated in one country, with critical components single-sourced for capability and secrecy, is what makes the capability possible and what makes the chain fragile. That is Chapter 19's subject, and it is not a flaw in Apple's design so much as the price of it.

---

## 9. Questions to think about

1. Apple holds 9.4 days of inventory; Wayfair holds about 0.6 percent of sales but owns almost none of its goods. Which firm is taking more inventory *risk*, and what does the comparison show about reading a balance-sheet ratio without knowing who holds title?
2. Pre-order is described here as the information lever rather than a sales channel. Construct the counter-argument — that pre-order is primarily marketing and its operational value is incidental. What evidence would settle it?
3. A first-generation foldable sits high on both axes of Figure 2-2. If you could reduce only one of the two uncertainties, which would you choose, and which lever or driver would you use?
4. Chapter 2 offers five levers; Chapter 3 offers six drivers; sourcing is the driver with no lever. Is that a gap in the framework or a signal that sourcing is a different kind of act? Defend one reading.
5. Apple's design requires high margin, high value-to-weight ratio, a patient brand, and supplier leverage. Name a firm that has two of the four, and say which element of Apple's approach it could adopt and which would destroy it.
6. Suppose the foldable's panel yield came in at 55 percent rather than above 80. Walk through which of the five levers Apple would have to pull harder, and estimate what each would cost it.
7. Apple's air freight and its concentrated supplier base both buy responsiveness while creating exposure. Which is easier to unwind under pressure, and what does that imply about which risk to hedge first?

---

## 10. Sources & verification

**Disclosed by Apple (with dates).** Fiscal 2025 net sales of $416,161M, prior-year net sales of $391,035M, cost of sales of $220,960M, inventories of $5,718M, and accounts receivable of $39,777M, for the year ended September 27, 2025 — Apple Q4 FY2025 consolidated financial statements. Supplier list header language ("98 percent of our direct spend for materials, manufacturing, and assembly of our products worldwide") and the roughly two hundred supplier entries with manufacturing locations concentrated in China mainland — Apple Supplier List covering **fiscal year 2023**; a more recent edition may exist and was not consulted. CEO transition effective September 1, 2026, with John Ternus as CEO and Tim Cook as executive chairman — Apple Newsroom, April 2026. Event date, name, and 10:00 a.m. Pacific start — Apple Events.

**Press reporting of expectations, unconfirmed at the time of writing.** Foldable iPhone configuration and a launch price "at least $2,000"; iPhone 18 Pro finishes and a reported $100–$300 increase; pre-order Saturday September 12 and availability Friday September 18; deferral of the standard iPhone 18 to spring 2027 — MacRumors September 2026 event preview and TechCrunch, September 8, 2026. Samsung Display as exclusive foldable panel supplier, yields above 80 percent prior to approval, and approximately three million panels for 2026 — AppleInsider, June 22, 2026, attributing *The Elec*; this is secondhand and not disclosed by either company.

**Reported facts, dated.** The April 2025 airlift of roughly 600 tonnes and more than one million iPhones from India, and approximately $2 billion of air shipments in March 2025 — Reuters, as reported by CNBC and Fortune, April 2025. Note that this was a response to anticipated tariffs, not a product launch.

**Generated for this course (analysis and framing).** The mapping of Apple's strategy onto all six rows of Table 2-1; the four-profile reading of Apple's demand; the placement of the foldable in the high-demand, high-supply-uncertainty corner of Figure 2-2; the lever-to-driver crosswalk table in §6; the argument that pre-order is best read as a measurement instrument; the argument that Apple's nine days of inventory is a residual rather than a policy; the claim that sourcing changes the quantity of uncertainty rather than absorbing it; the boundary-condition analysis in §8; and the Wayfair comparisons.

**Thinner, and flagged.** Vision Pro's $3,499 launch price is Apple's announced U.S. figure but was not re-verified for this reading; check it before using it in a graded task. The characterization of Apple as funding and specifying supplier tooling and process development is well established in trade reporting and in Apple's own descriptions of its supplier programs, but no single citation is offered here and no dollar figures are asserted. The claim that finished iPhones move predominantly by air is well established in practice; **Apple does not disclose its mode split**, and no percentage is asserted. Per-model production volumes, launch-quarter inventory positions, supplier capacity figures, and the split of assembly among China, India, and Vietnam are **not disclosed** and are not asserted anywhere above.

**Further reading.**
- Apple Inc., Q4 FY2025 consolidated financial statements: https://www.apple.com/newsroom/pdfs/fy2025-q4/FY25_Q4_Consolidated_Financial_Statements.pdf
- Apple Inc., fiscal 2025 Form 10-K (SEC EDGAR): https://www.sec.gov/Archives/edgar/data/320193/000032019325000079/aapl-20250927.htm
- Apple Newsroom, "Tim Cook to become Apple executive chairman; John Ternus to become Apple CEO" (April 2026): https://www.apple.com/newsroom/2026/04/tim-cook-to-become-apple-executive-chairman-john-ternus-to-become-apple-ceo/
- AppleInsider, "Samsung Display milestone moves the iPhone Fold beyond rumor territory" (June 22, 2026): https://appleinsider.com/articles/26/06/22/samsung-display-milestone-moves-the-iphone-fold-beyond-rumor-territory
- CNBC, "Apple airlifted iPhones worth a record $2 billion from India in March" (April 15, 2025): https://www.cnbc.com/2025/04/15/apple-airlifted-iphones-worth-a-record-2-billion-from-india-in-march-as-trump-tariffs-loomed.html
- Chopra, *Supply Chain Management*, 8th ed., Chapters 2 and 3; forward to 13, 14, 18, 19.

---

*Reading 6 in the "Supply chains that work" series. Written September 9, 2026, before Apple's "Surprise and Shine" event; launch specifics are labelled as expectations throughout.*
