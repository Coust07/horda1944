# t334 · v0.99.4: botón VER TODO del mapa (zoom out) y acercar tocando un lugar.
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
        await ev("(()=>{CAMP.turbo=false;CAMP.nueva();CAMP.salir();CAMP.pintar()})()");await pg.wait_for_timeout(1500)
        chk(await ev("CAMP.fase")=='mapa','estamos en el mapa')
        geo="(()=>{const S=document.querySelector('#camp .cMapS'),W=document.querySelector('#camp .cMapW'),s=S.getBoundingClientRect(),w=W.getBoundingClientRect();return {sw:Math.round(s.width),ww:Math.round(w.width),wh:Math.round(w.height),sh:Math.round(s.height),sx:Math.round(S.scrollLeft),lejos:!!CAMP.MAPA.lejos,btn:(document.querySelector('#camp .cZm')||{}).textContent,nd:getComputedStyle(document.querySelector('#camp .nd')).pointerEvents}})()"
        g0=await ev(geo)
        chk(g0['ww']>g0['sw']*2 and not g0['lejos'] and g0['btn'],f'normal: el mapa mide más del doble de la pantalla y hay botón {g0}')
        await pg.screenshot(path='/tmp/t334_a.png')
        await pg.click('#camp .cZm');await pg.wait_for_timeout(900);g1=await ev(geo)
        chk(g1['lejos'] and abs(g1['ww']-g1['sw'])<=3 and g1['sx']==0,f'VER TODO: el mapa entero cabe a lo ancho {g1}')
        chk(abs(g1['wh']/g1['sh']-g1['sw']/g0['ww'])<.02,'conserva su proporción (se encoge parejo)')
        chk(g1['nd']=='none' and g1['btn']!=g0['btn'],'en la vista general las casillas no se tocan y el botón dice ACERCAR')
        await pg.screenshot(path='/tmp/t334_b.png')
        pos0=await ev("CAMP.P.pos+'|'+CAMP.P.hoy")
        s=await ev("(()=>{const r=document.querySelector('#camp .cMapS').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
        await pg.mouse.click(s[0]+s[2]*.8,s[1]+s[3]*.5);await pg.wait_for_timeout(900);g2=await ev(geo)
        esp=.8*g0['ww']-g0['sw']/2
        chk((not g2['lejos']) and abs(g2['sx']-min(g0['ww']-g0['sw'],esp))<40,f'tocar al 80% acerca ahí (scroll {g2["sx"]}, esperado ~{round(min(g0["ww"]-g0["sw"],esp))})')
        chk(await ev("CAMP.P.pos+'|'+CAMP.P.hoy")==pos0,'tocar en la vista general no mueve al pelotón ni gasta parada')
        chk(g2['nd']!='none','ya de cerca las casillas vuelven a tocarse')
        # rueda hacia arriba también acerca; salir del mapa apaga la vista general
        await pg.click('#camp .cZm');await pg.wait_for_timeout(600);await pg.mouse.move(s[0]+s[2]*.1,s[1]+s[3]*.5);await pg.mouse.wheel(0,-200);await pg.wait_for_timeout(700);g3=await ev(geo)
        chk((not g3['lejos']) and g3['sx']<60,f'rueda hacia arriba acerca donde está el cursor {g3["sx"]}')
        await pg.click('#camp .cZm');await pg.wait_for_timeout(500)
        await ev("(()=>{CAMP.fase='bunker';CAMP.pintar()})()");await pg.wait_for_timeout(400)
        chk(not await ev("!!CAMP.MAPA.lejos"),'al salir del mapa se apaga la vista general')
        chk(errs==[],f'sin errores de página {errs[:2]}')
        await b.close()
    print(f'{ok} OK, {tot-ok} MAL');sys.exit(0 if ok==tot else 1)
asyncio.run(main())
