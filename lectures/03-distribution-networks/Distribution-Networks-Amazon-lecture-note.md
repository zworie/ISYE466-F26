# Designing the Distribution Network

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Lecture note*

> **Learning objective.** Identify the three broad distribution network designs in Chopra
> (8th ed., Ch. 4), state how each performs on the service and cost dimensions of Tables
> 4-1 and 4-2, and use that framework to explain why one firm's network changes over time
> and why a single firm operates several designs at once.
>
> **Maps to Chopra (8th ed.).** Ch. 4, Learning Objectives 4.1–4.4 (role of network design,
> influencing factors, the four-phase framework, designing a broad network). Builds on Ch. 2
> (strategic fit) and Ch. 3 (the six drivers). Forward links: Ch. 11 (safety inventory and
> aggregation), Ch. 13 (transportation), Ch. 18 (segmentation and tailoring).
>
> **AI use.** Permitted without restriction for this note. Graded work states its own rule.
>
> **Expected time on task.** 20–25 minutes.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. What a network design decision is

Network design fixes the physical structure within which every later planning and operating
decision must be made. Four questions define it: how many facilities, where they are located,
what capacity each carries, and which markets each serves. The answers commit capital for
years and cannot be revised at the speed at which demand, costs, and tariffs change, so the
design must be evaluated not only against today's conditions but against the range of
conditions plausible over the facility's life.

The objective is not minimum cost. It is maximum long-run supply chain profitability at a
level of responsiveness appropriate to the firm's competitive strategy. Cost and
responsiveness trade against each other, and the trade is settled by the strategic-fit
argument of Ch. 2, not by the network model itself. The model prices the alternatives; it
does not choose among them.

## 2. The three broad designs

Chopra reduces the space of distribution networks to three broad forms, distinguished by
where inventory is held relative to the customer and by who performs the final movement.

**Manufacturer storage with drop-shipping.** Inventory is held upstream, at the manufacturer
or at a single national source, and is shipped directly to the customer when an order
arrives. The retailer takes the order and the payment but never touches the product.

**Distributor storage with package carrier delivery.** Inventory is held at an intermediate
set of warehouses operated by the distributor or retailer, and a package carrier moves it
the last stretch to the customer.

**Retail storage with customer pickup.** Inventory is held at the point of sale, and the
customer performs the final movement. The customer is a stage in the supply chain, and an
unpaid one.

## 3. How the three compare

Table 4-1 ranks the designs on eleven dimensions, 1 being best and 3 worst. The ranks are
not independent; they follow from a single structural fact, which is the degree to which
inventory is aggregated.

| Dimension | Retail storage, customer pickup | Distributor storage, package carrier | Manufacturer storage, drop-ship |
|---|---|---|---|
| Response time | 1 | 2 | 3 |
| Product variety | 3 | 2 | 1 |
| Product availability | 3 | 2 | 1 |
| Customer experience | varies, 1 to 3 | 2 | 3 |
| Time to market | 3 | 2 | 1 |
| Order visibility | 1 | 2 | 3 |
| Returnability | 1 | 2 | 3 |
| Inventory cost | 3 | 2 | 1 |
| Transportation cost | 1 | 2 | 3 |
| Facility and handling cost | 3 | 2 | 1 |
| Information cost | 1 | 2 | 3 |

*Source: Chopra, 8th ed., Table 4-1.*

Read down the columns rather than across the rows. Aggregating inventory upstream reduces
the inventory and facility cost of carrying a given service level, because demand pooled
across many markets is proportionally less variable than demand in any one of them; it also
widens the variety that can be offered, because a slow-moving item need be stocked only
once rather than in every location. The same aggregation lengthens the distance and reduces
the shipment size of the final movement, which raises transportation cost and response time,
and it places the order outside the seller's direct control, which degrades visibility and
returns. Disaggregating inventory toward the customer reverses every one of these effects.
There is no design that wins on all eleven dimensions, and no amount of operational skill
removes the trade.

Table 4-2 converts the ranking into a matching rule. Manufacturer storage with drop-shipping
suits very-low-demand, high-value, high-variety items; retail storage suits high-demand items
and customers who require an immediate response; distributor storage occupies the middle and
is the best single answer for medium-demand items when customer effort must be low. The
practical consequence, stated explicitly in Ch. 4, is that most firms are best served by a
combination of networks rather than by one, with the combination determined by product
characteristics and by the strategic position being targeted.

## 4. Amazon as a sequence of network designs

Amazon is useful here because it has occupied all three positions in the table, in order,
and now occupies all three at once. The arc is a thirty-year demonstration that the right
network design is a function of what the firm is selling, to whom, and how fast it has
promised to deliver.

**1995–1997 — manufacturer storage with drop-shipping.** Amazon sold books it did not own.
Roughly 60 percent of its 1997 inventory purchases came from a single wholesaler, Ingram Book
Group, and orders placed electronically were, in the company's own words, "often shipped to
the Company by the distributor within hours." The catalogue ran to 2.5 million titles at a
time when a large physical bookstore stocked on the order of one hundred thousand. Table 4-1
predicts this exactly: variety and availability rank first, facility and inventory cost rank
first, response time ranks last. The design was chosen because books are a very-low-demand,
high-variety product at the title level, which is the cell of Table 4-2 in which drop-shipping
is "very suitable."

