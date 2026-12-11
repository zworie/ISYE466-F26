# ISYE 466/566: Analysis and Design of Supply Chain Systems — Lecture Notes

## Review of Optimization Modeling and the Linear-Programming Solver

**Northern Illinois University — Department of Industrial & Systems Engineering** | Fall 2026

**Instructor:** Dr. Ziteng Wang | **Reading:** none — these notes are the reading. | **Companion:** `ISYE466-566_S5_Lab_AMPL_Solving_Sensitivity.ipynb`

**Learning objective.** Translate a supply-chain decision into a linear optimization model, solve it in Google Colab with AMPL, and read the full solver output — plan, binding constraints, shadow prices, reduced costs, and the ranges over which each holds — to answer a management question the plan alone cannot answer.

**Where this maps in the course.** These two sessions are a toolkit review, not a Chopra chapter. The five model families return throughout the term: capacity and product mix in aggregate planning (Chopra 7–8), least-cost input blends in sourcing (Chapter 14), workforce covering in aggregate planning (Chapter 7), the multi-period production–inventory plan in aggregate planning and sales-and-operations planning (Chapters 7–8), and the transportation model in network design and transportation (Chapters 4 and 13).

*These notes were prepared with the assistance of Claude (Anthropic). The five worked problems are original, instructor-constructed examples written in a supply-chain style; they are not drawn from Chopra. The instructor is responsible for all content and any errors. Every reported figure was computed with a solver, not asserted.*

---

## 1  Why a Supply-Chain Course Reviews Linear Optimization

Supply-chain design is a sequence of decisions made under scarce capacity: how much to make and when, where to source inputs, how to staff a facility, how much inventory to carry across a season, and how to move product through a distribution network. Each of these is a decision about *how much* of several competing activities to choose, subject to limits, at least cost or greatest margin. That is exactly the shape of a **linear optimization model** — a *linear program*, or LP — and it is why the analytical spine of this course is optimization before it is anything else.

A model is an LP when three conditions hold: the objective is a weighted sum of the decision variables; every constraint is a weighted sum of the decision variables compared to a number by $\le$, $=$, or $\ge$; and the variables can take any value in a continuous range. That is a narrow definition, and three properties justify beginning there.

**Linear models scale to a real network.** A modern solver handles a linear program with hundreds of thousands of variables in seconds, without tuning. The distribution-network and aggregate-planning models later in this course are large, and it is the linear structure that keeps them solvable.

**Linear models report more than the answer.** The second half of these notes covers the sensitivity report: what one more unit of capacity is worth, which constraint is holding the plan back, how far a cost can drift before the plan changes. That report is a by-product of the linear structure, and to a supply-chain manager deciding whether to authorize overtime, accept a rush order, or expand a facility, it is often worth more than the plan itself.

**Linearity is the vocabulary the rest of the course is built on.** Network-design models with facility-open decisions (Chapter 4–5) are linear models with some variables restricted to whole numbers; the transportation and aggregate-planning models are linear directly.

This review assumes you have seen linear programming in prior operations-research coursework. It moves quickly through formulation and spends its weight on reading solver output, because that is the skill the rest of the semester leans on.

---

## 2  Formulation in Three Questions

The mathematics of formulation is arithmetic; the difficulty is the translation from a paragraph a planner wrote to a model a solver can read. Three questions, asked in this order, on every problem:

> **1. What do I get to choose?** → decision variables
> **2. What am I trying to make large or small?** → objective function
> **3. What is off limits?** → constraints

**Variables are defined in words before they appear in mathematics.** A complete definition names three things — the quantity, the time period, and the unit of measure:

> $x_1$ = units of the mounting bracket produced **next week**, in **units**

A missing part corrupts the constraints in a way that is nearly impossible to locate later, and an undefined variable is the most reliable place to catch an AI-generated formulation: asked to model a staffing problem, an AI tool will produce $x_i$ without ever saying whether it counts *people working shift $i$* or *shifts worked by person $i$* — different models with different answers.

**Units constrain the constraints.** Every term inside one constraint carries the same unit. If the left side accumulates hours, the right side is hours; dollars cannot be added to pounds. Checking units takes thirty seconds and catches a large fraction of all formulation errors.

**Decision variable versus parameter.** A quantity that can be looked up, requested from someone, or read from a spreadsheet is a *parameter*, known before the solver runs. A quantity that exists only after somebody decides is a *decision variable*, unknown until the solver runs. This distinction causes the most trouble under time pressure.

### 2.1  Notation, briefly

Two products can be called $x$ and $y$; forty cannot. Write $x_j$ for $j \in P$, where the subscript $j$ is an **index** — a label — and $P$ is the **index set** it runs over. Summation is shorthand for addition over the set:

$$\sum_{j \in P} c_j x_j \;=\; c_1 x_1 + c_2 x_2 + \cdots$$

If $c_j$ is the margin per unit of product $j$ and $x_j$ the quantity produced, the sum is total margin. A constraint written with one index summed away and one left **free** is not one constraint but one copy per value of the free index:

