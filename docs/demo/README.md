# Recorded ROS 2 algorithm demo

Actual request/reply messages from the existing ROS 2 Jazzy nodes, using synthetic inputs. Frames visualize the observed algorithm responses; this is not Gazebo, RViz screen capture, or physical robot footage. The MP4 is decoded in CI before publication.

- [MP4](demo.mp4) · [Telemetry](telemetry.json) · [SHA-256](SHA256SUMS) · [Provenance](provenance.txt)
- [CI artifacts](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/ros-video.yml)

Reproduce in a sourced Jazzy environment from repository root: `python3 tools/ros_video.py`; then install matplotlib and FFmpeg and run `python tools/render_video.py`. The workflow runs both stages and publishes the generated media only after validation.

## Native physics camera capture

[PyBullet MP4](physics.mp4) · [Physics telemetry](physics_telemetry.json) · [Hashes](physics_SHA256SUMS) · [Provenance](physics_provenance.txt). Actual simulator frames, not a physical robot. The video retains the lift outcome including failure. [Workflow](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/physics-video.yml).
