# Distribution Network Design: Three Structures and the Trade Between Them

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Topic reading*

> **Learning objective.** After this reading a student should be able to (i) describe the
> three broad distribution network designs in Chopra (8th ed., Ch. 4) in terms of where
> inventory is held and who performs the final movement; (ii) explain, from the underlying
> cost structure rather than from memorisation, why each design ranks as it does on the
> eleven dimensions of Table 4-1; (iii) apply Table 4-2 to assign a product and customer
> segment to a design; and (iv) analyse a real network's evolution as a sequence of design
> choices driven by changes in assortment, promised response time, and control of
> transportation.
>
> **Maps to Chopra (8th ed.).** Ch. 4, Learning Objectives 4.1 through 4.4. Prerequisite
> material: Ch. 2 (strategic fit, implied demand uncertainty) and Ch. 3 (the six drivers).
> Forward links: Ch. 5 (optionality in global networks), Ch. 11 (safety inventory and the
> aggregation result used in §4), Ch. 13 (transportation and the economics of the last mile),
> Ch. 18 (segmentation and tailoring).
>
> **AI use.** This is background reading. Generative AI may be used without restriction to
> check terminology, work the arithmetic in §4 and §7, or pursue the further reading. Graded
> tasks that build on this reading state their own AI rule.
>
> **Expected time on task.** 50 to 65 minutes, including the two numerical illustrations.
>
> **A note on sources.** Every load-bearing factual claim about Amazon is dated and cited in
> §10, and the citations separate primary sources from trade reporting. Framework content is
> Chopra's and is attributed as such. Analysis and the two numerical illustrations are the
> instructor's own. Current as of September 2026.

---

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

## 1. The decision under study

A supply chain network is defined by four quantities: the number of facilities, their
locations, the capacity installed at each, and the assignment of markets to facilities. Chopra
groups the decisions that fix these quantities under the heading of network design and places
them at the top of the planning hierarchy, because they are the slowest to change and because
every subsequent decision is taken within the constraints they impose. A firm can revise its
forecast monthly, its production plan weekly, and its shipment allocation hourly, but it
cannot revise the location of a distribution centre at any of those frequencies. Network
design decisions are therefore made against a forecast of conditions over the facility's
economic life, and are revisited when market conditions, ownership, or factor costs change
enough to invalidate the forecast that justified them.

The governing objective, in Chopra's statement of it, is to maximise the overall profitability
of the supply chain network while providing customers with an appropriate level of
responsiveness. Two features of that sentence deserve attention. Profitability, not cost, is
the objective, which means that a design raising cost is acceptable whenever it raises revenue
by more. And responsiveness is qualified by *appropriate*, which refers the standard back to
the strategic fit argument of Ch. 2: appropriate means matched to the implied demand
uncertainty of the segment being served. A network that would be correct for a firm competing
on price is wrong for a firm competing on availability, and the network model cannot settle
which the firm is. It prices the alternatives once the strategy has been chosen.

Chopra organises the decision into four phases. Phase I defines the broad supply chain
strategy and design, including which stages are performed in-house and which are outsourced,
evaluated against the value delivered to the customer along seven dimensions — response time,
product variety, product availability, customer experience, time to market, order visibility,
and returnability — and against the cost of delivering it through the four logistical levers
of inventory, transportation, facilities, and information. Phase II sets the regional facility
configuration, using regional demand forecasts, fixed and variable costs, scale and scope
economies, tariffs and local-production requirements, and the risks attached to demand,
exchange rates, and politics. Phase III selects desirable potential sites within the chosen
regions against hard and soft infrastructure requirements. Phase IV chooses locations and
allocates markets to them. This reading addresses Phase I. The optimisation models covered in
the following sessions address Phases II through IV.

## 2. Why the space of designs is small

A distribution network can in principle be configured in an unbounded number of ways. Chopra's
useful reduction is that the configurations differ meaningfully along only two axes: where
inventory is held relative to the customer, and who performs the final movement to the
customer. Fixing those two choices fixes almost everything else, because the remaining
characteristics of the network follow from them as consequences rather than as independent
decisions.

The 8th edition collapses the space to three broad networks used to serve customer demand.

**Manufacturer storage with drop-shipping.** Inventory is held upstream, at the manufacturer
or at a single national source. The retailer or platform takes the order, takes payment, and
transmits the order upstream; the product moves directly from the upstream stock to the
customer and never passes through a facility the seller operates. Inventory is maximally
aggregated. The final movement is a small parcel travelling a long distance.

