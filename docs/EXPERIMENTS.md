# Experimental protocol

## Hypothesis
Bayesian grasp-family selection with feedback from failed or successful grasp attempts.

## Method
Run the CLI with seeds 0 through 29, holding the number of steps fixed at 100. Preserve every run's JSON, including failures. Do not tune on the evaluation seeds. Report per-seed outcomes and uncertainty intervals; distinguish paired comparisons from unpaired ones.

## Outcomes
Successes and attempts under a fixed retry budget, compared with fixed-order selection on common random numbers.

## Limitations
This is a constructed simulation and not evidence of hardware performance or scientific novelty. Parameters are illustrative rather than calibrated. No measured results are included until the experiment is executed.
