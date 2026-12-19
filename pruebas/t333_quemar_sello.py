# t333 · v0.99.1: el sello «+N» de la carta elegida es el botón QUEMAR, y un arma que no alcanzas a pagar se puede arrastrar al contador.
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    ok=0;tot=0
    def chk(c,t):
        nonlocal ok,tot;tot+=1;ok+=1 if c else 0;print(('  ok  ' if c else '  MAL ')+t)
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1482,height=676));pg=await ctx.new_page();ev=pg.evaluate;errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");await ev('CAMP.abrir()');await pg.wait_for_timeout(400)
        await ev("""(async()=>{CAMP.T.menor=1;CAMP.turbo=false;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar()})()""")
        await pg.wait_for_timeout(3000);await ev("Object.keys(CAMP.QUEMA_X).forEach(k=>delete CAMP.QUEMA_X[k])")
        async def pon(k,muni):
            i=await ev(f"(()=>{{const C=CAMP.C;C.mano=['{k}','sacos','cubierto','menor_fusilero'];C.sel=null;C.muni={muni};CAMP.pintar();return 0}})()");await pg.wait_for_timeout(350);return i
        # 1) Garand con munición de sobra: elegir y tocar su sello
        await pon('garand',30)
        chk(await ev("document.querySelector('#camp .cMano .ct[data-i=\"0\"] .pq').textContent")=='+20','sin elegir, el sello dice +20')
        chk(await pg.query_selector('#camp .cMano .pq.qsel') is None,'y todavía no es botón')
        c=await pg.query_selector('#camp .cMano .ct[data-i="0"]');bb=await c.bounding_box();await pg.mouse.click(bb['x']+bb['width']/2,bb['y']+30);await pg.wait_for_timeout(500)
        q=await pg.query_selector('#camp .cMano .ct.sel .pq.qsel')
        chk(q is not None and ('+20' in (await q.text_content())) and (await q.text_content()).strip()!='+20','al elegir el Garand su sello se vuelve QUEMAR +20')
        qb=await q.bounding_box();await pg.mouse.click(qb['x']+qb['width']/2,qb['y']+qb['height']/2);await pg.wait_for_timeout(900)
        r=await ev("({m:CAMP.C.muni,n:CAMP.C.mano.length,d:CAMP.C.desc.includes('garand')})")
        chk(r=={'m':50,'n':3,'d':True},f'tocar el sello quema el Garand: +20 y al descarte {r}')
        # 2) Garand sin munición: arrastrarlo al contador
        await pon('garand',0)
        c=await pg.query_selector('#camp .cMano .ct[data-i="0"]');bb=await c.bounding_box();mu=await pg.query_selector('#camp .cRec [data-id="muni"]');mb=await mu.bounding_box()
        await pg.mouse.move(bb['x']+bb['width']/2,bb['y']+20);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(bb['x']+bb['width']/2,bb['y']-60,steps=6);await pg.mouse.move(mb['x']+mb['width']/2,mb['y']+mb['height']/2,steps=12);await pg.wait_for_timeout(200);await pg.mouse.up();await pg.wait_for_timeout(1000)
        r=await ev("({m:CAMP.C.muni,n:CAMP.C.mano.length})")
        chk(r=={'m':20,'n':3},f'sin munición, el Garand arrastrado al contador sí se quema {r}')
        # 3) sin munición y soltado sobre un zombi: no dispara ni se pierde
        await pon('garand',0)
        z=await pg.query_selector('#camp [data-a="z"]')
        if z:
            zb=await z.bounding_box();c=await pg.query_selector('#camp .cMano .ct[data-i="0"]');bb=await c.bounding_box()
            await pg.mouse.move(bb['x']+bb['width']/2,bb['y']+20);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(bb['x']+bb['width']/2,bb['y']-60,steps=6);await pg.mouse.move(zb['x']+zb['width']/2,zb['y']+zb['height']/2,steps=12);await pg.wait_for_timeout(200);await pg.mouse.up();await pg.wait_for_timeout(900)
            r=await ev("({m:CAMP.C.muni,n:CAMP.C.mano.length,g:CAMP.C.mano[0]})")
            chk(r=={'m':0,'n':4,'g':'garand'},f'sin munición y soltado sobre un zombi: no pasa nada {r}')
        # 4) la orden del héroe no trae sello de quemar
        i=await ev("CAMP.C.mano.indexOf('menor_fusilero')")
        chk(await pg.query_selector(f'#camp .cMano .ct[data-i="{i}"] .pq') is None,'la orden del héroe no trae sello')
        chk(errs==[],f'sin errores de página {errs[:2]}')
        await b.close()
    print(f'{ok} OK, {tot-ok} MAL');sys.exit(0 if ok==tot else 1)
asyncio.run(main())
