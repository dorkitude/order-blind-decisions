---
title: Results index
type: index
updated: 2026-12-21
---

# Results

Every result in this folder is computed from the committed receipts in [`../runs/`](../runs/). Rebuild the database with `./order-blind import` and regenerate the report with `./order-blind report`. The gates ran in this order:

```mermaid
flowchart LR
    T[truncation-probe.md<br/>can every model read the whole request?] --> P[pilot.md<br/>does the pipeline work?]
    P --> F[plan frozen<br/>and pushed]
    F --> M[main-report.md<br/>generated endpoints]
    M --> A[analysis.md<br/>written interpretation]
```

| Document | What it is | Headline |
|---|---|---|
| [`analysis.md`](analysis.md) | **Start here.** Written analysis of the main run, with charts and caveats | Jev is order-blind in both versions (1.13 and 1.14); 1.14 shifts choice primacy by −1.9 pp, still inside the margin. OpenAI Decisions, SubQ Snap and [Rune](https://fireworks.ai/models/fireworks/rune) favor the first response (+6.1, +7.0 and +4.8 pp); Microsoft-Decision-1 disfavors the last (−4.5 pp). Clef-flash is inconclusive. |
| [`main-report.md`](main-report.md) | Generated report: every preregistered and secondary endpoint for all 76,200 requests per model (seven model arms), with 90% bootstrap intervals | Primary endpoints, paired differences from Jev, question-order arm, consistency, ties, planted-bias check, per-subset results, refusals, cost and latency |
| [`pairwise-slots.md`](pairwise-slots.md) | All six pairwise slot contrasts in the choice arm, for every model arm, with the same cluster bootstrap as the main analysis ([script](../scripts/pairwise_slots.py)) | Three shapes: first-slot preference (Decisions, SubQ), monotone decline (Rune, Microsoft-Decision-1), and a zigzag favoring slot 2 (Jev 1.13 +5.5 pp over slot 3; Clef-flash). Jev 1.14 halves the zigzag to +2.7 pp. The pooled-middle endpoints do not show the third shape. |
| [`item-stability.md`](item-stability.md) | Item-level repeat agreement, order agreement, retention, McNemar reorder-vs-repeat tests, and order changes by probability margin, for every arm ([scripts](../scripts/retention.py)) | Mean accuracy moves <0.3 pp across presentations while 18-33% of items change their pick in some ordering; reordering changes picks more than resending for all seven arms (Holm p < 1e-20); above a 0.6 margin Jev changes under 2% of picks, Decisions and Rune 16-17%. |
| [`official-prompt.md`](official-prompt.md) | The 14,920 choice/haystack requests re-sent to Jev 1.13 and 1.14 with RewardBench 2's anti-position-bias sentence restored ([plan](../plans/official-prompt-v1.md), [receipts](../runs/official-prompt/), [script](../scripts/official_prompt_table.py)) | Slot pattern, order sensitivity and accuracy unchanged (paired accuracy change -0.2 pp in both versions; 98% of verdicts identical). |
| [`robustness-checks.md`](robustness-checks.md) | Equivalence-margin sensitivity (±2/3/5 pp), accuracy by top-2 probability margin, probability averaging over 1/2/4 orderings, Kendall τ between the rankings of the three readings ([script](../scripts/robustness_checks.py)) | At ±2 pp Jev 1.14 becomes inconclusive; at ±5 pp Clef-flash becomes order-blind. Averaging two orderings lowers order changes by 1.6–4.2 pp for every model and raises accuracy by up to 2.0 pp (SubQ Snap unchanged). |
| [`margin-strata.md`](margin-strata.md) | Order changes by top-2 probability margin at the first presentation ([script](../scripts/margin_strata.py)) | Above a 0.6 margin Jev changes under 2% of picks, Decisions and Rune 16–17%. |
| [`lukassen-two-readings.md`](lukassen-two-readings.md) | Marginal and item-level readings of the public CALM position test of Lukassen et al. (2026), 8 decision models, 439 pairs ([script](../scripts/lukassen_two_readings.py); data: github.com/fabian-lu/TDM_as_a_Judge) | Perplexity Decider: +0.0 pp marginal but 7.7% flips on a swap; Jev 1.13: −5.2 pp and +8.9 pp excess flips. |
| [`pilot.md`](pilot.md) | Pilot on 35 seeded items (1,400 requests per model) | Every provider passed, including Jev 1.14 (1,400/1,400, no retries). SubQ: 1,400/1,400, no refusals or invalid answers, $0.1005 estimated list-price cost. Rune: 1,400/1,400, no refusals or invalid answers, $0.0897. |
| [`truncation-probe.md`](truncation-probe.md) | Needle-at-start/end probe of how much request text each model reads | No truncation up to about 9,700 reported tokens for any probed model, SubQ and Jev 1.14 included, so no v1 request was cut short. Rune was not probed; none of its requests (longest 5,568 reported tokens) was rejected. |

Figures for the three shapes: [`../figures/`](../figures/) ([script](../figures/fig_shapes_panels.py)).

Raw receipts: [`../runs/probe/`](../runs/probe/), [`../runs/pilot/`](../runs/pilot/), [`../runs/main/`](../runs/main/). The frozen plan is in [`../frozen/v1/`](../frozen/v1/) and the design in [`../plans/v1-design.md`](../plans/v1-design.md).
