# BASE NUEVA, quemar cartas (etapa 66): baraja de 12 sin munición, valor de parque, quemar por botón, por el contador y arrastrando,
# (la orden menor del héroe se apaga aquí con T.menor=0: tiene su propia prueba, t325)
# guardar 2 al acabar la ronda, tope de 30 de munición; y sin ?nueva todo sigue igual
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,x)
async def pelea(pg,ev):
    await ev("localStorage.removeItem('nmd1944_campana')");await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
    await ev('CAMP.abrir()');await pg.wait_for_timeout(400)
    await ev("""(async()=>{CAMP.T.menor=0;CAMP.turbo=false;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar()})()""")
    await pg.wait_for_timeout(2500)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));ev=pg.evaluate
        # --- sin ?nueva: como antes
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(1500);await pelea(pg,ev)
        r=await ev("({n:CAMP.P.mazo.length,mun:CAMP.P.mazo.filter(k=>CAMP.CARTAS[k].t==='mun').length,pq:document.querySelectorAll('.cMano .pq').length,T:CAMP.T.parque})")
        chk('sin ?nueva la baraja sigue de 16 con 7 de munición',r['n']==16 and r['mun']==7 and r['T']==0,r);chk('sin ?nueva las cartas no enseñan parque',r['pq']==0,r)
        # --- con ?nueva
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500);await pelea(pg,ev)
        # desde la etapa 9 hay cartas que al quemarlas hacen algo (Café roba 1): aquí se prueba solo el quemado, así que se apagan
        await ev("Object.keys(CAMP.QUEMA_X).forEach(k=>delete CAMP.QUEMA_X[k])")
        r=await ev("({n:CAMP.P.mazo.length,mun:CAMP.P.mazo.filter(k=>CAMP.CARTAS[k].t==='mun').length,pq:[...document.querySelectorAll('.cMano .pq')].map(e=>e.textContent),mano:CAMP.C.mano.slice(),muni:CAMP.C.muni,T:CAMP.T.parque,prem:CAMP.PREMIOS.includes('mun20')})")
        chk('con ?nueva la baraja es de 17 (12 + 2 trampas + 3 accesorios) y sin munición',r['n']==17 and r['mun']==0 and r['T']==1,r);chk('la mano es de 5 y cada carta enseña su parque',len(r['mano'])==5 and len(r['pq'])==5,r)
        chk('Munición x20 ya no sale de premio',not r['prem'],r)
        v=await ev("['cubierto','garand','todos','katana','cafe','cubierto+agil'].map(k=>CAMP.parqueDe(k))");chk('valores de parque 30/20/10',v==[30,20,10,10,20,30],v)
        # quemar con el botón de la barra
        k0=r['mano'][0];pq0=await ev(f"CAMP.parqueDe('{k0}')")
        await pg.click('.cMano .ct[data-i="0"]');await pg.wait_for_timeout(500)
        bt=await pg.query_selector('button[data-a="quema"]');chk('al elegir una carta sale el botón QUEMAR',bt is not None)
        tx=await bt.inner_text() if bt else '';chk('el botón dice cuánto carga',str(pq0) in tx,tx)
        qm=await ev("!!document.querySelector('.cRec [data-id=\"muni\"].qm')");chk('el contador de munición se enciende como blanco',qm)
        await bt.click();await pg.wait_for_timeout(900)
        r2=await ev("({muni:CAMP.C.muni,mano:CAMP.C.mano.length,desc:CAMP.C.desc.slice(),mazo:CAMP.P.mazo.length})")
        chk('quemar suma su parque y la carta va al descarte',r2['muni']==r['muni']+pq0 and r2['mano']==4 and k0 in r2['desc'] and r2['mazo']==17,r2)
        # quemar tocando el contador
        await pg.click('.cMano .ct[data-i="0"]');await pg.wait_for_timeout(400);m1=await ev("CAMP.C.muni");k1=await ev("CAMP.C.mano[0]");p1=await ev(f"CAMP.parqueDe('{k1}')")
        await pg.click('.cRec [data-id="muni"]');await pg.wait_for_timeout(900)
        r3=await ev("({muni:CAMP.C.muni,mano:CAMP.C.mano.length})");chk('quemar tocando el contador',r3['muni']==m1+p1 and r3['mano']==3,r3)
        # quemar arrastrando una carta sin blanco (o con blanco de soldado) al contador
        i=await ev("CAMP.C.mano.findIndex(k=>CAMP.CARTAS[k].obj!=='z')")
        if i>=0:
            m2=await ev("CAMP.C.muni");k2=await ev(f"CAMP.C.mano[{i}]");p2=await ev(f"CAMP.parqueDe('{k2}')")
            c=await pg.query_selector(f'.cMano .ct[data-i="{i}"]');bb=await c.bounding_box();mu=await pg.query_selector('.cRec [data-id="muni"]');mb=await mu.bounding_box()
            await pg.mouse.move(bb['x']+bb['width']/2,bb['y']+20);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(bb['x']+bb['width']/2,bb['y']-60,steps=6);await pg.mouse.move(mb['x']+mb['width']/2,mb['y']+mb['height']/2,steps=10);await pg.wait_for_timeout(150);await pg.mouse.up();await pg.wait_for_timeout(1000)
            r4=await ev("({muni:CAMP.C.muni,mano:CAMP.C.mano.length})");chk('quemar arrastrando la carta al contador',r4['muni']==m2+p2 and r4['mano']==2,(r4,m2,p2,k2))
        else: chk('quemar arrastrando la carta al contador',True)
        # con 2 o menos en la mano no pregunta: se guardan solas
        mano=await ev("CAMP.C.mano.slice()");await ev("CAMP.C.muni=70");await pg.click('button[data-a="fin"]');await pg.wait_for_timeout(300)
        md=await ev("!!document.querySelector('.cModal .gq')");chk('con 2 cartas o menos no pregunta qué guardar',not md)
        await pg.wait_for_function("CAMP.C&&CAMP.C.ronda===2&&!CAMP.C.turnoZ",timeout=40000);await pg.wait_for_timeout(600)
        r5=await ev("({mano:CAMP.C.mano.slice(),muni:CAMP.C.muni})")
        chk('las cartas guardadas siguen en la mano y robas hasta 5',len(r5['mano'])==5 and all(k in r5['mano'] for k in mano),(mano,r5));chk('la munición guardada se queda en 30',r5['muni']==30,r5)
        # con más de 2 pregunta, trae 2 marcadas, se cambia la elección y se respeta
        await pg.click('button[data-a="fin"]');await pg.wait_for_timeout(500)
        g=await ev("({n:document.querySelectorAll('.cModal .gq .opB').length,on:[...document.querySelectorAll('.cModal .gq .opB.gon')].map(e=>+e.dataset.i),t:(document.querySelector('.cModal [data-a=gok]')||{}).textContent})")
        chk('con 5 en la mano pregunta qué guardas y trae 2 marcadas',g['n']==5 and len(g['on'])==2 and '2/2' in (g['t'] or ''),g)
        otro=[i for i in range(5) if i not in g['on']][0];await pg.click(f'.cModal .gq .opB[data-i="{otro}"]');await pg.wait_for_timeout(300)
        g2=await ev("[...document.querySelectorAll('.cModal .gq .opB.gon')].map(e=>+e.dataset.i)");chk('al marcar otra suelta la más vieja y siguen siendo 2',len(g2)==2 and otro in g2,g2)
        kk=await ev(f"[{g2[0]},{g2[1]}].map(i=>CAMP.C.mano[i])");await pg.click('.cModal [data-a="gok"]')
        await pg.wait_for_function("CAMP.C&&CAMP.C.ronda===3&&!CAMP.C.turnoZ||!CAMP.C",timeout=40000);await pg.wait_for_timeout(600)
        r6=await ev("CAMP.C?CAMP.C.mano.slice():null")
        if r6 is not None:
            m=r6[:];ok=True
            for k in kk:
                if k in m: m.remove(k)
                else: ok=False
            chk('en la ronda 3 la mano trae las 2 que elegiste',ok and len(r6)==5,(kk,r6))
        chk('sin errores de JS',not errs,errs)
        # el bot juega una campaña con la base nueva sin trabarse
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);const s=CAMP.P.stats;return {fin:r.fin,peleas:r.peleas,cq:Object.values(s.cq||{}).reduce((a,b)=>a+b,0),mun:(s.cj||{}).mun10||0}})()"),120)
        chk('el bot acaba una campaña quemando cartas',rb['fin'] and rb['cq']>0 and rb['mun']==0,rb);chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL');await b.close()
asyncio.run(main())
