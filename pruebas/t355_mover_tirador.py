import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1172,height=600));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1200)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        await pg.evaluate("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;CAMP.pintar()})()""")
        await pg.wait_for_timeout(1500)
        print(await pg.evaluate("CAMP.C.mesa.map((u,i)=>[i,u.s.nom,u.cl,u.pos,u.oculto,u.s.hp]).concat([['mando',CAMP.C.mando,CAMP.C.movio]])"))
        i=await pg.evaluate("CAMP.C.mesa.findIndex(u=>u.cl==='tirador')")
        if i<0: print('sin tirador');return
        u=await pg.query_selector(f'[data-a="u"][data-i="{i}"]');r=await u.bounding_box()
        # puesto vacío
        pts=await pg.evaluate("[...document.querySelectorAll('.cS .pto')].map(e=>{const r=e.getBoundingClientRect();return [+e.dataset.p,!!e.querySelector('[data-a=pto]'),r.x+r.width/2,r.y+r.height/2]})")
        print(pts)
        dest=[q for q in pts if q[1]][0]
        await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down()
        await pg.mouse.move(dest[2],dest[3],steps=12);await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/camp/kam-arr.png')
        print('mirando',await pg.evaluate("document.querySelector('#camp').classList.contains('mirando')||document.querySelector('.mirando')!=null"),'cmv',await pg.evaluate("!!document.querySelector('.cmv')"))
        await pg.mouse.up();await pg.wait_for_timeout(800)
        print('1a',await pg.evaluate(f"[CAMP.C.mesa[{i}].pos,CAMP.C.mando,CAMP.C.movio]"),errs)
        u=await pg.query_selector(f'[data-a="u"][data-i="{i}"]');r=await u.bounding_box()
        pts=await pg.evaluate("[...document.querySelectorAll('.cS .pto')].map(e=>{const r=e.getBoundingClientRect();return [+e.dataset.p,!!e.querySelector('[data-a=pto]'),r.x+r.width/2,r.y+r.height/2]})")
        dest=[q for q in pts if q[1]][-1]
        await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down()
        await pg.mouse.move(dest[2],dest[3],steps=12);await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/camp/kam-no.png')
        print('lente',await pg.evaluate("(document.querySelector('#cMira .lec')||{}).textContent"),'cno',await pg.evaluate("!!document.querySelector('.cno')"))
        await pg.mouse.up();await pg.wait_for_timeout(600)
        print('2a',await pg.evaluate(f"[CAMP.C.mesa[{i}].pos,CAMP.C.mando,CAMP.C.msg]"),errs)
        await b.close()
asyncio.run(main())