**Distributor storage with package carrier delivery.** Inventory is held at an intermediate
tier of warehouses operated by a distributor or by the retailer itself, positioned between the
manufacturer and the customer. A package carrier performs the final movement from the
warehouse. Inventory is partially aggregated: pooled across many customers, but replicated
across the several warehouses.

**Retail storage with customer pickup.** Inventory is held at the point of sale, close to the
customer and replicated across every store. The customer performs the final movement. The
seller's transportation obligation ends at the store, and the last mile is executed by the
customer at the customer's own expense.

It is worth stating plainly what the third design implies, because it is easy to overlook. The
customer is inside the supply chain, not at the end of it. The drive to the store is a leg of
the distribution network that happens to be unpriced. When a firm moves from retail storage to
delivery, it is not adding a service; it is taking back a leg of the network it had previously
outsourced to the customer, and it must now pay for that leg itself.

## 3. The comparison, and how to read it

Table 4-1 ranks the three designs on eleven dimensions, with 1 denoting the best performance
and 3 the worst.

| Dimension | Retail storage, customer pickup | Distributor storage, package carrier | Manufacturer storage, drop-ship |
|---|---|---|---|
| Response time | 1 | 2 | 3 |
| Product variety | 3 | 2 | 1 |
| Product availability | 3 | 2 | 1 |
| Customer experience | varies, 1 to 3 | 2 | 3 |
| Time to market | 3 | 2 | 1 |
| Order visibility | 1 | 2 | 3 |
| Returnability | 1 | 2 | 3 |
| Inventory | 3 | 2 | 1 |
| Transportation | 1 | 2 | 3 |
| Facility and handling | 3 | 2 | 1 |
| Information | 1 | 2 | 3 |

*Source: Chopra, 8th ed., Table 4-1, as reproduced in the publisher's Chapter 4 instructor deck.*

The table invites memorisation and should be resisted on that ground. Nine of the eleven rows
are strict reversals of one another, and the pattern is not coincidence: it is the visible
trace of a single underlying variable. That variable is the degree of inventory aggregation,
and the eleven rows are its consequences.

Consider what happens as inventory is pulled upstream, away from the customer and into fewer
locations. Safety stock requirements fall, for the reason developed formally in Ch. 11 and
illustrated numerically in §4 below: demand pooled across markets is proportionally less
variable than demand in any one market, so a given service level is achievable with less
buffer. Facility cost falls, because there are fewer buildings and less handling
infrastructure. Variety rises, because a slow-moving item now needs to be stocked once rather
than replicated in every location, and stocking it once is affordable where stocking it a
thousand times is not. Availability at the promised service level rises for the same reason.
Time to market falls, because a new item enters the assortment by being added to one stocking
point rather than by being pushed into a thousand.

Every one of those gains is paid for on the other side of the ledger. The final movement now
originates far from the customer, so it is long and it is small — a single parcel rather than a
consolidated truckload — and transportation cost per unit rises sharply, because parcel
economics punish distance and reward density, both of which move the wrong way. Response time
rises with the distance. Order visibility degrades, because the order is now executed by a
party the seller does not control, and information systems must be built to reconstruct a view
the seller previously had for free, which is why information cost ranks worst for
drop-shipping. Returns degrade for the same structural reason: the customer's natural return
point is a facility the seller does not operate.

Customer experience is the one row that does not follow the pattern, and the table records it
as varying from 1 to 3 for retail storage. This is honest rather than evasive. A store visit
is an excellent experience for a customer who wanted to see the item, and a poor one for a
customer who wanted not to leave the house. The dimension is not a property of the network
alone; it is a property of the network in combination with the customer's preference, which is
precisely why the same design is right for one segment and wrong for another.

The correct summary is therefore not a ranking but a statement of the trade. Designs that
centralise inventory and ship directly to the customer are better suited to a large variety of
high-value products with low and uncertain demand; they incur lower facility and inventory
cost, and higher transportation cost and response time. Designs that carry local inventory in
retail stores suit products with high demand, especially where transportation is a large
fraction of total cost; they incur higher facility and inventory cost, and lower transportation
cost and response time. Nothing in either sentence is an inefficiency to be engineered away.

## 4. The quantitative core: why aggregation works

The aggregation claim deserves an explicit demonstration, because students who have not yet
reached Ch. 11 often accept it as a slogan rather than as a result.

