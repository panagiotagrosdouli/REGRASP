"""Capture the actual PyBullet camera frames of a commissioning run."""
import json,sys,subprocess,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from PIL import Image,ImageDraw,ImageFont
from regrasp.physics import mission

def main():
    out=Path("results/physics-demo");out.mkdir(parents=True,exist_ok=True)
    frames=out/"frames";frames.mkdir(exist_ok=True)
    count=0;telemetry=[]
    def capture(p,client,obj,attempt,tick):
        nonlocal count
        view=p.computeViewMatrixFromYawPitchRoll(cameraTargetPosition=[0,0,.10],distance=.42,yaw=40,pitch=-22,roll=0,upAxisIndex=2)
        projection=p.computeProjectionMatrixFOV(fov=48,aspect=16/9,nearVal=.01,farVal=4)
        w,h,rgba,_,_=p.getCameraImage(960,540,view,projection,renderer=p.ER_TINY_RENDERER,physicsClientId=client)
        image=Image.fromarray(rgba).convert("RGB")
        draw=ImageDraw.Draw(image)
        z=p.getBasePositionAndOrientation(obj,physicsClientId=client)[0][2]
        draw.rectangle((0,0,960,56),fill="#101d2e")
        draw.text((16,12),"REGRASP | PyBullet native camera | commissioning",fill="white",font=ImageFont.load_default(size=20))
        draw.rectangle((0,490,960,540),fill="#101d2e")
        draw.text((16,505),f"Attempt {attempt}   |   simulated time {tick/240:.2f} s   |   object height {z:.3f} m   |   target > 0.12 m",fill="white",font=ImageFont.load_default(size=18))
        image.save(frames/f"{count:04d}.png")
        telemetry.append({"frame":count,"tick":tick,"attempt":attempt,"height_m":z});count+=1
    result=mission(0,"retry",capture=capture)
    if not count:raise RuntimeError("no native camera frames")
    last=Image.open(frames/f"{count-1:04d}.png").copy()
    draw=ImageDraw.Draw(last)
    draw.rectangle((0,210,960,325),fill="#101d2e")
    draw.text((25,230),"Lift criterion: "+("PASSED" if result["success"] else "NOT MET"),fill="#54e1ba" if result["success"] else "#ffbd77",font=ImageFont.load_default(size=35))
    draw.text((25,282),"No attachment constraint; idealized kinematic fingers.",fill="white",font=ImageFont.load_default(size=20))
    for j in range(24):last.save(frames/f"{count+j:04d}.png")
    (out/"physics_telemetry.json").write_text(json.dumps({"scope":"actual PyBullet camera, simulated rigid-body commissioning","mission":result,"frames":telemetry},indent=2)+"\n")
    subprocess.run(["ffmpeg","-y","-v","error","-framerate","12","-i",str(frames/"%04d.png"),"-c:v","libx264","-pix_fmt","yuv420p","-r","24","-movflags","+faststart",str(out/"physics.mp4")],check=True)
    subprocess.run(["ffmpeg","-v","error","-i",str(out/"physics.mp4"),"-f","null","-"],check=True)
    (out/"physics_SHA256SUMS").write_text("".join(f"{hashlib.sha256((out/n).read_bytes()).hexdigest()}  {n}\n" for n in ("physics.mp4","physics_telemetry.json")))
    print("Native camera frames:",count,"mission success:",result["success"])
if __name__=="__main__":main()
