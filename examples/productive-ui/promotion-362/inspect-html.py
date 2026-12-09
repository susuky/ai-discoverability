from pathlib import Path
from html.parser import HTMLParser
import json
class Metadata(HTMLParser):
    def __init__(self,html):
        super().__init__()
        self.values={'title':'','description':None,'canonical':None,'robots':None,'social':{},'structuredData':[]}
        self.mode=None;self.buffer=''
        self.feed(html)
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='title': self.mode='title';self.buffer=''
        elif tag=='script' and attrs.get('type')=='application/ld+json': self.mode='jsonld';self.buffer=''
        elif tag=='link' and 'canonical' in attrs.get('rel','').split(): self.values['canonical']=attrs.get('href')
        elif tag=='meta':
            name=attrs.get('name',attrs.get('property',''))
            if name in ['description','robots']:self.values[name]=attrs.get('content')
            elif name.startswith(('og:','twitter:')):self.values['social'][name]=attrs.get('content')
    def handle_data(self,data):
        if self.mode:self.buffer+=data
    def handle_endtag(self,tag):
        if self.mode=='title' and tag=='title':self.values['title']=self.buffer;self.mode=None
        elif self.mode=='jsonld' and tag=='script':self.values['structuredData'].append(json.loads(self.buffer));self.mode=None

case=Path(__file__).resolve().parent
for route in ["cue-desk","shoe-bench"]:
 values={p.stem:Metadata(p.read_text()).values for p in sorted((case/"html"/route).glob("*.html"))}
 print(json.dumps({"route":route,"sources":values},ensure_ascii=False,indent=2))
