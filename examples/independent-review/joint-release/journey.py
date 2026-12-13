from playwright.sync_api import sync_playwright
from pathlib import Path
import json, datetime
def snap(p,name):
    print(name,p.url,p.locator('body').inner_text())
    print(p.locator('body').aria_snapshot())
    print(p.evaluate("({innerWidth, innerHeight, scrollWidth:document.documentElement.scrollWidth, scrollHeight:document.documentElement.scrollHeight})"))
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
        snap(p,'desk-01')
        def button(pg, name):
            return pg.get_by_role('button',name=name,exact=True)
        for _ in range(8):
            p.keyboard.press('Tab')
            current=p.locator(':focus').inner_text()
            print('focus',current)
            if current=='Import CSV': break
        assert current=='Import CSV'
        p.keyboard.press('Enter')
        snap(p,'desk-02')
        with p.expect_download() as dl:
            p.get_by_role('link',name='Example CSV').press('Enter')
        print('download',dl.value.url)
        dl.value.save_as('download.csv')
        print(Path('download.csv').read_text())
        p.get_by_role('textbox',name='Deck name').fill('Forest 甲')
        button(p,'Choose CSV').set_input_files('download.csv')
        p.wait_for_function("document.querySelector('textarea').value.includes('小徑')")
        print('header was checked',p.get_by_role('checkbox').is_checked())
        p.get_by_role('checkbox').check()
        button(p,'Preview').press('Enter')
        snap(p,'desk-03')
        button(p,'Import').press('Enter')
        snap(p,'desk-04')
        for option in ['Start','Study now','Start review','Reveal answer','Show answer','Got it Tomorrow','Backup']:
            if button(p,option).count():
                button(p,option).press('Enter')
                print(option,p.locator('body').aria_snapshot())
        snap(p,'desk-05')
        with p.expect_download() as dl:
            button(p,'Export all decks as JSON').press('Enter')
        dl.value.save_as('progress.json')
        print('exported',Path('progress.json').read_text())
        c.close()
        phone=br.new_context(viewport={'width':320,'height':568},has_touch=True,is_mobile=True,locale='zh-TW',timezone_id='Asia/Taipei')
        m=phone.new_page()
        m.set_default_timeout(6000)
        print('mobile',m.goto(url,timeout=25000).status)
        snap(m,'phone-01')
        with m.expect_file_chooser() as fc:
            m.get_by_role('button',name='Import backup').or_(m.get_by_role('button',name='匯入備份')).tap()
        fc.value.set_files('progress.json')
        m.wait_for_timeout(250)
        snap(m,'phone-02')
        button(m,'匯入').tap()
        m.wait_for_timeout(250)
        snap(m,'phone-03')
        m.reload()
        for name in ['顯示答案','翻開答案','看答案','Show answer','Reveal answer']:
            if button(m,name).count():
                button(m,name).tap()
        snap(m,'phone-04')
        button(m,'Undo').tap()
        snap(m,'phone-05')
        m.reload()
        snap(m,'phone-06')
        phone.close()
    finally:
        br.close()
