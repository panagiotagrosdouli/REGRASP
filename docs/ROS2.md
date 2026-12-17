# ROS 2 Jazzy research adapter

Replays grasp feedback to propose a grasp family using contextual Thompson sampling. Does not actuate a manipulator or estimate grasp pose.

The transport uses std_msgs/msg/String JSON envelopes on /regrasp/request and /regrasp/result, with reliable default QoS and depth 10. Run from repository root in a sourced Jazzy environment:

```bash
python3 -m regrasp.ros_bridge
# In another sourced terminal:
python3 tools/ros_smoke.py
```

The smoke client launches its own adapter; stop any manually launched instance before running it. The fixture is examples/ros_request.json, wrapped as {"id":"unique","payload":...}. The reply includes id, ok, and result or error. This is a research-only batch interface, not a standard ROS action/service, not a controller, not native simulation or real sensor validation. The workflow tests actual DDS transport if it passes; no runtime claim is made before CI evidence exists. For production integration use typed messages, deadlines, authentication/isolation and independent safety checks.

Reference: https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html