Suppose a firm serves a market whose weekly demand for one item is normally distributed with a
mean of 1,000 units and a standard deviation of 300 units. Suppose the item has a replenishment
lead time of two weeks, and that the firm targets a cycle service level of 95 percent, for
which the standard normal quantile is 1.645. Safety stock required in a single stocking
location is

$$ ss = z \cdot \sigma \cdot \sqrt{L} = 1.645 \times 300 \times \sqrt{2} \approx 698 \text{ units.} $$

Now suppose the same total demand is served instead from *n* identical regional warehouses,
each seeing one *n*-th of the demand, with demands across regions independent. Each warehouse
faces a standard deviation of $300/\sqrt{n}$, and the total safety stock across the system is

$$ ss_{\text{total}}(n) = n \cdot z \cdot \frac{\sigma}{\sqrt{n}} \cdot \sqrt{L} = \sqrt{n} \cdot z \cdot \sigma \cdot \sqrt{L}. $$

Total safety stock grows with the square root of the number of stocking locations. The
arithmetic is easily checked:

| Stocking locations *n* | Safety stock per site | System safety stock | Index (n = 1 → 100) |
|---|---|---|---|
| 1 | 698 | 698 | 100 |
| 4 | 349 | 1,396 | 200 |
| 9 | 233 | 2,094 | 300 |
| 16 | 174 | 2,792 | 400 |
| 25 | 140 | 3,490 | 500 |

Going from one national warehouse to twenty-five regional ones, holding the service level
fixed, multiplies system safety stock by five. This is the entire content of the inventory row
of Table 4-1, and it is why drop-shipping ranks first on inventory and retail storage ranks
last. It also explains why the variety row runs in the same direction: an item whose demand is
too thin to justify 698 units of buffer in one place is far further from justifying 3,490 units
spread across twenty-five.

Two cautions belong with the result. The independence assumption is doing real work; when
regional demands are positively correlated, as they are for seasonal and fashion goods, the
pooling benefit shrinks. And the calculation holds the service level fixed, which is the only
way the comparison is meaningful — a network that reduces inventory by reducing availability
has not demonstrated anything.

*Reproducibility.* Every figure in the table is $\sqrt{n} \times 1.645 \times 300 \times \sqrt{2}$,
rounded. It is a two-line spreadsheet and should be rebuilt rather than taken on trust.

## 5. The other side: why disaggregation also works

The aggregation result would settle the question if inventory were the only cost. It is not,
and the countervailing force is transportation, which behaves in the opposite direction for
reasons that are structural rather than contractual.

Outbound transportation from a stocking point to a customer is, in the aggregated design, a
single small parcel moving a long distance. Parcel carriage is priced on weight and zone, and
the cost per unit shipped falls very slowly with volume because each parcel is handled
individually. Inbound transportation into a stocking point, by contrast, moves in truckload or
container quantities, where cost per unit falls steeply with volume. A network with more
stocking points shifts mileage from the expensive outbound leg to the cheap inbound leg: goods
travel most of the distance consolidated, and only the final short segment individually. A
network with fewer stocking points does the reverse.

Facility cost runs with inventory rather than against it, which is why the two rows of Table
4-1 agree. Each additional facility carries fixed cost — building, equipment, management,
systems — largely independent of throughput, so cost per unit handled falls as throughput per
facility rises, and adding facilities to a fixed total demand reduces throughput per facility.

Putting the three together produces the standard result that total logistics cost is
U-shaped in the number of facilities. Inventory cost and facility cost rise with the facility
count; transportation cost falls with it, steeply at first and then flattening as the marginal
facility removes progressively less outbound distance. The cost-minimising facility count is
where the rising and falling components balance. It is essential to notice that this
cost-minimising count is not in general the count the firm should build, because response time
has not yet entered. Response time is bounded below by the distance from the nearest stock to
the customer, so a promised response time imposes a lower bound on the facility count that is
entirely independent of cost. Chopra lists customer response time and service level first among
the quantifiable factors influencing network design for this reason. When the promised response
time binds above the cost-minimising facility count — as it does for any firm promising
same-day or next-day service — the firm is operating a network it knows to be more expensive
than necessary, and is doing so deliberately, in exchange for revenue it believes the promise
generates.

## 6. Matching design to product and customer

Table 4-2 converts the ranking into an assignment rule, stated over product and customer
characteristics rather than over industries.

