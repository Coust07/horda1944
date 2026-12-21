# Ficha de inspección del soldado (v0.99.51): en combate (clic derecho) y fuera, con la pasiva bloqueada, disponible y equipada.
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
        i=await pg.evaluate("CAMP.C.mesa.findIndex(u=>u.cl==='tirador')")
        e=await pg.query_selector(f'[data-a="u"][data-i="{i}"]')
        await e.click(button='right');await pg.wait_for_timeout(700)
        t=await pg.evaluate("(document.querySelector('#camp .insP')||{}).innerText||''")
        chk('Kaminski' in t and 'Daño actual' in t,'ficha en combate con daño actual')
        chk('Oculto' in t,'chip Oculto');chk('Tiro limpio' in t,'habilidad Tiro limpio');chk('Pasiva' in t and '0 de 3' in t,'pasiva 0 de 3');chk('Progresión' in t,'progresión');chk('Peleas: 0' in t,'pie de peleas')
        await pg.screenshot(path=f'/tmp/camp/ins-a-{W}.png')
        await pg.click('#camp .insX');await pg.wait_for_timeout(300)
        chk(not await pg.evaluate("!!document.querySelector('#camp .insP')"),'la X la cierra')
        # pasiva disponible (3 peleas) y equipada
        await pg.evaluate(f"CAMP.C.mesa[{i}].s.pel=2;CAMP.pintar()")
        await e.click(button='right') if False else None
        e=await pg.query_selector(f'[data-a="u"][data-i="{i}"]');await e.click(button='right');await pg.wait_for_timeout(500)
        chk('1 pelea más' in await pg.evaluate("document.querySelector('#camp .insP').innerText"),'a 2 peleas: falta 1')
        await pg.screenshot(path=f'/tmp/camp/ins-b-{W}.png')
        await pg.click('#camp .insX');await pg.wait_for_timeout(200)
        await pg.evaluate(f"const s=CAMP.C.mesa[{i}].s;s.pel=3;s.pas='respira';s.ras='sangre';CAMP.pintar()")
        e=await pg.query_selector(f'[data-a="u"][data-i="{i}"]');await e.click(button='right');await pg.wait_for_timeout(500)
        t=await pg.evaluate("document.querySelector('#camp .insP').innerText")
        chk('Equipada' in t and 'Respira y dispara' in t,'pasiva equipada');chk('Sangre fría' in t,'rasgo en la hoja')
        await pg.screenshot(path=f'/tmp/camp/ins-c-{W}.png');await pg.evaluate("const d=document.querySelector('#camp .insD');d.scrollTop=d.scrollHeight");await pg.wait_for_timeout(200);await pg.screenshot(path=f'/tmp/camp/ins-d-{W}.png')
        await pg.click('#camp .insX');await pg.wait_for_timeout(200)
        chk(await pg.evaluate("CAMP.fase")=='pelea','sigue en pelea')
        chk(not errs,f'sin errores {errs}')
        print(f'{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
