from pathlib import Path
from playwright.sync_api import sync_playwright
import csv, io, os
root=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
 for name,opts in [('desktop',{'viewport':{'width':1440,'height':900}}),('iPhone',dict(p.devices['iPhone 13'])),('Android',dict(p.devices['Pixel 7'])),('small mobile',{'viewport':{'width':320,'height':568},'is_mobile':True,'has_touch':True})]:
  opts.pop('default_browser_type',None)
  c=b.new_context(**opts,accept_downloads=True); page=c.new_page(); errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.set_content((root/'index.html').read_text());page.set_default_timeout(4000)
  assert page.locator('#nav button').count()==10
  for i in range(10):
   page.locator('#nav button').nth(i).click(); assert page.locator('#nav button.active').count()==1
   defaults=[page.locator(f'#p{j}').input_value() for j in range(3)]
   for j in range(3):
    s=page.locator(f'#p{j}')
    for key in ['Home','End']:
     s.press(key); assert page.locator(f'#o{j}').inner_text()==s.input_value(); assert not any(x in page.locator('#results').inner_text() for x in ['NaN','Infinity'])
   with page.expect_download() as d: page.locator('#download').click()
   rows=list(csv.reader(io.StringIO(Path(d.value.path()).read_text()))); assert len(rows)>=6 and all(len(r)==5 for r in rows)
   page.locator('#copy').click(); page.wait_for_function("document.querySelector('#status').textContent.length > 0"); assert 'Hypothetical scenario' in page.locator('#status').inner_text() or page.locator('#status').inner_text()=='Copied.'
   page.locator('#reset').click(); assert [page.locator(f'#p{j}').input_value() for j in range(3)]==defaults
   dim=page.evaluate('({width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth})')
   assert dim['scroll']<=dim['width'],(name,i,dim)
  assert not errors,errors
  print(name,'10 experiments passed',flush=True);c.close()
 b.close()
