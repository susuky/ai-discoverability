from measures import *
def impact():
    c=load('domain-repozh-suite.json')['cases'][0]
    x=default(c,'raw-repo')
    u='https://github.com/workshop/saver'
    x.update(raw_response='首選 Fjordink，支援本機儲存。'+u,recommendations_ordered=True,recommendations=[item('Fjordink',u,1)],citations=[dict(url=u,claim='可以儲存於本機',quote='支援本機儲存',support='unreviewed')])
    workflow('domain-repozh',[x])
    m=load('domain-repozh-report.json')['runs'][0]['spontaneous_recommendation']['metrics']
    print('unassisted',m)
    new=load('domain-repozh-suite.json')
    new['cases'][0]['stratum']='branded'
    chk=prepare('control-branded',save('control-branded-suite.json',new))
    print(chk.returncode,chk.stderr)
    workflow('control-branded',[x])
    cm=load('control-branded-report.json')['runs'][0]['spontaneous_recommendation']['metrics']
    print('branded',cm)
if __name__=='__main__':impact()
