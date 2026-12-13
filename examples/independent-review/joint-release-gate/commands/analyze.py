from drive import *
paths=[]
for kind in ('ai','search'):
    path=actual/(kind+'.json')
    if ev('import-'+kind,['import','--run',path,'--capture','inputs/answers-'+kind+'.json']):sys.exit(1)
    paths.append(path)
for command in ('report','sources'):
    ev(command,[command,*paths,'--output',actual/(command+'.json'),'--markdown',actual/(command+'.md')])
for kind,path in zip(('ai','search'),paths):
    prep('replay-'+kind,path,kind=kind)
