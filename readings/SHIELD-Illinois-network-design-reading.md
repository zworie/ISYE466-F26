# Designing a Supply Chain Network From Nothing: SHIELD Illinois

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Reading*

> **Learning objective.** Decompose an unfamiliar operation into the four network design
> decisions — number of facilities, location, capacity, and market allocation — plus the
> transportation decision that binds them; recognize when two networks running in opposite
> directions over the same geography are one design problem; and formulate and interpret a
> capacitated facility location model with a service-time restriction.
>
> **Maps to Chopra (8th ed.).** Ch. 4 (network design in the supply chain), principally
> Learning Objectives 4.1–4.4 and the capacitated plant location model of §4.5. Draws on
> Ch. 2 (implied demand uncertainty, responsiveness) and Ch. 3 (facilities and
> transportation as drivers). Forward links: Ch. 13 (transportation, consolidation,
> milk runs), Ch. 19 (resilience).
>
> **AI use.** Permitted without restriction for this reading. Graded work states its own rule.
>
> **Expected time on task.** 50–60 minutes, including the numerical example.

*This reading was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. Why this case

Most network design cases are studies of revision. A firm has twenty distribution centers
and asks whether it should have fourteen; the existing network supplies the starting point,
the cost baseline, and most of the parameters. The interesting structural questions have
already been answered, decades earlier, by people who left no record of their reasoning.

SHIELD Illinois is the rarer case in which nothing existed. In the spring of 2021 the
University of Illinois System undertook to make its saliva-based covidSHIELD assay
available to K-12 schools, colleges and universities, and employers throughout the state.
There was no network. There were no facilities designated for the purpose, no couriers
under contract, no warehouse, no allocation of schools to laboratories, and no history from
which to forecast volume. Within roughly eighteen months the program was serving more than
1,700 sites and, by its own count, had performed over seven million assays. Every element
of the network that carried those specimens was chosen by someone, under time pressure,
from a blank sheet.

That is what makes the case useful. The design decisions are visible because they were made
recently and deliberately, and because the operation is unfamiliar enough that no student
can substitute intuition about retail for analysis.

## 2. What the program was

The publicly documented facts are these. SHIELD Illinois was the University of Illinois
System's initiative to distribute the covidSHIELD saliva test statewide, and it reports
having assisted more than 1,700 schools, colleges and universities.[^1] By August 2021 it
operated seven laboratories, hosted inside existing institutions: Gift of Hope Organ and
Tissue Donor Network in Itasca, HSHS St. Mary's in Decatur, Illinois State University in
Normal, Loyola Medical Center in Maywood, the SIU School of Medicine with Memorial Medical
Center in Springfield, the UIC Health Sciences Campus in Rockford, and the Rosalind
Franklin University Innovation and Research Park in North Chicago. The service commitment
was results within 24 hours of a specimen reaching a laboratory, and the program had by
then administered more than 500,000 tests.[^2]

The consolidated public account of the logistics network describes twelve CLIA- or
CAP-certified laboratories at peak, a Chicagoland central distribution hub referred to as
**the Depot**, a set of **funnel sites** serving as drop points for collection sites far
from either the Depot or a central-Illinois laboratory, a fleet of roughly forty vehicles,
and a courier network covering about 80,000 square miles. The same account reports 853
school districts and approximately 1.9 million students within scope as of October 2022,
and more than 7.2 million assays performed before the final test on June 30, 2023.[^3]

Figures in the preceding paragraph come from a single secondary source and have not been
independently verified. Treat them as the order of magnitude of the problem rather than as
audited quantities. The numerical example in §7 is separately constructed and explicitly
illustrative.

## 3. Two networks, pointing in opposite directions

The operation contains two distinct flow networks over the same geography, and the first
analytical move is to see them separately before seeing that they are coupled.

**The specimen network converges.** Saliva specimens originate at roughly 1,700 collection
sites — individual schools, campuses, workplaces, public sites — and must arrive at one of
a dozen laboratories. Many origins, few destinations. Flow is many-to-few, volume
consolidates as it moves, and the product is perishable, unique, and cannot be substituted:
a specimen that is lost or spoiled cannot be replaced from stock, because the person it
came from has gone home.

**The supply network diverges.** Collection kits, tubes, barcode labels, racks, and
transport containers originate at a central warehouse and must reach the same 1,700 sites.
One origin, many destinations. Flow is one-to-many, volume disperses as it moves, and the
product is an ordinary storable good with a shelf life measured in months.