| Characteristic | Retail storage, customer pickup | Distributor storage, package carrier | Manufacturer storage, drop-ship |
|---|---|---|---|
| High-demand product | Very suitable | Neutral | Very unsuitable |
| Medium-demand product | Somewhat suitable | Somewhat suitable | Somewhat unsuitable |
| Low-demand product | Somewhat unsuitable | Somewhat suitable | Somewhat suitable |
| Very-low-demand product | Very unsuitable | Neutral | Very suitable |
| High product value | Somewhat unsuitable | Somewhat suitable | Very suitable |
| Quick desired response | Very suitable | Somewhat unsuitable | Very unsuitable |
| High product variety | Somewhat unsuitable | Somewhat suitable | Very suitable |
| Low customer effort | Very unsuitable | Very suitable | Somewhat suitable |

*Source: Chopra, 8th ed., Table 4-2, as reproduced in the publisher's Chapter 4 instructor deck.*

Three features of the table matter more than its individual cells.

First, the rows are characteristics of individual products, not of firms. Demand volume,
product value, variety, and required response time vary enormously *within* a single firm's
assortment. A grocery retailer sells milk and it sells a specialist cookware item, and those
two products sit in opposite corners of the table. It follows immediately that a firm applying
one design to its whole assortment is mismatching most of it.

Second, the columns conflict. "Quick desired response" points to retail storage; "high product
variety" points to drop-shipping. A firm whose customers want both — and most customers want
both — cannot satisfy them with a single structure. The resolution is not a compromise design
that does neither well but a segmented one, with fast-moving items positioned close to the
customer and the long tail held centrally.

Third, and for that reason, Chopra states directly that most companies are best served by a
combination of networks, and that the combination depends on product characteristics and on
the strategic position the firm is targeting. The combination is the answer; a single design is
almost never the answer at the scale of a real firm. This is the seed of the tailoring argument
developed in Ch. 18.

## 7. Amazon: thirty years as a sequence of design choices

Amazon is an unusually clean illustration because it has occupied each of the three designs in
turn, in the order the table would predict given how its assortment and its promises changed,
and because it now operates all three simultaneously.

### 7.1 Books without inventory, 1995 to 1997

Amazon opened in 1995 selling books it did not own. The 1998 Form 10-K records that the company
purchased a majority of its products from Ingram Book Group, Baker & Taylor, and Valley Media,
and that Ingram alone accounted for approximately 60 percent of inventory purchases in 1997 —
falling to roughly 40 percent in 1998 as the company's own facilities came on line. The same
filing records the operating mechanism: electronically ordered books were "often shipped to the
Company by the distributor within hours" of the order. By November 1997 the catalogue stood at
2.5 million titles, against a large physical bookstore's stock of roughly one hundred thousand.

This is manufacturer storage with drop-shipping, and every rank in the corresponding column of
Table 4-1 was realised. Variety ranked first, and the catalogue advantage was the entire
commercial proposition. Inventory and facility cost ranked first, which is what allowed a
company with almost no capital to offer that catalogue at all. Response time ranked last, and
delivery in the mid-1990s took the better part of a week. The design was correct because the
product was correct for it: at the level of the individual title, a book is a very-low-demand,
high-variety item, which is the cell of Table 4-2 where drop-shipping is rated very suitable.

### 7.2 Building the middle tier, 1997 to 2005

On 18 November 1997 Amazon opened a 200,000-square-foot distribution centre in New Castle,
Delaware, and simultaneously expanded its Seattle facility, together raising stocking and
shipping capacity to nearly six times its previous level. A 323,000-square-foot facility in
Fernley, Nevada, was leased in December 1998. Bezos's stated rationale at the Delaware opening
was that with distribution centres on both coasts the company could "dramatically reduce
order-to-mailbox time."

That sentence is a movement along Table 4-1, stated in plain language. Amazon bought response
time and order control, and paid for them in inventory and facility cost — the two rows on
which it had previously ranked best. Transportation continued to be purchased from UPS and the
Postal Service, so the transportation row was, for the moment, someone else's problem.

### 7.3 Prime, 2005: a promise becomes a constraint

Amazon Prime was announced on 2 February 2005: unlimited two-day shipping for a flat annual fee
of \$79. It is conventionally discussed as a pricing or loyalty programme, and it is those
things, but structurally it is a network design decision. A promised response time is a
constraint in the Ch. 4 framework, and §5 established that a binding response-time constraint
sets a lower bound on facility count independent of cost. From February 2005 onward, Amazon's
network was no longer being designed to minimise logistics cost subject to serving demand; it
was being designed to minimise cost subject to serving demand within two days. Every subsequent
expansion is a consequence of that commitment, and each successive tightening of the promise —
to same-day in selected markets from 2014, and to one-day as the standard Prime speed — tightens
the constraint further and forces the facility count up again.

