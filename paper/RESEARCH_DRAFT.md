# Contextual grasp-family adaptation under changing outcomes

**Working manuscript — not submitted; novelty and external validation pending.**

## Abstract
We investigate contextual grasp-family adaptation under changing outcomes using reproducible controlled synthetic experiments and a ROS 2 Jazzy research adapter. In 30 seeded synthetic sequences of 200 episodes, fixed success was 80.92%, cumulative 89.73%, discounted with decay 0.96 88.28%. Cumulative cost per episode was 1.6473 versus 1.7063 discounted. Discounting did not outperform the cumulative baseline in this setting. The findings are conditional on the constructed scenario generator and are not hardware evidence.

## Method
Contextual Thompson sampling over grasp families, including bounded retries, cumulative and discounted evidence, and an explicit attempt-cost model. The ROS 2 adapter replays feedback and proposes a grasp family rather than a pose. Compare policies on shared exogenous scenarios; retain all seeds and failure outcomes.

## Results
In 30 seeded synthetic sequences of 200 episodes, fixed success was 80.92%, cumulative 89.73%, discounted with decay 0.96 88.28%. Cumulative cost per episode was 1.6473 versus 1.7063 discounted. Discounting did not outperform the cumulative baseline in this setting. See [benchmark run](https://github.com/panagiotagrosdouli/REGRASP/actions/runs/50030726615) and [figure](../docs/figures/phase3.svg). 11 unit tests passed in the ROS 2 container and a valid request plus an invalid request were evaluated over DDS in [the integration run](https://github.com/panagiotagrosdouli/REGRASP/actions/runs/50031711262).

## Limitations
Descriptive means do not establish significance or novelty. No calibrated physical dynamics, real robot deployment, or independent dataset performance is claimed. The adapter is research-only JSON transport, not a safety-rated controller.

## External evaluation
Use official RGB-D scenes and grasp annotations under their terms to define geometry-aware candidates and hold out object instances. Grasp annotation scores are not sequential executed grasp outcomes. Validate retry feedback separately with a physics simulator or robot trials, keeping grasp candidates and retry budgets identical. Report success, attempts, cost, collisions, and failure classes without treating annotations as actual successes.

## Data availability
Synthetic scripts and CI artifacts are available in this repository. Proposed external source: [GraspNet-1Billion](https://graspnet.net/); no external data copied or evaluated in this draft.
