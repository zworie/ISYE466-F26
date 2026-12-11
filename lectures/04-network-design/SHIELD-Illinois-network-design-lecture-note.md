# Network Design From a Blank Sheet: SHIELD Illinois

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Lecture note*

> **Learning objective.** State the four network design decisions — number, location,
> capacity, allocation — and the transportation decision that binds them; apply them to an
> operation with no incumbent network; and read a capacitated location model with a service
> -time constraint, including what its infeasibility reports.
>
> **Maps to Chopra (8th ed.).** Ch. 4, Learning Objectives 4.1–4.4, and the capacitated
> plant location model of §4.5. Builds on Ch. 2 (responsiveness) and Ch. 3 (facilities,
> transportation). Forward links: Ch. 13 (cross-docking, milk runs), Ch. 19 (resilience).
>
> **AI use.** Permitted without restriction for this note. Graded work states its own rule.
>
> **Expected time on task.** 20–25 minutes. Companion reading:
> `SHIELD-Illinois-network-design-reading.md`.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. The case in one paragraph

In 2021 the University of Illinois System undertook to deliver its covidSHIELD saliva test
to schools, universities, and employers across Illinois. No network existed: no designated
laboratories, no couriers under contract, no warehouse, no assignment of schools to
laboratories, and no demand history. By October 2022 the program reports serving more than
1,700 sites, and it performed more than seven million assays before closing in June 2023.[^1][^3]
Every node and every arc in that network was chosen deliberately, recently, and under time
pressure. The design reasoning is therefore recoverable in a way that it is not for a
retail network assembled over forty years.

## 2. Two networks over one geography

| | Specimen network | Supply network |
|---|---|---|
| Direction | Converging, many-to-few | Diverging, one-to-many |
| Origins → destinations | ~1,700 sites → ~12 labs | 1 warehouse → ~1,700 sites |
| Cargo | Perishable, unique, unsubstitutable | Storable, fungible, months of shelf life |
| Inventory | Impossible | Possible anywhere |
| Binding constraint | Time | Cost |

The first analytical move is to see these as two networks. The second is to see that they
are one design problem, because the same vehicles traverse the same roads between the same
points in opposite directions on the same days.

## 3. The four decisions, in this setting

**Number of facilities.** Determined by the service promise, not by cost. A result is
useful only if it arrives before the tested person returns to a classroom. That deadline,
less assay and handling time, bounds road time, and that bound sets how far apart
laboratories may be.

**Location.** The candidate set was not the state of Illinois. A diagnostic laboratory must
be CLIA- or CAP-certified, which is a property of an organization rather than a building
and cannot be created in weeks. Feasible locations were the institutions that already held
certification and would host — hospitals, universities, a tissue bank. The seven
laboratories operating in August 2021 were sited at Itasca, Decatur, Normal, Maywood,
Springfield, Rockford, and North Chicago.[^2] In this case the candidate set was the
binding constraint on the entire design.

**Capacity.** Lumpy, instrument-determined, and expensive whether used or not. Adding a
shift and opening a laboratory both add throughput, but only the second also shortens
transport time. When response time binds, they are not substitutes. In the short run
capacity was bought through host partnerships rather than built, which is what made an
eighteen-month network possible.

**Allocation.** Not proximity. If the nearest laboratory is full, the marginal specimen
travels further by definition. The deadline is a constraint; among feasible assignments,
cost decides. And the assignment was not static — the program's operating records document
daily re-routing of consolidated shipments from the Depot to laboratories against that
day's actual volume and laboratory availability. Design produced the option set;
operations chose within it each morning.

## 4. The intermediate echelon

No courier collects from 1,700 sites and delivers to twelve laboratories in one day.

**The Depot**, a Chicagoland hub, consolidates and cross-docks specimens from the dense
northeast of the state into a small number of full, direct, long-haul runs. Nothing is
stored there. **Funnel sites** perform the same aggregation for regions too far from the
Depot or a central-Illinois laboratory for a single vehicle to reach within the window. The
reported network comprised roughly forty vehicles covering about 80,000 square miles.[^3]

The funnel site is the structural insight of the case. When a location model reports that a
remote region cannot be served within the promise, there are exactly three responses: open
a facility nearer it, relax the promise for it, or insert an intermediate node that changes
the transport structure. SHIELD chose the third, and the third is the one a single-echelon
model cannot see.

