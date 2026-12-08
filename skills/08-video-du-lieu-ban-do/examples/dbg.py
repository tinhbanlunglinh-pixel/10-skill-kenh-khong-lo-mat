import sys,os,asyncio
sys.path.insert(0,'../scripts');import dat as ui,dat_story as ms
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for i,js in enumerate(ms.S):
            pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
            open('/tmp/y.html','w').write(ui.scene_html(js));await pg.goto('file:///tmp/y.html');await pg.wait_for_timeout(300);print(i,errs[:2],flush=True);await pg.close()
        await b.close()
asyncio.run(main())
