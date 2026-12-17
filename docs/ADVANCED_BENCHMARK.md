# Advanced synthetic benchmark

Context-dependent Thompson sampling for grasp-family selection with feedback, paired potential outcomes, novel-object context and bounded retries. Bernoulli grasp abstraction, not rigid-body simulation.

```bash
python -m regrasp.contextual --seeds 30 --steps 100
python -m unittest discover -s tests -v
```

All rows and seed-level outputs are retained in results/advanced.json and the CI artifact. Summaries are descriptive, not evidence of statistical significance or external validity. The experiment is synthetic; a negative comparison is an informative outcome. No physical deployment, real sensor validation or scientific novelty is asserted.
