Items with all 4 orderings (repeat 1) for all 7 models: 1770; calibration 884, evaluation 886.

## 1. Evaluation half: accuracy, order dependence and calls per item

τ chosen on the calibration half. Order dependence: pick differs between ordering sequences A and B. USD per 1,000 items from mean receipt cost × calls.

| Model | Policy | τ | Acc. (%) | Order dep. (%) | Calls/item | USD / 1k items |
|---|---|---:|---:|---:|---:|---:|
| Jev 1.13 | S0 one ordering | — | 80.6 | 13.4 | 1.00 | 0.10 |
| Jev 1.13 | S1 average 2 orderings | — | 81.2 | 8.7 | 2.00 | 0.19 |
| Jev 1.13 | S1 average 4 orderings | — | 81.8 | 0.0 | 4.00 | 0.39 |
| Jev 1.13 | S2 gated, +1 ordering(s) | 0.20 | 81.2 | 9.6 | 1.19 | 0.11 |
| Jev 1.13 | S2 gated, +3 ordering(s) | 0.35 | 81.7 | 1.2 | 1.85 | 0.18 |
| Jev 1.13 | S3 gated escalation → Jev 1.14 | 0.10 | 81.6 | 12.8 | 1.09 | 0.11 |
| Jev 1.14 | S0 one ordering | — | 81.7 | 12.1 | 1.00 | 0.10 |
| Jev 1.14 | S1 average 2 orderings | — | 83.0 | 7.9 | 2.00 | 0.19 |
| Jev 1.14 | S1 average 4 orderings | — | 82.8 | 0.0 | 4.00 | 0.39 |
| Jev 1.14 | S2 gated, +1 ordering(s) | 0.20 | 83.0 | 8.7 | 1.19 | 0.12 |
| Jev 1.14 | S2 gated, +3 ordering(s) | 0.35 | 82.7 | 0.7 | 1.91 | 0.19 |
| Jev 1.14 | S3 gated escalation → Jev 1.13 | 0.00 | 81.7 | 12.1 | 1.00 | 0.10 |
| OpenAI Decisions | S0 one ordering | — | 78.2 | 21.1 | 1.00 | 0.20 |
| OpenAI Decisions | S1 average 2 orderings | — | 81.9 | 15.6 | 2.00 | 0.40 |
| OpenAI Decisions | S1 average 4 orderings | — | 84.3 | 0.0 | 4.00 | 0.79 |
| OpenAI Decisions | S2 gated, +1 ordering(s) | 0.60 | 81.5 | 16.4 | 1.29 | 0.25 |
| OpenAI Decisions | S2 gated, +3 ordering(s) | 1.00 | 84.1 | 0.2 | 3.33 | 0.66 |
| OpenAI Decisions | S3 gated escalation → Jev 1.13 | 0.05 | 79.3 | 19.8 | 1.04 | 0.20 |
| Clef-flash | S0 one ordering | — | 62.6 | 22.3 | 1.00 | 0.19 |
| Clef-flash | S1 average 2 orderings | — | 63.9 | 16.7 | 2.00 | 0.38 |
| Clef-flash | S1 average 4 orderings | — | 64.7 | 0.0 | 4.00 | 0.76 |
| Clef-flash | S2 gated, +1 ordering(s) | 0.50 | 63.7 | 16.8 | 1.34 | 0.25 |
| Clef-flash | S2 gated, +3 ordering(s) | 0.80 | 64.7 | 0.5 | 2.99 | 0.57 |
| Clef-flash | S3 gated escalation → Jev 1.13 | 0.00 | 62.6 | 22.3 | 1.00 | 0.19 |
| Microsoft-Decision-1 | S0 one ordering | — | 71.4 | 21.4 | 1.00 | 0.09 |
| Microsoft-Decision-1 | S1 average 2 orderings | — | 72.2 | 15.9 | 2.00 | 0.17 |
| Microsoft-Decision-1 | S1 average 4 orderings | — | 72.5 | 0.0 | 4.00 | 0.34 |
| Microsoft-Decision-1 | S2 gated, +1 ordering(s) | 0.50 | 72.5 | 16.4 | 1.32 | 0.11 |
| Microsoft-Decision-1 | S2 gated, +3 ordering(s) | 0.75 | 72.6 | 0.5 | 2.68 | 0.23 |
| Microsoft-Decision-1 | S3 gated escalation → Jev 1.13 | 0.00 | 71.4 | 21.4 | 1.00 | 0.09 |
| SubQ Snap | S0 one ordering | — | 79.2 | 10.9 | 1.00 | 2.04 |
| SubQ Snap | S1 average 2 orderings | — | 80.0 | 9.9 | 2.00 | 4.09 |
| SubQ Snap | S1 average 4 orderings | — | 80.0 | 0.0 | 4.00 | 8.18 |
| SubQ Snap | S2 gated, +1 ordering(s) | 0.25 | 80.2 | 9.8 | 1.17 | 2.38 |
| SubQ Snap | S2 gated, +3 ordering(s) | 0.60 | 80.1 | 0.3 | 2.28 | 4.66 |
| SubQ Snap | S3 gated escalation → Jev 1.13 | 0.00 | 79.2 | 10.9 | 1.00 | 2.04 |
| Rune | S0 one ordering | — | 68.4 | 21.2 | 1.00 | 0.09 |
| Rune | S1 average 2 orderings | — | 70.7 | 13.1 | 2.00 | 0.17 |
| Rune | S1 average 4 orderings | — | 70.7 | 0.0 | 4.00 | 0.34 |
| Rune | S2 gated, +1 ordering(s) | 0.70 | 70.3 | 13.7 | 1.28 | 0.11 |
| Rune | S2 gated, +3 ordering(s) | 0.95 | 70.7 | 0.8 | 2.54 | 0.22 |
| Rune | S3 gated escalation → Jev 1.13 | 0.00 | 68.4 | 21.2 | 1.00 | 0.09 |

