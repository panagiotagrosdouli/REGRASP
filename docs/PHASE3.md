# Phase 3 — robustness evaluation

Contextual grasp selection under a changing success model and different grasp costs. Compares cumulative Thompson sampling and exponentially discounted evidence, with explicit failure and attempt-cost tradeoffs. Bernoulli abstraction only.

```bash
python -m regrasp.nonstationary --seeds 30 --steps 200
```

All seeds and all outcomes are kept. Policies share exogenous scenarios; policy-specific decisions may differ. The scenarios and hyperparameters are illustrative, not calibrated; results are descriptive and not evidence of physical performance or novelty. Report negative outcomes and separate in-distribution from external validation.
