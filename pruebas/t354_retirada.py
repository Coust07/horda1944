import asyncio,sys
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (667,375)
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana')")
        await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300)
        await pg.click('.nd.alc');await pg.wait_for_timeout(250)
        if await pg.evaluate("!!document.querySelector('#camp .pop [data-a=\"ir\"]')"):await pg.click('#camp .pop [data-a="ir"]')
        await pg.wait_for_timeout(400)
        chk(await pg.evaluate("CAMP.fase")=='informe','llega al informe')
        pos0,hoy0,nodo=await pg.evaluate("[CAMP.P.pos,CAMP.P.hoy,CAMP.C.nodo]")
        await pg.screenshot(path=f'/tmp/camp/ret-a-{W}.png')
        await pg.click('[data-a="retirar"]');await pg.wait_for_timeout(200)
        chk(await pg.evaluate("CAMP.fase")=='informe','el primer toque solo pide confirmar')
        chk('SEGURO' in await pg.inner_text('[data-a="retirar"]'),'el botón pregunta ¿SEGURO?')
        await pg.screenshot(path=f'/tmp/camp/ret-b-{W}.png')
        await pg.wait_for_timeout(3800)
        chk('SEGURO' not in await pg.inner_text('[data-a="retirar"]'),'si no confirmas, vuelve solo a RETIRARSE')
        await pg.click('[data-a="retirar"]');await pg.wait_for_timeout(150);await pg.click('[data-a="retirar"]');await pg.wait_for_timeout(500)
        r=await pg.evaluate("[CAMP.fase,CAMP.P.pos,CAMP.P.hoy,CAMP.C,CAMP.P.limpios.includes('"+nodo+"'),CAMP.P.stats.retiradas]")
        chk(r[0]=='mapa','regresa al mapa');chk(r[1]==pos0,'se queda donde estaba');chk(r[2]==hoy0+1,f'pierde una parada ({hoy0}->{r[2]})');chk(r[3] is None,'sin pelea abierta');chk(not r[4],'la casilla sigue con zombis');chk(r[5]==1,'cuenta la retirada')
        await pg.screenshot(path=f'/tmp/camp/ret-c-{W}.png')
        chk(await pg.evaluate("!!document.querySelector('#camp .cModal')") ,'sale el aviso de RETIRADA')
        chk(not errs,'sin errores '+str(errs))
        await b.close()
    print(f'\n{ok} OK, {mal} MAL')
asyncio.run(main())
