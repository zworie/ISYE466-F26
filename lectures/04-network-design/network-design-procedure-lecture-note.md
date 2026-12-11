# From Models to a Network Design Study

*ISYE 466/566 · Analysis and Design of Supply Chain Systems · Lecture note*

> **Learning objective.** Explain how the regional configuration model, the gravity location
> model, and the plant location and demand allocation models combine into a single network
> design procedure, state what each passes to the next, and identify where the sequential
> procedure can miss the jointly optimal network.
>
> **Maps to Chopra (8th ed.).** Ch. 4, Learning Objectives 4.3 and 4.5–4.7. Forward link:
> Ch. 5 (evaluating designs under uncertainty).
>
> **AI use.** Permitted without restriction for this note. Companion exercise:
> `tallgrass-linked-network-design-exercise.md`.

*This lecture note was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## 1. The problem

The models of Chapter 4 are taught one at a time, each on its own example: SunOil for the
regional configuration, Steel Appliances for the gravity model, TelecomOne and HighOptic for
demand allocation and plant location. A firm does not face three problems. It faces one: which
facilities to operate, where, at what capacity, and serving which markets. The models are
components of a procedure for answering that single question, and each is useful only for the
part of the question it is built to answer.

The reason for decomposing at all is scale. A model that simultaneously chose among every
industrial site in North America, every capacity level, and every assignment of customers to
facilities would be large, data-hungry, and in most of its search space pointless, since the
great majority of sites are eliminated by facts that require no optimization. Decomposition
spends modeling effort where the decision is actually contested.

## 2. The four phases

Chopra organizes network design into four phases.

| Phase | Decision | Principal inputs |
|---|---|---|
| I. Supply chain strategy and design | Stages performed in-house or outsourced; the responsiveness the network must deliver | Competitive strategy, implied uncertainty (Ch. 2), the drivers (Ch. 3) |
| II. Regional facility configuration | Regions that host facilities; their role and approximate capacity | Regional demand forecasts, fixed and variable costs, scale economies, tariffs, regional risk |
| III. Desirable potential sites | A shortlist of sites within each chosen region | Hard infrastructure (transport access, utilities, available land) and soft infrastructure (labor, community, incentives) |
| IV. Location choices and market allocation | Sites opened, capacity at each, markets served by each | Site-specific fixed and variable costs, market-level demand, service requirements |

Phase I is qualitative and is treated in the distribution network reading. Phases II–IV are
where the optimization models sit.

## 3. What passes between phases

The phases form a funnel. The output of each is the input of the next, and the level of
geographic detail rises as the number of alternatives falls.

| Phase | Model | Receives | Returns |
|---|---|---|---|
| II | Capacitated plant location, regional data | Demand and cost by region; candidate capacity levels | The regions that host facilities, their capacity, and the regional flows |
| III | Gravity location, then screening | The flows assigned to one region's facility; coordinates of its suppliers and markets | A transport-cost-minimizing point; a shortlist of real sites near it that pass infrastructure screening |
| IV | Capacitated plant location, site data; demand allocation | Shortlisted sites, existing facilities, market-level demand and costs | Sites opened or closed, capacity, and the allocation of each market |

Two features of this chain matter. First, the gravity model is run *per region*, on flows that
Phase II has already fixed. It cannot be run first, because its weights are the quantities a
facility will ship and receive, and those quantities do not exist until the regional
configuration assigns them. Second, the gravity model does not choose a site. It returns a
point that may be a field or a lake. Screening converts the point into candidates, and Phase IV
chooses among the candidates.

## 4. The two roles of demand allocation

The demand allocation model is the transportation problem: with the set of open facilities
fixed, send each market's demand from the facilities at least cost without exceeding capacity.
It appears twice in a network design study.

**As the baseline.** Before any redesign is considered, the allocation model is run on the
current network. Its result is the best cost the existing facilities can achieve. Every
proposed design is measured against this figure rather than against the firm's actual cost,
which also contains inefficiencies of operation that a redesign does not remove. A redesign
that beats actual cost but not the optimized baseline has improved operations, not the network.

**As the inner problem of plant location.** With the course index convention — $i$ sites,
$j$ markets, $\ell$ capacity options — the capacitated plant location model is

$$\min \ \sum_{i}\sum_{\ell} f_{i\ell}\,y_{i\ell} + \sum_{i}\sum_{j} c_{ij}\,x_{ij}
\quad \text{s.t.} \quad \sum_i x_{ij} = D_j \ \forall j, \qquad
\sum_j x_{ij} \le \sum_\ell K_{i\ell}\,y_{i\ell} \ \forall i, \qquad
\sum_\ell y_{i\ell} \le 1 \ \forall i.$$

