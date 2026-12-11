# The Refrigerator as an Inventory System

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Discussion handout · S20*

> **Learning objective.** Identify the costs that determine how much to buy and how often,
> using a household refrigerator as the system, and compute the resulting purchase quantity
> with the cycle inventory models of Chopra Ch. 10.
>
> **Maps to Chopra (8th ed.).** Ch. 10, Learning Objectives 10.1–10.4.
>
> **AI use.** Not needed for the discussion. Permitted for the case study.

*This handout was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## The system

A refrigerator in a student apartment holds milk, eggs, bread, produce, leftovers,
condiments, and drinks. It is restocked by trips to a grocery store or by orders placed
through a delivery app. Between restocks, the contents are used up at a fairly steady rate.
Each restocking decision answers two questions: how much to buy, and how often.

## Discussion

1. **Costs.** What does one grocery trip or delivery order cost, in money and in time? What
   does keeping food in the refrigerator cost? Which of these costs rise with the amount
   bought per trip, and which do not?
2. **Limits.** Refrigerator space and shelf life both cap how much can be bought at once. For
   which items does each cap bind?
3. **One trip, many items.** Which items are bought on every trip, and which only every few
   trips? Why? What changes if two roommates combine their shopping?
4. **Price.** A gallon of milk costs less per ounce than a half gallon, and yogurt is buy one
   get one free this week. When is buying more worth it, and what happens to waste?
5. **Changing plans.** The household leaves for a long weekend. Which household adjusts more
   easily: one that keeps the refrigerator full, or one that restocks small amounts often?

## Case study: how much milk to buy

All values are hypothetical, chosen for illustration.

| Input | Value |
|---|---|
| Milk use, D | 2 gallons per week (104 gallons per year) |
| Cost of one trip, S (time and gas) | $12.50 |
| Holding cost, H (waste risk and space) | $0.50 per gallon per week ($26 per gallon per year) |
| Shelf life after purchase | 1.5 weeks |
| Refrigerator space available for milk | 4 gallons |
| Price | $4.00 per gallon |

**(a) Milk alone, no limits.** Find the economic order quantity, the number of trips per
year, the average amount of milk in the refrigerator, and the annual cost of trips plus
holding. Then find the annual cost if 8 gallons are bought per trip instead. What does the
comparison show about the shape of the cost curve?

**(b) Apply the limits.** What is the largest amount of milk that can be bought per trip
without waste and within the available space? Find the trips per year and the annual cost
at that amount, and compare them with part (a).

**(c) Share the trip.** Each trip actually restocks 10 items, each with the same use and
holding cost as milk, and the trip cost is shared equally among them. Recompute the
economic order quantity for milk. Does the shelf-life limit still bind? Find the annual cost
for milk and compare it with part (b).

**(d) A bulk price.** The store offers $3.60 per gallon on purchases of 6 gallons or more.
Under the conditions of part (c), is the offer worth taking? Compare the cost per gallon
actually consumed.