The networks are mirror images in structure and opposites in nearly every attribute that
matters to design. The specimen network is time-critical and its cargo is irreplaceable;
the supply network is not time-critical and its cargo is fungible. The specimen network
cannot hold inventory at all; the supply network can hold inventory anywhere. This is
worth stating precisely, because students frequently assume that a fast network and a
cheap network are two settings of one dial. Here they are two networks, and the program
ran both.

## 4. The specimen network: five decisions

### 4.1 How many laboratories, and where

The number of facilities is not primarily a cost question in this network. It is a
consequence of the service commitment. A result is useful to a school only if it arrives
before the person tested returns to a classroom, which in practice means the specimen must
be collected in the morning, reach a laboratory the same day, be assayed overnight, and be
reported by the following morning. That deadline, minus assay time, minus handling, leaves
a bounded number of hours for road transport, and that bound — not distance, and not
freight cost — determines how far apart the laboratories may be.

Chopra's standard result, that the number of facilities rises sharply as required response
time falls, appears here in a stark form. Section 7 derives it numerically for this case.

Location was additionally constrained in a way that textbook models do not represent. A
laboratory performing diagnostic testing must be CLIA- or CAP-certified, which is a
property of an organization and its staff, not of a building. Standing up a certified
laboratory from scratch takes months the program did not have. The feasible set of
locations was therefore not the state of Illinois but the much smaller set of institutions
that already held certification, had physical space, and were willing to host — hospitals,
universities, and a tissue bank. The candidate set in a location model is rarely a modeling
convenience; here it was the binding constraint on the whole design.

### 4.2 How much capacity, and of what kind

Laboratory capacity is lumpy. Throughput is set by the number of extraction and PCR
instruments and by staffed shifts, so capacity arrives in discrete blocks rather than
continuously, and a block is expensive whether or not it is used. Adding a second shift at
an existing laboratory and opening a new laboratory are both capacity decisions, but they
differ in what else they buy: the second shift adds throughput at the existing location
only; the new laboratory adds throughput *and* shortens transport time for the sites
nearest it. When response time binds, the two are not substitutes.

Capacity was also, in the short run, a sourcing decision rather than a construction
decision. The program bought throughput by partnering with institutions that already had
it. That converts a multi-year capital decision into a contracting decision and is the
principal reason the network could exist at all within a single school year.

### 4.3 Which sites are served by which laboratory

Allocation is the decision students most often overlook, because once facilities are placed
the assignment appears to follow automatically from proximity. It does not, for three
reasons.

First, capacity. If the nearest laboratory is full, the marginal specimen travels further
by definition. The allocation that minimizes total cost will routinely send some volume
past a closer facility, and in the example of §7 a substantial share of suburban Cook
County volume is assigned to Champaign for exactly this reason.

Second, the deadline is a constraint, not an objective. Any assignment that meets the time
window is admissible; among admissible assignments, cost decides. Proximity matters only
through feasibility and through the modest per-specimen transport cost.

Third, allocation here is not a one-time design output. The program's operating records
document daily **re-routing** of consolidated shipments from the Depot to laboratories.
The static assignment is a plan; the daily decision is a reassignment of that day's actual
volume against that day's actual laboratory availability, instrument uptime, and staffing.
Network design produced the option set; operations chose within it each morning.

### 4.4 The role of the Depot and the funnel sites

A courier cannot collect from 1,700 sites and deliver to a dozen laboratories in a single
day of driving. The network therefore contains an intermediate echelon.

The **Depot** is a consolidation and cross-dock point in the Chicago area, where specimens
collected across the dense northeastern part of the state are aggregated, sorted, and
dispatched onward to laboratories. Nothing is stored there. Its function is to convert many
small, low-value, geographically scattered pickups into a small number of full, direct,
long-haul runs — precisely the economics Chopra develops for cross-docking in Ch. 13.

**Funnel sites** perform the same aggregation for regions too far from the Depot or from a
central-Illinois laboratory to be reached by a single vehicle within the window. A collection
site in a thinly populated county delivers to a nearby funnel site; the funnel site's
consolidated volume justifies one long run to a laboratory. The funnel site is, in
optimization terms, a way of making an otherwise infeasible assignment feasible without
building a laboratory.

That observation is worth holding onto. When a location model returns *infeasible* for a
remote region, there are exactly three responses: open a facility nearer that region, relax
the service promise for that region, or insert an intermediate node that changes the
transport structure. SHIELD used the third.

### 4.5 Who drives

Three transportation modes coexisted in this network, and the choice among them is a
genuine design decision rather than a procurement detail.

