# Paired factorial design. Author: Habib Hamam
from pathlib import Path
def factorial_audit(reps):
    labels=list(COUNTRY_CODES)
    matrices=np.array([LIV_NAT[c] for c in labels])
    adult=np.array([adult_median(LT_NAT[c]) for c in labels])
    indices=[np.flatnonzero(_p.country.to_numpy()==c) for c in labels]
    rng4=np.random.default_rng(SEED+408)
    def row(k,fallback):
        m=share_mix(k['cnt'],fallback);r=k['rate']
        total=ENTRY@r
        alive=np.einsum('ktba,ba->kt',matrices,m*r[:,None])
        p=np.divide(total-alive,total,out=np.zeros_like(alive),where=total>0)
        out=[]
        for line in p:
            where=np.flatnonzero((t_grid>=1)&(line>.5))
            if not len(where) or line[where[0]-1]>.5:out.append(np.nan);continue
            j=where[0]
            out.append(t_grid[j-1]+DS*(.5-line[j-1])/(line[j]-line[j-1]))
        return np.array(out)
    def parts(T):
        z=T-T.mean()
        a=z.mean(1)[:,None];b=z.mean(0)[None,:];e=z-a-b
        v=np.array([(a*a).mean(),(b*b).mean(),(e*e).mean()])
        assert np.isclose(v.sum(),(z*z).mean())
        return v/v.sum()
    ks=[estimate_kernel(keep=(_p.country.to_numpy()==c)) for c in labels]
    T=np.stack([row(k,MIX0) for k in ks])
    for i,k in enumerate(ks):
        for j,c in enumerate(labels):
            direct=cohort_curves(365.25*k['rate'][bin_of_j],(share_mix(k['cnt'],MIX0)@EXPAND)[bin_of_j],G_NAT[c])
            assert abs(first_crossing(direct['P'])-T[i,j])<1e-6
    gaps=np.array([gap_median(k['rate'],share_mix(k['cnt'],MIX0),80.) for k in ks])
    tab=pd.DataFrame([(c,d,T[i,j],adult[j],gaps[i],T[i,j]-adult[j]+gaps[i]) for i,c in enumerate(labels) for j,d in enumerate(labels)],columns=['encounter','mortality','age','adult_median','gap80','residual'])
    tab.to_csv(Path(OUT_DIR)/'factorial.csv',index=False)
    print('factorial',parts(T),'max interaction',np.abs(T-T.mean(1)[:,None]-T.mean(0)+T.mean()).max())
    print('ranges',np.ptp(T,axis=1),np.ptp(T,axis=0))
    print('diagonal',T.diagonal())
    for a4 in (tab[tab.encounter!=tab.mortality],tab):
        print(len(a4),abs(a4.age-a4.adult_median).mean(),a4.residual.abs().mean(),sum(a4.residual.abs()<abs(a4.age-a4.adult_median)))
    for ix in range(8):
        print('omit',labels[ix],parts(np.delete(np.delete(T,ix,0),ix,1)))
    # Stratified participant bootstrap. The fallback distribution is re-estimated.
    vals=[]; counts=[]
    boot=[]
    rate=np.stack([row(dict(rate=KER["rate"],cnt=k["cnt"]),MIX0) for k in ks])
    mix=np.stack([row(dict(rate=k["rate"],cnt=KER["cnt"]),MIX0) for k in ks])
    long=np.stack([row(estimate_kernel(keep=(_p.country.to_numpy()==c),min_duration=3),MIX0) for c in labels])
    for draw in range(reps):
        ws=[np.bincount(rng4.choice(i,len(i)),minlength=len(_p)) for i in indices]
        pooled=share_mix(estimate_kernel(np.sum(ws,axis=0))['cnt'],MIX0)
        sample=np.stack([row(estimate_kernel(w),pooled) for w in ws])
        boot.append(sample)
        counts.append(int(np.isnan(sample).sum()))
        vals.append(parts(np.nan_to_num(sample,nan=105.)))
    pd.DataFrame(vals,columns=['encounters','mortality','interaction']).assign(capped=counts).to_csv(Path(OUT_DIR)/'factorial_bootstrap.csv',index=False)
    np.savez_compressed("ages.npz",labels=labels,T=T,adult=adult,rate=rate,mix=mix,long=long,boot=boot)
    print('capped',sum(counts),sum(x>0 for x in counts),np.nanpercentile(vals,[2.5,50,97.5],axis=0))
factorial_audit(NBOOT)
