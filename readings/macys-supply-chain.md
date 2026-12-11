# Macy's Furniture — a supply chain that works

ISYE 466/566. Fall 2026.

> **Learning objective.** After this reading you should be able to describe how a pure retailer that owns no manufacturing fulfills furniture; explain why Macy's runs **two** furniture fulfillment paths with **two different push/pull boundaries**; and recognize that "skipping an echelon" (dropping the retailer's own distribution center out of the flow) is **not** the same thing as pulling, but a shorter push chain with the inventory risk relocated onto the vendor.
>
> **Maps to Chopra (8th ed.).** Chapter 1 (push/pull view), Chapter 2 (strategic fit), Chapter 3 (the six drivers). Forward links: Chapter 4 (network design), Chapter 12 (product availability), Chapter 18 (segmentation and tailoring: Macy's tailors a different chain to different assortments).
>
> **AI use.** Background reading. Use AI freely.
>
> **A note on sources.** Facts dated; original figures marked. One honesty flag up front: the *existence* of Macy's two fulfillment paths is well documented, but the specific rationale that vendor-direct is used for "odd sizes and unique colors" is industry-typical language, not a Macy's quote (§10 says so). Current as of **August 2026**.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. Why Macy's is worth studying

Ethan Allen makes its furniture; IKEA designs and sources its furniture; Macy's does **neither**. Macy's is a pure retailer: it owns no furniture factories and buys everything it sells from vendors. The first two readings showed firms that control production setting a push/pull boundary. Macy's asks a different question: with no manufacturing, where does the boundary sit, and is there only one?

Macy's runs **two** furniture fulfillment paths at once, with **two different boundaries.** Some furniture it buys, holds in its own distribution centers, and delivers: a stocked path. Other furniture it never physically touches: the customer orders on macys.com, and the *vendor* ships directly to the customer, a vendor-direct, or drop-ship, path. Same retailer, same website, same product category, two structurally different chains. The contrast teaches two ideas: one firm can hold more than one push/pull boundary, and moving a boundary by *removing your own warehouse from the flow* does not turn a push process into a pull process.

---

## 2. The business in brief

Macy's, Inc. (NYSE: M) is a large American department-store retailer. In its fiscal year ended February 1, 2025 (fiscal 2024) it reported **net sales of about \$22.3 billion**, of which the "Home/Other" line (furniture, mattresses, and other home goods) was about **\$3.4 billion**; for fiscal 2025 (ended January 31, 2026) net sales were about **\$21.8 billion**. It sells through department stores, smaller-format stores, and macys.com, on an omnichannel model (buy online, fulfill from stores or distribution centers).

The structural fact everything hangs on: **Macy's owns no manufacturing.** It sources from a large, diversified supplier base (no single supplier accounted for more than 5% of purchases in fiscal 2024), the majority made outside the United States, primarily in Asia. Everything it sells was made to *somebody's* forecast before Macy's decided how to get it to the customer, and whichever path a furniture item travels, **neither crosses a factory** that Macy's controls. For a pure retailer the design question is never "make or buy" (always already "buy") but "**who holds the finished goods, and where.**"

---

## 3. Macy's competitive strategy

Macy's competes on **assortment and convenience**: a broad selection of national and private brands across apparel, home, beauty, and more, across stores and online, with the service and delivery a mid-market department store provides. In furniture, the competitive promise is *breadth*: more styles, sizes, and finishes than any store floor could hold.

That promise creates a split demand profile, and the split is the origin of the two paths. A small set of **popular, predictable** items (the best-selling sofa in the two or three most common configurations) has steady enough demand to stock. A much larger **long tail** (the unusual size, the uncommon finish, the extended assortment that rounds out the online catalogue) has demand too thin and uncertain to justify holding in Macy's own inventory. Macy's serves the predictable core one way and the uncertain tail another. In Chopra's language this is **tailoring** (Chapter 18): a different supply chain for a different demand profile, from the same retailer.

---

## 4. The supply chain, described

**Make versus buy.** Buy, entirely. Macy's is a merchant; its supply chain begins at the vendor's finished-goods dock, not at a factory.

**The two paths.** For furniture, Macy's fulfills through two structurally different flows.

*The stocked path.* Macy's buys furniture from vendors, holds it as finished goods in its **own distribution and fulfillment centers**, and delivers it to the customer, for large furniture typically a scheduled, in-home ("white-glove") delivery. It has been modernizing this network: in October 2025 it opened a **2.5-million-square-foot automated fulfillment center in China Grove, North Carolina**, its third site with high-performance automation, serving all categories including home.

*The vendor-direct path.* For items Macy's chooses **not** to stock (the extended assortment, unusual sizes and finishes, secondary lines), it runs a formal **Vendor Direct Fulfillment** program: the customer orders through Macy's, but the **vendor holds the inventory and ships the item directly to the customer.** Macy's markets this as a way to widen assortment without carrying the inventory. It also operates a third-party **online marketplace** (launched September 2022) in which independent sellers ship directly to customers; for our purposes this belongs to the same family as vendor-direct (assortment breadth fulfilled by someone else's inventory), and the reading treats them together.

