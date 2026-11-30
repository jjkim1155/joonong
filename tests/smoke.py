from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for route in ['home','detail?005930','signup','login','passes','checkout?QUARTER','result','my','about','support']:
  page.goto(base+'/index.html#'+route);page.wait_for_timeout(150);assert page.locator('main').inner_text().strip();print(route,'OK')
 for route in ['dashboard','members','payments','images','stats','support']:
  page.goto(base+'/admin/index.html#'+route);page.wait_for_timeout(150);assert page.locator('#main').inner_text().strip();print('admin/'+route,'OK')
 page.goto(base+'/index.html#detail?005930');page.wait_for_timeout(150);page.locator('.detail-head button').click();assert page.locator('.detail-head button').inner_text()==page.locator('.detail-actions button').last.inner_text();print('favorite sync OK')
 page.goto(base+'/index.html#checkout?QUARTER');page.wait_for_timeout(150);page.locator('.checkout-agree input').check();page.locator('.pass-pay').click();page.wait_for_timeout(150);assert '결제 완료' in page.locator('#content').inner_text();print('demo checkout OK')
 assert not errors,errors
 b.close()
server.shutdown()
