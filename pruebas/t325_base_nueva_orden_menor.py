# BASE NUEVA, orden menor del héroe (etapa 69): sale cada ronda como carta, cuesta 1 de Mando, no se quema ni se guarda,
# y hace lo suyo con cada héroe. Sin ?nueva no existe
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,x)
async def abre(pg,ev,url,heroe='fusilero'):
    await pg.goto(url);await pg.wait_for_timeout(1500)
    await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_coleccion');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
    await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.ponHeroe&&CAMP.ponHeroe('%s');const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;CAMP.pintar()})()"""%heroe)
    await pg.wait_for_timeout(600)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));ev=pg.evaluate
        await abre(pg,ev,'http://localhost:8766/index.html?prueba')
        r=await ev("CAMP.C.mano.filter(k=>CAMP.CARTAS[k].menor).length");chk('sin ?nueva no hay orden menor en la mano',r==0,r)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({h:CAMP.P.heroe||'fusilero',mano:CAMP.C.mano.slice(),n:document.querySelectorAll('.cMano .ct').length,pq:document.querySelectorAll('.cMano .pq').length})")
        chk('con ?nueva la mano trae 5 cartas y la orden menor de Sánchez',len(r['mano'])==6 and r['mano'][-1]=='menor_fusilero' and r['n']==6,r);chk('la orden menor no enseña parque',r['pq']==5,r)
        # no se quema
        rq=await ev("(()=>{const C=CAMP.C,i=C.mano.indexOf('menor_fusilero'),m=C.muni;CAMP.quemarCarta(i);return {m0:m,m1:C.muni,sigue:C.mano.includes('menor_fusilero')}})()");chk('la orden menor no se puede quemar',rq['m1']==rq['m0'] and rq['sigue'],rq)
        # Sánchez: Blindaje 2 a un soldado, 1 de Mando, no cuenta para su pasiva
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie()[0],b0=CAMP.blindDe(u),m0=C.mando,cj=C.cj||0,i=C.mano.indexOf('menor_fusilero');await CAMP.jugarCarta(i,{u});return {b0,b1:CAMP.blindDe(u),m0,m1:C.mando,cj0:cj,cj1:C.cj||0,queda:C.mano.includes('menor_fusilero'),desc:C.desc.includes('menor_fusilero'),mazo:CAMP.P.mazo.includes('menor_fusilero')}})()""")
        chk('¡Cúbrete! da Blindaje 2 y cuesta 1 de Mando',r['b1']==r['b0']+2 and r['m1']==r['m0']-1,r);chk('se va de la mano sin entrar a la baraja ni al descarte',not r['queda'] and not r['desc'] and not r['mazo'],r);chk('no cuenta como carta jugada para la pasiva de Sánchez',r['cj1']==r['cj0'],r)
        # al acabar la ronda no se guarda y vuelve a salir; no entra en «¿qué guardas?»
        await ev("CAMP.C.mano=['garand','cafe','menor_fusilero'];CAMP.pintar()");await pg.click('button[data-a="fin"]');await pg.wait_for_timeout(300)
        md=await ev("!!document.querySelector('.cModal .gq')");chk('con 2 cartas y la orden menor no pregunta qué guardar',not md)
        await pg.wait_for_function("CAMP.C&&CAMP.C.ronda===2&&!CAMP.C.turnoZ",timeout=40000);await pg.wait_for_timeout(500)
        r=await ev("({mano:CAMP.C.mano.slice(),desc:CAMP.C.desc.filter(k=>k.startsWith('menor')).length,mazo:CAMP.C.mazo.filter(k=>k.startsWith('menor')).length})")
        chk('en la ronda 2 vuelve a salir una sola y la mano es de 5 más ella',r['mano'].count('menor_fusilero')==1 and len(r['mano'])==6 and 'garand' in r['mano'] and 'cafe' in r['mano'] and r['desc']==0 and r['mazo']==0,r)
        await pg.click('button[data-a="fin"]');await pg.wait_for_timeout(400)
        g=await ev("document.querySelectorAll('.cModal .gq .opB').length");chk('«¿qué guardas?» enseña las 5 cartas, sin la orden menor',g==5,g)
        # los otros tres héroes
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva','medico')
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P;if(!C.mano.includes('menor_medico'))return {mano:C.mano};const u=CAMP.enPie()[0];u.s.hp=u.s.hpMax-3;const h0=u.s.hp;await CAMP.jugarCarta(C.mano.indexOf('menor_medico'),{u});return {h0,h1:u.s.hp,m:C.mando}})()""")
        chk('Russo: Venda cura 2',r.get('h1')==r.get('h0',0)+2 and r.get('m')==2,r)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva','demoliciones')
        r=await ev("""(async()=>{const C=CAMP.C;if(!C.mano.includes('menor_demoliciones'))return {mano:C.mano};CAMP.turbo=true;const z=CAMP.vivos().filter(z=>!z.ocu&&!z.tierra)[0];z.hp=z.max=20;z.blin=0;await CAMP.jugarCarta(C.mano.indexOf('menor_demoliciones'),{z});CAMP.turbo=false;return {hp:z.hp,m:C.mando}})()""")
        chk('Muro: Mecha corta hace 2 de explosión, 3 con su pasiva',r.get('hp') in (17,18) and r.get('m')==2,r)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva','francotirador')
        r=await ev("""(async()=>{const C=CAMP.C;if(!C.mano.includes('menor_francotirador'))return {mano:C.mano};const z=CAMP.vivos().filter(z=>!z.ocu&&!z.tierra)[0];await CAMP.jugarCarta(C.mano.indexOf('menor_francotirador'),{z});CAMP.pintar();return {marca:z.marca,m:C.mando,tx:(document.querySelector('.mk')||{}).textContent}})()""")
        chk('Becker: Señalar marca con +2',r.get('marca')==2 and r.get('m')==2 and r.get('tx')=='+2',r)
        chk('sin errores de JS',not errs,errs)
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        fin=[];us=0
        for i in range(4):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);const s=CAMP.P.stats;return {fin:r.fin,us:Object.entries(s.cj||{}).filter(x=>x[0].startsWith('menor')).reduce((a,b)=>a+b[1],0),sucio:CAMP.P.mazo.filter(k=>k.startsWith('menor')).length}})()"),150)
            fin.append(rb['fin']);us+=rb['us'];chk('la orden menor nunca se cuela a la baraja',rb['sucio']==0,rb)
        chk('el bot acaba 4 campañas y usa la orden menor',all(fin) and us>0,(fin,us));chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,'usos',us);await b.close()
asyncio.run(main())
