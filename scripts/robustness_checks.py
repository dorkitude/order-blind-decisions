#!/usr/bin/env python3
"""Robustness checks requested by the 2026-11-14 design review.

A. Equivalence-margin sensitivity: how the preregistered P1/P2 verdict and the count of
   pairwise contrasts outside the margin change at +-2, +-3, +-5 pp (90% item bootstrap).
B. Calibration by margin: accuracy of the first-presentation pick within the four margin
   bands used in Table margin (is a high top-2 margin also a correct pick?).
C. Permutation averaging: accuracy and slot-2 - slot-3 contrast of the majority vote over
   1, 2 and 4 orderings (repeat 1), with first-presentation reference and lost-to-reorder.
D. Metric agreement: Kendall tau between the seven-model rankings under
   (i) |P1|+|P2| (marginal), (ii) max |pairwise contrast|, (iii) 1 - retention.

Usage (from this repository root, with runs/ and frozen/ checked out): python3 scripts/robustness_checks.py . [--resamples 10000]
Standard library only. Same data selection as pairwise_slots.py / retention.py.
"""
import sys, os, json, glob, random, argparse, itertools
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from retention import load, ARMS as ALL_ARMS


def probs(raw):
    """(choice, sorted top probabilities, {candidate code: probability})."""
    if isinstance(raw.get("result"), dict): raw = raw["result"]
    a = raw.get("answers"); a = a["evaluation"] if isinstance(a, dict) else a[0]
    p = a.get("probabilities")
    if isinstance(p, dict): d = dict(p)
    elif isinstance(p, list): d = {(x.get("value", x.get("code")) if isinstance(x, dict) else x[0]): (x["probability"] if isinstance(x, dict) else x[1]) for x in p}
    else: d = None
    return a.get("choice"), (sorted(d.values(), reverse=True) if d else None), d

ARMS = {k: v for k, v in ALL_ARMS.items() if k not in ("official", "official113")}
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BANDS = [(0, 0.1), (0.1, 0.3), (0.3, 0.6), (0.6, 1.01)]


def load_grid(root, arm, items, req):
    rec = {}
    for pth in sorted(glob.glob(os.path.join(root, "runs/main", arm, "*.jsonl"))):
        for l in open(pth, encoding="utf-8"):
            x = json.loads(l); rid = x.get("request_id")
            if rid in req and x.get("ok"):
                try: rec[rid] = probs(x["raw"])
                except Exception: pass
    grid = defaultdict(dict); slot_of = {}
    for rid, r in req.items():
        it = items[r["item"]]
        cc = [c["code"] for c in it["candidates"] if c.get("correct")]
        if len(cc) != 1 or rid not in rec: continue
        grid[r["item"]][(r["ordering"], r["repeat"])] = rec[rid]
        slot_of[(r["item"], r["ordering"])] = (r["state_order"].index(cc[0]), cc[0])
    return {k: g for k, g in grid.items() if len(g) == 8}, slot_of


def slot_rates(keys, grid, slot_of):
    tot = [[0, 0] for _ in range(4)]
    for k in keys:
        for o in range(4):
            s, cc = slot_of[(k, o)]
            for r in (1, 2):
                tot[s][0] += grid[k][(o, r)][0] == cc; tot[s][1] += 1
    return [a / b for a, b in tot]