## 5. Who drives

| Mode | Cost structure | What it buys | What it costs |
|---|---|---|---|
| Contracted courier | Variable, scales with volume | No asset commitment | Reliability is purchased, not controlled |
| Depot-operated vehicle | Largely fixed | Routing, sequencing, priority | Economic only where volume is dense |
| Site-operated vehicle | Free to the program | Capacity at no cost | Heterogeneous arrival times; compliance not enforceable |

The third is structurally identical to retail customer pickup, with the same virtues and
the same exposure. The program offered it on the outbound side as well: sites could collect
supplies from the Depot rather than receive delivery.

## 6. The outbound network in Chopra's taxonomy

A central warehouse fulfilling site orders, with delivery or customer pickup, is
distributor storage in both of Table 4-1's variants. The design questions are the standard
ones. Centralizing kit inventory pools demand across 1,700 sites and cuts safety stock;
positioning forward at the Depot and funnel sites cuts response time. Kits are cheap,
compact, non-perishable and undifferentiated, and a kit stockout shuts a site down for a
day. The inventory is cheap and the stockout is not, which settles the question in the
direction of holding more than the theoretical minimum and holding some of it close.

## 7. The model, and what it shows

Capacitated laboratory location with allocation and a road-time window. Full statement,
data, and script in the companion reading and in `shield_network.py`.

$$\min \sum_i f_i y_i + \sum_i \sum_j (c_{ij}+a_i) d_j x_{ij}$$

$$\text{s.t.}\quad \sum_i x_{ij}=1\ \forall j; \qquad \sum_j d_j x_{ij}\le K_i y_i\ \forall i;
\qquad x_{ij}\le y_i; \qquad x_{ij}=0 \text{ if } t_{ij}>T$$

Everything the case contributes sits in the last constraint and in the composition of the
candidate set. Run on a nine-region, six-candidate instance at 45,000 specimens per day
(figures illustrative, not SHIELD data):

| $T$ (h) | Labs open | \$ per assay |
|---:|---|---:|
| 6.0–4.5 | 1 | 7.462 |
| 4.0 | 2 | 7.524 |
| 3.5–3.0 | 3 | 7.635 |
| 2.5–2.0 | 5 | 7.818 |
| 1.75 | 6 | 7.964 |
| 1.5 | *infeasible* | — |

Three readings. First, cost minimization alone centralizes everything into the largest,
cheapest laboratory; every additional facility is bought by the promise, not by freight.
Second, the whole responsiveness range costs 6.7 percent on unit cost — small in percentage,
roughly \$22,600 per day in absolute terms, and the choice between those two framings is
the strategic-fit argument of Ch. 2, not an output of the model. Third, infeasibility below
1.75 hours is a statement about the candidate set and the absence of an intermediate
echelon, not a failure of the solver.

Forcing single sourcing at $T = 4$ costs 0.13 percent and yields a network a courier
schedule can actually execute. That is a bargain, and it is the kind of trade a model
reports but does not make.

## 8. Board plan

1. Draw Illinois. Mark 1,700 site dots and 12 lab squares. Ask which way the arrows point.
2. Erase and redraw with one warehouse and 1,700 dots. Ask which way the arrows point now.
3. Overlay. Ask what is standing next to the specimens at 10 a.m.
4. Introduce the deadline. Ask what it constrains — and get to "how many labs" rather than
   "how fast the van drives."
5. Put up the $T$ table. Let the room explain the monotonicity before it is explained to them.
6. Ask what happens at $T = 1.5$. Take all three answers; name the third one funnel site.

## 9. Sources and status

[^1]: University of Illinois System, "SHIELD." https://www.uillinois.edu/shield (accessed September 14, 2026).

[^2]: "SHIELD Illinois Establishes 7th COVID-Test Laboratory at Rosalind Franklin University Innovation and Research Park," PR Newswire, August 3, 2021.

[^3]: "Shield Illinois," Wikipedia (accessed September 14, 2026) — the Depot, funnel sites, forty vehicles, 80,000 square miles, twelve laboratories, 7.2 million assays. Secondary source; figures not independently verified.

All costs, capacities, volumes, and distances in §7 are constructed for teaching and are not
SHIELD Illinois data. Numerical results are reproducible from `shield_network.py`.

*Draft 1, September 14, 2026.*