### 7.4 Marketplace and Fulfillment by Amazon: selling the network

Amazon's third-party marketplace, and the Fulfillment by Amazon service that placed third-party
inventory inside Amazon's own warehouses, changed what the network is *for*. Third-party sellers
account for approximately 60 percent of paid units. A distribution network built as a cost of
serving the firm's own retail demand became a service sold to other firms, which changes the
economics in a way Ch. 4 does not model directly but which the student should notice: a facility
whose fixed cost is spread over both the firm's own volume and its competitors' volume has a
lower effective cost per unit than the same facility serving the firm alone, which in turn shifts
the U-shaped curve of §5 and justifies a larger network than the firm's own demand would support.

### 7.5 Owning transportation, 2018 onward

Amazon launched the Delivery Service Partner programme in 2018, contracting last-mile delivery
to small independent operators running Amazon-branded vehicles, and built Amazon Air alongside
it. In 2025 Amazon delivered 6.7 billion parcels in the United States, ahead of the Postal
Service at 6.6 billion, UPS at 4.4 billion, and FedEx at 3.6 billion, in a market of
approximately 23.9 billion parcels.

The analytical significance is not the scale but the change in what is optimisable.
Transportation appears in Ch. 3 as one of the six drivers, and a firm buying carriage at a
carrier's published rates treats those rates as data. A firm that owns the carriage treats them
as decisions, and can trade transportation cost against facility and inventory cost inside a
single optimisation rather than across a contract boundary. Regionalisation, discussed next,
would have been far harder to execute against third-party carrier networks designed around
someone else's hubs.

### 7.6 Regionalisation, 2023: re-solving the allocation

Between 2022 and 2023 Amazon divided its United States network into eight self-contained
regions, each holding the breadth of selection its customers expect, with cross-region shipment
by exception. The share of orders fulfilled entirely within the customer's own region rose from
62 percent to 76 percent, delivery speeds improved, and truck fill rates on direct
fulfilment-centre-to-delivery-station lanes improved substantially.

This episode deserves particular attention because no facilities were built. Capacity was
unchanged. What changed was the assignment of markets to facilities and the placement of
inventory across them — which is exactly the decision the demand-allocation model of Ch. 4
addresses, and which can be re-solved at a fraction of the cost of building anything. A network
constructed incrementally over two decades had drifted away from optimality as demand shifted;
re-solving the allocation recovered a large part of the gap. Students should take from this that
the highest-return network decision available to a mature firm is frequently not where to build
next but how to use what has already been built.

### 7.7 The third design, added rather than substituted

Amazon's acquisition of Whole Foods Market in 2017, its Amazon Fresh stores, and its Locker and
Counter pickup points give it a retail-storage-with-customer-pickup leg. In April 2025 the
company committed more than \$4 billion through the end of 2026 to more than 200 additional
delivery stations covering roughly 13,000 rural ZIP codes, extending same-day and next-day
capability into geographies whose density had previously made the promise uneconomic.

The point to hold is that none of these replaced anything. Amazon today runs all three designs
concurrently: drop-shipping for long-tail items held by third parties or by manufacturers,
distributor storage for the bulk of its assortment, and retail storage with customer pickup for
groceries and for customers who prefer to collect. Assortment is assigned across the three
according to demand volume, value, and required response time — that is, according to Table 4-2.
Amazon is not an example of one network design. It is an example of the combination that Ch. 4
says most firms need, executed at a scale that makes the segmentation visible.

## 8. What to carry forward

Five propositions summarise the reading.

1. The three designs differ in where inventory sits relative to the customer and who moves it
   the last stretch; every other difference between them follows from those two facts.
2. Aggregating inventory reduces inventory and facility cost and widens feasible variety, at
   the price of transportation cost, response time, visibility, and returns. The trade is
   structural and cannot be engineered away.
3. Total logistics cost is U-shaped in facility count, but the cost-minimising count is not the
   right count whenever a promised response time binds above it.
4. The design is selected per product and per segment, not per firm, because the characteristics
   in Table 4-2 vary within any real assortment. Most firms therefore need a combination.
5. Network design is revisited rather than settled, and re-solving the allocation of markets to
   existing facilities is frequently a larger opportunity than building new ones.

## 9. Questions to think about

