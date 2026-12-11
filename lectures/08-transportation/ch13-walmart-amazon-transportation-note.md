# Walmart and Amazon: Two Transportation Designs for One Customer

*ISYE 466/566 · Lecture note · Companion to Chopra (8th ed.) Ch. 13*

**Why this pair.** Both firms sell overlapping assortments to the same U.S. households and both promise fast delivery. Demand is roughly held constant while the network varies, so differences in transportation design trace to where inventory sits and who performs the last mile.

| | Walmart | Amazon |
|---|---|---|
| Network origin | Store replenishment network; e-commerce added on top | Parcel network built for individual orders |
| U.S. nodes | 192 distribution facilities; 4,611 stores | Fulfillment centers, sortation centers, delivery stations; eight regions since 2023 |
| Middle mile | Private truck fleet plus common carriers; largest U.S. private fleet (13,589 tractors) | Own transportation systems, including Amazon Air, plus third-party carriers |
| Unit moved | Truckloads to stores | Parcels, one per order |
| Last mile | Customer drives to the store, or store-fulfilled delivery | Delivery Service Partners (since 2018) |
| Scale indicator | Same-day delivery reaches 93% of U.S. households (Feb. 2025) | 6.7 billion U.S. parcels in 2025; shipping costs $102.7 billion |

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

## 1. Last mile: proximity bought in advance

In the last-mile cost formula, drive time *T* and stops per route *N* set the cost per delivery. Roughly 90% of U.S. residents live within 10 miles of a Walmart store, so Walmart's *T* is short because its stores already stand near customers. Historically the customer performed the last mile and paid its cost. Amazon had no stores, so it built delivery stations to shorten *T* and relies on parcel density to raise *N*. Its $4 billion rural program extends that build to sparse areas, where Walmart's stores already are.

## 2. Inventory placement: disaggregated versus aggregated

Walmart holds inventory in thousands of stores, which suits high-demand, low-value goods such as groceries (Table 13-11: stock locally, replenish by a cheap mode). Amazon holds a very large assortment in fewer fulfillment centers, which suits the long tail of low-demand items (centralize, ship fast). Regionalization moved Amazon partway toward disaggregation: in-region fulfillment rose from 62% to 76%.

## 3. Load size and freight cost

Walmart moves full truckloads to stores on regular routes, the cheapest road option per unit, with inventory held in stores. Amazon ships each order separately, which raises freight cost per unit. Its reported shipping costs, which include sortation and delivery centers, rose from $95.8 billion in 2024 to $102.7 billion in 2025.

## 4. Convergence toward a tailored network

Each firm is adding the other's design. Walmart ships e-commerce orders from stores and from dedicated fulfillment centers. Amazon adds same-day sites near dense markets and a grocery tier. Both are moving toward the tailored network of Table 13-2, matching each product and customer to its own path, at the price of the highest coordination complexity.

**Discussion.** (a) Which firm faces higher marginal cost to serve one additional rural household, and why? (b) Which Ch. 13 parameter does each firm's largest recent investment target?

*Sources:* Walmart Form 10-K, FY ended Jan. 31, 2026 (facilities, stores, fleet use); Walmart Q4 FY25 earnings release, via Supply Chain Dive (93%); Transport Topics Top 100 Private Carriers, 2026 (tractors); Morgan Stanley via AP, May 2026 (10-mile figure); Amazon Form 10-K, FY2025 (shipping costs); Amazon Science (regions, 62% to 76%); Amazon DSP program page; Amazon, Apr. 30, 2025 ($4 billion); ShipMatrix, Mar. 16, 2026 (parcels). Sections 1 to 4 are instructor analysis.
