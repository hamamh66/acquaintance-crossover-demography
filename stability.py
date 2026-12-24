"""Crossover stability on annual model outputs. Author: Habib Hamam."""
import json, csv
from pathlib import Path
root=Path(__file__).resolve().parent/'outputs'
data=json.loads((root/'reader.json').read_text())
f,m=([v[0] for v in data[k]['values']] for k in 'FM')
assert len(f)==len(m)==105
assert all(a<b for x in (f,m) for a,b in zip(x,x[1:]))
def crossing(x,y):
    for i,(a,b) in enumerate(zip(x,x[1:]),1):
        if a<=y<b:return i+(y-a)/(b-a)
    raise ValueError('Threshold outside range')
def interp(x,t):
    i=int(t)
    return x[i-1]+(x[i]-x[i-1])*(t-i)
r=crossing([(a+b)/2 for a,b in zip(f,m)],.5)
eps=interp(f,r)-.5
assert abs(interp(m,r)+eps-.5)<1e-12
print('tie age, radius',r,eps)
with (root/'stability.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['error','F_early','F_late','M_early','M_late','min_gap','max_gap'])
    for e in (0,.01,.02,eps,.03,.04):
        a,b,c,d=[crossing(x,y) for x in (f,m) for y in (.5-e,.5+e)]
        w.writerow([e,a,b,c,d,c-b,d-a])
        print(*[round(v,4) for v in (e,a,b,c,d,c-b,d-a)])
        assert (c-b>0)==(e<eps) or abs(c-b)<1e-10
