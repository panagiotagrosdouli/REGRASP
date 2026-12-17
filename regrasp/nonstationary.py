import random
from statistics import mean
from .contextual import FAMILIES,PROB

COST={"pinch":1.0,"power":1.7,"side":1.3}

def trial(seed,steps=200,decay=.96):
    if steps<10 or not 0<decay<=1: raise ValueError("invalid scenario")
    rng=random.Random(seed)
    rows=[]
    for t in range(steps):
        c=rng.choice(list(PROB))
        probs=PROB[c] if t<steps//2 else tuple(reversed(PROB[c]))
        rows.append((c,{f:rng.random()<p for f,p in zip(FAMILIES,probs)}))
    result={}
    for policy in ("fixed","cumulative","discounted"):
        agent=random.Random(seed+10000)
        evidence={}
        successes=attempts=late=0;cost=0.
        for t,(c,outcome) in enumerate(rows):
            if policy=="discounted":
                for pair in evidence.values():
                    pair[0]*=decay;pair[1]*=decay
            used=set()
            for _ in range(2):
                options=[f for f in FAMILIES if f not in used]
                def score(f):
                    a,b=evidence.setdefault((c,f),[0.,0.])
                    return agent.betavariate(a+1,b+1)/COST[f]**.3
                f=options[0] if policy=="fixed" else max(options,key=score)
                used.add(f);attempts+=1;cost+=COST[f]
                ok=outcome[f]
                pair=evidence.setdefault((c,f),[0.,0.]);pair[0 if ok else 1]+=1
                if ok:
                    successes+=1;late+=t>=steps//2;break
        result[policy]={"success_rate":successes/steps,"post_shift_success":late/(steps-steps//2),
                        "cost_per_episode":cost/steps,"attempts_per_episode":attempts/steps}
    return result

def benchmark(seeds=30,steps=200):
    if seeds<1: raise ValueError("positive seed count required")
    rows=[{"seed":s,"decay":d,"metrics":trial(s,steps,d)} for d in (.9,.96,.99) for s in range(seeds)]
    return {"rows":rows,"summary":{str(d):{p:{m:mean(r["metrics"][p][m] for r in rows if r["decay"]==d)
           for m in ("success_rate","post_shift_success","cost_per_episode","attempts_per_episode")}
           for p in ("fixed","cumulative","discounted")} for d in (.9,.96,.99)}}

if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description="Phase 3 stress benchmark")
    p.add_argument("--seeds",type=int,default=30)
    p.add_argument("--steps",type=int,default=120)
    p.add_argument("--output",type=Path,default=Path("results/phase3.json"))
    a=p.parse_args()
    result=benchmark(a.seeds,a.steps)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))