$$\sum_{j \in J} x_{ij} \le s_i \qquad \text{for all } i \in I$$

is one capacity constraint *per plant $i$*. Reading that correctly — "for each plant, total shipped out is at most its supply" — is most of what reading a formulation means.

### 2.2  What "linear" assumes

Four assumptions, each of which fails somewhere; naming which one broke is how a model that produced an unacceptable plan gets diagnosed. **Proportionality**: doubling a decision doubles its contribution — fails under quantity discounts, learning curves, and fixed setup costs. **Additivity**: contributions add with no interaction — fails in sequence-dependent changeovers. **Divisibility**: fractional answers are meaningful — fine for pounds of an input, not for 2.4 warehouses or 22.33 workers. **Certainty**: every parameter is known — margins, yields, and demands are estimates. A failed assumption is not a reason to abandon the LP; it is a reason to state the assumption, solve the model, and say in which direction reality bends the answer.

---

## 3  Five Supply-Chain Model Families

The rest of these notes is five worked models. They are five recurring *shapes*; once the shapes are familiar, most supply-chain problems declare which one they are within a paragraph. Each is built below with data, and every reported figure was computed.

| # | Family | The decision | The signature constraint | Returns in |
|---|---|---|---|---|
| 1 | Resource allocation / product mix | How much of each product to make | $\le$ on a shared resource | Aggregate planning (Ch 7–8) |
| 2 | Blending / sourcing | What proportions to combine inputs in | Composition spec, plus a batch total | Sourcing (Ch 14) |
| 3 | Covering | How many of a resource to schedule | $\ge$ on a requirement, with overlap | Aggregate planning (Ch 7) |
| 4 | Multi-period planning | How much to do in each period | An $=$ balance linking period to period | Aggregate planning / S&OP (Ch 7–8) |
| 5 | Transportation | How much to move between locations | Supply out, demand in, on two indices | Network design, transportation (Ch 4, 13) |

---

### 3.1  Model 1 — Resource Allocation: What Should the Supplier Make?

**The situation.** Kishwaukee Fabrication is a contract metal shop and a Tier-1 supplier to several OEMs. It makes three products — a **mounting bracket**, a **pump housing**, and a **drive frame** — each of which passes through machining, welding, and inspection in different proportions. Capacity is fixed for the coming week; the shop cannot hire a welder by Tuesday. One OEM holds a standing agreement for at least 120 brackets a week. The plant manager wants next week's most profitable schedule. This is the supply side of an aggregate-planning problem, at one facility over one period.

| Product | Contribution margin | Machining (h/unit) | Welding (h/unit) | Inspection (h/unit) |
|---|---|---|---|---|
| Mounting bracket | \$20 | 0.5 | 0.2 | 0.1 |
| Pump housing | \$42 | 0.8 | 0.6 | 0.2 |
| Drive frame | \$90 | 2.0 | 1.0 | 0.5 |
| **Available this week** | | **340 h** | **190 h** | **80 h** |

**Decisions.** $x_1, x_2, x_3$ = units of bracket, housing, and frame produced next week.

**Objective.** Total contribution margin per week: $\max\; 20x_1 + 42x_2 + 90x_3$.

**Constraints.** One per department — hours consumed cannot exceed hours available — plus the contract floor:

$$
\begin{aligned}
0.5x_1 + 0.8x_2 + 2.0x_3 &\le 340 &&\text{(machining, h)}\\
0.2x_1 + 0.6x_2 + 1.0x_3 &\le 190 &&\text{(welding, h)}\\
0.1x_1 + 0.2x_2 + 0.5x_3 &\le 80 &&\text{(inspection, h)}\\
x_1 &\ge 120 &&\text{(OEM contract, units)}\\
x_1,\, x_2,\, x_3 &\ge 0
\end{aligned}
$$

**In general form**, with products $P$ and resources $R$, margin $c_j$, usage $a_{rj}$, and availability $b_r$:

$$\max \sum_{j \in P} c_j x_j \quad \text{s.t.} \quad \sum_{j \in P} a_{rj} x_j \le b_r \;\; \forall r \in R, \qquad x_j \ge 0 \;\; \forall j \in P.$$

Three products and three resources, or three hundred: the formulation does not change.

**The answer** (computed): make **200** brackets, **150** housings, and **60** frames, for **\$15,700** a week.

**Margin per unit is the wrong ranking.** The optimal plan is not "make the highest-margin product." Drive frames earn \$90 each, four and a half times a bracket, yet the model makes only 60 of them. Per *inspection hour* — the scarcest resource in the shop — a frame returns \$180 and a bracket \$200. No amount of experience makes the correct ranking obvious when three resources compete at once, which is the argument for the method.

---

### 3.2  Model 2 — Blending / Sourcing: What Inputs, in What Proportion, at Least Cost?

**The situation.** Prairie Alloy Works pours a 1,000-pound batch of bearing bronze. Its procurement group can charge the furnace from four inputs: two grades of purchased scrap, and pure copper and pure tin ingot to trim the chemistry. The finished batch must analyze between 86% and 89% copper and at least 9% tin. Scrap is cheap and variable in composition; ingot is expensive and exact. The question — least-cost input mix that meets a specification — is a **sourcing** decision, and blending is its canonical model.

