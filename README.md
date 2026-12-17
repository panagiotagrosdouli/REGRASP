# REGRASP

## Native Gazebo / RViz2 — close-up recording

[![Actual close-up simulator capture](docs/native-closeup/preview.png)](docs/native-closeup/mission.mp4)

[Watch close-up MP4](docs/native-closeup/mission.mp4) · [Measured mission](docs/native-closeup/mission.json) · [CI](https://github.com/panagiotagrosdouli/REGRASP/actions/runs/50049401998). 26.1 s, second grasp attempt reached 0.1816 m; first attempt failed. Known-geometry simulation, not hardware validation. Earlier capture remains available.


## Actual Gazebo + RViz2 recording

[![Native Gazebo and RViz2 desktop capture](docs/native/preview.png)](docs/native/mission.mp4)

**[Watch native MP4](docs/native/mission.mp4)** · [Mission telemetry](docs/native/mission.json) · [ROS bag summary](docs/native/bag_info.txt) · [Independent capture review](docs/native/CAPTURE_REVIEW.json) · [Original CI](https://github.com/panagiotagrosdouli/REGRASP/actions/runs/50046857251)

ROS 2 Jazzy / Gazebo Harmonic / RViz2 · 24.5 s · 1600 × 900. First grasp-family attempt failed; the second reached 0.1816 m object height (criterion >0.12 m). A single known-geometry commissioning trial, not hardware or general grasp performance. The original video is preserved.


**Native Gazebo / RViz2:** [Commissioning protocol](docs/NATIVE_DEMO.md) · [Native CI and recording](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/native-demo.yml). Capture and lift success are verified separately.

## Earlier ROS 2 algorithm visualization (not Gazebo footage)

[Earlier algorithm visualization (MP4)](docs/demo/demo.mp4)

[Watch MP4](docs/demo/demo.mp4) · [Video and telemetry](docs/demo/README.md) · [CI recording](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/ros-video.yml). Visualization of executed DDS responses, not physical robot footage.

**Native PyBullet camera:** [Watch physics simulation](docs/demo/physics.mp4) · [Simulation telemetry](docs/demo/physics_telemetry.json). The recording preserves the actual lift outcome.

Bayesian grasp-family selection with feedback from failed or successful grasp attempts.

**Status:** v0.1 executable CPU-only research baseline. All experiments use synthetic data; no real robot, ROS 2 integration, scientific novelty or production readiness is claimed.

## Quick start

Python 3.10+; no third-party runtime dependencies.

```bash
python -m regrasp --seed 42 --steps 100
python -m unittest discover -s tests -v
```

Add `--output results/run.json` to retain the JSON experiment output. See [experimental protocol](docs/EXPERIMENTS.md).

## Evaluation

Successes and attempts under a fixed retry budget, compared with fixed-order selection on common random numbers.

Related research: [AETHER-GENESIS](https://github.com/panagiotagrosdouli/AETHER-GENESIS). No code dependency or integration is asserted.

## Roadmap

- Validate on independent scenarios and multiple seeds.
- Implement simulator and real-sensor adapters and stronger baselines.
- Report failure cases, uncertainty intervals and reproducible configuration.

License: MIT.

## Robustness evaluation

[Phase 3 protocol](docs/PHASE3.md) · [CI results and artifacts](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/phase3.yml).

## ROS 2 Jazzy research adapter

[Interface and demo](docs/ROS2.md) · [ROS 2 CI](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/ros2.yml).
