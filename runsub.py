import json
n=json.load(open('DR_Crossovers.ipynb'))
for i in [1,3,5,7,9,13,17,33,37]:
 s=''.join(n['cells'][i]['source'])
 if i==13:s=s[:s.find('rng =')];RES={};NBOOT=1000
 if i==17:s=s[s.index('LT_NAT ='):s.index('def country_curve')]
 if i==33:s=s.replace('import urllib.request, rdata, pyreadr','import urllib.request')
 if i==37:s=s.split('KERNELS =')[0]
 if i==33:s=s.replace(next(x for x in s.splitlines() if x.startswith('LIV_SEX =')),'')
 exec(s)
exec(open('cross.py').read())