| Input | Cost (\$/lb) | Copper | Tin | Available (lb) |
|---|---|---|---|---|
| Copper scrap | 2.90 | 92% | 5% | 600 |
| Bronze scrap | 2.40 | 84% | 10% | 700 |
| Pure copper | 4.10 | 100% | 0% | unlimited |
| Pure tin | 9.50 | 0% | 100% | unlimited |

**Decisions.** $x_j$ = pounds of input $j$ charged into this batch.

**Objective.** Total charge cost: $\min\; 2.90x_1 + 2.40x_2 + 4.10x_3 + 9.50x_4$.

**Constraints.** A blending model always carries a **batch-size** constraint, and it is an *equality* — the batch is exactly 1,000 pounds. Then the **composition** constraints; 86% of a 1,000-pound batch is 860 pounds of copper:

$$
\begin{aligned}
x_1 + x_2 + x_3 + x_4 &= 1000 &&\text{(batch, lb)}\\
0.92x_1 + 0.84x_2 + 1.00x_3 &\ge 860 &&\text{(copper} \ge 86\%\text{, lb)}\\
0.92x_1 + 0.84x_2 + 1.00x_3 &\le 890 &&\text{(copper} \le 89\%\text{, lb)}\\
0.05x_1 + 0.10x_2 + 1.00x_4 &\ge 90 &&\text{(tin} \ge 9\%\text{, lb)}\\
x_1 \le 600,\quad x_2 &\le 700 &&\text{(scrap availability, lb)}\\
x_1,\, x_2,\, x_3,\, x_4 &\ge 0
\end{aligned}
$$

**Write the ratio first, then clear it.** A specification is naturally a *ratio* — "copper is at least 86% of the batch" is $(0.92x_1 + 0.84x_2 + 1.00x_3)/(x_1+x_2+x_3+x_4) \ge 0.86$ — and a ratio of variables is **not linear**. Multiplying through by the (positive) denominator makes it linear. Here the batch is fixed at 1,000, so the right side is simply 860 and the step is invisible; when the batch size is itself a decision, the denominator must be cleared explicitly. AI-drafted blending models fail here more often than anywhere else, comparing a pound count to a percentage.

**The answer** (computed): **320.0 lb** copper scrap, **673.3 lb** bronze scrap, **0 lb** pure copper, **6.7 lb** pure tin, at **\$2,607.33**. The plan buys no pure copper at all — §6.2 explains at what price it would.

---

### 3.3  Model 3 — Covering: How Many Associates, Starting When?

**The situation.** A regional distribution center runs its inbound dock around the clock. Staffing requirements vary sharply by time of day; dock associates work eight-hour shifts — two consecutive four-hour blocks — starting at one of six times. Because the day wraps, the crew starting at 2:00 a.m. covers the 2:00–6:00 a.m. and 6:00–10:00 a.m. blocks. Night shifts carry a pay differential. The operations manager wants the cheapest weekly staffing plan that never leaves the dock short. This is workforce planning, the labor half of aggregate planning.

| Block | Hours | Associates required | Weekly cost per associate starting here |
|---|---|---|---|
| 1 | 6 a.m. – 10 a.m. | 8 | \$160 |
| 2 | 10 a.m. – 2 p.m. | 12 | \$160 |
| 3 | 2 p.m. – 6 p.m. | 15 | \$170 |
| 4 | 6 p.m. – 10 p.m. | 10 | \$185 |
| 5 | 10 p.m. – 2 a.m. | 6 | \$200 |
| 6 | 2 a.m. – 6 a.m. | 4 | \$200 |

**Decisions.** The natural choice — "how many people are on the dock during block $j$" — is a *consequence*, not a choice: the manager schedules **shift starts**, and presence follows. So $s_k$ = number of associates whose shift **starts** at block $k$, for $k = 1, \dots, 6$.

**Objective.** Weekly labor cost: $\min \sum_{k=1}^{6} w_k s_k$, with $w = (160, 160, 170, 185, 200, 200)$.

**Constraints.** Block $j$ is staffed by the crew that started at block $j$ and the crew that started at block $j-1$ and is still there. The requirement is a floor, so the sense is $\ge$, and the day wraps ($s_0 \equiv s_6$):

$$s_{j-1} + s_j \ge r_j \qquad \text{for } j = 1, \dots, 6, \quad s_0 \equiv s_6.$$

**The signature of this family is the overlap.** In an allocation model each constraint owns a distinct resource; in a covering model the same decision appears in several constraints, because one hire covers more than one period. Hiring for the 2 p.m. peak also staffs the 6 p.m. block, so the peak and evening requirements are not two separate hiring decisions.

**The answer** (computed): **8, 7, 8, 2, 4, 0** associates starting at blocks 1–6; **29** associates, **\$4,930** a week. Five blocks are covered exactly; block 2 is staffed 15 against a requirement of 12, because the eight associates needed at 6 a.m. are still on the clock at 10 a.m. The overcoverage is structural, not an oversight. Here every value came out whole, which is luck — change the requirements and the same model could report 22.33 associates, and rounding a covering plan up is always feasible but frequently not optimal.

