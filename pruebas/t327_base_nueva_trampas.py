# BASE NUEVA, trampas boca abajo (etapa 71): colocar, espacios (2, 3 con Minador), las 10 trampas, Reflector, Zapador infectado,
# brújula rota y el bot. Sin ?nueva no existen
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:400])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=3;C.muni=100;CAMP.vivos().forEach(z=>{if(/Reflector/.test(z.n))z.hp=0});return 1})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
            await ev(PREP)
        async def pon(k):
            # las trampas de soldado se le ponen al primero de pie que no lleve una
            return await ev("""(async(k)=>{const C=CAMP.C;C.mano.push(k);const c=CAMP.CARTAS[k],u=c.obj==='u'?CAMP.enPie().find(x=>!CAMP.trDe(x).length):null;await CAMP.jugarCarta(C.mano.length-1,u?{u}:undefined);return (C.tr||[]).map(o=>o.k)})('%s')"""%k)
        await abre('http://localhost:8766/index.html?prueba')
        r=await ev("({T:CAMP.T.trampas,c:!!CAMP.CARTAS.tr_emb,pr:CAMP.PREMIOS.some(k=>k.startsWith('tr_')),ui:!!document.querySelector('.cTr')})");chk('sin ?nueva no hay trampas',r['T']==0 and not r['c'] and not r['pr'] and not r['ui'],r)
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({n:CAMP.TRAMPAS.filter(k=>CAMP.CARTAS[k]&&CAMP.CARTAS[k].t==='trampa').length,pr:CAMP.TRAMPAS.every(k=>CAMP.PREMIOS.includes(k)),mj:!!CAMP.CARTAS['tr_emb+agil'],pq:[CAMP.parqueDe('tr_cuerda'),CAMP.parqueDe('tr_nido'),CAMP.parqueDe('tr_emb')]})")
        chk('hay 10 cartas de trampa, salen de premio y tienen mejoras',r['n']==10 and r['pr'] and r['mj'],r);chk('parque de las trampas 30/10/20',r['pq']==[30,10,20],r)
        # colocar: cuesta su Mando, queda boca abajo en un espacio
        m0=await ev("CAMP.C.mando");t=await pon('tr_emb');m1=await ev("CAMP.C.mando")
        await ev("CAMP.turbo=false;CAMP.pintar()");ui=await ev("({n:document.querySelectorAll('.cTr i').length,on:document.querySelectorAll('.cTr i.on').length})")
        chk('poner Emboscada cuesta 1 de Mando y ocupa un espacio',t==['tr_emb'] and m1==m0-1 and ui=={'n':2,'on':1},(t,m0,m1,ui))
        await pg.click('.cTr');await pg.wait_for_timeout(300);z=await ev("(document.querySelector('.cZoom,.zoom')||document.body).textContent.includes('TRAMPAS')");chk('tocar los espacios enseña tus trampas',z)
        await ev("CAMP.turbo=true")
        t=await pon('tr_cuerda');t=await pon('tr_senuelo');d=await ev("CAMP.C.desc.includes('tr_emb')")
        chk('con los 2 espacios llenos, la más vieja se quita al descarte',t==['tr_cuerda','tr_senuelo'] and d,t)
        r=await ev("(()=>{const C=CAMP.C,u=CAMP.enPie()[0],c0=u.cl;u.cl='minador';const n=CAMP.trMax();u.cl=c0;return n})()");chk('con un Minador en la mesa caben 3',r==3,r)
        # emboscada: el que se cuela recibe 6 y no pega
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_emb')
        r=await ev("""(async()=>{const z=CAMP.vivos()[0];z.hp=z.max=20;z.blin=0;const c=await CAMP.trampaZ(z,null,[CAMP.enPie()[0]]);return {c,hp:z.hp,tr:CAMP.C.tr.length}})()""");chk('Emboscada: el que se cuela recibe 6 y no pega',r['c'] and r['hp']==14 and r['tr']==0,r)
        # cuerda: el primer ataque de la ronda se cancela y queda suprimido
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_cuerda')
        r=await ev("""(async()=>{const z=CAMP.vivos()[0],d=CAMP.enPie().find(x=>CAMP.trDe(x).length),otro=CAMP.enPie().find(x=>x!==d);const c0=otro?await CAMP.trampaZ(z,otro,[otro]):false,t0=CAMP.C.tr.length,s0=z.supr||0;const c=await CAMP.trampaZ(z,d,[d]);return {due:!!d,c0,t0,s0,c,s:z.supr,tr:CAMP.C.tr.length}})()""")
        chk('Cuerda de tropiezo: si atacan a OTRO soldado no se dispara',r['due'] and (not r['c0']) and r['t0']==1 and r['s0']==0,r)
        chk('Cuerda de tropiezo: cuando atacan a su soldado, el ataque se cancela y queda suprimido',r['c'] and r['s']>=1 and r['tr']==0,r)
        # fuego de reacción
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_reac')
        r=await ev("""(async()=>{const fr=CAMP.enPie().find(x=>CAMP.trDe(x).length),at=CAMP.enPie().find(u=>u!==fr&&CAMP.CL[u.cl].d>0);if(!fr||!at)return {skip:1};const z=CAMP.vivos()[0];z.hp=z.max=30;z.blin=0;const c=await CAMP.trampaZ(z,fr,[fr]);return {c,hp:z.hp,tr:CAMP.C.tr.length}})()""")
        if not r.get('skip'): chk('Fuego de reacción: un compañero le dispara antes del golpe a su soldado',(not r['c']) and r['hp']<30 and r['tr']==0,r)
        # bengala de tropiezo con un infiltrado que cae atrás
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_beng')
        r=await ev("""(async()=>{const at=CAMP.enPie().find(u=>u.pos>=3);const z=CAMP.vivos()[0];z.n='Paracaidista infectado';const c=await CAMP.trampaZ(z,at,[at]);return {c,m:z.marca,tr:CAMP.C.tr.length}})()""");chk('Bengala de tropiezo: el infiltrado queda marcado y pierde el ataque',r['c'] and r['m']==1 and r['tr']==0,r)
        # nido
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_nido')
        r=await ev("""(async()=>{const C=CAMP.C;const G=[CAMP.zom('Caminante',false),CAMP.zom('Caminante',false),CAMP.zom('Caminante',false)];C.grupos.forEach(g=>{while(g.length>2)g.pop()});C.grupos.unshift(G);G.forEach(z=>{z.hp=z.max=20;z.blin=0});await CAMP.trNido();return {hp:G.map(z=>z.hp),s:G.map(z=>z.supr||0),tr:C.tr.length}})()""")
        chk('Nido: 2 de bala a la agrupación de 3 y quedan suprimidos',all(h in (17,18) for h in r['hp']) and all(s>=1 for s in r['s']) and r['tr']==0,r)
        # campo minado y zapador infectado con zombis nuevos
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_minado')
        r=await ev("""(async()=>{const C=CAMP.C;C.ronda=2;C.zVis={};CAMP.vivos().forEach(z=>C.zVis[z.id]=1);const z=CAMP.zom('Caminante',false);z.hp=z.max=20;z.blin=0;C.grupos[0].push(z);await CAMP.trNuevos();return {hp:z.hp,tr:C.tr.length}})()""");chk('Campo minado: el zombi que llega recibe 3',r['hp']==17 and r['tr']==0,r)
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_cuerda')
        r=await ev("""(async()=>{const C=CAMP.C;C.ronda=2;C.zVis={};CAMP.vivos().forEach(z=>C.zVis[z.id]=1);const z=CAMP.zom('Zapador infectado',false);C.grupos[0].push(z);await CAMP.trNuevos();return {tr:C.tr.length,d:C.desc.includes('tr_cuerda')}})()""");chk('el Zapador infectado desarma tu trampa al llegar',r['tr']==0 and r['d'],r)
        # reflector: mientras viva no se disparan
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_emb')
        r=await ev("""(async()=>{const C=CAMP.C,R=CAMP.zom('El Reflector',false);C.grupos[0].push(R);const z=CAMP.vivos()[0];const h=z.hp;const c=await CAMP.trampaZ(z,null,[CAMP.enPie()[0]]);return {c,h0:h,h1:z.hp,tr:C.tr.length}})()""");chk('con el Reflector vivo las trampas no se disparan',(not r['c']) and r['h1']==r['h0'] and r['tr']==1,r)
        # señuelo
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_senuelo')
        r=await ev("(()=>{const a=CAMP.trHay('tr_senuelo');const u=CAMP.trUsa('tr_senuelo');return {a,u,tr:CAMP.C.tr.length}})()");chk('Señuelo se dispara cuando hay un llamado',r=={'a':True,'u':True,'tr':0},r)
        # trinchera falsa cambia de fila
        r=await ev("(()=>{const u=CAMP.enPie().find(u=>u.pos===0),v=CAMP.enPie().find(u=>u.pos===3);CAMP.trFalsa(u);return {u:u.pos,v:v?v.pos:null}})()");chk('Trinchera falsa: cambia de fila con el de atrás',r['u']==3 and (r['v'] in (0,None)),r)
        # bidón: muere uno ardiendo y prende a su agrupación
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_bidon')
        r=await ev("""(async()=>{const C=CAMP.C;let g=C.grupos.find(g=>g.filter(z=>z.hp>0).length>=2);if(!g)return {skip:1};const [a,b2]=g.filter(z=>z.hp>0);b2.hp=b2.max=20;b2.blin=0;a.quema=2;a.blin=0;C.quien='heroe';await CAMP.golpe(a,99,'bala');C.quien=null;return {b:b2.hp,q:b2.quema,tr:C.tr.length}})()""")
        if not r.get('skip'): chk('Bidón: al morir uno ardiendo, 3 de fuego a su agrupación y arden',r['b']<=17 and r['q']>0 and r['tr']==0,r)
        # última bala
        await abre('http://localhost:8766/index.html?prueba&nueva');await pon('tr_ultima')
        r=await ev("""(async()=>{const P=CAMP.P;P.salud=4;const z=CAMP.vivos()[0];z.hp=z.max=30;z.blin=0;await CAMP.trUltima(z);return {hp:z.hp,tr:CAMP.C.tr.length}})()""");chk('Última bala: tu arma dispara con daño doble',r['hp']<=22 and r['tr']==0,r)
        # --- TRAMPAS DE SOLDADO (v0.99.3) ---
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C;C.mando=3;C.mano.push('tr_cuerda');await CAMP.jugarCarta(C.mano.length-1);const sin=(C.tr||[]).length,enMano=C.mano.includes('tr_cuerda');
          const u=CAMP.enPie()[0];await CAMP.jugarCarta(C.mano.indexOf('tr_cuerda'),{u});const con=C.tr.length,due=C.tr[0].u===u.s.id;
          C.mano.push('tr_reac');await CAMP.jugarCarta(C.mano.length-1,{u});const dos=C.tr.length,sigue=C.mano.includes('tr_reac');
          CAMP.turbo=false;CAMP.pintar();const sello=document.querySelectorAll('#camp .ft.u .trS').length,slots=document.querySelectorAll('#camp .cTr i.on').length;CAMP.turbo=true;
          return {sin,enMano,con,due,dos,sigue,sello,slots,ob:CAMP.CARTAS.tr_cuerda.obj,ter:CAMP.CARTAS.tr_minado.obj||null}})()""")
        chk('Cuerda, Reacción y Trinchera piden soldado; Campo minado no',r['ob']=='u' and r['ter'] is None,r)
        chk('sin soldado no se pone y la carta sigue en la mano',r['sin']==0 and r['enMano'],r)
        chk('con soldado queda puesta en él y ocupa un espacio',r['con']==1 and r['due'] and r['slots']==1,r)
        chk('un soldado solo lleva una trampa a la vez',r['dos']==1 and r['sigue'],r)
        chk('el soldado enseña el sello rosa de la trampa',r['sello']==1,r)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie()[0],e=[];CAMP.tipoPorque(u,e);const txt=e.map(x=>x[1]).join(' | ');u.s.hp=0;u.grave=0;u.s.caido=1;CAMP.trLimpia();return {txt,tr:C.tr.length,d:C.desc.includes('tr_cuerda')}})()""")
        chk('al tocar al soldado dice qué trampa lleva',('Cuerda de tropiezo' in r['txt']) or ('Tripwire' in r['txt']),r)
        chk('si el soldado cae, su trampa regresa al descarte',r['tr']==0 and r['d'],r)
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C;C.mando=3;const a=CAMP.enPie().find(u=>u.pos===0)||CAMP.enPie()[0],b=CAMP.enPie().find(u=>u!==a);C.mano.push('tr_falsa');await CAMP.jugarCarta(C.mano.length-1,{u:a});
          return {otro:CAMP.trHay('tr_falsa',b),suyo:CAMP.trHay('tr_falsa',a),usaOtro:CAMP.trUsa('tr_falsa',b),t1:C.tr.length,usa:CAMP.trUsa('tr_falsa',a),t2:C.tr.length}})()""")
        chk('Trinchera falsa solo salva al soldado que la lleva',(not r['otro']) and r['suyo'] and (not r['usaOtro']) and r['t1']==1 and r['usa'] and r['t2']==0,r)
        # brújula rota
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        r=await ev("""(async()=>{CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.amu=['brujula'];P.mazo.push('tr_cuerda');P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();return (CAMP.C.tr||[]).map(o=>o.k)})()""");chk('la brújula rota pone una trampa de tu baraja al empezar',len(r)==1 and r[0] in ('tr_cuerda','tr_minado'),r)
        chk('sin errores de JS',not errs,errs)
        # el bot
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        fin=[];tq=0;tf=0
        for i in range(5):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.P.mazo.push('tr_emb','tr_cuerda','tr_nido');const r=await CAMP.auto(1500);const s=CAMP.P.stats;return {fin:r.fin,tq:Object.values(s.tq||{}).reduce((a,b)=>a+b,0),tf:Object.values(s.tf||{}).reduce((a,b)=>a+b,0)}})()"),150)
            fin.append(rb['fin']);tq+=rb['tq'];tf+=rb['tf']
        chk('el bot acaba 5 campañas, pone trampas y se disparan',all(fin) and tq>0 and tf>0,(fin,tq,tf));chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,'puestas',tq,'disparadas',tf);await b.close()
asyncio.run(main())
