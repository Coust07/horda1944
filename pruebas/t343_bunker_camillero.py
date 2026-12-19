# t343 · v0.99.14 · PASO 5: MÓDULOS DEL BÚNKER. El Camillero pasa a la enfermería (personal, no pelea, solo rango), el Capellán queda como médico de combate,
# vuelve el cuartel a la base nueva. Y el arreglo de v0.99.13: las heridas por días ya no comparten campo con la Herida del Carnicero.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:700])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url,nueva=True,e5=0):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            if nueva: await ev("CAMP.T.elige5=%d;CAMP.turbo=%s;CAMP.nueva();CAMP.turbo=false"%(e5,'false' if e5 else 'true'))
        NV='http://localhost:8766/index.html?nueva'
        # --- con ?prueba todo queda como antes
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({cb:CAMP.T.camBunker,cu:CAMP.T.cuartel,cl:CAMP.P.plantel.map(s=>s.cl),st:CAMP.P.plantel.filter(s=>CAMP.esStaff(s)).length,van:CAMP.P.van.length})")
        chk('con ?prueba: el Camillero sigue peleando y no hay cuartel',not r['cb'] and not r['cu'] and 'camillero' in r['cl'] and r['st']==0 and r['van']==5,r)
        await abre('http://localhost:8766/index.html?vieja')
        r=await ev("({cb:CAMP.T.camBunker,cl:CAMP.P.plantel.map(s=>s.cl),st:CAMP.P.plantel.filter(s=>CAMP.esStaff(s)).length})")
        chk('base anterior: sin cambios',not r['cb'] and 'camillero' in r['cl'] and r['st']==0,r)
        # --- base nueva: inicio
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,T=CAMP.T,L=P.plantel,lu=L.find(s=>s.cl==='camillero'),ca=L.find(s=>s.cl==='capellan');return {cb:T.camBunker,cu:T.cuartel,n:L.length,cl:L.map(s=>s.cl),van:P.van.length,
          lu:lu&&{nom:lu.nom,rg:lu.rg,st:CAMP.esStaff(lu),va:P.van.includes(lu.id),arma:lu.arma,pr:(lu.pr||[]).length,car:lu.car,ini:lu.ini,gp:lu.gp},ca:ca&&{nom:ca.nom,rg:ca.rg,va:P.van.includes(ca.id),arma:ca.arma,st:CAMP.esStaff(ca),ini:ca.ini},cs:CAMP.camStaff()&&CAMP.camStaff().nom}})()""")
        chk('base nueva: cuartel y Camillero de búnker prendidos',r['cb'] and r['cu'],r)
        chk('arrancas con 5 que pelean y Luján aparte',r['n']==6 and r['van']==5,r)
        chk('Luján: Camillero rango D, personal del búnker, no sale',r['lu'] and r['lu']['nom']=='Luján' and r['lu']['rg']=='D' and r['lu']['st'] and not r['lu']['va'] and r['lu']['ini']==1,r)
        chk('Luján no tiene nivel de arma, pasivas ni puesto',r['lu']['arma'] is None and r['lu']['pr']==0 and r['lu']['car']=='oficio' and r['lu']['gp'] is None,r)
        chk('un Capellán toma su lugar en el pelotón',r['ca'] and r['ca']['nom']=='Brennan' and r['ca']['rg']=='D' and r['ca']['va'] and r['ca']['arma']==1 and not r['ca']['st'] and r['ca']['ini']==1,r)
        chk('el búnker reconoce a su Camillero',r['cs']=='Luján',r)
        # --- reclutas
        r=await ev("(()=>{const o={};for(let i=0;i<1500;i++){const c=CAMP.recCl();o[c]=(o[c]||0)+1}return o})()")
        chk('ningún recluta llega como Camillero de combate; sí llegan Capellanes',not r.get('camillero') and r.get('capellan',0)>50,r)
        r=await ev("""(()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero'),rd=Math.random;P.plantel.push({id:901,nom:'R',cl:'radioperador',rg:'D',hp:5,hpMax:5},{id:902,nom:'M',cl:'mensajero',rg:'D',hp:5,hpMax:5},{id:903,nom:'Ci',cl:'cirujano',rg:'D',hp:5,hpMax:5});P.radioYa=1;
          Math.random=()=>0;const a=CAMP.staffToca({nom:'X',cl:'tirador',rg:'D'}).cl;lu.caido=1;const b=CAMP.staffToca({nom:'Y',cl:'tirador',rg:'D'}).cl;lu.caido=0;Math.random=rd;P.plantel=P.plantel.filter(s=>s.id<900);return {a,b}})()""")
        chk('si te quedas sin Camillero, otro puede tocar la puerta',r['a']=='tirador' and r['b']=='camillero',r)
        # --- no se puede sacar a pelear
        r=await ev("""(()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero');P.van.push(lu.id);CAMP.T.herida=1;const st0=P.van.includes(lu.id);const e=[...document.querySelectorAll('[data-a="sold"]')].length;return {st0,e}})()""")
        await ev("(()=>{const P=CAMP.P;P.van=P.van.filter(i=>!CAMP.esStaff(P.plantel.find(s=>s.id===i)))})()")
        # --- heridas: con Camillero (cualquier rango) la de 2 días se queda en 1; sin él, 2
        r=await ev("""(()=>{const P=CAMP.P,T=CAMP.T,lu=P.plantel.find(s=>s.cl==='camillero'),rd=Math.random;T.herida=1;const C0=CAMP.C;const f=(conCam,rg)=>{P.plantel.forEach(s=>{delete s.hdia;s.car='fresco'});lu.caido=conCam?0:1;lu.rg=rg||'D';
            P.van=P.plantel.filter(s=>!CAMP.esStaff(s)).map(s=>s.id);const a=P.plantel.find(s=>s.id===P.van[0]);return a};return {ok:typeof CAMP.herFin}})()""")
        r=await ev("""(async()=>{const P=CAMP.P,T=CAMP.T,lu=P.plantel.find(s=>s.cl==='camillero'),rd=Math.random;T.herida=1;CAMP.turbo=true;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();
          const C=CAMP.C,o={cls:P.van.map(i=>P.plantel.find(s=>s.id===i).cl),pie:CAMP.enPie().map(u=>u.cl)};const uno=(conCam)=>{P.plantel.forEach(s=>{delete s.hdia;s.car='fresco'});lu.caido=conCam?0:1;P.van=P.plantel.filter(s=>!CAMP.esStaff(s)&&!s.caido).map(s=>s.id);const a=P.plantel.find(s=>s.id===P.van[0]);
            C.rec={};C.cayoG={};C.cayoG[a.id]=1;Math.random=()=>.1;const nv=[];CAMP.herFin(nv);Math.random=rd;return CAMP.herDias(a)};
          o.con=uno(1);o.sin=uno(0);lu.caido=0;P.plantel.forEach(s=>{delete s.hdia});return o})()""")
        chk('a la pelea sale el Capellán y no el Camillero','capellan' in r['cls'] and 'camillero' not in r['cls'] and len(r['cls'])==5 and 'camillero' not in r['pie'],r)
        chk('con Camillero en el búnker: la herida grave deja 1 día',r['con']==1,r)
        chk('sin Camillero: la herida grave deja 2 días',r['sin']==2,r)
        # --- enfermería por rango
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,T=CAMP.T,lu=P.plantel.find(s=>s.cl==='camillero'),L=P.plantel.filter(s=>!CAMP.esStaff(s)),o={};
          const uno=rg=>{lu.rg=rg;L.forEach(s=>{s.hpMax=12;s.hp=4;delete s.hdia});P.van=L.slice(0,3).map(s=>s.id);P.dia=5;L[3].hdia=4;L[0].hdia=4;lu.hp=1;lu.hpMax=5;P.nota=[];CAMP.enfDia();return {q:L[4].hp,v:L[1].hp,h:L[3].hp,hv:L[0].hp,lu:lu.hp,nota:P.nota.length}};
          o.D=uno('D');o.C=uno('C');o.B=uno('B');o.A=uno('A');o.S=uno('S');lu.rg='D';return o})()""")
        chk('rango D: no cura de más a los que se quedan',r['D']['q']==4 and r['D']['h']==4,r)
        chk('rango C y B: +2 a los que se quedaron en el búnker, no a los que salen',r['C']['q']==6 and r['B']['q']==6 and r['C']['v']==4 and r['C']['h']==6,r)
        chk('rango A y S: los heridos amanecen con la vida completa (salgan o no) y sigue el +2',r['A']['h']==12 and r['A']['hv']==12 and r['S']['h']==12 and r['A']['q']==6 and r['A']['v']==4,r)
        chk('el personal no se cura a sí mismo en la cuenta',r['C']['lu']==1,r)
        # --- la enfermería lo muestra
        r=await ev("""(async()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero'),o={};const ve=async rg=>{lu.rg=rg;CAMP.abrirEscena('enf');await new Promise(r=>setTimeout(r,250));const e=document.querySelector('.camF');return e?{t:e.textContent,on:e.querySelectorAll('.camR.on').length,n:e.querySelectorAll('.camR').length}:null};
          o.D=await ve('D');o.C=await ve('C');o.A=await ve('A');lu.caido=1;CAMP.abrirEscena('enf');await new Promise(r=>setTimeout(r,250));o.sin=(document.querySelector('.cSalaP')||document.body).textContent.includes('No tienes Camillero');lu.caido=0;lu.rg='D';return o})()""")
        chk('la enfermería dice quién es y su rango',r['D'] and 'Luján' in r['D']['t'] and 'rango D' in r['D']['t'].replace('\xa0',' '),r)
        chk('marca lo que ya hace según su rango: D 1 de 3, C 2 de 3, A 3 de 3',r['D']['n']==3 and r['D']['on']==1 and r['C']['on']==2 and r['A']['on']==3,r)
        chk('sin Camillero, la enfermería lo avisa',r['sin'],r)
        # --- pantalla de inicio
        await abre(NV,True,1)
        await ev("CAMP.pintar&&0");await pg.wait_for_timeout(300)
        r=await ev("""(()=>{const h=CAMP.pInicio();return {cap:h.includes('Capellán'),bre:h.includes('Brennan'),lu:h.includes('se queda en la enfermería'),cam:(h.match(/Camillero/g)||[]).length}})()""")
        chk('inicio: el recomendado enseña al Capellán (Brennan) y avisa que Luján se queda en la enfermería',r['cap'] and r['bre'] and r['lu'] and r['cam']==1,r)
        r=await ev("""(()=>{const P=CAMP.P;CAMP.iniciaCon([['Kaminski','tirador','D'],['A','granadero','D'],['B','lanzallamas','D'],['Luján','camillero','D'],['El Viejo','zapador','D']]);const L=P.plantel;return {cl:L.map(s=>s.cl+':'+s.nom),van:P.van.length,st:L.filter(s=>CAMP.esStaff(s)).map(s=>s.nom)}})()""")
        chk('eligiendo a mis 5 con el médico: entra Brennan de Capellán y Luján va al búnker',('capellan:Brennan' in r['cl']) and r['st']==['Luján'] and r['van']==5 and len(r['cl'])==6,r)
        await abre(NV,True,1)
        r=await ev("""(()=>{const P=CAMP.P;CAMP.iniciaCon([['Kaminski','tirador','D'],['A','granadero','D'],['B','lanzallamas','D'],['C','escopetero','D'],['El Viejo','zapador','D']]);const L=P.plantel;return {cl:L.map(s=>s.cl),van:P.van.length,st:L.filter(s=>CAMP.esStaff(s)).map(s=>s.nom)}})()""")
        chk('eligiendo 5 sin médico: Luján igual está en la enfermería',r['st']==['Luján'] and r['van']==5 and 'capellan' not in r['cl'],r)
        # --- partida guardada con un Camillero que peleaba
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P;P.plantel=P.plantel.filter(s=>s.cl!=='camillero');const c=P.plantel.find(s=>s.cl==='capellan');c.cl='camillero';c.nom='Luján';c.rg='C';c.xp=40;c.xpT=640;c.gasto=200;c.arma=2;c.hp=3;c.pr=['x'];const k=P.van.indexOf(c.id);delete P.camIni;P.fin=null;
          CAMP.guardar();const ok=CAMP.cargar();const Q=CAMP.P,st=Q.plantel.find(s=>s.cl==='camillero'),cap=Q.plantel.find(s=>s.cl==='capellan');
          const o={ok,k,n:Q.plantel.length,st:st&&{nom:st.nom,rg:st.rg,arma:st.arma,xpT:st.xpT,pr:(st.pr||[]).length,car:st.car,va:Q.van.includes(st.id)},cap:cap&&{nom:cap.nom,rg:cap.rg,xp:cap.xp,xpT:cap.xpT,gasto:cap.gasto,arma:cap.arma,hp:cap.hp,k:Q.van.indexOf(cap.id)},ini:Q.camIni,van:Q.van.length};
          CAMP.guardar();CAMP.cargar();o.n2=CAMP.P.plantel.length;o.caps=CAMP.P.plantel.filter(s=>s.cl==='capellan').length;return o})()""")
        chk('partida guardada: el Camillero que peleaba pasa a la enfermería con su rango',r['ok'] and r['st'] and r['st']['nom']=='Luján' and r['st']['rg']=='C' and r['st']['arma'] is None and r['st']['pr']==0 and r['st']['car']=='oficio' and not r['st']['va'],r)
        chk('y en su lugar queda un Capellán con su rango, XP y nivel de arma, en el mismo sitio de la salida',r['cap'] and r['cap']['nom']=='Brennan' and r['cap']['rg']=='C' and r['cap']['xp']==40 and r['cap']['xpT']==640 and r['cap']['gasto']==200 and r['cap']['arma']==2 and r['cap']['hp']==3 and r['cap']['k']==r['k'] and r['van']==5,r)
        chk('la conversión se hace una sola vez',r['ini']==1 and r['n']==6 and r['n2']==6 and r['caps']==1,r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