**1997–2005 — distributor storage with package carrier delivery.** In November 1997 Amazon
opened a 200,000-square-foot distribution center in New Castle, Delaware, and expanded its
Seattle facility, raising stocking and shipping capacity to nearly six times its previous
level; a 323,000-square-foot facility in Fernley, Nevada, followed in December 1998. Ingram's
share of purchases fell to about 40 percent in 1998. The firm bought response time and order
control, and paid for them in inventory and facility cost, exactly as the table predicts.
Transportation remained purchased from UPS and the Postal Service.

**2005 — the response-time constraint becomes a commitment.** Amazon Prime, announced on
February 2, 2005, sold unlimited two-day shipping for a flat annual fee. This is a network
design decision disguised as a pricing decision. A promised response time is a constraint in
the Ch. 4 framework, and tightening it raises the number of facilities required, because
response time is bounded below by the distance from stock to customer. Every subsequent
change to Amazon's network follows from having made the promise.

**2000s–2010s — the network becomes the product.** Marketplace and Fulfillment by Amazon
placed third-party inventory inside Amazon's own distributor-storage network. Third-party
sellers account for roughly 60 percent of paid units. The firm no longer only uses a
distribution network; it sells access to one, which makes the network an asset earning
revenue rather than a cost to be minimized.

**2018 onward — vertical integration of transportation.** The Delivery Service Partner
program launched in 2018, alongside Amazon Air. In 2025 Amazon delivered 6.7 billion parcels
in the United States, more than the Postal Service (6.6 billion), UPS (4.4 billion), or FedEx
(3.6 billion). Transportation moved from a purchased service, priced by a carrier's published
rates, to an owned driver that Amazon can design around. Chopra treats transportation as one
of the six drivers precisely because a firm that controls it faces a different network
optimization than one that does not.

**2023 — regionalization.** Amazon divided the United States into eight self-contained
regions, each holding the breadth of selection its customers expect, and shipped across
regions only by exception. The share of orders fulfilled entirely within a customer's own
region rose from 62 percent to 76 percent. No facilities were added by this change. What
changed was the allocation of markets to facilities and the placement of inventory across
them, which is the second of the two questions the Ch. 4 optimization models answer.

**2017 onward — the third design, added rather than substituted.** Whole Foods, Amazon Fresh,
and the Locker and Counter pickup network give Amazon a retail-storage-with-customer-pickup
leg for the products whose demand and desired response time place them in that cell of Table
4-2. In April 2025 the firm committed more than $4 billion through 2026 to over 200 additional
delivery stations serving some 13,000 rural ZIP codes, extending the response-time frontier
into geographies where population density had previously made it uneconomic.

## 5. What the case establishes

Three claims survive the narrative and should be carried into the network design models.

First, the design is a function of the product, not of the firm. Amazon changed designs when
the assortment changed from very-low-demand titles to high-demand consumables, and it holds
several designs at once because it sells several kinds of product.

Second, response time is purchased, not achieved. The number of facilities required rises
sharply as the promised response time falls, and someone pays for the additional facilities
and the inventory held in them. Amazon's willingness to offer credit to customers who accept
slower delivery is the price of that promise, quoted back to the customer.

Third, network design is revisited, not settled. Amazon's 2023 regionalization changed no
capacity and opened no site; it re-solved the allocation problem against a network that had
been built for a different demand pattern. Re-solving the allocation is frequently the highest
return decision available, and it is the one the optimization models of Ch. 4 address directly.

## 6. Sources

**Primary and well-sourced.**

- Chopra, *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed., Pearson, 2026 — Ch. 4; Tables 4-1 and 4-2. Verified against the publisher's Chapter 4 instructor deck, September 2026.
- Amazon.com, Inc., press release, "Amazon.com Celebrates Opening of Second Distribution Center," November 18, 1997.
- Amazon.com, Inc., Form 10-K for fiscal year 1998 — distribution center locations and square footage; Ingram share of inventory purchases (approximately 60 percent in 1997, 40 percent in 1998); distributor shipment timing.
- ShipMatrix, press release on the 2025 U.S. parcel market, March 16, 2026 — carrier volumes.
- Amazon Science, "Sizing down to scale up: how Amazon reworked its fulfillment network" — eight regions; in-region fulfillment 62 to 76 percent.
- Amazon, "Amazon's investing $4B in rural America," April 30, 2025 — investment, 200-plus delivery stations, approximately 13,000 ZIP codes, timeline to end of 2026.
- Amazon Delivery Service Partners program page — 2018 program launch.
- Marketplace Pulse, "Amazon percent of units by third-party sellers" — approximately 60 percent, first quarter 2026.

**Generated by the instructor.** The mapping of Amazon's six network eras onto Chopra's three
designs, the reading of Table 4-1 by column rather than by row, and the three closing claims.

*Current as of September 2026.*
