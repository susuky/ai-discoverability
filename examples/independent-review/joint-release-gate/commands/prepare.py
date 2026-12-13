from drive import *
for p in read('expected/probes.json'):
    key='probe-'+p['id']
    prep(key,'inputs/'+key+'.json',p['exit'])
for kind in ('ai','search'): prep(kind,'inputs/suite.json',kind=kind)
