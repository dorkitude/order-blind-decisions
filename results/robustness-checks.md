## A. Equivalence-margin sensitivity (P1/P2 verdict; pairwise intervals outside / inside the margin, of 6)

| Model | P1 [90%] | P2 [90%] | ±2 pp | ±3 pp | ±5 pp |
|---|---|---|---|---|---|
| Jev 1.13 | +0.2 [-0.8, +1.3] | +0.2 [-0.7, +1.0] | blind; 1 out / 1 in | blind; 1 out / 1 in | blind; 0 out / 5 in |
| Jev 1.14 | -1.7 [-2.6, -0.7] | -0.5 [-1.4, +0.4] | inconclusive; 0 out / 2 in | blind; 0 out / 4 in | blind; 0 out / 6 in |
| OpenAI Decisions | +6.1 [+4.8, +7.4] | -1.5 [-2.7, -0.4] | fail; 3 out / 1 in | fail; 3 out / 1 in | inconclusive; 2 out / 3 in |
| Clef-flash | -2.1 [-3.5, -0.8] | +1.9 [+0.8, +3.0] | inconclusive; 4 out / 2 in | inconclusive; 1 out / 2 in | blind; 0 out / 2 in |
| Microsoft-Decision-1 | +1.0 [-0.2, +2.2] | -4.5 [-5.6, -3.4] | fail; 4 out / 0 in | fail; 3 out / 1 in | inconclusive; 1 out / 2 in |
| SubQ Snap | +7.0 [+6.0, +8.0] | +0.5 [-0.4, +1.4] | fail; 3 out / 3 in | fail; 3 out / 3 in | fail; 3 out / 3 in |
| Rune | +4.8 [+3.7, +6.0] | -2.1 [-3.2, -1.0] | fail; 4 out / 0 in | fail; 2 out / 1 in | inconclusive; 1 out / 4 in |

## B. Accuracy of the first-presentation pick by top-2 margin band (n / accuracy %)

| Model | <0.1 | 0.1–0.3 | 0.3–0.6 | ≥0.6 |
|---|---|---|---|---|
| Jev 1.13 | 152 / 36.8 | 312 / 58.7 | 365 / 76.4 | 985 / 96.8 |
| Jev 1.14 | 191 / 42.4 | 296 / 59.1 | 366 / 77.9 | 961 / 97.3 |
| OpenAI Decisions | 105 / 28.6 | 163 / 45.4 | 230 / 56.5 | 1290 / 91.7 |
| Clef-flash | 132 / 32.6 | 227 / 34.8 | 433 / 52.2 | 1022 / 77.8 |
| Microsoft-Decision-1 | 131 / 32.8 | 228 / 37.7 | 368 / 54.1 | 1087 / 87.9 |
| SubQ Snap | 126 / 41.3 | 229 / 52.8 | 422 / 64.2 | 1037 / 95.8 |
| Rune | 68 / 25.0 | 136 / 41.9 | 217 / 45.2 | 1393 / 78.5 |

## C. Probability averaging over orderings (argmax of summed candidate probabilities, repeat 1): accuracy %, and share of items whose averaged pick changes when a disjoint set of the same number of orderings is used

| Model | 1 ordering: acc / change vs ordering 2 | 2 orderings: acc / change vs orderings 3–4 | 4 orderings: acc |
|---|---|---|---|
| Jev 1.13 | 81.1 / 10.3 | 81.6 / 8.7 | 82.5 |
| Jev 1.14 | 81.3 / 10.1 | 82.2 / 8.0 | 82.7 |
| OpenAI Decisions | 78.1 / 20.9 | 80.1 / 16.8 | 81.3 |
| Clef-flash | 63.0 / 20.3 | 63.3 / 17.5 | 64.6 |
| Microsoft-Decision-1 | 70.7 / 18.4 | 71.3 / 15.7 | 72.4 |
| SubQ Snap | 79.2 / 12.0 | 79.2 / 10.4 | 79.6 |
| Rune | 69.7 / 17.2 | 70.9 / 13.3 | 71.8 |

## D. Kendall τ between model rankings under the three readings (7 models)

| | |P1|+|P2| (marginal) | max |pairwise| (shape) | 1 − retention (item-level) |
|---|---|---|---|
| |P1|+|P2| (marginal) | +1.00 | +0.52 | -0.05 |
| max |pairwise| (shape) | +0.52 | +1.00 | +0.05 |
| 1 − retention (item-level) | -0.05 | +0.05 | +1.00 |

Ranking inputs (model: marginal, shape, item-level):
- Jev 1.13: 0.4 pp, 5.5 pp, 12.6%
- Jev 1.14: 2.2 pp, 3.0 pp, 11.9%
- OpenAI Decisions: 7.6 pp, 7.6 pp, 18.8%
- Clef-flash: 4.1 pp, 4.6 pp, 21.5%
- Microsoft-Decision-1: 5.5 pp, 7.7 pp, 19.2%
- SubQ Snap: 7.5 pp, 7.4 pp, 11.1%
- Rune: 6.9 pp, 6.9 pp, 19.2%
