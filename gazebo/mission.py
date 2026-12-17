"""ROS 2 controlled Gazebo gripper with measured object height; commissioning only."""
import json,time,math
from pathlib import Path
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from std_msgs.msg import Float64,String
from tf2_msgs.msg import TFMessage
from visualization_msgs.msg import Marker,MarkerArray
from regrasp.ros_bridge import evaluate
class Demo(Node):
    def __init__(self):
        super().__init__("regrasp_gazebo_mission");self.xyz=None;self.count=0;self.trace=[]
        self.pubs={k:self.create_publisher(Float64,"/gripper/"+k,10) for k in ("lift","left_close","right_close")}
        self.create_subscription(TFMessage,"/model/object/pose",self.pose,qos_profile_sensor_data)
        self.mark=self.create_publisher(MarkerArray,"/demo/markers",10);self.status=self.create_publisher(String,"/demo/status",10)
    def pose(self,m):
        for t in m.transforms:
            if t.child_frame_id.split("::")[-1].split("/")[-1]=="object":
                p=t.transform.translation;self.xyz=(p.x,p.y,p.z);self.count+=1
    def phase(self,label,lift,close,duration):
        until=time.monotonic()+duration
        while time.monotonic()<until:
            rclpy.spin_once(self,timeout_sec=.04)
            for k,v in (("lift",lift),("left_close",close),("right_close",close)):
                msg=Float64();msg.data=float(v);self.pubs[k].publish(msg)
            if self.xyz:
                m=Marker();m.header.frame_id="world";m.header.stamp=self.get_clock().now().to_msg();m.ns="object";m.id=0;m.type=Marker.CUBE;m.action=Marker.ADD
                m.pose.position.x,m.pose.position.y,m.pose.position.z=self.xyz;m.pose.orientation.w=1.;m.scale.x=m.scale.y=m.scale.z=.06;m.color.r=1.;m.color.g=.6;m.color.a=1.
                text=Marker();text.header=m.header;text.ns="status";text.id=1;text.type=Marker.TEXT_VIEW_FACING;text.action=Marker.ADD;text.pose.position.z=.42;text.pose.orientation.w=1.;text.scale.z=.05;text.color.r=text.color.g=text.color.b=text.color.a=1.;text.text=f"{label} | z={self.xyz[2]:.3f}m"
                a=MarkerArray();a.markers=[m,text];self.mark.publish(a);s=String();s.data=text.text;self.status.publish(s)
                self.trace.append({"phase":label,"xyz":self.xyz,"lift_command":lift,"close_command":close})
            time.sleep(.04)
def main():
    rclpy.init();n=Demo();r={"passed":False,"scope":"native Gazebo joint-controlled grasp commissioning; idealized known geometry, not hardware or MoveIt"}
    try:
        until=time.monotonic()+45
        while time.monotonic()<until and (n.xyz is None or not all(p.get_subscription_count() for p in n.pubs.values())):rclpy.spin_once(n,timeout_sec=.1)
        if n.xyz is None:raise RuntimeError("object pose unavailable")
        initial=n.xyz;feedback=[]
        for i in range(2):
            reply=evaluate({"context":"small","seed":42+i,"feedback":feedback,"excluded":[f["family"] for f in feedback]})
            family=reply["suggested_family"];close={"pinch":.048,"power":.055,"side":.052}[family]
            n.phase("Open / "+family,0.,0.,2);n.phase("Close / "+family,0.,close,3);n.phase("Lift / "+family,.20,close,4)
            success=n.xyz[2]>.12;feedback.append({"context":"small","family":family,"success":success})
            if success:break
            n.phase("Lower and release",0.,0.,3)
        r.update(passed=success,initial_xyz=initial,final_xyz=n.xyz,feedback=feedback)
    except Exception as e:r["error"]=str(e)
    finally:
        r.update(trace=n.trace,truth_counts=[n.count],odom_counts=[n.count])
        out=Path("results/native");out.mkdir(parents=True,exist_ok=True);(out/"mission.json").write_text(json.dumps(r,indent=2)+"\n")
        print(json.dumps({k:v for k,v in r.items() if k!="trace"}));n.destroy_node();rclpy.shutdown()
if __name__=="__main__":main()