---

### 3.4  Model 4 — Multi-Period Planning: How Much, and When?

**The situation.** A consumer-goods plant builds one product against a seasonal demand forecast for the next four months — the core aggregate-planning problem. Regular-time capacity is 600 units a month at \$20 a unit; overtime adds up to 200 more at \$28. Units produced early and not shipped sit in inventory at \$3 per unit per month. There are 100 units on hand today, and the plant has committed to finish the horizon with at least 50 in stock. Demand is 400, 700, 900, and 500.

| | Month 1 | Month 2 | Month 3 | Month 4 |
|---|---|---|---|---|
| Demand (units) | 400 | 700 | 900 | 500 |
| Regular capacity | 600 | 600 | 600 | 600 |
| Overtime capacity | 200 | 200 | 200 | 200 |

Month 3 demands 900 against a regular capacity of 600. The plant can cover the gap with overtime in month 3, or by building ahead in months 1–2 and carrying the units. Overtime costs \$8 a unit extra; carrying costs \$3 a unit per month. That trade-off is the problem, and it cannot be settled one month at a time.

**Decisions**, indexed by $t \in T = \{1,2,3,4\}$: $R_t$ = regular-time units, $O_t$ = overtime units, $I_t$ = units in inventory at the **end** of month $t$. $I_t$ is the new element — a decision variable even though nobody sets it directly, since inventory is whatever production and demand leave behind. Declaring it a variable is what links one month to the next.

**Objective.** $\min \sum_{t \in T} (20 R_t + 28 O_t + 3 I_t)$.

**Constraints.** The **inventory-balance** equation is the signature of this family, and it reads as a sentence: *what you had, plus what you made, minus what you shipped, is what you have left.*

$$I_{t-1} + R_t + O_t - D_t = I_t \qquad \forall t \in T, \quad I_0 = 100.$$

It is an **equality**. Written $\le$, the month may end holding more than it started with and made — the model manufactures units from nothing and returns a fiction that solves cleanly (§8.3). Then $R_t \le 600$, $O_t \le 200$, $I_4 \ge 50$, and $R_t, O_t, I_t \ge 0$. The non-negativity on $I_t$ is what forbids backorders; a business that allows backlog needs a different model splitting $I_t$ into a positive stock variable and a positive shortage variable.

**The answer** (computed; total cost **\$51,450**):

| | Month 1 | Month 2 | Month 3 | Month 4 |
|---|---|---|---|---|
| Regular production | 600 | 600 | 600 | 550 |
| Overtime production | 0 | 0 | **100** | 0 |
| Ending inventory | 300 | 200 | 0 | 50 |

Months 1 and 2 run at capacity even though demand does not require it, building 300 units of stock that is drawn down through month 3 — which still needs 100 units of overtime, because building ahead was not enough by itself against a capped regular capacity. The model located a crossover that depends on four numbers no planner holds in mind simultaneously: the overtime premium, the holding rate, the capacity, and the demand shape. Add a product index and this becomes multi-product planning; add a plant index and it becomes a supply-chain plan. The balance constraint is the same sentence every time.

---

### 3.5  Model 5 — Transportation: What Moves From Where?

**The situation.** A manufacturer ships a single commodity from three plants to four distribution centers. Plant capacities and center requirements are known for the month, and the freight cost per unit depends on the lane. Total supply equals total demand. What is the cheapest shipping plan? This is the transportation model at the heart of Chapters 4 and 13.

| Cost (\$/unit) | DC 1 | DC 2 | DC 3 | DC 4 | **Supply** |
|---|---|---|---|---|---|
| **Plant 1** | 4 | 6 | 9 | 5 | **300** |
| **Plant 2** | 7 | 3 | 5 | 8 | **500** |
| **Plant 3** | 6 | 8 | 4 | 3 | **400** |
| **Demand** | **250** | **350** | **300** | **300** | 1,200 |

**Decisions.** One quantity for every lane, which is what the second index is for: $x_{ij}$ = units shipped from plant $i$ to DC $j$ this month. Three plants times four centers is twelve variables.

**Objective.** Total freight cost: $\min \sum_{i \in I} \sum_{j \in J} c_{ij} x_{ij}$.

**Constraints.** Two families; the free index tells you how many constraints each produces:

