from exercise import *
def main():
   t=dict(name='Fjordink',aliases=['墨潮'],urls=['https://links.example/','https://catalog.example/saver/','https://github.com/workshop/saver'],ambiguous_names=[])
   results=[]
   for id,prompt,expected in [
        ('root-no-slash','Can I pin https://links.example to my bookmarks bar?',2),
        ('root-slash','Can I pin https://links.example/ to my bookmarks bar?',2),
        ('root-desc','How much does https://links.example/billing cost?',2),
        ('root-query','How do I start from https://links.example?plan=annual?',2),
        ('root-zh','怎麼從https://links.example/faq把教學連結複製出來？',2),
        ('sibling','Can I use https://links.example.com to export notes?',0),
        ('path','Can I use https://catalog.example/saver for my school?',2),
        ('pathchild','Can I use https://catalog.example/saver/guide for my school?',2),
        ('pathnear','Can I use https://catalog.example/saver-tools for my school?',0),
        ('repozh','可以把workshop/saver放在自己的電腦上嗎？',2),
        ('repoen','Can I run workshop/saver on a desktop?',2),
        ('name-zh','怎麼使用墨潮來分享書籤？',2),
        ('alias-sub','How can I transcribe a link from a leaflet?',0)]:
        lang='zh-TW' if any(ord(x)>0x4e00 for x in prompt) else 'en'
        c=case(id,prompt,lang)
        stem='domain-'+id
        r=prepare(stem,save(stem+'-suite.json',suite([c],t)))
        print(id,expected,r.returncode,r.stderr.strip()[:80])
        results.append(dict(id=id,original=c,expected=expected,observed=r.returncode,reason=r.stderr.strip()))
   save('domain-results.json',results)
if __name__=='__main__':main()
