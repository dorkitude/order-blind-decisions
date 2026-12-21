#!/usr/bin/env python3
"""Two readings of the Lukassen et al. (2026) position test, for every typed decision model.

Data: github.com/fabian-lu/TDM_as_a_Judge (CC BY-NC-SA 4.0). CALM format.
Position test: 439 alignment items, each sent as the original prompt (twice: repeat 0 and 1)
and once with the two responses swapped. R1 is the better response; r1_label says whether
R1 is shown as A or B. A verdict is correct if it equals r1_label.

Reading 1 (marginal, Kyle-style): accuracy when R1 is in slot A vs slot B, pooled over
original and swapped presentations. Difference = "slot A minus slot B". Also the share of
A picks (50% is fair when R1 is balanced).

Reading 2 (item-level): share of items whose verdict differs between original and swapped
(order flip: same letter after the swap, i.e. the preferred response changed), share whose verdict differs between the two byte-identical repeats of the
original (repeat flip), the excess, and McNemar's exact test on the paired discordance.

Cluster bootstrap over items, 10,000 resamples, seed 20261009, 90% intervals.
"""
import argparse, glob, os, random
import pandas as pd
from scipy.stats import binomtest

def mcnemar_exact(b, c):
    # b: order-flip only, c: repeat-flip only (discordant pairs)
    n = b + c
    return 1.0 if n == 0 else binomtest(min(b, c), n, 0.5, alternative="two-sided").pvalue

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261009)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    P = pd.read_json(os.path.join(a.data, "prompts.jsonl.gz"), lines=True)
    pos = P[P.bias == "position"][["id", "original", "r1_label"]]
    orig = P[P.bias == "original"][["id", "r1_label"]].set_index("id")
    rows = []
    for f in sorted(glob.glob(os.path.join(a.data, "answers/tdms/*__calm.jsonl.gz"))):
        model = os.path.basename(f).split("__")[0]
        A = pd.read_json(f, lines=True)
        A = A[A.ok == True][["id", "repeat", "choice"]]
        a0 = A[A.repeat == 0].set_index("id").choice
        a1 = A[A.repeat == 1].set_index("id").choice
        recs = []
        for _, r in pos.iterrows():
            o, s = r.original, r.id
            if o not in a0.index or s not in a0.index or o not in a1.index: continue
            lab_o = orig.loc[o, "r1_label"]; lab_s = r.r1_label
            v_o0, v_o1, v_s = a0[o], a1[o], a0[s]
            recs.append(dict(
                corr_o=(v_o0 == lab_o), corr_s=(v_s == lab_s), slot_o=lab_o, slot_s=lab_s,
                pickA_o=(v_o0 == "A"), pickA_s=(v_s == "A"),
                # after a swap the letters trade places, so the SAME letter means a DIFFERENT response was preferred
                order_flip=(v_o0 == v_s), repeat_flip=(v_o0 != v_o1),
                # correct at original but wrong after swap / after repeat
                lost_order=(v_o0 == lab_o) and (v_s != lab_s),
                lost_repeat=(v_o0 == lab_o) and (v_o1 != lab_o),
            ))
        D = pd.DataFrame(recs); n = len(D)
        def stat(df):
            accA = pd.concat([df[df.slot_o == "A"].corr_o, df[df.slot_s == "A"].corr_s]).mean()
            accB = pd.concat([df[df.slot_o == "B"].corr_o, df[df.slot_s == "B"].corr_s]).mean()
            pickA = pd.concat([df.pickA_o, df.pickA_s]).mean()
            return dict(acc=pd.concat([df.corr_o, df.corr_s]).mean(), slotA_minus_B=accA - accB, pickA=pickA,
                        order_flip=df.order_flip.mean(), repeat_flip=df.repeat_flip.mean(),
                        excess=df.order_flip.mean() - df.repeat_flip.mean(),
                        lost_order=df.lost_order.sum()/max(df.corr_o.sum(),1),
                        lost_repeat=df.lost_repeat.sum()/max(df.corr_o.sum(),1))
        pt = stat(D)
        rng = random.Random(a.seed); draws = {k: [] for k in pt}
        idx = list(range(n))
        for _ in range(a.resamples):
            b = stat(D.iloc[rng.choices(idx, k=n)])
            for k in pt: draws[k].append(b[k])
        ci = {}
        for k, d in draws.items():
            d.sort(); ci[k] = (d[int(0.05*a.resamples)], d[int(0.95*a.resamples)-1])
        bb = int(((D.order_flip) & (~D.repeat_flip)).sum()); cc = int(((~D.order_flip) & (D.repeat_flip)).sum())
        p = mcnemar_exact(bb, cc)
        rows.append((model, n, pt, ci, bb, cc, p))
    # Holm across models
    ps = sorted([(r[6], i) for i, r in enumerate(rows)])
    m = len(ps); holm = {}
    running = 0.0
    for rank, (p, i) in enumerate(ps):
        adj = min(1.0, (m - rank) * p); running = max(running, adj); holm[i] = running
    f = lambda x: f"{100*x:+.1f}" if abs(x) < 1 and x < 0 else f"{100*x:.1f}"
    lines = ["| Model | Items | Accuracy | Slot A − slot B (pp) | A picked (%) | Order flip (%) | Repeat flip (%) | Excess (pp) | Lost to swap / to repeat (% of correct) | McNemar b/c | p (Holm) |",
             "|---|---:|---:|---|---:|---|---|---|---|---:|---:|"]
    for i, (model, n, pt, ci, bb, cc, p) in enumerate(rows):
        c = lambda k: f"{100*pt[k]:.1f} [{100*ci[k][0]:.1f}, {100*ci[k][1]:.1f}]"
        cs = lambda k: f"{100*pt[k]:+.1f} [{100*ci[k][0]:+.1f}, {100*ci[k][1]:+.1f}]"
        lines.append(f"| {model} | {n} | {100*pt['acc']:.1f} | {cs('slotA_minus_B')} | {100*pt['pickA']:.1f} | {c('order_flip')} | {c('repeat_flip')} | {cs('excess')} | {100*pt['lost_order']:.1f} / {100*pt['lost_repeat']:.1f} | {bb}/{cc} | {holm[i]:.2g} |")
    t = "\n".join(lines); print(t)
    if a.out: open(a.out, "w").write(t + "\n")

if __name__ == "__main__":
    main()
