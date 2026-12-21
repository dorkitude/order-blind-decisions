---
title: "Item-level stability of choice verdicts"
type: analysis
run: main
created: 2026-11-08
author: Yusuke Takahashi
data: runs/main/ (receipts), frozen/v1/ (plan)
scripts: scripts/retention.py, scripts/mcnemar_kyle.py, scripts/margin_strata.py
tags: [position-bias, retention, repeatability, decision-models]
---

# Item-level stability of choice verdicts

The slot tables average over presentations. This note reads the same receipts one item at a time: haystack arm, choice format, 1,814 items with one correct response, 4 Williams orderings x 2 byte-identical repeats = 8 presentations per item. 90% percentile intervals from a cluster bootstrap over items, 10,000 resamples, seed 20261009.

## Repeat agreement, order agreement, retention

Columns (item-level, %): accuracy at the first presentation (ordering 0, repeat 1); mean accuracy over all 8; share of ordering pairs where the two repeats pick the same response; share of items with the same pick in all 4 orderings; first-presentation successes lost at the identical repeat / in >=1 other ordering; retention (first-presentation successes correct in all 7 others); items wrong at first / wrong at least once; relative growth of that failure set; items wrong in all 8.

| Model | Items | acc_first | acc_mean | repeat_agree | order_agree | flip_repeat | flip_order | retention | fail_first | fail_any | fail_growth | always_wrong |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jev 1.13 | 1,814 | 81.1 [79.5, 82.6] | 81.0 [79.7, 82.3] | 97.9 [97.6, 98.2] | 80.7 [79.1, 82.2] | 1.4 [0.9, 1.9] | 11.2 [9.9, 12.6] | 87.4 [85.9, 88.8] | 18.9 [17.4, 20.5] | 29.2 [27.3, 30.9] | 54.2 [46.6, 63.0] | 10.3 [9.1, 11.5] |
| Jev 1.14 | 1,814 | 81.4 [79.9, 82.9] | 81.6 [80.3, 82.9] | 97.5 [97.2, 97.8] | 81.5 [80.0, 83.0] | 0.9 [0.5, 1.4] | 10.4 [9.1, 11.7] | 88.1 [86.7, 89.5] | 18.6 [17.1, 20.1] | 28.3 [26.5, 30.0] | 51.8 [44.3, 60.3] | 10.4 [9.2, 11.6] |
| OpenAI Decisions | 1,814 | 78.1 [76.5, 79.7] | 78.5 [77.2, 79.8] | 100.0 [100.0, 100.0] | 67.0 [65.2, 68.9] | 0.0 [0.0, 0.0] | 18.8 [17.1, 20.6] | 81.2 [79.4, 82.9] | 21.9 [20.3, 23.5] | 36.6 [34.7, 38.5] | 67.3 [58.9, 76.6] | 8.2 [7.2, 9.3] |
| Clef-flash | 1,814 | 63.0 [61.2, 64.9] | 62.9 [61.3, 64.6] | 98.6 [98.3, 98.8] | 64.9 [63.1, 66.8] | 0.6 [0.3, 1.0] | 20.7 [18.8, 22.7] | 78.5 [76.5, 80.5] | 37.0 [35.1, 38.8] | 50.6 [48.6, 52.5] | 36.7 [32.4, 41.4] | 23.8 [22.2, 25.5] |
| Microsoft-Decision-1 | 1,814 | 70.7 [69.0, 72.4] | 70.3 [68.8, 71.9] | 97.9 [97.6, 98.2] | 69.1 [67.3, 70.8] | 1.1 [0.6, 1.6] | 18.2 [16.5, 20.0] | 80.8 [79.0, 82.6] | 29.3 [27.6, 31.0] | 42.8 [40.9, 44.7] | 46.3 [40.6, 52.4] | 17.0 [15.6, 18.5] |
| SubQ Snap | 1,814 | 79.2 [77.7, 80.8] | 78.8 [77.4, 80.2] | 100.0 [100.0, 100.0] | 79.4 [77.9, 81.0] | 0.0 [0.0, 0.0] | 11.1 [9.8, 12.5] | 88.9 [87.5, 90.2] | 20.8 [19.2, 22.3] | 29.6 [27.8, 31.3] | 42.4 [36.2, 49.4] | 13.8 [12.5, 15.1] |
| Rune | 1,814 | 69.7 [68.0, 71.5] | 69.9 [68.4, 71.5] | 97.0 [96.6, 97.4] | 69.2 [67.4, 71.0] | 1.4 [0.9, 2.0] | 18.0 [16.3, 19.8] | 80.8 [79.0, 82.6] | 30.3 [28.5, 32.0] | 43.7 [41.7, 45.5] | 44.3 [38.9, 50.2] | 17.6 [16.2, 19.1] |

