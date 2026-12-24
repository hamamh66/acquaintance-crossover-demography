# Author: Habib Hamam
import json
nb=json.load(open('DR_Crossovers.ipynb'))
for i,c in enumerate(nb['cells']):
 if c['cell_type']=='code':
  print('Cell',i,flush=True)
  exec(''.join(c['source']))
