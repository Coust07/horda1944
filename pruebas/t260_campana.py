import asyncio,sys,json
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (667,375)
LANG=sys.argv[3] if len(sys.argv)>3 else 'es'
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H),has_touch=False);pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('CON '+m.text[:300]) if m.type=='error' and 'Failed to load' not in m.text else None)
        await ctx.add_init_script(f"try{{localStorage.setItem('horda1944_idioma','{LANG}')}}catch(e){{}}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana')")
        await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'/tmp/camp/a-bunker-{W}.png')
        await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'/tmp/camp/b-mapa-{W}.png')
        await pg.click('.nd.alc');await pg.wait_for_timeout(250)
        if await pg.evaluate("!!document.querySelector('#camp .pop [data-a=\"ir\"]')"):await pg.click('#camp .pop [data-a="ir"]')   # camino en niebla (beta 0.16): con miradas, tocar una «???» abre el globo MIRAR / IR A CIEGAS
        await pg.wait_for_timeout(400)
        chk(await pg.evaluate("CAMP.fase")=='informe','llega al informe')
        o1=await pg.evaluate("CAMP.C.orden.slice()")
        await pg.locator('[data-a="ent"]').nth(0).click();await pg.locator('[data-a="ent"]').nth(2).click();await pg.wait_for_timeout(150)
        o2=await pg.evaluate("CAMP.C.orden.slice()");chk(o1[0]==o2[2] and o1[2]==o2[0],'cambia el orden de entrada')
        await pg.locator('[data-a="ent"]').nth(0).click();await pg.locator('[data-a="ent"]').nth(2).click();await pg.wait_for_timeout(150)
        f1=await pg.evaluate("JSON.stringify(CAMP.C.form)")
        await pg.locator('[data-a="frm"]').nth(0).click();await pg.locator('[data-a="frm"]').nth(1).click();await pg.wait_for_timeout(150)
        f2=await pg.evaluate("JSON.stringify(CAMP.C.form)");chk(f1!=f2,'cambia dos soldados de puesto en la formación')
        await pg.locator('[data-a="frm"]').nth(0).click();await pg.locator('[data-a="frm"]').nth(1).click();await pg.wait_for_timeout(150)
        chk(await pg.evaluate("JSON.stringify(CAMP.C.form)")==f1,'y los regresa')
        await pg.screenshot(path=f'/tmp/camp/c-informe-{W}.png')
        await pg.click('[data-a="pelear"]');await pg.wait_for_timeout(2600)
        chk(await pg.evaluate("CAMP.fase=='pelea'&&CAMP.C.mesa.length==2&&CAMP.C.mando==3"),'pelea: entran 2 y hay 3 de Mando')
        chk(await pg.evaluate("CAMP.C.mesa[1].oculto===true"),'el tirador entra oculto')
        chk(await pg.evaluate("CAMP.C.grupos.flat().some(z=>z.prov>0)"),'la bengala atrajo zombis')
        # munición a toques
        n=await pg.evaluate("CAMP.C.mano.filter(k=>k.startsWith('mun')).length")
        for _ in range(n):
            await pg.click('.ct.t-mun');await pg.wait_for_timeout(120)
        m0=await pg.evaluate("CAMP.C.muni");print('munición',m0)
        await pg.evaluate("CAMP.C.muni=60");await pg.evaluate("CAMP.pintar()")
        # flecha cancelada: no gasta
        u=await pg.query_selector('[data-a="u"][data-i="0"]');r=await u.bounding_box()
        await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down()
        await pg.mouse.move(r['x']+140,r['y']-20,steps=6);await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'/tmp/camp/e-flecha-{W}.png')
        await pg.mouse.up();await pg.wait_for_timeout(250)
        chk(await pg.evaluate("CAMP.C.mando==3&&CAMP.C.muni==60"),'soltar la flecha fuera de un zombi no gasta nada')
        # flecha sobre un zombi: ataca
        z=await pg.query_selector('[data-a="z"]');zr=await z.bounding_box();hp0=await pg.evaluate("CAMP.C.grupos.flat().map(z=>z.hp).reduce((a,b)=>a+b,0)")
        u=await pg.query_selector('[data-a="u"][data-i="0"]');r=await u.bounding_box()
        await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down()
        await pg.mouse.move(zr['x']+zr['width']/2,zr['y']+zr['height']/2,steps=8);await pg.wait_for_timeout(250)
        await pg.screenshot(path=f'/tmp/camp/f-flecha-fija-{W}.png')
        await pg.mouse.up();await pg.wait_for_timeout(900)
        hp1=await pg.evaluate("CAMP.C?CAMP.C.grupos.flat().filter(z=>z.hp>0).map(z=>z.hp).reduce((a,b)=>a+b,0):0")
        chk(hp1<hp0 and await pg.evaluate("CAMP.C.mando==2&&CAMP.C.muni==50"),f'la flecha ataca: salud zombi {hp0}->{hp1}, gasta 1 Mando y 10 de munición')
        # a toques: tirador
        await pg.click('[data-a="u"][data-i="1"]');await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'/tmp/camp/g-sel-{W}.png')
        await pg.click('[data-a="z"]');await pg.wait_for_timeout(900)
        chk(await pg.evaluate("CAMP.C.mando==1"),'a toques también ataca')
        await pg.click('[data-a="u"][data-i="0"]');await pg.wait_for_timeout(150)
        chk(await pg.evaluate("CAMP.C.mando==1"),'un soldado que ya actuó no gasta al tocarlo')
        await pg.click('[data-a="fin"]');await pg.wait_for_timeout(400);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(300)
        chk(await pg.evaluate("CAMP.fase!='pelea'||CAMP.C.ronda==2"),'pasa a la ronda 2')
        await pg.screenshot(path=f'/tmp/camp/h-ronda2-{W}.png')
        # se sale de los bordes
        fuera=await pg.evaluate("""[...document.querySelectorAll('#camp .ft,#camp .ct,#camp button,#camp .chip,#camp .grp,#camp .plc,#camp .bd')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>innerWidth+1||(!e.classList.contains('ct')&&r.bottom>innerHeight+1)||r.left<-1||r.top<-1)}).map(e=>e.textContent.trim().slice(0,20))""")
        chk(not fuera,'nada se sale de la pantalla '+str(fuera))
        # el bot termina la partida
        r=await pg.evaluate("CAMP.auto(600)");print('BOT',r)
        chk(r['fin'] is not None,'el bot llega a un final')
        await pg.wait_for_timeout(300);await pg.screenshot(path=f'/tmp/camp/i-fin-{W}.png')
        chk(not errs,'sin errores '+str(errs[:4]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
