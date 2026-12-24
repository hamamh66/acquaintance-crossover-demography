"""Check key manuscript values from the aggregate archive. Author: Habib Hamam."""
import csv,io,zipfile,statistics
from pathlib import Path
def audit(path):
    def read(name):
        with zipfile.ZipFile(path) as z:
            return list(csv.DictReader(io.StringIO(z.read('reference/'+name+'.csv').decode())))
    a=read('table_age_gap')[3:]
    assert len(a)==12
    for subset in [a[:8],a[8:],a]:
        print('N, adult, through crossing, through age 80:',len(subset),*[round(statistics.mean(abs(float(x[k])) for x in subset),4) for k in ('deviation','error','error_80')])
    r=read('table_regimes')
    assert len(r)==1180 and sum(abs(float(x['t_star'])-float(x['adult_median']))<=1.2 for x in r)==1137
    f=read('factorial')
    assert len(f)==64
    diag={x['encounter']:float(x['age']) for x in f if x['encounter']==x['mortality']}
    assert max(abs(diag[x['group']]-float(x['t_star'])) for x in a[:8])<1e-4
    avg=lambda rows:statistics.mean(float(x['age']) for x in rows)
    v=statistics.pvariance(float(x['age']) for x in f)
    shares=[statistics.pvariance(avg([x for x in f if x[k]==c]) for c in diag)/v for k in ['encounter','mortality']]
    print('Shares:',shares+[1-sum(shares)])
    assert round(shares[0]*100,2)==85.95
    boots=read('factorial_bootstrap')
    assert len(boots)==1000 and sum(int(x['capped']) for x in boots)==178
    assert sum(int(x['capped'])>0 for x in boots)==52
    print('All checks passed')
if __name__=='__main__':audit(Path(__file__).with_name('reference.zip'))