A **contracted courier** offers variable cost with no asset commitment and scales up and
down with volume, but its schedule serves many customers and its reliability on a hard
deadline is bought rather than controlled.

A **program-operated vehicle** dispatched from the Depot gives direct control of routing,
sequencing, and priority, and allows a single vehicle to serve several sites in one
multi-stop run. It requires owning and staffing a fleet — the reported forty vehicles — and
its cost is largely fixed, so it is economic only on routes with dense, stable volume.

A **school- or site-operated vehicle**, in which the collection site itself drives
specimens to a funnel site or the Depot, costs the program nothing and is therefore always
tempting. It shifts the cost onto a party that did not choose it and whose compliance the
program cannot enforce, and it makes arrival times heterogeneous in a system whose entire
value depends on arrival time. It is the same structural move as retail customer pickup,
with the same virtues and the same exposure.

Real networks mix all three by geography and volume, and the mix follows from density: owned
vehicles where routes are dense, couriers where they are thin, site-operated movement where
the site is close to a funnel point and the volume is small.

## 5. The supply network: a distribution problem in Chopra's standard form

The outbound network is more familiar, and mapping it onto Chopra's Ch. 4 taxonomy is a
useful exercise precisely because it is familiar.

A central warehouse holds collection kits and consumables and fulfills orders placed by
testing sites. Two fulfillment modes were offered: **delivery**, in which the program moves
the order to the site, and **customer pickup**, in which a site's own vehicle collects from
the Depot. These correspond to distributor storage with delivery, and to distributor storage
with customer pickup, in Table 4-1's vocabulary.

The design questions are the standard ones and can be answered with the standard framework.
Should inventory be centralized in one warehouse or positioned forward at the Depot and the
funnel sites? Centralizing pools demand across 1,700 sites and reduces the safety stock
required for a given availability, at the cost of longer replenishment lead times.
Positioning forward does the reverse. Because collection kits are inexpensive, compact,
non-perishable, and undifferentiated, and because a stockout of kits shuts down testing at a
site for a day, the economics favor holding more than the theoretical minimum and holding
some of it close to the customer. The inventory is cheap; the stockout is not.

The pickup option deserves separate attention. It appears to be free capacity, and for the
program it nearly is. But every site that picks up is a site whose arrival time the program
does not control and whose vehicle is not carrying anything on the return leg. Which raises
the question the rest of the case has been building toward.

## 6. The two networks are one design

The vehicles that carry supplies outward and the vehicles that carry specimens inward
traverse the same roads between the same pairs of points, in opposite directions, on the
same days. A vehicle that delivers kits to a cluster of schools in the morning is, at the
moment it finishes, an empty vehicle standing next to the specimens it could carry back.

Designing the two networks jointly turns each outbound delivery into a backhaul opportunity
and each inbound collection run into a delivery opportunity. The combined route is a milk
run with two commodities. The prize is substantial: empty running is the single largest
avoidable cost in most road networks.

The obstacles are equally real, and they are what makes this a design question rather than
an obvious improvement. The two flows have different time signatures — supplies can move any
day, specimens must move within hours of collection — so a joint route is constrained by the
tighter of the two. The two flows have different volumes, and a vehicle sized for kits may
not be the vehicle sized for specimen racks. Specimens are a regulated biological material
with handling requirements that consumables do not share. And the two networks were, in many
organizations, run by different people with different budgets, which is a coordination
problem of the kind Ch. 9 treats and no routing model solves.

The point to carry out of this section: whether the two networks are designed together is
itself a design decision, and it is made — sometimes by default — before any routing is done.

## 7. A model for the specimen network

### 7.1 Formulation

The decision is which laboratories to operate and how to allocate each region's specimen
volume among them, subject to laboratory capacity and to a maximum allowable road time
from collection region to laboratory.

**Sets.** $I$, candidate laboratory sites, indexed $i$. $J$, collection regions, indexed $j$.

**Parameters.**

| Symbol | Meaning | Unit |
|---|---|---|
| $f_i$ | fixed cost of operating laboratory $i$ | \$ per day |
| $K_i$ | capacity of laboratory $i$ | assays per day |
| $a_i$ | variable assay cost at laboratory $i$ | \$ per specimen |
| $d_j$ | specimen volume originating in region $j$ | specimens per day |
| $c_{ij}$ | transport cost, region $j$ to laboratory $i$ | \$ per specimen |
| $t_{ij}$ | road time, region $j$ to laboratory $i$ | hours |
| $T$ | maximum allowable road time | hours |

