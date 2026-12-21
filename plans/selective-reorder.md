# Selective re-ordering and escalation (offline, frozen 2026-12-20)

Status: frozen before any policy result is computed. The receipts used below were already analysed descriptively
(results/margin-strata.md, robustness-checks.md §B–C), so this plan fixes the split, the threshold rule and the
metrics in advance to keep the threshold from being tuned on the evaluation half.

## Question
1. Does re-querying only low-margin items (top-1 minus top-2 probability below a threshold τ) recover most of the
   accuracy and stability gain of averaging over orderings, at a fraction of the calls?
2. Must τ be set per model, or does one τ transfer across models?
3. Is it better to re-query the same model with another ordering, or to escalate low-margin items to another model?

## Data
runs/main receipts for the 7 decision models (choice format, haystack arm): 1,814 single-correct items ×
4 orderings × 2 repeats. Repeat 1 is used for all policies. No new requests; cost USD 0.

## Policies (each starts from an ordering sequence)
Two sequences: A = (o0, o1, o2, o3) and B = (o2, o3, o0, o1).
- S0: pick from the first ordering. Calls: 1.
- S1(m), m ∈ {2, 4}: argmax of summed candidate probabilities over the first m orderings. Calls: m.
- S2(τ, k), k ∈ {1, 3}: if the first ordering's margin < τ, add the next k orderings and take the argmax of the
  summed probabilities; otherwise keep the first pick. Calls: 1 + k · (share gated).
- S3(τ): if the first ordering's margin < τ, replace the pick with the escalation model's pick at the same first
  ordering. Escalation model = the other decision model with the highest S0 accuracy on the calibration half.
  Calls: 1 + share gated (one call of the escalation model).

## Split and threshold rule
- Items are split 50/50 into calibration and evaluation halves, stratified by RewardBench 2 subset,
  with random.Random(20261220) over sorted item keys.
- Grid τ ∈ {0.00, 0.05, …, 1.00}.
- For S2(τ, k): on the calibration half, the smallest τ with accuracy ≥ accuracy of S1(k+1) − 0.5 pp
  and order dependence ≤ order dependence of S1(k+1) + 0.5 pp. If none, τ = 1.00 (always re-query).
- For S3(τ): the smallest τ with accuracy ≥ accuracy of S1(2) − 0.5 pp. If none, τ = 1.00.
- Transfer check: the τ chosen for Jev 1.13 is applied unchanged to every other model.

## Metrics (evaluation half)
- Accuracy of the policy's pick under sequence A.
- Order dependence: share of items whose pick under sequence A differs from the pick under sequence B.
  (S1(4) and S2(τ, 3) for gated items use the same four orderings under A and B, so their order dependence is
  structurally low; this is reported, not hidden.)
- Expected calls per item, and USD per 1,000 items from the mean cost_usd in the receipts.
- Share of gated items.
- Paired differences against S0 and against S1(k+1), with 90% item-cluster bootstrap intervals
  (10,000 resamples, seed 20261009).

## Margin
p(top-1) − p(top-2) of the candidate probabilities reported by the model at that presentation
(OpenAI Decisions reports a list of {value, probability}; it is converted to the same map).

## Reported
results/selective-reorder.md, produced by scripts/selective_reorder.py.
