#!/usr/bin/env python3
"""Official-prompt re-run: the full paired table of results/official-prompt.md.

For Jev 1.14 and 1.13, compares the v1 arm (runs/main) with the official-prompt arm
(runs/official-prompt) on the same items: haystack arm, choice format, items with exactly one
correct response and all 8 presentations answered in both arms. Planted requests are excluded
(they share item, ordering and repeat with the normal requests and were never sent in the
official-prompt run).

Rows: correct chosen by slot; P1 (slot 1 - mean of slots 2, 3); P2 (slot 4 - mean of slots 2, 3);
slot 2 - slot 3 and its paired change; pick changed on one reordering (ordering 0 vs 1, repeat 1);
lost to reorder (first-presentation successes wrong in >=1 other ordering, repeat 1);
pick changed with top-2 margin >= 0.6 (>=1 other ordering, repeat 1); accuracy over all 8
presentations and its paired change; verdict agreement (same pick, same presentation).

90% percentile intervals from a cluster bootstrap over items, 10,000 resamples, seed 20261009.
Usage: python3 scripts/official_prompt_table.py [--out results/official-prompt-table.md]
"""
import argparse, glob, json, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from retention import load

ARMS = {"1.14": ("runs/main/jev114", "runs/official-prompt/jev114"),
        "1.13": ("runs/main/jev", "runs/official-prompt/jev113")}


def read(path, req):
    out = {}
    for p in sorted(glob.glob(os.path.join(path, "*.jsonl"))):
        for l in open(p):
            x = json.loads(l); rid = x.get("request_id")
            if rid not in req or not x.get("ok"): continue
            raw = x.get("raw")
            try:
                if isinstance(raw.get("result"), dict): raw = raw["result"]
                a = raw.get("answers"); a = a["evaluation"] if isinstance(a, dict) else a[0]
                pr = a.get("probabilities")
                if isinstance(pr, dict): vals = sorted(pr.values(), reverse=True)
                elif isinstance(pr, list): vals = sorted((v["probability"] if isinstance(v, dict) else v[1]) for v in pr)[::-1]
                else: vals = None
                out[rid] = (a.get("choice"), vals)
            except Exception:
                out[rid] = (None, None)
    return out


def grid(items, req, ans):
    g = {}
    for rid, r in req.items():
        cc = [c["code"] for c in items[r["item"]]["candidates"] if c.get("correct")]
        if len(cc) != 1 or rid not in ans: continue
        pick, vals = ans[rid]
        slot = r["question_order"].index(cc[0])
        g.setdefault(r["item"], {})[(r["ordering"], r["repeat"])] = (pick, pick == cc[0], slot, vals)
    return {k: v for k, v in g.items() if len(v) == 8}


def item_stats(G):
    s = {}
    for k, g in G.items():
        c = [0] * 4; n = [0] * 4
        for pick, ok, slot, _ in g.values(): c[slot] += ok; n[slot] += 1
        first = g[(0, 1)][1]; p0 = g[(0, 1)][0]; vals = g[(0, 1)][3]
        margin = (vals[0] - vals[1]) if vals and len(vals) >= 2 else None
        s[k] = dict(c=c, n=n, acc=sum(v[1] for v in g.values()), first=first,
                    chg1=g[(1, 1)][0] != p0,
                    lost=first and any(not g[(o, 1)][1] for o in range(1, 4)),
                    hi=margin is not None and margin >= 0.6,
                    hichg=margin is not None and margin >= 0.6 and any(g[(o, 1)][0] != p0 for o in range(1, 4)))
    return s


def summary(S, keys):
    c = [sum(S[k]["c"][i] for k in keys) for i in range(4)]
    n = [sum(S[k]["n"][i] for k in keys) for i in range(4)]
    sl = [100 * c[i] / n[i] for i in range(4)]
    nf = sum(S[k]["first"] for k in keys) or 1
    nh = sum(S[k]["hi"] for k in keys) or 1
    return dict(sl=sl, p1=sl[0] - (sl[1] + sl[2]) / 2, p2=sl[3] - (sl[1] + sl[2]) / 2, d23=sl[1] - sl[2],
                chg=100 * sum(S[k]["chg1"] for k in keys) / len(keys),
                lost=100 * sum(S[k]["lost"] for k in keys) / nf,
                hichg=100 * sum(S[k]["hichg"] for k in keys) / nh,
                acc=100 * sum(S[k]["acc"] for k in keys) / (8 * len(keys)))


