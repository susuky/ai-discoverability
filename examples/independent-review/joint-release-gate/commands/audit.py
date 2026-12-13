from drive import *
url='https://susuky.github.io/productive-ui/apps/recall/'
for tag,args in [('guessed',[]),('explicit',['--sitemap','https://susuky.github.io/productive-ui/sitemap.xml'])]:
    name='audit-'+tag
    run(name,['python3',skill/'scripts/audit.py',url,'--max-pages','1',*args,'--output',actual/(name+'.json'),'--markdown',actual/(name+'.md')])
    if (actual/(name+'.md')).exists():print((actual/(name+'.md')).read_text()[:1500])
