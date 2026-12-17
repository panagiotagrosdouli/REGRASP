# Native Gazebo + RViz2 gripper commissioning

A fixed-base Cartesian gripper with three controlled prismatic joints attempts to lift a dynamic box in Gazebo Harmonic. ROS 2 Jazzy commands joint targets via ros_gz_bridge. The existing contextual grasp-family selector determines closure targets and consumes measured lift feedback. RViz2 shows the actual received object pose, not a fake animation. Known object geometry, simplified contact physics, no vision, no MoveIt arm planner, no hardware. The recording retains failed lifts. A successful capture is distinct from a successful grasp.

Run `xvfb-run -a -s '-screen 0 1600x900x24' bash gazebo/run.sh`. [CI](https://github.com/panagiotagrosdouli/REGRASP/actions/workflows/native-demo.yml).
