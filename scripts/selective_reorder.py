#!/usr/bin/env python3
"""Selective re-ordering and escalation, per plans/selective-reorder.md (receipts only, no requests)."""
import glob, json, os, random, sys
from collections import defaultdict
ROOT = "."
ARMS = {"jev":"Jev 1.13","jev114":"Jev 1.14","decisions":"OpenAI Decisions","clef-flash":"Clef-flash",
        "msd1":"Microsoft-Decision-1","subq":"SubQ Snap","rune":"Rune"}
GRID = [round(0.05*i,2) for i in range(21)]
SEQ_A, SEQ_B = (0,1,2,3), (2,3,0,1)

def probs_of(raw):
    r = raw.get("result", raw) if isinstance(raw, dict) else {}
    a = r.get("answers"); ev = a["evaluation"] if isinstance(a, dict) else a[0]
    p = ev.get("probabilities")
    if isinstance(p, list): p = {x["value"]: x["probability"] for x in p}
    return ev.get("choice"), p

def load():
    items = {}
    for l in open(os.path.join(ROOT,"frozen/v1/items.jsonl")):
        it = json.loads(l); cc = [c["code"] for c in it["candidates"] if c.get("correct")]
        if len(cc) == 1: items[it["key"]] = (cc[0], it["subset"])
    req = {}
    for l in open(os.path.join(ROOT,"frozen/v1/requests.jsonl")):
        r = json.loads(l)
        if r["format"]=="choice" and r["arm"]=="haystack" and r["kind"] in ("standard","ref") and r["repeat"]==1 and r["item"] in items and not r.get("planted"):
            req[r["id"]] = r
    return items, req

def arm_data(arm, req):
    g = defaultdict(dict); cost = []
    for p in sorted(glob.glob(os.path.join(ROOT,"runs/main",arm,"*.jsonl"))):
        for l in open(p):
            x = json.loads(l); r = req.get(x.get("request_id"))
            if r is None or not x.get("ok"): continue
            ch, pr = probs_of(x["raw"])
            if not pr: continue
            g[r["item"]][r["ordering"]] = (ch, pr)
            if x.get("cost_usd") is not None: cost.append(x["cost_usd"])
    g = {k: v for k, v in g.items() if len(v) == 4}
    return g, (sum(cost)/len(cost) if cost else float("nan"))

def margin(pr):
    v = sorted(pr.values(), reverse=True); return v[0] - v[1]

def argsum(prs):
    s = defaultdict(float)
    for pr in prs:
        for c, v in pr.items(): s[c] += v
    return max(sorted(s), key=lambda c: s[c])

def pick(policy, d, seq, esc=None, item=None):
    kind = policy[0]
    first = d[seq[0]]
    if kind == "S0": return first[0], 1
    if kind == "S1": return argsum([d[o][1] for o in seq[:policy[1]]]), policy[1]
    if kind == "S2":
        tau, k = policy[1], policy[2]
        if margin(first[1]) < tau: return argsum([d[o][1] for o in seq[:k+1]]), 1 + k
        return first[0], 1
    if kind == "S3":
        tau = policy[1]
        if margin(first[1]) < tau: return esc[item][seq[0]][0], 2
        return first[0], 1

def evaluate(policy, data, keys, correct, esc=None):
    acc = dep = calls = 0; per = {}
    for k in keys:
        d = data[k]
        pa, ca = pick(policy, d, SEQ_A, esc, k); pb, _ = pick(policy, d, SEQ_B, esc, k)
        per[k] = (pa == correct[k], pa != pb, ca)
        acc += per[k][0]; dep += per[k][1]; calls += ca
    n = len(keys)
    return dict(acc=100*acc/n, dep=100*dep/n, calls=calls/n), per

def boot(perA, perB, keys, idx, R=10000, seed=20261009):
    rng = random.Random(seed); d = [float(perA[k][idx]) - float(perB[k][idx]) for k in keys]
    n = len(d); pt = 100*sum(d)/n; draws = []
    for _ in range(R):
        s = 0.0
        for _ in range(n): s += d[rng.randrange(n)]
        draws.append(100*s/n)
    draws.sort(); return pt, draws[int(0.05*R)], draws[int(0.95*R)-1]