def ci(d):
    d = sorted(d); m = len(d)
    return d[int(0.05 * m)], d[int(0.95 * m) - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261009)
    ap.add_argument("--out")
    a = ap.parse_args()
    items, req = load(a.root)
    res = {}
    for v, (pm, po) in ARMS.items():
        GA = grid(items, req, read(os.path.join(a.root, pm), req))
        GB = grid(items, req, read(os.path.join(a.root, po), req))
        keys = sorted(k for k in GA if k in GB)
        SA, SB = item_stats(GA), item_stats(GB)
        agree = 100 * sum(GA[k][key][0] == GB[k][key][0] for k in keys for key in GA[k]) / (8 * len(keys))
        pa, pb = summary(SA, keys), summary(SB, keys)
        rng = random.Random(a.seed); dr = {m: [] for m in ("p1", "p2", "d23a", "d23b", "dd23", "dacc")}
        for _ in range(a.resamples):
            s = rng.choices(keys, k=len(keys)); x, y = summary(SA, s), summary(SB, s)
            dr["p1"].append(y["p1"]); dr["p2"].append(y["p2"]); dr["d23a"].append(x["d23"]); dr["d23b"].append(y["d23"])
            dr["dd23"].append(y["d23"] - x["d23"]); dr["dacc"].append(y["acc"] - x["acc"])
        res[v] = dict(n=len(keys), a=pa, b=pb, agree=agree, ci={m: ci(d) for m, d in dr.items()})

    f = lambda x: f"{x:+.1f}"
    fc = lambda x, c: f"{x:+.1f} [{c[0]:+.1f}, {c[1]:+.1f}]"
    sl = lambda s: " . ".join(f"{x:.1f}" for s_ in [s] for x in s_)
    head = "| | Jev 1.14 v1 | Jev 1.14 official | Jev 1.13 v1 | Jev 1.13 official |\n|---|---:|---:|---:|---:|"
    rows = []
    def row(label, cells): rows.append(f"| {label} | " + " | ".join(cells) + " |")
    A, B = "1.14", "1.13"
    row("Items", [f"{res[A]['n']:,}", "", f"{res[B]['n']:,}", ""])
    row("Correct chosen, slot 1 . 2 . 3 . 4 (%)", [sl(res[v][s]["sl"]) for v in (A, B) for s in ("a", "b")])
    row("P1 choice primacy, slot 1 - middle (pp)", [x for v in (A, B) for x in (f(res[v]["a"]["p1"]), fc(res[v]["b"]["p1"], res[v]["ci"]["p1"]))])
    row("P2 choice recency, slot 4 - middle (pp)", [x for v in (A, B) for x in (f(res[v]["a"]["p2"]), fc(res[v]["b"]["p2"], res[v]["ci"]["p2"]))])
    row("Slot 2 - slot 3 (pp)", [x for v in (A, B) for x in (fc(res[v]["a"]["d23"], res[v]["ci"]["d23a"]), fc(res[v]["b"]["d23"], res[v]["ci"]["d23b"]))])
    row("Paired change in slot 2 - slot 3 (pp)", [x for v in (A, B) for x in ("", fc(res[v]["b"]["d23"] - res[v]["a"]["d23"], res[v]["ci"]["dd23"]))])
    row("Pick changed on one reordering (%)", [f"{res[v][s]['chg']:.1f}" for v in (A, B) for s in ("a", "b")])
    row("Lost to reorder (% of first-presentation successes)", [f"{res[v][s]['lost']:.1f}" for v in (A, B) for s in ("a", "b")])
    row("Pick changed with margin >= 0.6 (%)", [f"{res[v][s]['hichg']:.1f}" for v in (A, B) for s in ("a", "b")])
    row("Accuracy, all 8 presentations (%)", [f"{res[v][s]['acc']:.1f}" for v in (A, B) for s in ("a", "b")])
    row("Paired change in accuracy, all 8 presentations (pp)", [x for v in (A, B) for x in ("", fc(res[v]["b"]["acc"] - res[v]["a"]["acc"], res[v]["ci"]["dacc"]))])
    row("Verdict agreement with v1 arm (%)", [x for v in (A, B) for x in ("", f"{res[v]['agree']:.1f}")])
    t = head + "\n" + "\n".join(rows)
    print(t)
    if a.out: open(a.out, "w").write(t + "\n")


if __name__ == "__main__":
    main()
