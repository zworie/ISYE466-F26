# Chapter 10 at a Glance: Cycle Inventory

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Handout · S20–S21*

> **Learning objective.** Relate each concept and model in Chopra Ch. 10 to the single cost
> trade-off that underlies the chapter, and identify the depth at which each is expected.
>
> **Maps to Chopra (8th ed.).** Ch. 10, Learning Objectives 10.1–10.8.
>
> **AI use.** Permitted without restriction.

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. The logic of the chapter

![Chapter 10 concept map](ch10-concept-map.svg)

One cost function frames the chapter (LO 10.1). Three economies of scale push the lot size
up: a fixed cost per lot, lot-size quantity discounts, and trade promotions. Each has a model
that computes the resulting lot size (LO 10.2–10.6), and the chapter closes with the
managerial levers that reduce cycle inventory by changing the cost structure itself
(LO 10.8). Orange boxes mark the three sources, blue boxes the core models, white boxes
supporting results, and the green box the levers.

## 2. Concepts and models: what each answers, and at what depth

**Depth key.** *Compute*: set up and solve a numerical problem. *Explain*: state the
result, its direction, and its reason. *Recognize*: know the term and what it addresses.

| LO | Concept or model | Question it answers | Depth |
|---|---|---|---|
| 10.1 | Cycle inventory, flow time | How much inventory, and how much waiting, does a lot size create? | Compute |
| 10.1 | Why keep lots small | What does a supply chain gain from less cycle inventory? | Explain |
| 10.2 | EOQ | What lot size balances fixed ordering cost against holding cost? | Compute |
| 10.2 | Flat cost curve; sensitivity to D and S | How costly is a near-optimal lot, and how does Q\* respond to demand and fixed cost? | Explain |
| 10.2 | EPQ; caps on the lot | How do a finite production rate, capacity, or shelf life change the lot? | Compute |
| 10.3 | Joint and tailored ordering | How much is saved by sharing a fixed cost, and why order slow movers less often? | Compute |
| 10.4 | All-unit quantity discount | What lot size minimizes total cost when price falls at break points? | Compute |
| 10.5 | Lot-size vs. volume-based discount | Why do suppliers offer discounts, and which kind inflates cycle inventory? | Explain |
| 10.6 | Forward buy, pass-through | How does a temporary discount change the retailer's purchase and price? | Compute |
| 10.6 | Countermeasures | How can a manufacturer limit forward buying? | Explain |
| 10.7 | Synchronized replenishment | Why does uncoordinated lot sizing raise inventory across stages? | Recognize |
| 10.8 | Managerial levers | Which lever addresses which cause of cycle inventory? | Explain |

## 3. Directional checks

Each statement follows from the models above and can be derived from the cost function.

| If … | then the optimal lot size … | because … |
|---|---|---|
| annual demand quadruples | doubles | Q\* ∝ √D |
| the fixed order cost falls by 75% | halves | Q\* ∝ √S |
| the holding-cost rate rises | falls | holding becomes more expensive relative to ordering |
| a supplier's per-order cost is shared with other products | falls | the fixed cost borne per product falls |
| the production rate falls toward the demand rate | rises | less inventory accumulates per unit produced |
| shelf life becomes shorter than the time to use up Q\* | falls to D·L | units beyond D·L spoil before use |
| a joint order exceeds truck capacity | falls, and orders become more frequent | the truck caps the combined order |
| a 2–3% all-unit discount is offered at a break point above the EOQ | often jumps to the break point | the saving applies to all annual purchases |
| a one-time 5% trade promotion is offered | rises several-fold, temporarily | the retailer buys ahead at the low price |
| a lot-size discount is replaced by a volume-based one | returns toward the EOQ | the price no longer depends on lot size |

## 4. Worked examples used in class

All are Chopra (8th ed.) examples; companion spreadsheets are in the Chapter 10 example files.

| Example | Topic |
|---|---|
| 10-1, 10-2 | EOQ at Best Buy; fixed cost needed for a target lot size |
| 10-3, 10-4, 10-6 | Independent, joint, and tailored ordering of three computer models |
| 10-5 | Aggregation under a truck capacity (W.W. Grainger) |
| 10-7 | All-unit quantity discount (Drugs Online) |
| 10-9 | Locally optimal lot sizes vs. the supply chain optimum (Drugs Online) |
| 10-11, 10-12 | Trade promotion: forward buy and pass-through (Drugs Online) |

The refrigerator discussion handout applies LO 10.1–10.4 to a household setting.
