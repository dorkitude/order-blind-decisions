## A. Equivalence-margin sensitivity (P1/P2 verdict; pairwise intervals outside / inside the margin, of 6)

| Model | P1 [90%] | P2 [90%] | ±2 pp | ±3 pp | ±5 pp |
|---|---|---|---|---|---|
| Jev 1.13 | +0.3 [-0.7, +1.4] | +0.2 [-0.7, +1.1] | blind; 1 out / 1 in | blind; 1 out / 1 in | blind; 0 out / 5 in |
| Jev 1.14 | -1.6 [-2.6, -0.6] | -0.6 [-1.5, +0.3] | inconclusive; 0 out / 2 in | blind; 0 out / 4 in | blind; 0 out / 6 in |
| OpenAI Decisions | +6.3 [+5.0, +7.6] | -1.5 [-2.7, -0.3] | fail; 3 out / 1 in | fail; 3 out / 1 in | fail; 2 out / 3 in |
| Clef-flash | -2.0 [-3.4, -0.7] | +1.9 [+0.8, +3.0] | inconclusive; 4 out / 2 in | inconclusive; 1 out / 2 in | blind; 0 out / 2 in |
| Microsoft-Decision-1 | +1.2 [-0.0, +2.4] | -4.4 [-5.5, -3.3] | fail; 4 out / 0 in | fail; 3 out / 1 in | inconclusive; 1 out / 2 in |
| SubQ Snap | +7.2 [+6.2, +8.2] | +0.4 [-0.5, +1.3] | fail; 3 out / 3 in | fail; 3 out / 3 in | fail; 3 out / 3 in |
| Rune | +4.7 [+3.5, +5.9] | -2.2 [-3.3, -1.1] | fail; 3 out / 0 in | fail; 2 out / 1 in | inconclusive; 1 out / 4 in |

## B. Accuracy of the first-presentation pick by top-2 margin band (n / accuracy %)

| Model | <0.1 | 0.1–0.3 | 0.3–0.6 | ≥0.6 |
|---|---|---|---|---|
| Jev 1.13 | 156 / 37.2 | 307 / 59.9 | 368 / 75.8 | 983 / 96.7 |
| Jev 1.14 | 188 / 43.6 | 298 / 58.4 | 366 / 78.1 | 962 / 97.3 |
| OpenAI Decisions | 101 / 26.7 | 165 / 44.2 | 236 / 58.5 | 1285 / 91.8 |
| Clef-flash | 134 / 32.8 | 225 / 35.1 | 435 / 52.0 | 1020 / 77.9 |
| Microsoft-Decision-1 | 133 / 32.3 | 222 / 37.8 | 371 / 54.2 | 1088 / 87.8 |
| SubQ Snap | 127 / 38.6 | 232 / 54.7 | 415 / 63.6 | 1040 / 95.7 |
| Rune | 71 / 22.5 | 127 / 40.2 | 224 / 46.0 | 1392 / 78.4 |

## C. Probability averaging over orderings (argmax of summed candidate probabilities, repeat 1): accuracy %, and share of items whose averaged pick changes when a disjoint set of the same number of orderings is used

| Model | 1 ordering: acc / change vs ordering 2 | 2 orderings: acc / change vs orderings 3–4 | 4 orderings: acc |
|---|---|---|---|
| Jev 1.13 | 81.1 / 10.4 | 81.6 / 8.7 | 82.6 |
| Jev 1.14 | 81.4 / 9.9 | 82.2 / 8.1 | 82.7 |
| OpenAI Decisions | 78.1 / 21.2 | 80.2 / 16.8 | 81.1 |
| Clef-flash | 63.1 / 20.3 | 63.2 / 17.6 | 64.6 |
| Microsoft-Decision-1 | 70.7 / 18.5 | 71.3 / 15.5 | 72.2 |
| SubQ Snap | 79.1 / 12.2 | 79.2 / 10.5 | 79.6 |
| Rune | 69.5 / 17.5 | 71.1 / 13.1 | 71.7 |

## D. Kendall τ between model rankings under the three readings (7 models)

| | |P1|+|P2| (marginal) | max |pairwise| (shape) | 1 − retention (item-level) |
|---|---|---|---|
| |P1|+|P2| (marginal) | +1.00 | +0.62 | -0.14 |
| max |pairwise| (shape) | +0.62 | +1.00 | +0.05 |
| 1 − retention (item-level) | -0.14 | +0.05 | +1.00 |

Ranking inputs (model: marginal, shape, item-level):
- Jev 1.13: 0.5 pp, 5.5 pp, 12.8%
- Jev 1.14: 2.2 pp, 2.9 pp, 12.0%
- OpenAI Decisions: 7.8 pp, 7.8 pp, 18.9%
- Clef-flash: 3.9 pp, 4.6 pp, 21.6%
- Microsoft-Decision-1: 5.6 pp, 7.6 pp, 19.2%
- SubQ Snap: 7.6 pp, 7.5 pp, 11.1%
- Rune: 6.9 pp, 6.9 pp, 19.0%
