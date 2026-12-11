"""
ISYE 466/566 - Network design worked example (SHIELD Illinois, stylized)
Capacitated lab location + specimen allocation with a courier time window.

All cost, capacity, and volume figures are ILLUSTRATIVE, constructed for teaching.
Road distances are approximate driving miles between Illinois city pairs.
Lab host cities are the real SHIELD Illinois laboratory hosts.

This code was prepared with the assistance of Claude (Anthropic). The instructor is
responsible for all content and any errors. License: MIT (see LICENSE at the repository root).
"""
import pulp, itertools

LABS = ["CMI", "MAY", "NCH", "SPI", "RFD", "CBD"]
LAB_NAME = {
    "CMI": "Urbana-Champaign", "MAY": "Maywood (Chicago west)",
    "NCH": "North Chicago", "SPI": "Springfield", "RFD": "Rockford",
    "CBD": "Carbondale (hypothetical)"}
# fixed operating cost $/day, capacity assays/day, variable assay cost $/assay
f   = {"CMI": 9000, "MAY": 7000, "NCH": 6500, "SPI": 5500, "RFD": 5000, "CBD": 4800}
cap = {"CMI": 45000,"MAY": 18000,"NCH": 12000,"SPI": 10000,"RFD": 6000, "CBD": 5000}
a   = {"CMI": 6.50, "MAY": 7.00, "NCH": 7.00, "SPI": 7.25, "RFD": 7.50, "CBD": 7.50}

REG = ["R1","R2","R3","R4","R5","R6","R7","R8","R9"]
REG_NAME = {"R1":"Chicago city","R2":"West/south suburban Cook","R3":"Lake County",
            "R4":"Fox Valley (Aurora-Elgin)","R5":"Rockford region",
            "R6":"Peoria-Bloomington","R7":"Champaign-Danville",
            "R8":"Springfield-Decatur","R9":"Southern Illinois"}
d = {"R1":12000,"R2":8000,"R3":4000,"R4":5000,"R5":3000,
     "R6":4000,"R7":3500,"R8":3000,"R9":2500}

# approximate road miles, region centroid -> lab host city
miles = {
 "R1":{"CBD":330,"CMI":135,"MAY":12, "NCH":40, "SPI":200,"RFD":90},
 "R2":{"CBD":325,"CMI":130,"MAY":8,  "NCH":45, "SPI":195,"RFD":85},
 "R3":{"CBD":365,"CMI":170,"MAY":45, "NCH":10, "SPI":235,"RFD":75},
 "R4":{"CBD":345,"CMI":150,"MAY":30, "NCH":45, "SPI":205,"RFD":55},
 "R5":{"CBD":390,"CMI":200,"MAY":85, "NCH":75, "SPI":235,"RFD":5},
 "R6":{"CBD":230,"CMI":75, "MAY":160,"NCH":195,"SPI":70, "RFD":150},
 "R7":{"CBD":200,"CMI":10, "MAY":135,"NCH":175,"SPI":90, "RFD":200},
 "R8":{"CBD":170,"CMI":80, "MAY":200,"NCH":240,"SPI":15, "RFD":230},
 "R9":{"CBD":25,"CMI":180,"MAY":330,"NCH":370,"SPI":180,"RFD":380},
}
SPEED = 45.0          # avg mph for a multi-stop courier run
VAN   = 1.20          # $ per vehicle-mile
LOAD  = 200           # specimens per courier run
c = {j:{i: VAN*miles[j][i]/LOAD for i in LABS} for j in REG}   # $/specimen
t = {j:{i: miles[j][i]/SPEED for i in LABS} for j in REG}      # hours

def solve(T, single_source=False, verbose=True):
    m = pulp.LpProblem("shield", pulp.LpMinimize)
    y = pulp.LpVariable.dicts("y", LABS, cat="Binary")
    cat = "Binary" if single_source else "Continuous"
    x = pulp.LpVariable.dicts("x", (REG, LABS), 0, 1, cat=cat)
    m += (pulp.lpSum(f[i]*y[i] for i in LABS)
          + pulp.lpSum((c[j][i]+a[i])*d[j]*x[j][i] for j in REG for i in LABS))
    for j in REG:
        m += pulp.lpSum(x[j][i] for i in LABS) == 1
        for i in LABS:
            m += x[j][i] <= y[i]
            if t[j][i] > T + 1e-9:
                m += x[j][i] == 0
    for i in LABS:
        m += pulp.lpSum(d[j]*x[j][i] for j in REG) <= cap[i]*y[i]
    st = m.solve(pulp.PULP_CBC_CMD(msg=0))
    if pulp.LpStatus[m.status] != "Optimal":
        return None
    open_labs = [i for i in LABS if y[i].value() > 0.5]
    total = pulp.value(m.objective)
    fixed = sum(f[i] for i in open_labs)
    if verbose:
        print(f"\n--- T = {T:.1f} h ---  status {pulp.LpStatus[m.status]}")
        print(f"labs open: {', '.join(open_labs)}   total ${total:,.0f}/day  "
              f"(fixed ${fixed:,.0f}, variable+transport ${total-fixed:,.0f})")
        print(f"cost per assay ${total/sum(d.values()):.3f}")
        for j in REG:
            parts = [f"{i} {x[j][i].value()*100:.0f}%" for i in LABS if x[j][i].value() > 1e-6]
            print(f"  {j} {REG_NAME[j]:<28} {d[j]:>6,} -> {', '.join(parts)}")
        for i in open_labs:
            used = sum(d[j]*x[j][i].value() for j in REG)
            print(f"  lab {i} {LAB_NAME[i]:<24} {used:>6,.0f} / {cap[i]:,} "
                  f"({used/cap[i]*100:.0f}% utilized)")
    return dict(T=T, open=open_labs, total=total, fixed=fixed)

if __name__ == "__main__":
    print("Total daily volume:", f"{sum(d.values()):,}", "specimens")
    base = solve(4.0)
    print("\n\n=== response-time sensitivity (multi-sourcing allowed) ===")
    print(f"{'T (h)':>6} {'labs open':<24} {'total $/day':>12} {'$/assay':>9}")
    for T in [6.0, 5.0, 4.5, 4.0, 3.5, 3.0, 2.5, 2.0, 1.75, 1.5]:
        r = solve(T, verbose=False)
        if r is None:
            print(f"{T:>6.1f} {'INFEASIBLE':<24}")
        else:
            print(f"{T:>6.1f} {', '.join(r['open']):<24} {r['total']:>12,.0f} "
                  f"{r['total']/sum(d.values()):>9.3f}")
    print("\n\n=== single sourcing forced, T = 4.0 h ===")
    solve(4.0, single_source=True)