def main():
    items, req = load()
    data, cost = {}, {}
    for a in ARMS: data[a], cost[a] = arm_data(a, req)
    common = sorted(set.intersection(*[set(v) for v in data.values()]))
    correct = {k: items[k][0] for k in common}
    # stratified split
    rng = random.Random(20261220); bysub = defaultdict(list)
    for k in common: bysub[items[k][1]].append(k)
    cal, ev = [], []
    for s in sorted(bysub):
        ks = sorted(bysub[s]); rng.shuffle(ks); h = len(ks)//2; cal += ks[:h]; ev += ks[h:]
    cal.sort(); ev.sort()
    out = []
    out.append(f"Items with all 4 orderings (repeat 1) for all 7 models: {len(common)}; calibration {len(cal)}, evaluation {len(ev)}.\n")
    s0acc_cal = {a: evaluate(("S0",), data[a], cal, correct)[0]["acc"] for a in ARMS}
    chosen = {}
    rows = []
    for a in ARMS:
        d = data[a]
        esc_arm = max((b for b in ARMS if b != a), key=lambda b: s0acc_cal[b])
        res = {}
        # thresholds on calibration half
        for k in (1, 3):
            ref = evaluate(("S1", k+1), d, cal, correct)[0]; tau = 1.0
            for t in GRID:
                r = evaluate(("S2", t, k), d, cal, correct)[0]
                if r["acc"] >= ref["acc"] - 0.5 and r["dep"] <= ref["dep"] + 0.5: tau = t; break
            chosen[(a, "S2", k)] = tau
        ref = evaluate(("S1", 2), d, cal, correct)[0]; tau = 1.0
        for t in GRID:
            r = evaluate(("S3", t), d, cal, correct, data[esc_arm])[0]
            if r["acc"] >= ref["acc"] - 0.5: tau = t; break
        chosen[(a, "S3")] = tau
        pols = [("S0",), ("S1", 2), ("S1", 4), ("S2", chosen[(a,"S2",1)], 1), ("S2", chosen[(a,"S2",3)], 3), ("S3", chosen[(a,"S3")])]
        evs = {}
        for p in pols:
            evs[p] = evaluate(p, d, ev, correct, data[esc_arm] if p[0]=="S3" else None)
        rows.append((a, esc_arm, pols, evs))
    # transfer: Jev 1.13's tau
    out.append("## 1. Evaluation half: accuracy, order dependence and calls per item\n")
    out.append("τ chosen on the calibration half. Order dependence: pick differs between ordering sequences A and B. USD per 1,000 items from mean receipt cost × calls.\n")
    out.append("| Model | Policy | τ | Acc. (%) | Order dep. (%) | Calls/item | USD / 1k items |")
    out.append("|---|---|---:|---:|---:|---:|---:|")
    names = {"S0":"S0 one ordering","S1":"S1 average {m} orderings","S2":"S2 gated, +{k} ordering(s)","S3":"S3 gated escalation → {e}"}
    for a, e, pols, evs in rows:
        for p in pols:
            r = evs[p][0]
            nm = names[p[0]].format(m=p[1] if p[0]=="S1" else "", k=p[2] if p[0]=="S2" else "", e=ARMS[e])
            tau = f"{p[1]:.2f}" if p[0] in ("S2","S3") else "—"
            usd = cost[a]*1000*r["calls"] if p[0]!="S3" else 1000*(cost[a] + cost[e]*(r["calls"]-1))
            out.append(f"| {ARMS[a]} | {nm} | {tau} | {r['acc']:.1f} | {r['dep']:.1f} | {r['calls']:.2f} | {usd:.2f} |")
    out.append("\n## 2. Paired differences on the evaluation half (pp, 90% item-bootstrap CI)\n")
    out.append("| Model | Comparison | Δ accuracy | Δ order dependence |")
    out.append("|---|---|---|---|")
    for a, e, pols, evs in rows:
        s0 = evs[("S0",)][1]
        for p, ref in ((pols[3], ("S0",)), (pols[3], ("S1",2)), (pols[4], ("S1",4)), (pols[5], ("S0",))):
            A, B = evs[p][1], evs[ref][1]
            da = boot(A, B, ev, 0); dd = boot(A, B, ev, 1)
            lab = {("S0",):"S0",("S1",2):"S1(2)",("S1",4):"S1(4)"}[ref]
            pn = f"S2(+{p[2]})" if p[0]=="S2" else "S3"
            out.append(f"| {ARMS[a]} | {pn} − {lab} | {da[0]:+.1f} [{da[1]:+.1f}, {da[2]:+.1f}] | {dd[0]:+.1f} [{dd[1]:+.1f}, {dd[2]:+.1f}] |")
    out.append("\n## 3. Transfer check: Jev 1.13's τ applied to every model (S2, +1 ordering; evaluation half)\n")
    t13 = chosen[("jev","S2",1)]
    out.append(f"Jev 1.13's τ = {t13:.2f}.\n")
    out.append("| Model | Own τ | Acc. own τ | Acc. τ from Jev 1.13 | Acc. S1(2) | Order dep. own τ | Order dep. τ from Jev 1.13 | Order dep. S1(2) |")
    out.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for a, e, pols, evs in rows:
        own = evs[pols[3]][0]; tr = evaluate(("S2", t13, 1), data[a], ev, correct)[0]; s12 = evs[("S1",2)][0]
        out.append(f"| {ARMS[a]} | {chosen[(a,'S2',1)]:.2f} | {own['acc']:.1f} | {tr['acc']:.1f} | {s12['acc']:.1f} | {own['dep']:.1f} | {tr['dep']:.1f} | {s12['dep']:.1f} |")
    print("\n".join(out))

if __name__ == "__main__":
    main()
