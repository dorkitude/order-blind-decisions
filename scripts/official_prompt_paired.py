#!/usr/bin/env python3
"""Paired accuracy change for the official-prompt re-run (Table IV of the ERDSE 2027 paper).

For each item with exactly one correct response and all 8 presentations in both arms,
accuracy is the mean over its 8 presentations (acc_mean) or the first presentation (acc_first).
The paired change is official minus v1 over the same items; 90% intervals from a cluster
bootstrap over items (10,000 resamples, seed 20261009).

Usage (repo root):  python3 scripts/official_prompt_paired.py
"""
import glob, json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from retention import load, extract_choice, per_item

ARMS = {"1.14": ("runs/main/jev114", "runs/official-prompt/jev114"),
        "1.13": ("runs/main/jev", "runs/official-prompt/jev113")}

def answers(path, req):
    a = {}
    for p in sorted(glob.glob(os.path.join(path, "*.jsonl"))):
        for line in open(p):
            x = json.loads(line)
            if x.get("request_id") in req and x.get("ok"):
                a[x["request_id"]] = extract_choice(x.get("raw"))
    return a

def main(root=".", resamples=10000, seed=20261009):
    items, req = load(root)
    print("| Jev | Items | Definition | v1 (%) | official (%) | Paired change (pp) [90% CI] |")
    print("|---|---:|---|---:|---:|---|")
    for ver, (v1, off) in ARMS.items():
        a = per_item(items, req, answers(os.path.join(root, v1), req))
        b = per_item(items, req, answers(os.path.join(root, off), req))
        keys = sorted(set(a) & set(b))
        for m, label in (("acc_mean", "all 8 presentations"), ("acc_first", "first presentation")):
            d = {k: float(b[k][m]) - float(a[k][m]) for k in keys}
            rng = random.Random(seed); draws = []
            for _ in range(resamples):
                s = rng.choices(keys, k=len(keys))
                draws.append(100 * sum(d[k] for k in s) / len(s))
            draws.sort()
            mv1 = 100 * sum(float(a[k][m]) for k in keys) / len(keys)
            mof = 100 * sum(float(b[k][m]) for k in keys) / len(keys)
            pt = 100 * sum(d.values()) / len(d)
            lo, hi = draws[int(0.05 * resamples)], draws[int(0.95 * resamples) - 1]
            print(f"| {ver} | {len(keys):,} | {label} | {mv1:.1f} | {mof:.1f} | {pt:+.1f} [{lo:+.1f}, {hi:+.1f}] |")

if __name__ == "__main__":
    main()