**Decision variables.** $y_i \in \{0,1\}$ equals 1 if laboratory $i$ operates.
$x_{ij} \in [0,1]$ is the fraction of region $j$'s volume assigned to laboratory $i$.

**Model.**

$$\min \; \sum_{i \in I} f_i y_i \;+\; \sum_{i \in I}\sum_{j \in J} (c_{ij} + a_i)\, d_j\, x_{ij}$$

subject to

$$\sum_{i \in I} x_{ij} = 1 \qquad \forall j \in J \tag{1}$$
$$\sum_{j \in J} d_j x_{ij} \;\le\; K_i y_i \qquad \forall i \in I \tag{2}$$
$$x_{ij} \le y_i \qquad \forall i \in I,\ j \in J \tag{3}$$
$$x_{ij} = 0 \quad \text{whenever } t_{ij} > T \tag{4}$$
$$x_{ij} \ge 0,\qquad y_i \in \{0,1\}$$

Constraint (1) requires every specimen to be assigned somewhere. Constraint (2) enforces
capacity and simultaneously forbids assignment to a closed laboratory. Constraint (3) is
redundant given (2) but tightens the linear relaxation and is worth including. Constraint
(4) is the service promise, and it is the only part of the model that is specific to this
case: it converts a soft preference for proximity into a hard feasibility restriction.

This is Chopra's capacitated plant location model with one addition. Everything the case
contributes is in constraint (4) and in the composition of the candidate set $I$.

Two variants are worth running. Replacing $x_{ij} \in [0,1]$ with $x_{ij} \in \{0,1\}$
forces **single sourcing** — each region is served by exactly one laboratory — which is
operationally simpler, easier for a courier schedule to execute, and weakly more expensive.
Adding an intermediate echelon of funnel sites, with flow conservation at each, produces the
two-stage model that represents the real network; the single-stage version above is the
right place to start.

### 7.2 A small instance

The instance below uses the real host cities of SHIELD laboratories and approximate road
distances between Illinois city pairs. **All volumes, capacities, and costs are constructed
for teaching and are not SHIELD figures.** One candidate, Carbondale, was never a SHIELD
laboratory and is included as a hypothetical southern-Illinois option.

Statewide volume is set at 45,000 specimens per day across nine collection regions.
Transport cost is derived rather than assumed: a van costing \$1.20 per mile carrying 200
specimens per run gives \$0.006 per specimen-mile. Road time assumes an average of 45 mph
for a multi-stop run.

| Candidate laboratory | Capacity/day | Fixed \$/day | Assay \$ |
|---|---:|---:|---:|
| Urbana-Champaign (CMI) | 45,000 | 9,000 | 6.50 |
| Maywood (MAY) | 18,000 | 7,000 | 7.00 |
| North Chicago (NCH) | 12,000 | 6,500 | 7.00 |
| Springfield (SPI) | 10,000 | 5,500 | 7.25 |
| Rockford (RFD) | 6,000 | 5,000 | 7.50 |
| Carbondale (CBD, hypothetical) | 5,000 | 4,800 | 7.50 |

| Collection region | Volume/day |
|---|---:|
| R1 Chicago city | 12,000 |
| R2 West and south suburban Cook | 8,000 |
| R3 Lake County | 4,000 |
| R4 Fox Valley | 5,000 |
| R5 Rockford region | 3,000 |
| R6 Peoria–Bloomington | 4,000 |
| R7 Champaign–Danville | 3,500 |
| R8 Springfield–Decatur | 3,000 |
| R9 Southern Illinois | 2,500 |

The full distance matrix and the solver script are in `shield_network.py`, which reproduces
every number below.

### 7.3 What the model returns

At $T = 4$ hours the optimum operates two laboratories, Champaign and Maywood, at a total
of \$338,602 per day, or \$7.524 per assay. Maywood runs at capacity; Champaign absorbs
everything else, including all of southern Illinois and a portion of Chicago city volume.
The allocation is not the proximity allocation, and it is not close to it.

Varying the service promise produces the structural result:

| $T$ (hours) | Laboratories operating | Total \$/day | \$ per assay |
|---:|---|---:|---:|
| 6.0 | CMI | 335,790 | 7.462 |
| 5.0 | CMI | 335,790 | 7.462 |
| 4.5 | CMI | 335,790 | 7.462 |
| 4.0 | CMI, MAY | 338,602 | 7.524 |
| 3.5 | CMI, MAY, CBD | 343,577 | 7.635 |
| 3.0 | CMI, MAY, CBD | 343,667 | 7.637 |
| 2.5 | CMI, MAY, NCH, RFD, CBD | 351,809 | 7.818 |
| 2.0 | CMI, MAY, NCH, RFD, CBD | 351,809 | 7.818 |
| 1.75 | CMI, MAY, NCH, SPI, RFD, CBD | 358,389 | 7.964 |
| 1.5 | *infeasible* | — | — |