**The network.** Macy's owns distribution and fulfillment centers feeding both store replenishment and direct-to-customer orders, now being automated (China Grove) and "right-sized" as underproductive stores close (see §8). The vendor-direct and marketplace paths add assortment without adding Macy's-owned nodes.

<!-- FIGURE: original, Macy's two paths, two boundaries -->
![Macy's two furniture fulfillment paths and their two push/pull boundaries](img/macys-two-paths.png)

*Figure 1 (original). Stocked path: vendors make to forecast, Macy's holds finished goods in its own DC, and the boundary sits at the Macy's DC. Vendor-direct path: the vendor holds the finished goods and the boundary sits one echelon upstream, at the vendor's stock. Neither boundary crosses manufacturing. Both goods were made to a forecast before the customer ordered.*

---

## 5. Strategic fit (Chopra Ch. 2)

Macy's achieves fit by **tailoring two supply chains**, each matched to a different slice of implied demand uncertainty.

For the **predictable core**, the stocked path is efficient: buy in volume, hold in Macy's own DCs close to demand, deliver reliably. Holding inventory yourself is worth it when demand is steady enough that the goods will turn.

For the **uncertain tail**, holding inventory would be a mistake: thin, hard-to-forecast demand across many variants produces stockouts or markdowns. So Macy's pushes that risk **onto the vendor**, which holds the finished goods and ships direct while Macy's earns the sale without owning the stock. This is a responsiveness-versus-efficiency tailoring, and a sensible fit.

In Figure 1, the stocked-path boundary sits at **Macy's own distribution center**: everything up to and including holding stock in the DC is push (made and positioned to forecast), and the customer order pulls only the final delivery. In the vendor-direct path, Macy's DC is **removed from the flow**, and the boundary moves one echelon *upstream* to the **vendor's** finished-goods stock. The trap: **dropping the DC out of the flow looks like a move toward pull, but it is nothing of the kind.** The vendor-direct chain is still a *push* chain: the vendor made the goods to a forecast and holds them speculatively. It is merely a **shorter** push chain with the **inventory risk relocated** from Macy's onto the vendor. *(mechanism with boundary conditions: relocating who holds the speculative stock changes who bears the risk and shortens the echelon count, but does not convert speculation into response; the boundary condition is that the vendor is now the one forecasting, so the chain is only as responsive as the vendor's stock position.)*

---

## 6. The six drivers (Chopra Ch. 3)

The through-line: **owning no factories, Macy's uses the drivers to decide, item by item, who holds the finished goods, itself or the vendor, and everything follows from that one choice.**

### 6.1 Facilities
Macy's owns no manufacturing. Its supply-chain facilities are **distribution and fulfillment centers** (increasingly automated, as at China Grove) plus stores that double as fulfillment points in the omnichannel model. On the vendor-direct path, the relevant facility is the **vendor's** warehouse, which Macy's does not own. *Net: facilities serve the stocked path; the vendor-direct path uses none of Macy's own.*

### 6.2 Inventory
This is Macy's defining driver, with two settings. For the stocked core, Macy's **holds finished-goods inventory** in its own DCs. For the extended assortment, it **holds none**; the vendor does. The two-path design is, at bottom, an inventory-ownership decision made separately for each item. *Net: inventory is held for the predictable core and pushed onto vendors for the uncertain tail.*

### 6.3 Transportation
For stocked furniture, Macy's controls a scheduled, in-home delivery. For vendor-direct furniture, **the vendor ships**, using carrier arrangements, and Macy's controls the transaction rather than the truck. *Net: transportation is owned for the stocked path, delegated for the vendor-direct path.*

### 6.4 Information
The information systems (the website, order-routing, the vendor-direct and marketplace platforms) let Macy's *offer* an assortment far larger than it stocks. A vendor-direct catalogue is, in effect, an information product: Macy's presents and sells inventory it never holds, and routes the order to whoever does. *Net: information is the driver that manufactures assortment breadth without inventory.*

### 6.5 Sourcing
Macy's buys everything, from a broad, diversified supplier base (no supplier above 5% of purchases), mostly made overseas. There is no vertical integration to speak of; the sourcing question is which vendors, on which of the two fulfillment models. *Net: sourcing serves breadth and flexibility.*

### 6.6 Pricing
Macy's prices as a promotional department-store retailer, using markdowns and events to move stocked inventory and shape demand. Pricing pressure on the stocked path is one more reason to push slow, uncertain items onto the vendor-direct path, where Macy's carries no markdown risk. *Net: pricing manages the stocked inventory and reinforces the split.*

---

## 7. Putting it together

| Driver | Macy's choice | Leans… | Serves |
|---|---|---|---|
| Facilities | Own DCs/fulfillment centers (automating) + stores; none on the vendor-direct path | Mixed | Stocked core vs. delegated tail |
| Inventory | Hold finished goods for the core; hold none for the tail (vendor holds it) | Efficient (core) / risk-shifted (tail) | Breadth without full inventory risk |
| Transportation | Own delivery for stocked; vendor ships for vendor-direct | Mixed | Control vs. reach |
| Information | Website, order-routing, vendor-direct & marketplace platforms | Responsive | Assortment far larger than stock |
| Sourcing | Buy everything from a diversified vendor base | Flexible | Breadth |
| Pricing | Promotional; markdowns on stocked goods | Efficient | Move stock; reinforce the split |

**The through-line.** Because Macy's owns no factories, its central design choice collapses to one repeated question: **for this item, who holds the finished goods, Macy's or the vendor?** Answer "Macy's" and you get the stocked path, a boundary at Macy's DC, owned delivery, and markdown risk. Answer "the vendor" and you get the vendor-direct path, a boundary one echelon upstream, delegated delivery, and the risk pushed off Macy's books. Two answers, two boundaries, one retailer. **Both answers are push**: the only thing that changes is *who is speculating, and how many echelons the speculation sits from the customer.*

---

## 8. Historical note: furniture through the store closures

Macy's furniture business has to be read against the retailer's contraction. In February 2024 Macy's announced "A Bold New Chapter," a strategy to **close roughly 150 underproductive stores** through 2026-2027 while investing in stronger locations, and to right-size its supply chain (including some distribution-center closures) accordingly.

Is furniture still structured as described? As of August 2026, **yes, with a caveat.** Macy's has **not** exited furniture or mattresses; Home remains a named core category, it continued investing in fulfillment capacity for all categories (the 2025 China Grove automation), and both stocked and vendor-direct furniture remain live on macys.com. The closures plausibly shift furniture's economics further toward **online and vendor-direct** fulfillment (fewer physical furniture floors, more assortment carried as vendor-held stock), but Macy's has published no furniture-specific statement to that effect, so treat the shift as a **reasonable inference, not a disclosed fact.** *(codified practice, dated: the two-path structure and the closure program are documented; the claim that closures are pushing furniture toward vendor-direct is instructor inference and is labeled as such.)*

---

## 9. Questions to think about

1. Macy's owns no factories, yet it still has a push/pull boundary, in fact two. Draw both, and explain why "owns no manufacturing" does not mean "has no push processes."
2. On the vendor-direct path, Macy's has removed its own distribution center from the flow. A classmate says, "So vendor-direct is a pull chain." Correct them: what makes it still a push chain, and what actually changed when the DC came out?
3. This question is deliberately ambiguous. **A customer orders a Macy's furniture item that is out of stock at Macy's own DC and is itself backordered from the vendor. Where is the push/pull boundary now?** Argue for an answer, then against it.
4. Vendor-direct lets Macy's offer a huge assortment while holding little inventory. Name two costs or risks of that arrangement that do not appear on Macy's balance sheet but are real, and say who bears them.
5. If Macy's wanted its furniture supply chain *responsive* (not merely shorter), what would have to change upstream of the boundary, and why can't it get there just by moving more items onto the vendor-direct path?

---

## 10. Sources & verification

**Well-sourced (with dates).** Fiscal 2024 (ended February 1, 2025) net sales of ~$22.3 billion and the ~$3.4 billion "Home/Other" line, and fiscal 2025 (ended January 31, 2026) net sales of ~$21.8 billion, from Macy's fiscal 2024 Form 10-K and 2025 annual report. The no-manufacturing / diversified-sourcing description (no supplier over 5% of purchases; majority sourced overseas) from the fiscal 2024 10-K. The Vendor Direct Fulfillment (drop-ship) program and its "expand assortment without holding inventory" rationale from Macy's vendor-standards materials and vendor-program coverage; the third-party marketplace launch (September 2022) from the launch announcement. The China Grove, NC automated fulfillment center (2.5 million sq ft, opened October 2025, third automated site) from Macy's newsroom. "A Bold New Chapter" and the ~150-store closure plan (announced February 27, 2024) from Macy's release and supply-chain trade coverage; Home retained as a core category corroborated by 2024 merchandising-leadership announcements.

**Generated for this course (analysis and framing).** The two-paths / two-boundaries reading; the "who holds the finished goods" through-line; the framing of vendor-direct as a *shorter push chain with relocated risk* rather than a pull chain; the tailoring interpretation; the deliberately ambiguous backorder question; and the original figure (`macys-two-paths`).

**Thinner or contested.** The specific rationale that vendor-direct serves "odd sizes and unique colors" is **industry-typical description, not a Macy's quote**: Macy's own language is the broader "expand assortment." A clean current count of Macy's distribution/fulfillment centers is **not cleanly stated** in the sources pulled here, and the network is actively being right-sized; treat any specific facility count as unverified. The claim that store closures are shifting furniture *heavily* toward vendor-direct is instructor inference, not a Macy's disclosure.

**Further reading.**
- Macy's, Inc., fiscal 2024 Form 10-K and 2025 annual report (investor relations).
- Macy's, "A Bold New Chapter" (February 27, 2024) and the China Grove fulfillment-center announcement (October 2025), Macy's newsroom: https://macysinc.com/newsroom
- Chopra, *Supply Chain Management*, 8th ed., Chapters 1 and 18 (push/pull view; segmentation and tailoring).

---

