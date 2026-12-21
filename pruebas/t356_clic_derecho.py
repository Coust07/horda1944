# Clic derecho en combate abre la carta grande (soldado, zombi, carta de la mano) y no rompe nada.
import asyncio,sys
from playwright.async_api import async_playwright
W=int(sys.argv[1]) if len(sys.argv)>1 else 1280;H=int(sys.argv[2]) if len(sys.argv)>2 else 720
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1200)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        await pg.evaluate("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;CAMP.pintar()})()""")
        await pg.wait_for_timeout(1500)
        chk(await pg.evaluate("CAMP.fase")=='pelea','en pelea')
        for sel,nom in [('[data-a="u"]','soldado'),('[data-a="z"]','zombi'),('.cMano [data-a="c"]','carta de la mano')]:
            e=await pg.query_selector(sel)
            if not e: chk(False,f'hay {nom}');continue
            await e.click(button='right');await pg.wait_for_timeout(400)
            t=await pg.evaluate("(document.querySelector('#camp .cModal')||{}).innerText||''")
            chk(len(t)>10,f'clic derecho en {nom} abre la carta: {t[:60]!r}')
            await pg.screenshot(path=f'/tmp/camp/cd-{nom.split()[0]}-{W}.png')
            await pg.keyboard.press('Escape');await pg.wait_for_timeout(200)
            if await pg.evaluate("!!document.querySelector('#camp .cModal')"):
                await pg.click('#camp .cModal[data-a="okz"]',position=dict(x=5,y=5));await pg.wait_for_timeout(250)
            chk(not await pg.evaluate("!!document.querySelector('#camp .cModal')"),f'se cierra ({nom})')
        chk(await pg.evaluate("CAMP.fase")=='pelea','sigue en pelea, nada se jugó')
        chk(not errs,f'sin errores {errs}')
        print(f'{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
