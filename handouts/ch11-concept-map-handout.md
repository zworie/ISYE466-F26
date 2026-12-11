# Chapter 11 at a Glance: Safety Inventory

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Handout · S22*

> **Learning objective.** Relate each concept and model in Chopra Ch. 11 to the single trade-off
> that underlies the chapter, product availability against holding cost under uncertainty, and
> identify the depth at which each is expected.
>
> **Maps to Chopra (8th ed.).** Ch. 11, Learning Objectives 11.1–11.8.
>
> **AI use.** Permitted without restriction.

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. The logic of the chapter

![Chapter 11 concept map](ch11-concept-map.svg)

Safety inventory is the stock carried beyond expected lead-time demand, ss = ROP − D·L, and
more of it buys availability at the price of holding cost (LO 11.1). Four factors set how
much is needed (LO 11.2): the availability target, demand uncertainty, supply uncertainty,
and the replenishment policy. The availability target is expressed as a cycle service level
or a fill rate, each with a model that converts it into a safety inventory (LO 11.3). Supply
uncertainty enters through a variable lead time (LO 11.4), and periodic review lengthens the
period of exposure from L to T + L (LO 11.6). Demand uncertainty is the factor most open to
redesign: aggregation lowers the uncertainty itself (LO 11.5). Multiechelon coordination
(LO 11.7) and the managerial levers (LO 11.8) close the chapter. Orange boxes mark the four
factors, blue boxes the core models, white boxes supporting results, and the green box the
levers.

## 2. Concepts and models: what each answers, and at what depth

**Depth key.** *Compute*: set up and solve a numerical problem. *Explain*: state the
result, its direction, and its reason. *Recognize*: know the term and what it addresses.

| LO | Concept or model | Question it answers | Depth |
|---|---|---|---|
| 11.1 | Safety inventory, ROP | How much stock is held beyond expected lead-time demand, and what does it buy? | Compute |
| 11.2 | CSL vs. fill rate | What is the difference between the fraction of cycles without a stockout and the fraction of demand filled? | Explain |
| 11.2 | Continuous vs. periodic review | When is an order placed, and for how much, under each policy? | Explain |
| 11.3 | CSL model | What CSL does a given ROP deliver, and what ss does a target CSL require? | Compute |
| 11.3 | Fill rate (ESC) | What fill rate does a given ss deliver, and what ss does a target fill rate require? | Compute |
| 11.3 | Lumpiness and seasonality | How should ss be adjusted for large customer orders and seasonal demand? | Explain |
| 11.4 | Uncertain lead time | How much does lead-time variability add to the required ss? | Compute |
| 11.5 | Aggregation, square-root law | How much ss is saved by pooling demand, and how does correlation change the saving? | Compute |
| 11.5 | Trade-offs of centralization | What does physical centralization cost in response time and transportation? | Explain |
| 11.5 | Information centralization, specialization, substitution, commonality, postponement | How can demand be pooled without consolidating every warehouse? | Explain |
| 11.6 | Periodic review | What ss and order-up-to level does a review interval T require? | Compute |
| 11.7 | Echelon inventory | Why should stages set safety inventory jointly? | Recognize |
| 11.8 | Managerial levers | Which lever addresses which driver of safety inventory? | Explain |

## 3. Directional checks

Each statement follows from the models above. Figures in parentheses are from the Chopra
companion spreadsheets for the example named.

| If … | then … | because … |
|---|---|---|
| the lead time quadruples (no lead-time variability) | safety inventory doubles | ss ∝ √L |
| the standard deviation of demand doubles | safety inventory doubles | ss ∝ σ<sub>D</sub> |
| the target CSL rises from 0.90 to 0.95 | safety inventory rises about 28% | the normal quantile rises from 1.28 to 1.64 |
| the lot size doubles with ss unchanged | the fill rate rises | the expected shortage per cycle is spread over more units |
| lead-time SD rises from 0 to 7 days (Ex. 11-7) | safety inventory rises from about 1,695 to about 22,491 units | the D²s<sub>L</sub>² term dominates σ<sub>L</sub> |
| four independent, identical outlets are served from one stock (Ex. 11-8) | total safety inventory halves (36.2 → 18.1) | ss falls by √k |
| demand at the outlets is perfectly positively correlated | aggregation saves nothing | σ<sub>C</sub> equals the sum of the σ<sub>i</sub> |
| a high-cv item (cv = 2) and a low-cv item (cv = 0.1) are each centralized (Ex. 11-10) | the high-cv item saves far more per unit sold (3.1% vs. 0.15% of product cost) | savings rise with the coefficient of variation |
| a component is shared by nine products instead of one (Ex. 11-11) | its safety inventory falls by a factor of 3 | ss falls by √9; each added product saves less |
| 100 paint colors are mixed at the store from one base (Ex. 11-12) | safety inventory falls tenfold | ss falls by √100 |
| a 4-week periodic review replaces continuous review, L = 2 weeks (Ex. 11-13) | safety inventory rises from 906 to 1,570 units | exposure lengthens from √L to √(T+L) |
| customer orders arrive in large lots | safety inventory rises by half the average order size | demand within a cycle is lumpy |

## 4. Worked examples used in class

All are Chopra (8th ed.) examples; companion spreadsheets are in the Chapter 11 example files.

| Example | Topic |
|---|---|
| 11-1, 11-2 | Safety inventory and CSL given a reorder point |
| 11-3 | Safety inventory given a target CSL |
| 11-4, 11-5 | Fill rate given ss; ss given a target fill rate (Goal Seek) |
| 11-6 | Reducing lead time and forecast error |
| 11-7 | Lead-time uncertainty |
| 11-8, 11-9 | Value of aggregation; trade-offs of physical centralization |
| 11-10 | Coefficient of variation and the value of aggregation (Home Depot) |
| 11-11 | Component commonality |
| 11-12 | Postponement (paint) |
| 11-13 | Periodic review |
