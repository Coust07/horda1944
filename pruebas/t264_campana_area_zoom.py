import asyncio,sys
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (667,375)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('CON '+m.text[:200]) if m.type=='error' and 'Failed to load' not in m.text else None)
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana')")
        await pg.click('#mBeta');await pg.wait_for_timeout(300);await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300)
        await pg.evaluate("""(async()=>{CAMP.P.visto={'Caminante':1,'Perro infectado':1,'Artillero blindado':1,'Portador':1};CAMP.P.reac={'Portador':1};CAMP.P.plantel.forEach(s=>{s.hp=s.hpMax=20});await CAMP.prepararPelea(CAMP.P.mapa.N.find(n=>n.id==='jefe'),'jefe',false);CAMP.pintar()})()""")
        await pg.wait_for_timeout(300);await pg.click('[data-a="pelear"]');await pg.wait_for_timeout(2600)
        await pg.evaluate("CAMP.C.mesa[1].cl='granadero';CAMP.C.mesa[1].gran=2;CAMP.C.mesa[1].oculto=false;CAMP.C.muni=80;CAMP.pintar()");await pg.wait_for_timeout(500)
        u=await pg.query_selector('[data-a="u"][data-i="1"]');r=await u.bounding_box()
        g=await pg.query_selector_all('.grp');gr=await g[1].bounding_box()
        await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down()
        await pg.mouse.move(r['x']+120,r['y']-40,steps=5);await pg.wait_for_timeout(250);await pg.screenshot(path=f'/tmp/camp/area-libre-{W}.png')
        await pg.mouse.move(gr['x']+gr['width']/2,gr['y']+gr['height']/2,steps=8);await pg.wait_for_timeout(450);await pg.screenshot(path=f'/tmp/camp/area-fija-{W}.png')
        hp0=await pg.evaluate("CAMP.vivos().map(z=>z.hp).join()");await pg.mouse.up();await pg.wait_for_timeout(520);await pg.screenshot(path=f'/tmp/camp/area-golpe-{W}.png');await pg.wait_for_timeout(1500)
        print('granada',hp0,'->',await pg.evaluate("CAMP.vivos().map(z=>z.hp).join()"),'granadas',await pg.evaluate("CAMP.C.mesa[1].gran"),'mando',await pg.evaluate("CAMP.C.mando"))
        await pg.click('[data-a="z"]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/camp/zoom-z-{W}.png');await pg.mouse.click(5,5);await pg.wait_for_timeout(200)
        await pg.click('.ct:not(.t-mun)');await pg.wait_for_timeout(250);await pg.click('[data-a="info"]');await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/camp/zoom-c-{W}.png');await pg.mouse.click(5,5);await pg.wait_for_timeout(200)
        await pg.click('[data-a="fin"]');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/tmp/camp/turno-z-{W}.png');await pg.wait_for_timeout(6000)
        await pg.screenshot(path=f'/tmp/camp/ronda2-jefe-{W}.png')
        print('errores',errs[:4])
        await b.close()
asyncio.run(main())