1. Table 4-1 ranks retail storage first on transportation cost. The customer's own drive is not
   counted. If it were counted, at what assumed cost per mile would the ranking change, and what
   does the answer imply about who actually bears the cost of a distribution network?
2. Amazon's regionalisation raised in-region fulfilment from 62 to 76 percent without adding
   capacity. Using §4, what should have happened to system safety stock if each region must now
   carry the breadth of selection locally, and how can that be reconciled with the claim that the
   change reduced cost?
3. A firm promising two-day delivery finds that its cost-minimising facility count is six, while
   its response-time constraint requires eleven. Identify three levers other than facility count
   that could relax the constraint, and state what each costs.
4. Chopra's Table 4-2 rates drop-shipping "very unsuitable" for high-demand products. Amazon
   nonetheless drop-ships some high-demand items from third-party sellers. Under what conditions
   is the table wrong, and under what conditions is Amazon accepting a known mismatch in exchange
   for something the table does not measure?
5. If a competitor could replicate Amazon's facility network exactly but not its ownership of
   transportation, which rows of Table 4-1 would it fail to match, and why?
6. The 1995 Amazon design and the 2026 Amazon long-tail marketplace are both manufacturer storage
   with drop-shipping. What, in the terms of this chapter, is genuinely different between them?

## 10. Sources and verification

**Framework.** Chopra, *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed.,
Pearson, 2026, Ch. 4 — the four-phase framework, the three broad networks, Tables 4-1 and 4-2.
Chapter structure, learning objectives, and both tables were read directly from the publisher's
Chapter 4 instructor deck (`Chopra-8e-ppt-04.pptx`) in September 2026 and are reproduced here in
the instructor's own wording, with the ranking values as printed.

**Primary sources on Amazon.**

- Amazon.com, Inc., "Amazon.com Celebrates Opening of Second Distribution Center," 18 November 1997 — New Castle, Delaware; 200,000 sq ft; Seattle expansion; capacity increase of nearly six times; 2.5 million titles; the Bezos quotation.
- Amazon.com, Inc., Form 10-K for fiscal year 1998 — distribution centre locations and square footage including Fernley, Nevada (323,000 sq ft, leased December 1998); Ingram Book Group approximately 60 percent of inventory purchases in 1997 and 40 percent in 1998; the "shipped to the Company by the distributor within hours" language.
- Amazon, "Amazon's investing \$4B in rural America to expand our delivery network," 30 April 2025 — more than \$4 billion through end of 2026; more than 200 delivery stations; approximately 13,000 ZIP codes.
- Amazon, Delivery Service Partners programme page — 2018 launch of the DSP programme.
- Amazon Science, "Sizing down to scale up: how Amazon reworked its fulfillment network to meet customer demand" — eight regions; regional rollout beginning 18 January 2023; in-region fulfilment rising from 62 to 76 percent; improved direct-lane truck fill.

**Trade and market data.**

- ShipMatrix, press release on the 2025 United States parcel market, 16 March 2026 — Amazon 6.7 billion, USPS 6.6 billion, UPS 4.4 billion, FedEx 3.6 billion parcels; total market approximately 23.9 billion parcels and \$196 billion of revenue.
- Marketplace Pulse, "Amazon percent of units by third-party sellers" — approximately 60 percent of paid units, first quarter 2026. This is an independent estimate derived from Amazon's quarterly disclosures rather than a direct company figure, and should be described as approximate.

**Amazon Prime, 2 February 2005, \$79 per year for unlimited two-day shipping** is contemporaneously
reported and is not contested, but the original press release was not retrievable at the time of
writing; treat the date and price as well-established secondary facts rather than as primary-sourced.

**Generated by the instructor.** The reading of Table 4-1 by column rather than by row and the
aggregation explanation in §3; the safety-stock calculation and table in §4; the U-shaped total
cost argument and the response-time-constraint argument in §5; the periodisation of Amazon's
network into the six eras of §7 and the mapping of each onto a Chopra design; the five
propositions in §8; all questions in §9.

**Further reading.** Chopra Ch. 11 for the aggregation result used in §4; Ch. 13 for last-mile
and package-carrier economics; Ch. 18 for the tailoring argument that §6 and §7.7 anticipate.
For the regionalisation episode there is a peer-reviewed account in *INFORMS Journal on Applied
Analytics* (2025) which was not retrievable in full at the time of writing and is offered as a
pointer rather than as a cited source.

---

*Topic reading, ISYE 466/566, Fall 2026. Current as of September 2026.*