$$
\begin{aligned}
\sum_{j \in J} x_{ij} &\le s_i && \forall i \in I \quad \text{(one per plant: don't ship more than it has)}\\
\sum_{i \in I} x_{ij} &\ge d_j && \forall j \in J \quad \text{(one per center: every center gets what it needs)}\\
x_{ij} &\ge 0 && \forall i \in I,\, j \in J
\end{aligned}
$$

The summed index is the one being added across; the free index is the one copies are made for. Reversing the two is the most common error in this family, and the check is mechanical: name the constraint out loud.

**The answer** (computed; total freight **\$4,400**):

| Units shipped | DC 1 | DC 2 | DC 3 | DC 4 |
|---|---|---|---|---|
| Plant 1 | **250** | 0 | 0 | **50** |
| Plant 2 | 0 | **350** | **150** | 0 |
| Plant 3 | 0 | 0 | **150** | **250** |

Plant 2 has the cheapest lane into DC 3 at \$5, yet DC 3's requirement is split with plant 3 at \$4, because plant 3's capacity is also wanted at DC 4, where it holds the cheapest lane in the table. Cheapest-lane-first is not the optimal plan, for the same reason highest-margin-first was not in §3.1. **Integrality comes free here**: every shipment came out whole, and nothing in the formulation asked for it — transportation and network models return integer solutions automatically when supplies and demands are integers.

---

## 4  Reading Solver Output in Order

A linear-programming solver returns four things: a **status** (whether a best plan exists at all), the **objective value**, the **variable values** (the plan), and **sensitivity information** (how the answer responds to changes in the inputs). The first three answer the question that was asked; the fourth answers the questions that were not, and it is the reason a linear model is worth building rather than a spreadsheet of scenarios. Nothing in the rest of these notes requires new mathematics — the whole of it is reading.

Output is read in a fixed order, and skipping ahead is the most common way to reach a confident wrong answer.

**First, the status.** A solver that fails still leaves numbers in the variables. Those numbers are residue from an abandoned search and mean nothing. Reading them is the single most expensive mistake available.

**Second, the objective value.** One number, checked against a rough expectation formed before the run. An objective ten times larger than anticipated indicates a units error or a missing constraint, not a discovery.

**Third, the plan.** The variable values, checked against the definitions in words. A negative quantity where none should exist, or a product not made at all, is a question to ask.

**Fourth, what is tight.** Which constraints have no room left — what is actually limiting the operation, which is rarely what the people in the room believe it is.

**Fifth, what each tight constraint is worth.** The shadow prices — the output a manager can act on.

---

## 5  Binding Constraints, Slack, and Surplus

A constraint is **binding** at a solution when it is satisfied with no room left, and **non-binding** when there is room to spare. The room has a name that depends on the direction: for $\sum a_j x_j \le b$ it is **slack** ($b - \sum a_j x_j$, unused capacity); for $\sum a_j x_j \ge b$ it is **surplus** (a requirement exceeded). Both are zero exactly when the constraint binds.

The binding constraints are the ones responsible for the answer. Deleting every non-binding constraint changes nothing about the solution; deleting a binding one usually changes both the plan and the objective. A facility's problem is not the sum of its limits — it is the two or three limits that happen to be tight. In Model 1, all three departments bind and the OEM contract floor does not:

| Constraint | Available | Used | Slack / surplus | Status |
|---|---|---|---|---|
| Machining | 340 h | 340 h | 0 | binding |
| Welding | 190 h | 190 h | 0 | binding |
| Inspection | 80 h | 80 h | 0 | binding |
| Bracket contract ($\ge 120$) | 120 units | 200 units | 80 surplus | not binding |

The contract requiring at least 120 brackets is not costing the plant anything, because the profitable plan makes 200 of them regardless. Whether that contract is a burden is a live question in most shops, and the model has just answered it: it is not.

*Usually*, not always. A constraint can bind and still do no work, because another constraint holds the plan at the same point. §6.1 returns to this — it is why "binding" and "responsible for the answer" are not quite synonyms.

---

## 6  Sensitivity Analysis: The Five Models, Read

### 6.1  Shadow prices and the ranking that reverses (Model 1)

The **shadow price** (dual value) of a constraint is the rate at which the optimal objective changes per unit increase in that constraint's right-hand side. Three things follow from the definition. It is a **rate, not a total** — dollars per hour, per pound, per unit of demand — and reporting it without its denominator is the error that converts a correct number into a wrong recommendation. A **non-binding constraint has a shadow price of zero**. And it is a **marginal value, not a market price**: what one more unit is worth *inside this model*, which is the number a capital request compares against what the unit costs to buy.

A note on signs: a solver reports the shadow price as the signed rate of change of the objective per unit increase in the right-hand side, so the sign follows from the model. In a maximization, a capacity row carrying $+20$ means one more hour adds \$20; in a minimization, a supply row carrying $-1$ means one more unit available *reduces* cost by \$1. These notes report the business quantity ("worth \$20 an hour"); the notebook prints the signed rate. They are the same number.

For Model 1:

| Department | Shadow price | Allowable range | Reading |
|---|---|---|---|
| Machining | \$20/h | 332 h – 370 h | One more machining hour raises weekly margin by \$20 |
| Welding | \$30/h | 160 h – 220 h | One more welding hour raises weekly margin by \$30 |
| Inspection | \$40/h | 75.7 h – **82 h** | One more inspection hour raises margin by \$40 — but only up to 82 hours |
| Bracket contract | \$0/unit | — | Not binding; relaxing it changes nothing |

A shadow price is valid only over an interval of right-hand-side values, the **allowable range**, because the rate holds only while the same set of constraints is binding. Inspection capacity is worth \$40 an hour *for two hours*: the 81st and 82nd hours earn \$40 each, the 83rd earns nothing, because by then brackets have fallen to the contractual floor of 120 and the plan can shift no further toward frames.

This produces the central lesson of sensitivity analysis. Kishwaukee is offered **20 additional hours in one department of its choosing**. The shadow prices rank inspection first. Re-solving tells the truth:

| Department | Shadow price | Predicted value of 20 h | **Actual value of 20 h** |
|---|---|---|---|
| Machining | \$20/h | \$400 | **\$400** |
| Welding | \$30/h | \$600 | **\$600** |
| Inspection | \$40/h | \$800 | **\$80** |

The ranking inverts. Welding is the correct choice and inspection the worst, because inspection's allowable increase is two hours and the remaining eighteen are worthless. A shadow price answers "what is one more unit worth," not "what are twenty more units worth," and purchasing, capital, and overtime decisions are almost never about one unit.

> **The practical rule:** a shadow price multiplied by a quantity is a valid estimate only while that quantity stays inside the allowable increase. Beyond it, re-solve.

### 6.2  Reduced cost as the price at which a decision changes (Model 2)

A shadow price describes a constraint; a **reduced cost** describes a variable, and it is reported for variables the plan sets to zero. It is the amount by which a variable's objective coefficient must **improve** (fall, in a minimization) before the variable becomes worth using. In Model 2 the optimal charge uses no pure copper, which carries a reduced cost of **\$0.70/lb** against a price of \$4.10. The reading: pure copper enters the charge at \$3.40 a pound or below, and not before. A supplier offering a 10% discount — to \$3.69 — is offering nothing the metallurgist can use. Re-solving confirms it, and shows that at exactly \$3.40 the two charges tie and either may be reported; the plan changes strictly beyond it. A reduced cost converts a purchasing conversation into a single number — the price at which the answer changes — which is more useful to a buyer than the plan is.

The two specification floors (copper $\ge 860$, tin $\ge 90$) bind and the copper ceiling does not, so the cheapest legal blend sits against the *bottom* of the copper band. Neither scrap runs out — both availability constraints have slack and shadow prices of zero — so negotiating a larger scrap allocation is worth nothing at current prices. One caution specific to blending: because both specifications are stated as percentages of the batch, enlarging the batch scales the requirements with it, and a shadow price on the batch constraint does not carry its usual isolated meaning. Where a constraint's right-hand side also appears inside other constraints, the honest instrument is a re-solve, not a dual.

### 6.3  A shadow price is one-sided (Model 3)

The covering model's shadow prices are **coupled**, because one decision appears in several constraints:

| Block | Requirement | Coverage | Shadow price |
|---|---|---|---|
| 1 (6 a.m.) | 8 | 8 | \$160 |
| 2 (10 a.m.) | 12 | **15** | **\$0** |
| 3 (2 p.m.) | 15 | 15 | \$160 |
| 4 (6 p.m.) | 10 | 10 | \$10 |
| 5 (10 p.m.) | 6 | 6 | \$175 |
| 6 (2 a.m.) | 4 | 4 | \$25 |

Block 2 is covered 15 against a requirement of 12, and its shadow price is zero: relaxing a requirement already exceeded saves nothing. The interesting entries are blocks 4 and 6, where a required associate costs \$10 and \$25 while the same requirement costs \$160 elsewhere. Those blocks are covered exactly, so the difference is not spare capacity — it is that the schedule can **rearrange**. Requiring one more associate at 6 p.m. does not add a hire; it moves one from a 10 a.m. start to a 2 p.m. start, paid for out of block 2's three units of overcoverage, and the extra \$10 is the difference in what those two shifts cost. A requirement is cheap exactly where the schedule has somewhere to shift work from.

This is the general point that **a shadow price is one-sided**: a constraint can bind and carry a shadow price of zero, and the two directions can cost different amounts. Where two constraints hold the plan at the same point, moving one outward is free and moving it inward is not; the solver reports one of the two rates. The check is mechanical and costs one re-solve: change the right-hand side by one unit *in the direction of interest* and read the objective. Where a reported shadow price and a re-solve disagree, the re-solve is correct. Nobody starts a shift at 2 a.m., and that start has a reduced cost of **\$15** — it would have to fall from \$200 to \$185 a week before the schedule used it.

### 6.4  Duals that price time (Model 4)

The multi-period model repays sensitivity analysis more than any of the others, because its constraints are equalities linking one period to the next and their duals **price time**. The shadow price on the month-$t$ balance is the cost of serving one more unit of demand in month $t$:

| | Month 1 | Month 2 | Month 3 | Month 4 |
|---|---|---|---|---|
| Marginal cost of one more unit of demand | \$22 | \$25 | \$28 | \$20 |
| Value of one more unit of regular capacity | \$2 | \$5 | \$8 | \$0 |

A rush order is priced differently depending on when it lands, and only month 4 costs the \$20 regular rate. A month-3 unit costs \$28, the overtime rate, because month 3 is already on overtime. A month-1 unit costs \$22, and the arithmetic is worth following: month 1 is at capacity, so the unit comes out of the stock month 3 was counting on; month 3 replaces it on overtime at \$28; and two months of holding at \$3 are no longer incurred — $28 - 6 = 22$. **The cost of a month-1 order is set in month 3.** Quoting the \$20 unit cost on any of these orders sells it below cost.

Regular capacity is worth four times as much in month 3 (\$8) as in month 1 (\$2) and nothing in month 4 — a capacity project justified on an annual average would be justified on a number that describes no month in the horizon. The **closing commitment** to end month 4 with 50 units carries a shadow price of \$23 a unit, so the promise the plant made in a meeting costs \$1,150; it is now a decision rather than a habit. And a sweep of the holding cost finds that build-ahead unwinds in **two** steps: at \$4/unit-month the plant stops building in month 1 for month 3 (carrying two months at \$4 equals the \$8 overtime premium), and at \$8 it stops building in month 2 as well (one month of carrying against the same premium). A coarse sweep of \$3, \$6, \$9 would have found the second breakpoint and missed the first — which is the argument for sweeping a range rather than two endpoints.

### 6.5  Contention, not utilization (Model 5)

The transportation model's **supply shadow prices** measure contention, not utilization:

| | Plant 1 | Plant 2 | Plant 3 |
|---|---|---|---|
| Value of one more unit of capacity | \$0 | \$1 | \$2 |

All three plants ship out everything they have, yet their capacities are worth \$0, \$1, and \$2. Plant 1's is worth nothing — not because its lanes are expensive, but because it is already serving the two centers where it is competitive and an extra unit has no better use. Plant 3 holds the cheapest lane into DC 4 and is simultaneously pulled to DC 3, so one more unit there relieves a genuine conflict. The **reduced costs on the unused lanes** state how much cheaper each would have to become to enter the plan — the plant 1–DC 2 lane by \$2, the plant 3–DC 2 lane by \$6 — exactly the table a logistics manager wants before renegotiating carrier contracts, produced as a by-product of a solve run for another reason.

**A warning specific to a balanced model.** Total supply equals total demand exactly, at 1,200 units. Raising any single center's requirement by one unit therefore makes the model **infeasible** — not expensive, infeasible — and there is no shadow price for a demand constraint that cannot be relaxed at all. A model balanced this tightly answers no "what if demand grows" question without an accompanying supply change. That is a limitation of the model, not of the method, and it recurs whenever a network-design model is built with supply and demand set equal.

### 6.6  Objective-coefficient ranging

Shadow prices describe changes to the right-hand sides; **objective-coefficient ranging** describes changes to the coefficients — margins, costs, prices — and answers how far a coefficient can move before the *plan* changes. For Model 1, the plan is unchanged over \$18–21 for the bracket margin, \$36–46 for the housing, and \$87.14–100 for the frame; inside these intervals the optimal quantities are identical and only the total margin shifts. This matters because objective coefficients are the least reliable numbers in most models — a contribution margin embeds an allocated overhead figure somebody chose. A margin known to \$\pm 2$ with an allowable range of \$\pm 10$ is not worth arguing about; the same margin with a range of \$\pm 0.50$ means the recommendation rests on an accounting convention and should be presented that way.

---

## 7  How Models Are Written from Here On: `.mod` + `.dat`

For the rest of the course a model is written as **two files**, and the companion notebook builds all five this way.

| File | Holds | Changes when |
|---|---|---|
| `something.mod` | The **structure** — sets, parameters, variables, objective, constraints | The business logic changes |
| `something.dat` | The **numbers** — which products, which departments, what they cost | Next period's figures arrive |

The `.mod` file never names a specific product or capacity. It says *for every product* and *for every department*, using the summation notation of §2.1 in a form the solver reads directly; the free index becomes a single line that generates one constraint per department. The `.dat` file names three products — it could name three hundred without a character changing in the `.mod`. Two payoffs show up immediately: asking what one more machining hour is worth becomes *change one number and re-solve* rather than retyping the model, and when something breaks, **the file you had to edit tells you what kind of error it is** — a wrong number is a data error, a wrong constraint is a model error, and §8 shows they are diagnosed differently.

The notebook uses **AMPL** (A Mathematical Programming Language) with the Gurobi solver, run in Google Colab through the `amplpy` interface. AMPL is chosen because its syntax reads almost exactly like the algebra above — `sum {p in PRODUCTS} margin[p] * Make[p]` is $\sum_{j \in P} c_j x_j$ — so the model file is legible next to the formulation. Excel with Solver remains fully supported in this course and is the native environment for Chopra's examples; the two paths reach the same numbers, and an assignment will say when it requires one.

---

## 8  When the Solver Does Not Return a Plan

Three failures account for essentially all bad solves. The first two announce themselves; the third does not.

**Infeasible.** No point satisfies every constraint. Infeasibility is a statement about the model, but often a true statement about the business — a commitment that cannot be met with the capacity on hand — so the first question is whether the model has correctly reported that the plan being contemplated is impossible. It is diagnosed not by staring at the formulation but by removing one constraint at a time and re-solving until the model becomes feasible; the last constraint removed is the one in conflict. **The distinction that matters:** a constraint removed to *diagnose* an infeasibility is put back; a constraint removed to *fix* one is a decision that the requirement it encoded no longer applies, and that is a business decision, not a modeling one.

**Unbounded.** The objective improves without limit — always a modeling error, because no real operation has unlimited profit. It means a constraint that exists in the world is absent from the model. Deleting the capacity rows from Model 1 reproduces it immediately.

**Solves, but wrong.** The status is `solved`, the plan is reported, and both are the correct answer to a model that does not describe the situation. This failure has no signature in the output. The clearest example is the inventory balance of §3.4: written as $\le$ instead of $=$, the four-month model permits a month to end holding more than it started with and made, and the solver reports a total cost of **\$150** against a plan that produces **nothing at all** — 0.3% of the true \$51,450, internally consistent, solved to optimality, and fiction. It is caught only by checking: an English list of constraints counted against the model, a tiny instance worked by hand, and a perturbation of one input to confirm the answer moves in the obvious direction. A plan that reports zero production against positive demand fails the third check in under a minute.

**Where AI helps and where it does not.** AI tools are reliable at AMPL syntax, at converting a formulation you have already written into working code, and at explaining an error message. They are unreliable at the translation step: they read "at least four units per order" as "exactly four," drop a constraint that appeared only in the last sentence of a paragraph, and return a well-formatted model of a problem adjacent to the one asked. Two failure modes recur in sensitivity work specifically: multiplying a shadow price by a quantity without checking the allowable range (the §6.1 error, off by an order of magnitude), and "fixing" an infeasibility by silently deleting a real requirement (the §8 error). Draft with AI, then verify against your own English constraint list before running anything. Under the course policy, a constraint may be removed from a model only by a stated decision that the requirement it encoded does not apply — removing it because the solver was unhappy is not a decision.

---

## 9  Summary — the Vocabulary

| Term | Meaning |
|---|---|
| Linear program (LP) | Linear objective, linear constraints, continuous variables |
| Free index | An index not summed away; it replicates a constraint, one copy per value |
| Binding constraint | Satisfied with no room left. Usually what limits the plan, though two constraints can bind at the same point and only one do any work (§6.3) |
| Slack / surplus | Unused capacity on a $\le$ constraint / amount a $\ge$ requirement is exceeded |
| Shadow price (dual value) | Rate of change of the optimal objective per unit increase in a right-hand side |
| Allowable range | The interval of right-hand-side values over which a shadow price holds |
| Reduced cost | How much a variable's objective coefficient must improve before the variable is used |
| Objective-coefficient ranging | The interval over which a coefficient can move with the plan unchanged |
| Infeasible / unbounded | No plan satisfies every constraint / the objective improves without limit (a missing constraint) |
| `.mod` / `.dat` | Structure held apart from numbers, so re-solving is changing one number |

---

## Practice — Before the Companion Notebook

Ungraded, and worth twenty minutes. For 1–2, name the family from §3 and define the decision variables in words; do not solve. For 3–5, answer from the reported figures above.

1. A regional 3PL operates four cross-dock doors and six customer accounts and wants next week's most profitable door assignment under a service-level floor for one account.
2. A food manufacturer must combine five ingredient lots so a finished batch has at least 40% protein and at most 0.5% of a contaminant, at minimum cost.
3. In Model 1, the machining shadow price is \$20/h with an allowable increase to 370 h. State, without re-solving, the value of 25 additional machining hours, and why the same reasoning cannot be applied to inspection.
4. In Model 5, plant 1's supply has a shadow price of \$0 while plant 3's is \$2. Explain the difference in terms of which lanes each plant holds.
5. In Model 4, a customer offers to move a 100-unit order from month 3 to month 4. State what that offer is worth from the duals, and name the one thing the duals do not settle about it.

---

---

## Sources and References

**Origin.** Written for this course by the instructor, with the assistance of Claude (Anthropic), from the instructor's own prior course materials, re-leveled for ISYE 466/566. The five worked problems are original. No passage is copied from a textbook.

**Textbook (optional reference).** Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026. The model families reappear in Ch. 4 (Network Design in the Supply Chain), Ch. 7 (Planning Supply in a Supply Chain: Aggregate Planning), Ch. 8 (Sales and Operations Planning in a Supply Chain), Ch. 13 (Transportation in a Supply Chain) and Ch. 14 (Sourcing Decisions in a Supply Chain).

**Named models and methods.**

- Dantzig, G. B. (1963). *Linear Programming and Extensions*. Princeton University Press.
- Hitchcock, F. L. (1941). The distribution of a product from several sources to numerous localities. *Journal of Mathematics and Physics*, 20, 224–230.
- Stigler, G. J. (1945). The cost of subsistence. *Journal of Farm Economics*, 27(2), 303–314.

**Software.**

- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury Press.
- amplpy, the AMPL Python interface: https://github.com/ampl/amplpy
- Gurobi Optimizer, Gurobi Optimization, LLC: https://www.gurobi.com
