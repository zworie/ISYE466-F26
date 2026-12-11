# Transportation in a Supply Chain

*ISYE 466/566 · Lecture note · Chopra (8th ed.) Ch. 13, LO 13.1–13.7*

**Central idea.** Freight cost alone is the wrong objective. Cheaper modes move larger, slower, less frequent loads, which raises cycle, safety, and in-transit inventory. Transportation is chosen jointly with inventory and facilities to minimize total cost at a required response time.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

## 1. Modes (LO 13.1–13.2)

| Mode | Strength | Weakness | Fits |
|---|---|---|---|
| Package, air | Fast, reliable | Highest unit cost | Small, high-value, urgent |
| Truck (TL, LTL) | Flexible | TL needs full loads; LTL slower via hubs | Regional, mid-size lots |
| Rail, water | Lowest cost for bulk | Slow, variable | Low value-to-weight, large lots |
| Intermodal | One container across modes | Handoff information | Global trade |

Table 13-3 ranks modes in opposite orders on freight cost and on inventory. Public infrastructure priced at average cost is overused, hence congestion pricing.

## 2. Network design (LO 13.3)

Design choices: direct or via an intermediate site; storage or cross-dock there; one or several stops per route (Table 13-2). Direct shipping suits destinations that fill a truck; consolidation suits small ones. In Example 13-1 stores already fill trucks, so milk runs halve store inventory but raise total cost from $972,800 to $985,600.

## 3. Tradeoffs (LO 13.5)

- **Mode vs. inventory (Ex. 13-3).** The lowest freight bill ($67,500) is not the lowest total cost; 500-motor truck lots are ($152,820, against $186,900 for rail).
- **Inventory aggregation (Ex. 13-4).** Centralizing 24 territories cuts inventory cost from $54,395 to $8,473 while transport rises from $530 to $14,464. Aggregation pays when value-to-weight and uncertainty are high (Table 13-7).
- **Responsiveness (Ex. 13-5).** Two-, three-, and four-day response cost $4,164.46, $3,464.46, and $3,264.46: temporal aggregation saves at a diminishing rate.

## 4. Last mile and tailoring (LO 13.4, 13.6–13.7)

Cost per delivery equals daily vehicle cost divided by deliveries per day. With Example 13-2 parameters, one order per route costs $35.75 against a $10 price; three orders per route give $13.90, and a depot 10 minutes away gives $11.92 (computed). Density and proximity drive last-mile economics. Tailoring matches the network to customer density and to product value and demand (Tables 13-10, 13-11). Machine learning supports routing and arrival-time prediction.

## 5. Current examples

- **Red Sea.** Since late 2023, Asia–Europe services have rerouted around the Cape of Good Hope, adding about 10 days to two weeks; the 2026 return to Suez has been partial and reversible. Longer, less certain lead time raises in-transit and safety inventory.
- **Amazon regionalization (2023).** Regional networks shortened transport distances, and per-unit cost to serve fell for the first time since 2018.
- **U.S. de minimis ends (2025).** Duty on parcels of $800 or less shifts sellers from individual air parcels to bulk ocean shipments into U.S. warehouses.

**Further study.** Vehicle routing; LTL and parcel hub network design; Michaels Hardware case (Ch. 13).

*Sources:* Chopra 8e Ch. 13 slides and `Chapter13-examples.xlsx`; Amazon 2023 shareholder letter; Drewry, Seatrade Maritime, Gulf News (2025–26); Retail Dive, GEODIS (2025).
