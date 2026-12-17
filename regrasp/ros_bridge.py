import json
import math

def number(value):
    if type(value) not in (int,float) or not math.isfinite(value):
        raise ValueError("finite numeric value required")
    return float(value)

def integer(value,lo,hi):
    if type(value) is not int or not lo<=value<=hi:
        raise ValueError("integer outside supported range")
    return value
from .contextual import Contextual,FAMILIES,PROB
def evaluate(payload):
    context=payload["context"]
    if context not in PROB: raise ValueError("unsupported context")
    agent=Contextual(integer(payload.get("seed",0),0,1000000000))
    feedback=payload.get("feedback",[])
    excluded=payload.get("excluded",[])
    if not isinstance(feedback,list) or len(feedback)>1000 or not isinstance(excluded,list) or any(f not in FAMILIES for f in excluded):
        raise ValueError("invalid feedback or exclusions")
    for item in feedback:
        if item["context"] not in PROB or item["family"] not in FAMILIES or type(item["success"]) is not bool:
            raise ValueError("invalid grasp feedback")
        agent.update(item["context"],item["family"],item["success"])
    return {"suggested_family":agent.choose(context,excluded),
            "posterior":{f:list(agent.stats(context,f)) for f in FAMILIES}}

def respond(raw):
    request_id=None
    try:
        if len(raw)>250000: raise ValueError("request too large")
        request=json.loads(raw)
        request_id=request["id"]
        if not isinstance(request_id,str) or not 1<=len(request_id)<=128:
            raise ValueError("invalid request id")
        result=evaluate(request["payload"])
        return json.dumps({"id":request_id,"ok":True,"result":result},allow_nan=False)
    except (ValueError,TypeError,KeyError,IndexError,OverflowError) as exc:
        return json.dumps({"id":request_id,"ok":False,"error":str(exc)[:200]})

def main():
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String
    rclpy.init()
    node=Node("regrasp_research_adapter")
    publisher=node.create_publisher(String,"/regrasp/result",10)
    def callback(msg):
        out=String();out.data=respond(msg.data);publisher.publish(out)
    subscription=node.create_subscription(String,"/regrasp/request",callback,10)
    try: rclpy.spin(node)
    except KeyboardInterrupt: pass
    finally:
        node.destroy_node()
        if rclpy.ok(): rclpy.shutdown()

if __name__=="__main__":main()
