from playwright.sync_api import sync_playwright
from pathlib import Path
import json, datetime
def snap(p,name):
    print(name,p.url,p.locator('body').inner_text())
    print(p.locator('body').aria_snapshot())
    print(p.evaluate("({innerWidth, innerHeight, scrollWidth:document.documentElement.scrollWidth, scrollHeight:document.documentElement.scrollHeight})"))
    p.wait_for_timeout(350)
    p.screenshot(path=f'{name}.png')
url='https://susuky.github.io/productive-ui/apps/recall/'
print(datetime.datetime.now(datetime.timezone.utc))
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/home/nvidia/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell',headless=True,args=['--disable-gpu'])
    try:
        c=br.new_context(viewport={'width':1280,'height':800},accept_downloads=True,locale='en-US',timezone_id='Asia/Taipei')
        p=c.new_page()
        p.set_default_timeout(7000)
        print(p.goto(url,timeout=22000).status)
        with p.expect_file_chooser() as fc:
            p.get_by_role('button',name='Import backup').click()
        fc.value.set_files('progress.json')
        imp=p.get_by_role('button',name='Import',exact=True)
        imp.click()
        def act(name):
            p.get_by_role('button',name=name,exact=True).click()
        act('All cards')
        snap(p,'edit-01')
        if p.get_by_role('button',name='Import CSV',exact=True).count():
            act('Import CSV')
            snap(p,'edit-02')
        act('Close')
        act('Forest 甲 · Deck settings')
        print(p.locator('body').aria_snapshot())
        if p.get_by_role('button',name='Import CSV',exact=True).count():
            act('Import CSV')
            print(p.locator('body').aria_snapshot())
            Path('revised.csv').write_text('question,answer\nle sentier,小路\nla clairière,林間空地\n')
            p.get_by_role('button',name='Choose CSV',exact=True).set_input_files('revised.csv')
            p.wait_for_function("document.querySelector('textarea').value.includes('小路')")
            act('Preview')
            snap(p,'edit-03')
        p.get_by_role('radio',name='Use CSV 小路').check()
        act('Apply')
        p.reload()
        act('All cards')
        snap(p,'edit-04')
        act('Close')
        act('Backup')
        with p.expect_download() as dl:
            act('Export all decks as JSON')
        dl.value.save_as('progress-revised.json')
        a,b=[json.loads(Path(f).read_text())['decks'][0] for f in ['progress.json','progress-revised.json']]
        print('original',a,'result',b)
        assert a['cards'][1]==b['cards'][1] and dict(a['cards'][0],back='小路')==b['cards'][0] and b['queue']==a['queue']
        print('Corrected answer, due dates, level, review day, remaining queue and untouched card confirmed.')
        c.close()
    finally:
        br.close()