Mean accuracy is within 0.3 pp of first-presentation accuracy for every arm, while 18-33% of items receive a different pick in at least one ordering. The two deterministic arms (OpenAI Decisions, SubQ Snap) have 100% repeat agreement and still change their pick across orderings on 33% and 21% of items.

## Reordering versus resending (McNemar)

Paired on items: pick at (ordering 0, repeat 1) versus the identical repeat, and versus one other ordering (ordering 1, repeat 1). McNemar exact test on the discordant counts; Holm correction across the seven arms. Right-hand columns restrict to items correct at the first presentation.

| Model | Items | Pick changed on repeat | Pick changed on one reordering | McNemar b/c | p (Holm) | Items correct first | Lost on repeat | Lost on one reordering | b/c | p (Holm) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Jev 1.13 | 1,814 | 2.4% | 10.1% | 167/26 | 2.1e-26 | 1,471 | 1.4% | 5.0% | 69/15 | 1.9e-09 |
| Jev 1.14 | 1,814 | 2.4% | 10.1% | 155/16 | 1.8e-29 | 1,476 | 0.9% | 5.1% | 67/6 | 7.9e-14 |
| OpenAI Decisions | 1,814 | 0.0% | 20.7% | 375/0 | 1.8e-112 | 1,417 | 0.0% | 9.7% | 138/0 | 4e-41 |
| Clef-flash | 1,814 | 1.5% | 20.3% | 353/11 | 1.1e-88 | 1,143 | 0.6% | 12.0% | 133/3 | 5.8e-35 |
| Microsoft-Decision-1 | 1,814 | 2.2% | 18.4% | 311/17 | 2.1e-70 | 1,283 | 1.1% | 9.8% | 120/8 | 4.5e-26 |
| SubQ Snap | 1,814 | 0.0% | 12.0% | 217/0 | 3.8e-65 | 1,437 | 0.0% | 6.0% | 86/0 | 1e-25 |
| Rune | 1,814 | 3.0% | 17.2% | 281/24 | 2.7e-56 | 1,265 | 1.4% | 9.2% | 106/8 | 1.7e-22 |

## Order changes by probability margin

Items binned by the margin between the top two probabilities at the first presentation. Per band: n, share whose pick changes in >=1 of the other three orderings (repeat 1), share whose pick changes on the identical repeat.

| Model | margin 0.0–0.1: n / reorder change / repeat change | margin 0.1–0.3: n / reorder change / repeat change | margin 0.3–0.6: n / reorder change / repeat change | margin 0.6–1.0: n / reorder change / repeat change |
|---|---|---|---|---|
| Jev 1.13 | 152 / 72.4% / 25.0% | 312 / 48.7% / 1.6% | 365 / 19.7% / 0.0% | 985 / 1.7% / 0.0% |
| Jev 1.14 | 191 / 70.7% / 21.5% | 296 / 45.6% / 1.0% | 366 / 15.8% / 0.0% | 961 / 0.8% / 0.0% |
| OpenAI Decisions | 105 / 86.7% / 0.0% | 163 / 79.1% / 0.0% | 230 / 67.0% / 0.0% | 1290 / 15.8% / 0.0% |
| Clef-flash | 132 / 78.0% / 5.3% | 227 / 76.7% / 6.2% | 433 / 52.7% / 1.2% | 1022 / 12.8% / 0.1% |
| Microsoft-Decision-1 | 131 / 83.2% / 20.6% | 228 / 67.5% / 3.9% | 368 / 50.0% / 0.8% | 1087 / 10.5% / 0.1% |
| SubQ Snap | 126 / 72.2% / 0.0% | 229 / 61.6% / 0.0% | 422 / 26.1% / 0.0% | 1037 / 3.0% / 0.0% |
| Rune | 68 / 85.3% / 38.2% | 136 / 80.1% / 16.9% | 217 / 68.7% / 2.3% | 1393 / 17.4% / 0.1% |

## Limits

Secondary and descriptive except where a test is named. Choice format only. The frozen verdict rule is unchanged.
