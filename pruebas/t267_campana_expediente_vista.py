import asyncio,sys
from playwright.async_api import async_playwright
W,H=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (667,375)
L=sys.argv[3] if len(sys.argv)>3 else 'es'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=W,height=H));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script(f"try{{localStorage.setItem('horda1944_idioma','{L}')}}catch(e){{}}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana')")
        await pg.click('#mBeta');await pg.wait_for_timeout(400)
        # estados variados: abatidos, reacción vista, identificados
        await pg.evaluate("""(()=>{const P=CAMP.P;const m={'Caminante':6,'Rezagado':2,'Perro infectado':1,'Enfermera infectada':1,'Portador':3,'Soldado infectado':2,'Corredor':1,'Artillero blindado':1,'Tanquista infectado':1,'El Remendado':1};
          Object.assign(P.muertos,m);['Gaseado','Corneta','Comando infectado'].forEach(n=>P.visto[n]=1);Object.keys(m).forEach(n=>P.visto[n]=1);
          Object.assign(P.reac,{'Portador':1,'Perro infectado':1,'Tanquista infectado':1,'El Remendado':1});Object.assign(P.ident,{'Caminante':1,'Portador':1,'El Remendado':1});CAMP.pintar()})()""")
        await pg.wait_for_timeout(300);await pg.screenshot(path=f'/tmp/camp/X-bunker-{W}.png')
        await pg.click('[data-a="xpo"]');await pg.wait_for_timeout(900);await pg.screenshot(path=f'/tmp/camp/X-lista-{W}.png')
        for i,nm in ((0,'caminante'),(5,'portador'),(3,'perro'),(7,'gaseado'),(13,'remendado')):
            await pg.click(f'[data-a="xpL"]') if await pg.query_selector('[data-a="xpL"]') else None
            await pg.wait_for_timeout(200);await pg.click(f'[data-a="xpA"][data-i="{i}"]');await pg.wait_for_timeout(1200);await pg.screenshot(path=f'/tmp/camp/X-{nm}-{W}.png')
        z=await pg.query_selector('.xpZona');r=await z.bounding_box()
        await pg.mouse.click(r['x']+r['width']*0.42,r['y']+r['height']*0.3);await pg.wait_for_timeout(600);await pg.screenshot(path=f'/tmp/camp/X-zoom-{W}.png')
        await pg.mouse.move(r['x']+r['width']*0.5,r['y']+r['height']*0.5);await pg.mouse.down();await pg.mouse.move(r['x']+r['width']*0.5+80,r['y']+r['height']*0.5-120,steps=6);await pg.mouse.up();await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'/tmp/camp/X-zoom2-{W}.png')
        print('errores',errs[:4])
        await b.close()
asyncio.run(main())