## 2. Paired differences on the evaluation half (pp, 90% item-bootstrap CI)

| Model | Comparison | Δ accuracy | Δ order dependence |
|---|---|---|---|
| Jev 1.13 | S2(+1) − S0 | +0.6 [-0.6, +1.7] | -3.8 [-5.3, -2.4] |
| Jev 1.13 | S2(+1) − S1(2) | +0.0 [-0.5, +0.5] | +0.9 [+0.2, +1.7] |
| Jev 1.13 | S2(+3) − S1(4) | -0.1 [-0.6, +0.3] | +1.2 [+0.7, +1.9] |
| Jev 1.13 | S3 − S0 | +1.0 [+0.0, +2.0] | -0.7 [-2.0, +0.8] |
| Jev 1.14 | S2(+1) − S0 | +1.2 [+0.0, +2.5] | -3.4 [-5.0, -1.8] |
| Jev 1.14 | S2(+1) − S1(2) | +0.0 [-0.5, +0.5] | +0.8 [+0.2, +1.5] |
| Jev 1.14 | S2(+3) − S1(4) | -0.1 [-0.5, +0.2] | +0.7 [+0.2, +1.1] |
| Jev 1.14 | S3 − S0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| OpenAI Decisions | S2(+1) − S0 | +3.3 [+1.8, +4.9] | -4.7 [-6.7, -2.9] |
| OpenAI Decisions | S2(+1) − S1(2) | -0.5 [-1.0, +0.1] | +0.8 [+0.1, +1.5] |
| OpenAI Decisions | S2(+3) − S1(4) | -0.2 [-0.6, +0.0] | +0.2 [+0.0, +0.6] |
| OpenAI Decisions | S3 − S0 | +1.1 [+0.5, +1.9] | -1.4 [-2.4, -0.5] |
| Clef-flash | S2(+1) − S0 | +1.0 [-0.3, +2.4] | -5.5 [-7.4, -3.6] |
| Clef-flash | S2(+1) − S1(2) | -0.2 [-0.6, +0.1] | +0.1 [-0.6, +0.8] |
| Clef-flash | S2(+3) − S1(4) | +0.0 [-0.2, +0.2] | +0.5 [+0.1, +0.9] |
| Clef-flash | S3 − S0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| Microsoft-Decision-1 | S2(+1) − S0 | +1.0 [-0.2, +2.4] | -5.1 [-6.9, -3.3] |
| Microsoft-Decision-1 | S2(+1) − S1(2) | +0.2 [-0.1, +0.6] | +0.5 [-0.1, +1.0] |
| Microsoft-Decision-1 | S2(+3) − S1(4) | +0.1 [+0.0, +0.3] | +0.5 [+0.1, +0.8] |
| Microsoft-Decision-1 | S3 − S0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| SubQ Snap | S2(+1) − S0 | +1.0 [-0.1, +2.1] | -1.1 [-2.6, +0.3] |
| SubQ Snap | S2(+1) − S1(2) | +0.2 [-0.2, +0.7] | -0.1 [-0.8, +0.6] |
| SubQ Snap | S2(+3) − S1(4) | +0.1 [+0.0, +0.3] | +0.3 [+0.1, +0.7] |
| SubQ Snap | S3 − S0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |
| Rune | S2(+1) − S0 | +1.9 [+0.6, +3.3] | -7.6 [-9.6, -5.6] |
| Rune | S2(+1) − S1(2) | -0.3 [-0.8, +0.1] | +0.6 [-0.1, +1.2] |
| Rune | S2(+3) − S1(4) | +0.0 [-0.3, +0.3] | +0.8 [+0.3, +1.2] |
| Rune | S3 − S0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] |

## 3. Transfer check: Jev 1.13's τ applied to every model (S2, +1 ordering; evaluation half)

Jev 1.13's τ = 0.20.

| Model | Own τ | Acc. own τ | Acc. τ from Jev 1.13 | Acc. S1(2) | Order dep. own τ | Order dep. τ from Jev 1.13 | Order dep. S1(2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Jev 1.13 | 0.20 | 81.2 | 81.2 | 81.2 | 9.6 | 9.6 | 8.7 |
| Jev 1.14 | 0.20 | 83.0 | 83.0 | 83.0 | 8.7 | 8.7 | 7.9 |
| OpenAI Decisions | 0.60 | 81.5 | 80.6 | 81.9 | 16.4 | 17.9 | 15.6 |
| Clef-flash | 0.50 | 63.7 | 62.9 | 63.9 | 16.8 | 18.4 | 16.7 |
| Microsoft-Decision-1 | 0.50 | 72.5 | 72.5 | 72.2 | 16.4 | 17.6 | 15.9 |
| SubQ Snap | 0.25 | 80.2 | 79.7 | 80.0 | 9.8 | 9.8 | 9.9 |
| Rune | 0.70 | 70.3 | 69.4 | 70.7 | 13.7 | 17.2 | 13.1 |
