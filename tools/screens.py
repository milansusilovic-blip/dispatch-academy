"""Store screenshots for Jetsetique, taken in CI with the real fonts (needs internet for Google Fonts).
Writes out/iphone-6.9-N.png (1290x2796) and out/android-N.png (1080x1920)."""
import asyncio, os, pathlib
from playwright.async_api import async_playwright
GAME = pathlib.Path('game/index.html').resolve().as_uri()
OUT = pathlib.Path('out'); OUT.mkdir(exist_ok=True)
SIZES = [('iphone-6.9', 430, 932), ('android', 360, 640)]
async def shots(b, tag, w, h):
    pg = await (await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=3)).new_page()
    await pg.emulate_media(reduced_motion='reduce')
    await pg.goto(GAME); await pg.wait_for_timeout(800)
    await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(1500)
    await pg.evaluate("document.fonts.ready")
    n = [0]
    async def snap(wait=600):
        await pg.wait_for_timeout(wait); n[0] += 1
        await pg.screenshot(path=str(OUT / f'{tag}-{n[0]}.png'))
    await snap()                                                    # 1 title screen
    await pg.click('[data-go]'); await pg.wait_for_timeout(500)
    await pg.evaluate("""const S=__t.S;S.tut=0;S.nudge=null;S.money=4800;S.fol=6400;S.trips=5;S.petAsked=true;
      S.visited=['paris','milan','santorini','venice'];S.cards=['paris','milan','santorini','venice'];S.tab='fly';S.sel='ibiza';__t.render()""")
    await snap()                                                    # 2 map + flights
    await pg.evaluate("__t.S.city='ibiza';__t.S.visited.push('ibiza');__t.S.sel=null;__t.S.tab='shop';__t.render()")
    await snap()                                                    # 3 Ibiza parties + Coco card
    await pg.evaluate("document.querySelector('[data-a=buy]').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelectorAll('[data-a=buy]')[1]&&document.querySelectorAll('[data-a=buy]')[1].click()")
    await pg.evaluate("__t.S.pet=true;__t.S.tab='earn';__t.render()")
    await snap()                                                    # 4 Earn money
    await pg.evaluate("document.querySelector('.ecard [data-a=shoot]').click()"); await pg.wait_for_timeout(3200)
    await snap(200)                                                 # 5 photo shoot with Coco
    gp = await pg.query_selector('.gpost')
    if gp: await gp.click(); await pg.wait_for_timeout(4200); await snap(200)   # 6 Glimmer likes
    d = await pg.query_selector('#shfx .done')
    if d: await d.click(); await pg.wait_for_timeout(300)
    await pg.evaluate("__t.S.tab='goals';__t.render()"); await pg.wait_for_timeout(300)
    c = await pg.query_selector('[data-a=card][data-c=santorini]')
    if c: await c.click(); await snap()                             # 7 postcard
    await pg.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        for t, w, h in SIZES: await shots(b, t, w, h)
        await b.close()
    print(sorted(os.listdir(OUT)))
asyncio.run(main())
