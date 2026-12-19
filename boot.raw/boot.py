#!/usr/bin/env python3
# boot.py — iki1uc/seeu · boot.raw · sagt UND tut
import json, pathlib
Q1 = {"respo":"Q1","id_op":"Q1","base":1,
      "line":"L(n)=3n","instance":"I(n)=base+3n","axis":"A(n)=floor(n/3)+1"}
ECKEN = ["H","B","T","PX","Q1"]
def q1(n):
    if not isinstance(n,int) or n<0: return {"ok":False,"grund":"n >= 0 ganzzahlig"}
    return {"ok":True,"n":n,"L":3*n,"I":1+3*n,"A":n//3+1,"pos":n%3}
def pentagramm(v):
    mitte=sum(v)/len(v)
    return {"ecken":dict(zip(ECKEN,v)),"mitte":mitte,
            "zustand":"GLEICH — FEST" if max(v)==min(v) else "UNGLEICH — WACKELT"}
def boot():
    hier=pathlib.Path(__file__).parent
    dateien={p.name:p.stat().st_size for p in sorted(hier.iterdir()) if p.is_file()}
    return {"boot":"seeu","q1":Q1,"q1_folge":[q1(n)["I"] for n in range(9)],
            "pentagramm":pentagramm([40,40,40,40,40]),"dateien_da":dateien}
if __name__=="__main__":
    print(json.dumps(boot(),indent=2,ensure_ascii=False))
