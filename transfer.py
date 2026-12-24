# Habib Hamam | MIT
import numpy as np,csv,itertools
a=np.load('ages.npz')
m=a['adult']; labels=a['labels']
print(labels,m)
def audit(t,detail=False):
 d=t[:,:,None]-t[:,None,:]
 q=np.ptp(d,axis=0)/2
 i,j=np.unravel_index(q.argmax(),q.shape)
 b,c=np.where(~np.eye(8,dtype=bool))
 D=d[:,b,c]
 other=np.array([np.delete(D,k,0) for k in range(8)])
 errors=[D,D-(m[b]-m[c]),D-other.mean(1),D-np.median(other,axis=1),D-(other.min(1)+other.max(1))/2,D[:,None,:]-other]
 z=t-t.mean(0)-t.mean(1)[:,None]+t.mean()
 assert np.isclose((errors[-1]**2).mean(),256/49*(z*z).mean())
 if detail:
  print(q.round(3),i,j,d[:,i,j])
  for e in errors:print(e.size,abs(e).mean(),np.sqrt((e**2).mean()),abs(e).max(),(abs(e)>1).sum())
  f=errors[1][b,np.arange(56)]
  print('matched',abs(f).mean(),abs(f).max(),(abs(f)>1).sum())
 return [q.max(),np.median(q[b,c]),*[abs(e).mean() for e in errors[1:3]]]
for k in ['T','mix','rate','long']:
 t=a[k];print(k,np.isnan(t).sum(),audit(np.nan_to_num(t,nan=105),k=='T'))
B=a['boot'];ok=np.isfinite(B).all((1,2))
for x in [np.nan_to_num(B,nan=105),B[ok]]:
 y=np.array([audit(t) for t in x]);print(len(y),np.percentile(y,[2.5,50,97.5],axis=0),(y[:,0]>.5).sum())
for r in csv.DictReader(open('table_external.csv')):
 s=float(r['t_star'])-float(r['t_star_common']);p=float(r['adult_median'])-82.35353584012847
 print(r['survey'],np.round([s,p,s-p],4))
# Maximum cycle mean and a feasible scalar index
t=a['T']; W=(t[:,:,None]-t[:,None,:]).max(0)
def cycles():
 for k in range(2,9):
  for S in itertools.combinations(range(8),k):
   for p in itertools.permutations(S[1:]):
    v=S[:1]+p
    yield sum(W[u,w] for u,w in zip(v,v[1:]+v[:1]))/k,v
R,V=max(cycles());h=np.zeros(8)
for _ in range(7):h=np.maximum(h,(W-R+h[None,:]).max(1))
assert (W-h[:,None]+h[None,:]).max()<R+1e-10
print(R,V,h-h[-1])
