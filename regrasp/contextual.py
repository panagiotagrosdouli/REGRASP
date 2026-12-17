import random
from statistics import mean
from . import Selector

FAMILIES=("pinch","power","side")
PROB={"small":(0.8,0.3,0.5),"large":(0.2,0.85,0.5),"fragile":(0.65,0.15,0.8)}

class Contextual:
    def __init__(self,seed=0):
        self.rng=random.Random(seed)
        self.counts={}
    def stats(self,context,family):
        return self.counts.setdefault((context,family),[1,1])
    def choose(self,context,used=()):
        candidates=[f for f in FAMILIES if f not in used]
        return max(candidates,key=lambda f:self.rng.betavariate(*self.stats(context,f))) if candidates else None
    def update(self,context,family,success):
        self.stats(context,family)[0 if success else 1]+=1

def trial(seed,episodes=120,budget=2):
    if episodes<1 or not 1<=budget<=len(FAMILIES): raise ValueError("invalid scenario")
    rng=random.Random(seed)
    scenarios=[]
    for _ in range(episodes):
        context=rng.choice(list(PROB))
        scenarios.append((context,{f:rng.random()<p for f,p in zip(FAMILIES,PROB[context])}))
    result={}
    for policy in ("fixed","pooled","contextual"):
        pooled=Selector(FAMILIES)
        agent=Contextual(seed+10000)
        successes=attempts=0
        by_context={c:{"success":0,"episodes":0} for c in PROB}
        for c,outcome in scenarios:
            used=set()
            by_context[c]["episodes"]+=1
            for _ in range(budget):
                if policy=="fixed": f=next(f for f in FAMILIES if f not in used)
                elif policy=="pooled": f=pooled.choose(used)
                else: f=agent.choose(c,used)
                used.add(f)
                attempts+=1
                ok=outcome[f]
                pooled.update(f,ok)
                agent.update(c,f,ok)
                if ok:
                    successes+=1
                    by_context[c]["success"]+=1
                    break
        result[policy]={"success_rate":successes/episodes,"attempts_per_episode":attempts/episodes,"by_context":by_context}
    return result

def benchmark(seeds=30,steps=120):
    if seeds<1: raise ValueError("invalid seed count")
    rows=[{"seed":s,"metrics":trial(s,steps)} for s in range(seeds)]
    return {"rows":rows,"summary":{p:{m:mean(r["metrics"][p][m] for r in rows)
            for m in ("success_rate","attempts_per_episode")} for p in ("fixed","pooled","contextual")}}

if __name__=="__main__":
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description="Multi-seed synthetic benchmark")
    parser.add_argument("--seeds",type=int,default=30)
    parser.add_argument("--steps",type=int,default=100)
    parser.add_argument("--output",type=Path,default=Path("results/advanced.json"))
    args=parser.parse_args()
    result=benchmark(args.seeds,args.steps)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["summary"],indent=2))