def ci(vals, q=0.05):
    v = sorted(vals); n = len(v)
    return v[int(q * n)], v[int((1 - q) * n) - 1]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("root"); ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261009); ap.add_argument("--outdir", default="tables")
    a = ap.parse_args()
    items, req = load(a.root)
    out = {}
    rank_inputs = {}
    for arm, label in ARMS.items():
        grid, slot_of = load_grid(a.root, arm, items, req)
        keys = list(grid); rng = random.Random(a.seed)
        # --- bootstrap of slot rates
        point = slot_rates(keys, grid, slot_of)
        draws = []
        for _ in range(a.resamples):
            draws.append(slot_rates(rng.choices(keys, k=len(keys)), grid, slot_of))
        def contrast(f):
            return f(point), ci([f(d) for d in draws])
        p1 = lambda r: r[0] - (r[1] + r[2]) / 2
        p2 = lambda r: r[3] - (r[1] + r[2]) / 2
        P1, (p1lo, p1hi) = contrast(p1); P2, (p2lo, p2hi) = contrast(p2)
        pair = {(i, j): contrast(lambda r, i=i, j=j: r[i] - r[j]) for i, j in PAIRS}
        # A. margin sensitivity
        rowA = {}
        for m in (0.02, 0.03, 0.05):
            blind = (-m < p1lo and p1hi < m) and (-m < p2lo and p2hi < m)
            fail = (p1lo > m or p1hi < -m) or (p2lo > m or p2hi < -m)
            verdict = "blind" if blind else ("fail" if fail else "inconclusive")
            n_out = sum(1 for (e, (lo, hi)) in pair.values() if lo > m or hi < -m)
            n_in = sum(1 for (e, (lo, hi)) in pair.values() if -m < lo and hi < m)
            rowA[m] = (verdict, n_out, n_in)
        # B. calibration by margin band (first presentation o0,r1)
        band = defaultdict(lambda: [0, 0])
        for k in keys:
            pick, pr, _ = grid[k][(0, 1)]
            if pr is None or len(pr) < 2: continue
            mg = pr[0] - pr[1]
            for i, (lo, hi) in enumerate(BANDS):
                if lo <= mg < hi:
                    band[i][0] += 1; band[i][1] += pick == slot_of[(k, 0)][1]
        rowB = [(band[i][0], band[i][1] / band[i][0] if band[i][0] else float("nan")) for i in range(4)]
        # C. permutation averaging: argmax of the summed candidate probabilities over the orderings (repeat 1)
        def vote(k, ords):
            tot = defaultdict(float)
            for o in ords:
                d = grid[k][(o, 1)][2]
                if not d: return grid[k][(o, 1)][0]
                for c, v in d.items(): tot[c] += v
            return max(tot, key=tot.get)
        rowC = {}
        for n_o in (1, 2, 4):
            ords = list(range(n_o))
            acc = sum(vote(k, ords) == slot_of[(k, 0)][1] for k in keys) / len(keys)
            # order sensitivity of the averaged judge: does the vote change when a different set of n_o orderings is used?
            if n_o < 4:
                alt = list(range(n_o, 2 * n_o)) if 2 * n_o <= 4 else None
                chg = sum(vote(k, ords) != vote(k, alt) for k in keys) / len(keys) if alt else float("nan")
            else:
                chg = 0.0
            rowC[n_o] = (acc, chg)
        # D. ranking inputs
        retention = 0; nfirst = 0
        for k in keys:
            cc = slot_of[(k, 0)][1]
            first = grid[k][(0, 1)][0] == cc
            if first:
                nfirst += 1
                retention += all(grid[k][(o, r)][0] == slot_of[(k, o)][1] for o in range(4) for r in (1, 2))
        if not nfirst: print(f"# {arm}: no first-presentation successes ({len(keys)} items)", file=sys.stderr); continue
        rank_inputs[label] = (abs(P1) + abs(P2), max(abs(e) for e, _ in pair.values()), 1 - retention / nfirst)
        out[label] = dict(P1=(P1, p1lo, p1hi), P2=(P2, p2lo, p2hi), A=rowA, B=rowB, C=rowC, n=len(keys))

    os.makedirs(a.outdir, exist_ok=True)
    L = []
    L.append("## A. Equivalence-margin sensitivity (P1/P2 verdict; pairwise intervals outside / inside the margin, of 6)\n")
    L.append("| Model | P1 [90%] | P2 [90%] | ±2 pp | ±3 pp | ±5 pp |"); L.append("|---|---|---|---|---|---|")
    for lab, o in out.items():
        f = lambda t: f"{100*t[0]:+.1f} [{100*t[1]:+.1f}, {100*t[2]:+.1f}]"
        cells = [f"{o['A'][m][0]}; {o['A'][m][1]} out / {o['A'][m][2]} in" for m in (0.02, 0.03, 0.05)]
        L.append(f"| {lab} | {f(o['P1'])} | {f(o['P2'])} | " + " | ".join(cells) + " |")
    L.append("\n## B. Accuracy of the first-presentation pick by top-2 margin band (n / accuracy %)\n")
    L.append("| Model | <0.1 | 0.1–0.3 | 0.3–0.6 | ≥0.6 |"); L.append("|---|---|---|---|---|")
    for lab, o in out.items():
        L.append(f"| {lab} | " + " | ".join(f"{n} / {100*acc:.1f}" for n, acc in o["B"]) + " |")
    L.append("\n## C. Probability averaging over orderings (argmax of summed candidate probabilities, repeat 1): accuracy %, and share of items whose averaged pick changes when a disjoint set of the same number of orderings is used\n")
    L.append("| Model | 1 ordering: acc / change vs ordering 2 | 2 orderings: acc / change vs orderings 3–4 | 4 orderings: acc |"); L.append("|---|---|---|---|")
    for lab, o in out.items():
        c = o["C"]
        L.append(f"| {lab} | {100*c[1][0]:.1f} / {100*c[1][1]:.1f} | {100*c[2][0]:.1f} / {100*c[2][1]:.1f} | {100*c[4][0]:.1f} |")
    # D. Kendall tau between rankings
    labs = list(rank_inputs)
    def tau(x, y):
        s = 0; n = len(x)
        for i, j in itertools.combinations(range(n), 2):
            s += (x[i] - x[j]) * (y[i] - y[j]) > 0
            s -= (x[i] - x[j]) * (y[i] - y[j]) < 0
        return s / (n * (n - 1) / 2)
    cols = ["|P1|+|P2| (marginal)", "max |pairwise| (shape)", "1 − retention (item-level)"]
    vecs = [[rank_inputs[l][i] for l in labs] for i in range(3)]
    L.append("\n## D. Kendall τ between model rankings under the three readings (7 models)\n")
    L.append("| | " + " | ".join(cols) + " |"); L.append("|---|---|---|---|")
    for i in range(3):
        L.append(f"| {cols[i]} | " + " | ".join(f"{tau(vecs[i], vecs[j]):+.2f}" for j in range(3)) + " |")
    L.append("\nRanking inputs (model: marginal, shape, item-level):")
    for l in labs:
        m, s, r = rank_inputs[l]; L.append(f"- {l}: {100*m:.1f} pp, {100*s:.1f} pp, {100*r:.1f}%")
    txt = "\n".join(L); print(txt)
    open(os.path.join(a.outdir, "robustness_checks.md"), "w").write(txt + "\n")


if __name__ == "__main__":
    main()
