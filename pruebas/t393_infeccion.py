# 22-dic (v0.99.104) · INFECCIÓN EN LUGAR DE FATIGA. Raúl: «cada batalla se aumenta 1… te obliga a regresar al búnker y descansar y cambiar hombres…
# cada día que pasen ahí se las baja uno» y «Sánchez no se infecta tan rápido, a él le sube 1 por día».
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);await g.evaluate("CAMP.T.cm1=0");ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=9000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300);await ev("(document.querySelector('.ya')||{click(){}}).click()")
        chk(await ev("CAMP.T.fatiga===0&&CAMP.T.infTr===1"),'la fatiga está apagada y la infección prendida')
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel[0];const o=[];for(const n of [0,3,4,6,7,9]){s.inf=n;o.push(CAMP.fatT(s))}s.inf=0;return o})()""");chk(r==[0,0,1,1,2,2],'0–3 bien · 4–6 pega 1 menos · 7–9 además pierde una habilidad '+str(r))
        # pelea: +1 a los que fueron, nada a los demás
        pel="(async()=>{const n=CAMP.P.mapa.N.find(x=>x.t==='combate'&&!CAMP.P.limpios.includes(x.id));n.z=[['Caminante'],['Caminante']];CAMP.P.fuera=true;CAMP.P.hoy=1;CAMP.prepararPelea(n,'combate',false);await (async()=>{const P=CAMP.P,C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));C.cola=[];await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0)})();CAMP.pintar();return CAMP.P.plantel.map(s=>[s.cl,s.inf||0,s.caido||0])})()"
        r=await ev(pel);chk([x[1] for x in r if x[0]!='camillero']==[1]*5 and [x[1] for x in r if x[0]=='camillero']==[0],'una pelea sube 1 a los 5 que fueron; el del búnker sigue igual '+str(r))
        r=await ev(pel);r=await ev(pel);chk([x[1] for x in r if x[0]!='camillero']==[3]*5,'tres peleas el mismo día suben 3')
        # volver: Sánchez +1; los que no fueron, −1; los que fueron, igual
        await ev("(()=>{const P=CAMP.P;const a=CAMP.sold('Novak','granadero','D'),b=CAMP.sold('Rossi','tirador','D');a.inf=5;b.inf=2;P.plantel.push(a,b);P.premio=null;P.inf=3;window.D0=P.dia;CAMP.abrir();CAMP.regresar(false)})()");await w(1200)
        r=await ev("[CAMP.P.inf,CAMP.P.plantel.find(s=>s.nom==='Novak').inf,CAMP.P.plantel.find(s=>s.nom==='Rossi').inf,CAMP.P.plantel[0].inf,CAMP.P.dia-D0]")
        chk(r==[4,3,1,3,1],'al volver: Sánchez +1; al que se quedó más infectado lo atiende el Camillero (−2), al otro −1; los que salieron no bajan '+str(r))
        # descansar desde la mesa
        await hasta("CAMP.PARTE===1");await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');await w(300)
        chk('DESCANSAR' in await ev("document.querySelector('#irDesc').textContent"),'la mesa tiene DESCANSAR');await g.click('#irDesc');await w(300);chk('DESCANSAR UN DÍA' in await ev("document.getElementById('camp').textContent"),'pregunta antes de gastar el día')
        await g.click('[data-a=descSi]');await w(1300);r=await ev("[CAMP.P.inf,CAMP.P.plantel.filter(s=>!['camillero'].includes(s.cl)).map(s=>s.inf||0),CAMP.P.dia-D0,HORDA.enMesa(),CAMP.P.desc]")
        chk(r[0]==2 and sorted(r[1])==[0,1,2,2,2,2,2] and r[2]==2 and r[3] and not r[4],'un día de descanso: Sánchez −2, la tropa −1, el atendido −2 '+str(r))
        chk(await hasta("CAMP.PARTE===1") and 'Nadie salió hoy' in await ev("document.querySelector('.pHoja').textContent"),'el parte lo cuenta');await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');await w(300)
        # avisos
        await ev("CAMP.P.plantel[0].inf=9;CAMP.guardar();HORDA.irA('cuartel')");await w(1300);chk('al rojo' in await ev("document.querySelector('#irPel').textContent"),'el casco avisa que va uno muy infectado')
        await g.click('#irBatalla');await w(1000);t=await ev("document.getElementById('camp').textContent");chk('SI PELEA, SE TRANSFORMA' in t,'LA PUERTA avisa antes de salir');await g.click('[data-a=salirInf]');chk(await hasta("CAMP.fase==='mapa'"),'y si insistes, sales')
        await ev("(()=>{const n=CAMP.P.mapa.N.find(x=>x.t==='combate'&&!CAMP.P.limpios.includes(x.id));n.z=[['Caminante'],['Caminante']];CAMP.P.hoy=1;CAMP.prepararPelea(n,'combate',false);CAMP.pintar()})()");await w(400);chk(await ev("!!document.querySelector('.infR')"),'el informe también avisa')
        await ev("(async()=>{window.N0=CAMP.P.plantel[0].nom;await (async()=>{const P=CAMP.P,C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));C.cola=[];await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0)})();CAMP.pintar()})()");await w(500);r=await ev("[CAMP.P.plantel[0].caido,CAMP.P.van.includes(CAMP.P.plantel[0].id),document.getElementById('camp').textContent.includes('SE TRANSFORMÓ')]");chk(r==[9,False,True],'al llegar a 10 se transforma, sale del pelotón y te lo dice '+str(r))
        await g.click('[data-a=transfOk]');await w(300);chk(not await ev("(CAMP.P.transf||[]).length"),'se avisa una sola vez')
        r=await ev("(()=>{const P=CAMP.P;return P.plantel.filter(s=>s.caido===P.mapa.n).some(s=>s.nom===N0)})()");chk(r is False,'no regresa cuando cae el jefe')
        # Sánchez al límite
        await ev("(()=>{const P=CAMP.P;P.premio=null;P.fuera=true;P.hoy=1;P.inf=9;P.legado=[];CAMP.abrir();CAMP.regresar(false)})()");await w(1300);chk(await ev("CAMP.P.inf")==9 and not await ev("CAMP.P.fin"),'volver nunca te mata: se queda en 9')
        await hasta("CAMP.PARTE===1");await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');await w(300);await g.click('#irBatalla');await w(900);chk('NO PUEDES SALIR ASÍ' in await ev("document.getElementById('camp').textContent"),'con 9 no te deja salir');await g.click('[data-a=descSi]');await w(1300);chk(await ev("CAMP.P.inf")==7,'y descansando baja a 7')
        # rango del camillero
        r=await ev("(()=>{const P=CAMP.P,c=P.plantel.find(s=>s.cl==='camillero'),o=[];P.van=[];P.plantel.forEach(s=>{if(s!==c)s.inf=5});for(const q of 'EDCBAS'){c.rg=q;o.push(CAMP.infAt().length)}return o})()");chk(r[:4]==[1,1,2,3] and r[4]>=4,'el Camillero atiende a más según su rango '+str(r))
        r=await ev("(()=>{const P=CAMP.P,s=P.plantel.find(x=>!x.caido&&x.cl!=='camillero');s.inf=4;CAMP.P.van=[s.id];return CAMP.fatTag(s).match(/class=\"on\"/g).length})()");chk(r==4,'la barra de la carta marca 4 de 10')
        await ev("localStorage.removeItem('nmd1944_campana_nv')");print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',E[:3]);await b.close();sys.exit(1 if mal or E else 0)
asyncio.run(main())
