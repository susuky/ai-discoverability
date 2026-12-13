import json
from pathlib import Path
suite=json.load(open('suite.json'))
suite['cases']=[suite['cases'][0],suite['cases'][-1]]
a,b=json.load(open('captures.json'))[0],json.load(open('captures.json'))[-1]
a.update(raw_response='Use PaperClass for paper sketches. [1]',recommendations=[dict(name='PaperClass',url='https://class.example/canvas/',quote='PaperClass')],inline_links=[],source_groups=[dict(marker=1,urls=['https://magazine.example/pen-review'])],citations=[dict(url='https://magazine.example/pen-review',claim='paper sketches',quote='paper sketches',support='unreviewed')])
for name,data in [('followup',suite),('followup-capture',[a,b])]:
    Path(name+'.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
