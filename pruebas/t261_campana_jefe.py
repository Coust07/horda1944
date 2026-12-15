import asyncio,sys
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2]))
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def fuera(pg):
    return await pg.evaluate("""[...document.querySelectorAll('#camp .ft,#camp .ct,#camp button,#camp .chip,#camp .nd,#camp .grp,#camp .plc,#camp .bd')].filter(e=>{const r=e.getBoundingClientRect(),S=e.closest('.cMapS');if(S){const s=S.getBoundingClientRect();return r.width&&(r.bottom>s.bottom+1||r.top<s.top-1)}return r.width&&(r.right>innerWidth+1||(!e.classList.contains('ct')&&r.bottom>innerHeight+1)||r.left<-1||r.top<-1)}).map(e=>e.textContent.trim().slice(0,18))""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana')")
        await pg.click('#mBeta');await pg.wait_for_timeout(500)
        # estado armado a mano: una pelea de jefe de noche con los 5 en la mesa, un caído y alguien tocando la puerta
        await pg.evaluate("""(async()=>{const P=CAMP.P;P.rac=6;P.salud=9;P.plantel[2].caido=1;P.plantel[2].hp=0;P.toca={nom:'Rossi',cl:'granadero',rg:'C'};P.dia=4;CAMP.pintar()})()""")
        await pg.wait_for_timeout(400);await pg.screenshot(path=f'/tmp/camp/A-bunker-{W}.png');chk(not await fuera(pg),'búnker cabe')
        await pg.click('[data-a="abre"]');await pg.wait_for_timeout(200)
        chk(await pg.evaluate("CAMP.P.plantel.length==6&&CAMP.P.rac==3"),'reclutar cuesta 3 raciones')
        await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300)
        await pg.evaluate("""(async()=>{const P=CAMP.P;P.hoy=3;P.limpios=['n1','n3'];P.pos='n3';CAMP.pintar()})()""");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'/tmp/camp/B-mapa-{W}.png');chk(not await fuera(pg),'mapa cabe '+str(await fuera(pg)))
        chk(await pg.locator('[data-a="marcha"]').count()==1,'sale la marcha forzada al caer la noche')
        await pg.evaluate("""(async()=>{CAMP.P.visto={'Caminante':1,'Perro infectado':1,'Artillero blindado':1};CAMP.P.reac={'Perro infectado':1};CAMP.P.binos=4;CAMP.P.plantel.forEach(s=>{if(!s.caido){s.hp=s.hpMax=30}});CAMP.P.salud=CAMP.P.saludMax=40;await CAMP.prepararPelea(CAMP.P.mapa.N.find(n=>n.id==='jefe'),'jefe',true);CAMP.pintar()})()""");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'/tmp/camp/C-informe-{W}.png');chk(not await fuera(pg),'informe cabe '+str(await fuera(pg)))
        await pg.click('[data-a="pelear"]');await pg.wait_for_timeout(2200)
        for _ in range(4):
            await pg.click('[data-a="fin"]');await pg.wait_for_timeout(400);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(300)
            if await pg.evaluate("CAMP.fase")!='pelea': break
        st=await pg.evaluate("CAMP.fase=='pelea'?[CAMP.C.ronda,CAMP.C.mesa.length,CAMP.C.mesa.filter(u=>u.pancho).length,CAMP.C.grupos.map(g=>g.length),CAMP.C.ola]:CAMP.fase");print('estado',st)
        await pg.screenshot(path=f'/tmp/camp/D-jefe-{W}.png');f=await fuera(pg);chk(not f,'pelea de jefe con todo en la mesa cabe '+str(f))
        if await pg.evaluate("CAMP.fase")=='pelea':
            chk(await pg.evaluate("CAMP.C.mesa.some(u=>u.pancho)"),'Belial le quita el nombre a alguien')
            i=await pg.evaluate("CAMP.C.mesa.findIndex(u=>u.pancho)")
            await pg.click(f'[data-a="u"][data-i="{i}"]');await pg.wait_for_timeout(200);await pg.screenshot(path=f'/tmp/camp/E-pancho-{W}.png')
            await pg.click('[data-a="nombra"]');await pg.wait_for_timeout(200)
            chk(await pg.evaluate(f"!CAMP.C.mesa[{i}].pancho&&CAMP.C.mando==2"),'decir su nombre cuesta 1 de Mando y lo recupera')
        # guardado: recargar regresa al mapa del mismo día
        dia=await pg.evaluate("CAMP.P.dia");await pg.reload();await pg.wait_for_timeout(900);await pg.click('#mBeta');await pg.wait_for_timeout(400)
        chk(await pg.evaluate("CAMP.fase")=='mapa' and await pg.evaluate("CAMP.P.dia")==dia and await pg.evaluate("CAMP.P.plantel.length")==6,'al recargar sigues en el mapa, mismo día y mismo pelotón')
        chk(not errs,'sin errores '+str(errs[:3]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