Fix the binary vector $y$ at any value $\bar y$. The fixed-cost term becomes a constant, the
capacity right-hand sides become constants, and what remains is exactly the demand allocation
LP. The location model is therefore a choice of $\bar y$ followed by an allocation, and a
branch-and-bound solver can be read as a search over values of $\bar y$ that solves one
allocation problem at each node it evaluates. This is also why allocation, unlike location,
is re-solved routinely in operation: once facilities exist, only the inner problem remains.

## 5. What practice adds

The textbook sequence is the core of a study, not the whole of one. Four further steps are
standard in industrial practice; they are summarized here, not taken from Chopra.

1. **Baseline validation.** The model of the current network is calibrated until its cost
   reproduces the firm's actual logistics and production cost to within a few percent. Until
   it does, the cost data are suspect and no scenario result is credible.
2. **Aggregation.** Customers are clustered into demand zones and products into families.
   Aggregation keeps the mixed-integer model tractable; its cost is that intra-zone distances
   and product differences disappear, and the regional model of Phase II is the most
   aggregated model of all.
3. **Scenarios.** A network lasts for decades and is designed against a forecast that will be
   wrong. The model is solved under several demand, cost, and disruption scenarios, and the
   design chosen is the one that performs acceptably across them, which need not be optimal
   in any. Chapter 5 develops this formally.
4. **Iteration.** The funnel is not strictly one-directional. When Phase IV finds that no
   shortlisted site is competitive, or that an existing facility dominates every new one, the
   study returns to Phase II or III with revised assumptions.

## 6. The procedure at industrial scale

The best-documented account of this procedure in a single firm is Procter & Gamble's North
American product supply study of the early 1990s (Camm et al., 1997). The study combined
integer programming and network optimization models with a geographic information system and
with managerial judgment applied to the model output. It reduced the number of North American
plants by almost 20 percent and is reported to have saved over \$200 million in pretax cost per
year. The role of the geographic information system corresponds to Phase III: it made the
spatial consequences of each alternative visible to the managers who had to accept them.

Two further accounts show the same components at global scale. Arntzen et al. (1995) describe
a global mixed-integer model at Digital Equipment Corporation that set plant roles, capacity,
and flows under tariffs and duty drawback. Fleischmann, Ferber, and Henrich (2006) describe
multi-period planning of BMW's global production network, in which the allocation of products
to plants and the capacity of each plant are decided together over a planning horizon.

## 7. Where the sequence can fail

Solving the phases in sequence is a heuristic. Each phase optimizes with information the next
phase refines, and three losses follow.

- **Regional aggregation.** The Phase II model measures distance between region centroids. A
  site near a regional boundary may serve a neighboring region more cheaply than the centroid
  suggests, and the regional result can understate or overstate the cost of the network that
  is eventually built.
- **The gravity model ignores everything but transportation.** It contains no fixed cost, no
  site-specific production cost, and no capacity. The site nearest the gravity point is
  therefore not necessarily the best site, and an existing facility well away from the
  gravity point may dominate every new candidate because its fixed cost is lower.
- **Screening is irreversible.** A site eliminated in Phase III is never priced in Phase IV.
  Screening thresholds should be set on true requirements, not on convenience.

The remedy is not to abandon decomposition but to close the loop: carry existing facilities
into Phase IV as candidates that may be kept or closed, include more than the minimum number of
shortlisted sites, and compare the Phase IV result with the Phase II estimate. A large gap
between the two is a signal that the aggregation in Phase II was too coarse. The companion
exercise exhibits both the second and the third of these effects on a single dataset.

---

## References

Arntzen, B. C., Brown, G. G., Harrison, T. P., & Trafton, L. L. (1995). Global supply chain
management at Digital Equipment Corporation. *Interfaces, 25*(1), 69–93.

Camm, J. D., Chorman, T. E., Dill, F. A., Evans, J. R., Sweeney, D. J., & Wegryn, G. W. (1997).
Blending OR/MS, judgment, and GIS: Restructuring P&G's supply chain. *Interfaces, 27*(1),
128–142.

Chopra, S. (2026). *Supply chain management: Strategy, planning, and operation* (8th ed.).
Pearson.

Fleischmann, B., Ferber, S., & Henrich, P. (2006). Strategic planning of BMW's global
production network. *Interfaces, 36*(3), 194–208.
