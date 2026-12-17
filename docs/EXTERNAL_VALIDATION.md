# External evaluation protocol (planned, not executed)

Candidate source: [GraspNet-1Billion](https://graspnet.net/). Check current dataset access and license terms; do not redistribute restricted data. Record source version, official citation, file SHA-256, sequence split, preprocessing parameters and excluded records.

Use official RGB-D scenes and grasp annotations under their terms to define geometry-aware candidates and hold out object instances. Grasp annotation scores are not sequential executed grasp outcomes. Validate retry feedback separately with a physics simulator or robot trials, keeping grasp candidates and retry budgets identical. Report success, attempts, cost, collisions, and failure classes without treating annotations as actual successes.

Acceptance: preserve all failed trials, report confidence intervals over independent sequences/objects rather than correlated frames, and distinguish real measurements from injected faults or simulation. No external dataset results currently claimed.
