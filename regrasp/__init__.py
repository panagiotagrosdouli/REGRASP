import random

class Selector:
    def __init__(self, families):
        self.counts={f:[1,1] for f in families}
        if not self.counts:
            raise ValueError("need grasp families")
    def choose(self, excluded=()):
        candidates=[f for f in self.counts if f not in excluded]
        if not candidates:
            return None
        return max(candidates,key=lambda f:self.counts[f][0]/sum(self.counts[f]))
    def update(self, family, success):
        self.counts[family][0 if success else 1]+=1

def trial(seed=42, steps=100):
    if steps<1:
        raise ValueError("steps must be positive")
    rng=random.Random(seed)
    families=("pinch","power","side")
    probabilities={"pinch":0.2,"power":0.75,"side":0.5}
    outcomes=[{f:rng.random()<probabilities[f] for f in families} for _ in range(steps)]
    result={}
    for policy in ("fixed","adaptive"):
        selector=Selector(families)
        successes=attempts=0
        for outcome in outcomes:
            used=set()
            for _ in range(2):
                f=selector.choose(used) if policy=="adaptive" else next(f for f in families if f not in used)
                used.add(f);attempts+=1
                ok=outcome[f]
                selector.update(f,ok)
                if ok:
                    successes+=1
                    break
        result[policy]={"successes":successes,"attempts":attempts,"episodes":steps}
    return result