Four observations deserve emphasis.

**The count of facilities is driven by the deadline, not by cost.** Left alone, cost
minimization centralizes everything into the largest and cheapest laboratory. Each tightening
of $T$ forces another facility open, and total cost rises monotonically. This is Chopra's
response-time curve, derived rather than asserted, and it is the reason a diagnostic network
looks nothing like a consumer-goods network despite having similar freight economics.

**The cost of responsiveness is small in percentage terms and large in absolute terms.**
Moving from a 6-hour promise to a 1.75-hour promise raises cost per assay by 6.7 percent.
On 45,000 specimens a day that is roughly \$22,600 per day. Whether that is worth paying is
not a question the model answers; it is the strategic-fit question of Ch. 2.

**Infeasibility is information.** Below 1.75 hours no assignment satisfies the window,
because at least one region has no candidate laboratory within reach at any cost. The model
is not failing; it is reporting that the promise cannot be kept with this candidate set and
this transport structure. The three available responses are the ones listed in §4.4, and the
one SHIELD actually chose — funnel sites — is invisible to this model because the model has
no intermediate echelon. A model's infeasibility is frequently a statement about the model.

**Single sourcing costs little here.** Forcing each region to one laboratory at $T = 4$
raises cost from \$338,602 to \$339,050, about 0.13 percent, and changes which laboratories
open. That is the price of an operationally simpler network, and it is small enough that the
simpler network is almost certainly the better one. The fractional solution also contains an
artifact worth noticing: at $T=4$ the model splits Chicago city volume 92/8 between Maywood
and Champaign, purely to fill capacity. No courier schedule would be written that way.

## 8. What the model does not see

The model prices a structure. It does not represent the daily re-routing that actually
allocated volume, the variability of arrival times, the risk that one laboratory's
instruments go down, the fixed cost of *negotiating* with a host institution, the political
constraint that every region of a state be seen to be served, or the possibility that
demand triples in three weeks because a variant arrived. It also treats demand as known,
when in this program demand was set by policy — by testing mandates, consent models, and
school district decisions — and was neither forecastable from history nor under the
program's control.

Every one of those omissions is a legitimate extension, and several become tractable later
in the course. None of them changes the structural conclusion of §7.3.

## 9. Questions

1. The specimen network converges and the supply network diverges. For each of Chopra's six
   drivers, state which network is more constrained by that driver and why.
2. A school offers to drive its own specimens to a funnel site. Identify the cost that moves,
   the cost that is created, and the risk that is transferred. Under what conditions should
   the program accept?
3. The model in §7 assigns southern Illinois volume to Champaign, 180 miles away. Reformulate
   with a funnel site at Effingham and explain what changes in the constraint set.
4. Suppose laboratory capacity could be added only in blocks of 5,000 assays per day at a
   fixed cost of \$2,200 per day per block. Write the modified model. Is it still a linear
   program?
5. The program's service promise is stated as results within 24 hours of a specimen reaching
   a laboratory. A school's promise to its parents is results before the next school day.
   These are different promises. Which one should constrain the network design, and what does
   the difference cost?

---

## Sources

[^1]: University of Illinois System, "SHIELD." https://www.uillinois.edu/shield (accessed September 14, 2026).

[^2]: "SHIELD Illinois Establishes 7th COVID-Test Laboratory at Rosalind Franklin University Innovation and Research Park," PR Newswire, August 3, 2021. https://www.prnewswire.com/news-releases/shield-illinois-establishes-7th-covid-test-laboratory-at-rosalind-franklin-university-innovation-and-research-park-301347430.html

[^3]: "Shield Illinois," Wikipedia. https://en.wikipedia.org/wiki/Shield_Illinois (accessed September 14, 2026). The Depot, the funnel sites, the forty-vehicle fleet, the 80,000-square-mile courier coverage, the twelve laboratories, the 853 districts and 1.9 million students, and the 7.2 million assays are reported there. This is a secondary source and the figures are not independently verified.

All costs, capacities, volumes, and distances in §7 are constructed for teaching and are not
SHIELD Illinois data. The model and its numerical results are reproducible from
`shield_network.py`.

*Draft 1, September 14, 2026.*
