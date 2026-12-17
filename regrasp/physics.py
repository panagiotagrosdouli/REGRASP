"""PyBullet DIRECT two-finger pinch commissioning on simple rigid bodies."""
import argparse,json,math,random
from pathlib import Path
from statistics import mean

def mission(seed,policy,capture=None):
    import pybullet as p
    if policy not in ("fixed","retry"):raise ValueError("unknown policy")
    rng=random.Random(seed)
    width=rng.uniform(.025,.055);mass=rng.uniform(.04,.12);friction=rng.uniform(.3,.9)
    offset=rng.choice([-1,1])*rng.uniform(.01,.04)
    client=p.connect(p.DIRECT)
    try:
        p.setGravity(0,0,-9.81,physicsClientId=client)
        p.setTimeStep(1/240,physicsClientId=client)
        plane=p.createCollisionShape(p.GEOM_PLANE,physicsClientId=client)
        p.createMultiBody(0,plane,physicsClientId=client)
        visual_obj=p.createVisualShape(p.GEOM_BOX,halfExtents=[width/2,.025,.03],rgbaColor=[.95,.58,.18,1],physicsClientId=client) if capture else -1
        visual_finger=p.createVisualShape(p.GEOM_BOX,halfExtents=[.008,.035,.035],rgbaColor=[.18,.72,.84,1],physicsClientId=client) if capture else -1
        tick=0
        objshape=p.createCollisionShape(p.GEOM_BOX,halfExtents=[width/2,.025,.03],physicsClientId=client)
        shape=p.createCollisionShape(p.GEOM_BOX,halfExtents=[.008,.035,.035],physicsClientId=client)
        attempts=[]
        for attempt in range(2 if policy=="retry" else 1):
            obj=p.createMultiBody(mass,objshape,baseVisualShapeIndex=visual_obj,basePosition=[offset,0,.031],physicsClientId=client)
            p.changeDynamics(obj,-1,lateralFriction=friction,physicsClientId=client)
            center=0 if attempt==0 else offset # idealized observable object position for retry
            fingers=[p.createMultiBody(0,shape,baseVisualShapeIndex=visual_finger,basePosition=[center+s*.08,0,.035],physicsClientId=client) for s in (-1,1)]
            for f in fingers:p.changeDynamics(f,-1,lateralFriction=1.2,physicsClientId=client)
            def step(n):
                nonlocal tick
                for _ in range(n):
                    p.stepSimulation(physicsClientId=client);tick+=1
                    if capture and tick%8==0:capture(p,client,obj,attempt+1,tick)
            step(120)
            # Kinematic fingers close to a prescribed aperture. No attachment constraint.
            final=width/2+.006
            for i in range(1,121):
                gap=.08+(final-.08)*i/120
                for f,s in zip(fingers,(-1,1)):
                    p.resetBasePositionAndOrientation(f,[center+s*gap,0,.035],[0,0,0,1],physicsClientId=client)
                step(1)
            contacts_before=sum(bool(p.getContactPoints(obj,f,physicsClientId=client)) for f in fingers)
            for i in range(1,241):
                z=.035+.15*i/240
                for f,s in zip(fingers,(-1,1)):
                    p.resetBasePositionAndOrientation(f,[center+s*final,0,z],[0,0,0,1],physicsClientId=client)
                step(1)
            step(60)
            pos,_=p.getBasePositionAndOrientation(obj,physicsClientId=client)
            success=pos[2]>.12
            attempts.append({"attempt":attempt+1,"contacts_before_lift":contacts_before,"final_height_m":pos[2],"success":success})
            p.removeBody(obj,physicsClientId=client)
            for f in fingers:p.removeBody(f,physicsClientId=client)
            if success:break
        return {"seed":seed,"width_m":width,"mass_kg":mass,"friction":friction,"initial_offset_m":offset,
                "success":attempts[-1]["success"],"attempts":attempts}
    finally:p.disconnect(client)

def run(seeds=20):
    if seeds<1:raise ValueError("positive seeds required")
    rows=[{"seed":s,"metrics":{p:mission(s,p) for p in ("fixed","retry")}} for s in range(seeds)]
    return {"scope":"native PyBullet rigid-body commissioning with kinematic fingers and idealized retry pose; not robot manipulator or physical data",
            "rows":rows,"summary":{p:{"success_rate":mean(r["metrics"][p]["success"] for r in rows),
                    "mean_attempts":mean(len(r["metrics"][p]["attempts"]) for r in rows)} for p in ("fixed","retry")}}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--seeds",type=int,default=20)
    p.add_argument("--output",type=Path,default=Path("results/physics.json"))
    a=p.parse_args();r=run(a.seeds);a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
    print(json.dumps(r["summary"],indent=2))
if __name__=="__main__":main()
