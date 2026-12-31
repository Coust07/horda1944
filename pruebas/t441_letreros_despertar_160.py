# v0.99.160 (Raúl, 26-dic 03:29 y 03:35):
#   · «si se puede poner el mouse sobre los símbolos y salga una descripción de qué son» (con la captura de La Sirena): letreros al pasar el mouse en la pelea.
#   · «si mueres, o sea todo tu pelotón, despiertas en el búnker» + «dale» a las 4 reglas: amanecen con 1 de vida, sin lo de esa salida, los que ya habían muerto siguen muertos, 3 por mapa.
import asyncio,json,re,sys
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
M='/home/claude/mazo/'
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
NUEVA="CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;"
TIP="(()=>{const t=document.querySelector('#ddTip');if(!t)return null;const r=t.getBoundingClientRect();return {on:t.classList.contains('on'),tx:t.innerText,b:(t.querySelector('b')||{}).textContent||'',x:r.left,y:r.top,w:r.width,h:r.height,W:innerWidth,H:innerHeight}})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append((str(e)+' @ '+(getattr(e,'stack','') or '')[:260])[:520]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        s=open(M+'campana.js',encoding='utf8').read();chk('la versión es la 0.99.160 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=160)
        # ============ A. LOS LETREROS ============
        await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.modo(1);0")
        await ev("""(async()=>{const A=DADOS._;A.sim(true);await DADOS.empieza(['La Sirena','Emboscador','Bruto','Mammon'],{frag:1,cabeza:1,cafe:1,mk2:1,ojoab:1});A.sim(false);const D=DADOS.D;D.ini=0;D.i=D.ord.indexOf(D.u[0].id);D.u.forEach(u=>{u.acc=u.rap=0});D.mano=['cabeza','cafe','mk2','ojoab'].map(A.copia);DADOS.pinta()})()""");await w(500)
        async def sobre(sel,i=0,dx=0,dy=0):
            q=await ev(f"(()=>{{const e=document.querySelectorAll({json.dumps(sel)})[{i}];if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.left,r.top,r.right,r.bottom]}})()")
            if not q:return None,None
            await g.mouse.move(q[0]+dx-3,q[1]+dy-3);await g.mouse.move(q[0]+dx,q[1]+dy);await w(160);return await ev(TIP),q
        r=await ev(TIP);chk('el letrero existe y empieza escondido',r is not None and not r['on'],r)
        hab=await ev("DADOS.D.z.map(z=>z.f.hab.map(h=>h.n))")
        t,q=await sobre('.ddC.z .hb s:not(.le)')
        chk('al pasar el mouse sobre el redondito de una habilidad sale su nombre y lo que hace',t and t['on'] and any(t['b'].startswith(n) for L in hab for n in L) and len(t['tx'])>len(t['b'])+25,t)
        chk('el letrero cabe en la pantalla y no tapa el símbolo',t and t['x']>=0 and t['y']>=0 and t['x']+t['w']<=t['W'] and t['y']+t['h']<=t['H'] and (t['y']+t['h']<=q[3]+1 or t['y']>=q[5]-1),[t,q])
        n=await ev("[document.querySelectorAll('.ddC.z .hb s:not(.le)').length,document.querySelectorAll('.ddC.z .hb s:not(.le)[data-tip]').length,DADOS.D.z.reduce((s,z)=>s+z.f.hab.length,0)]");chk('todas las habilidades de todos los enemigos traen su letrero',n[0]==n[1]==n[2] and n[0]>=3,n)
        dxe=await ev("(()=>{const e=document.querySelector('.ddC.z .hb s.le'),r=e.getBoundingClientRect();for(let k=1;k<r.width;k++)if(document.elementFromPoint(r.left+k,r.top+r.height/2)===e)return k-r.width/2;return 0})()");t,q=await sobre('.ddC.z .hb s.le',0,dxe);chk('las estrellas del jefe dicen qué son y cuántas le quedan',t and t['on'] and 'FUERA DE SU TURNO' in t['b'] and 'Le quedan' in t['tx'],t)
        t,q=await sobre('.ddC.z .ca');chk('el escudo dice que es la CA y para qué sirve',t and t['on'] and t['b'].startswith('CA ') and 'Clase de armadura' in t['tx'],t)
        t,q=await sobre('.ddC.z .vi');v=await ev("[DADOS.D.z[0].hp,DADOS.D.z[0].max]");chk('la gota dice cuánta vida le queda',t and t['on'] and t['b']=='VIDA' and re.search(r'Le quedan \d+ de \d+',t['tx']),t)
        t,q=await sobre('.ddC.u .mu0');chk('las balas del soldado también',t and t['on'] and t['b']=='BALAS' and 'recargar' in t['tx'],t)
        await g.mouse.move(640,300);await w(120);r=await ev(TIP);chk('al quitar el mouse se va',not r['on'],r)
        # --- los estados: todos los letreritos que puede traer una ficha tienen explicación
        await ev("""(()=>{const D=DADOS.D,A=DADOS._,S=D.u[0],K=D.u[1],z=D.z[0],y=D.z[1],x=D.z[2];
 Object.assign(S.est,{apo:1,ven:1,arenga:1,furia:2,env:{cd:12},mie:{cd:12},san:1,aci:2,que:{cd:12},atu:1,len:1,mal:{cd:12},traz:3,fino:1,ref:1,sue:3,adr:1,apd:1,pacto:1,rastro:1});S.oculto=1;S.casco=1;S.mun={k:'tox',n:2};S.regalo={d:'4d6'};S.masc=1;S.sinNom=1;S.tanq=2;
 Object.assign(K.est,{par:{cd:12},der:1,pre:{cd:12,de:z.id},cie:1,mar:1,sus:1});K.mun={k:'bend',n:1};K.fila=0;S.fila=0;
 Object.assign(D,{sacos:S.id,cbr:{a:S.id,de:S.id},barr:12,vig:S.id,gua:S.id,aqui:S.id,cub:{a:S.id,de:K.id},puerta:{de:S.id,d:'2d8'},trin:{n:2,de:S.id},ntv:S.id,hosp:{de:S.id,n:3},nido:{de:S.id,n:2},cob:S.id,ref:{de:S.id,n:2},bcal:{de:S.id,n:2},verde:K.id,marca:{z:z.id,de:S.id},luz:{q:z.dist,de:S.id}});
 Object.assign(z.est,{san:{n:2,k:2},tox:{n:3},que:{n:2,fos:1},tum:1,pie:1,ator:1,pan:1,desv:3,cieg:1,ent:1,mar:1,huye:1});z.peg={de:S.id};z.botin=D.ronda;z.baj=1;z.arrH=[z.f.hab[0]];z.trae=[A.copia('cafe')];z.mk3=3;z.sre=1;z.oc=1;z.bl=y.id;
 Object.assign(y.est,{mov:1,desv:2});x.est.desv=1;DADOS.pinta()})()""");await w(400)
        r=await ev("""(()=>{const L=[...document.querySelectorAll('#dd .ddC .es i')],sin=L.filter(e=>!e.dataset.tip).map(e=>e.textContent),corto=L.filter(e=>e.dataset.tip&&e.dataset.tip.replace(/<[^>]+>/g,'').length<e.textContent.length+14).map(e=>e.textContent),mal=L.filter(e=>/undefined|NaN|\\[object/.test(e.dataset.tip||'')).map(e=>e.textContent);return {n:L.length,dist:new Set(L.map(e=>e.textContent.replace(/[ ×+]*\\d+$/,''))).size,sin,corto,mal,tit:document.querySelectorAll('#dd .ddC [title]').length}})()""")
        chk('con todos los estados puestos a la vez (más de 50 letreritos distintos), cada uno trae su explicación',r['n']>=55 and r['dist']>=50 and r['sin']==[] and r['corto']==[] and r['mal']==[],r)
        chk('ya no queda ningún letrero del navegador (title) en las fichas',r['tit']==0,r['tit'])
        r=await ev("""(()=>{const q=t=>{const e=[...document.querySelectorAll('#dd .ddC .es i')].find(e=>e.textContent===t);return e?e.dataset.tip.replace(/<[^>]+>/g,' '):null};return {vig:q('VIGILA'),sac:q('SACOS'),tum:q('TUMBADO'),hem:q('HEMORRAGIA ×2'),ven:q('ENVENENADO'),cub:[...document.querySelectorAll('#dd .ddC.z .es i')].filter(e=>e.textContent==='CUBIERTO').map(e=>e.dataset.tip.replace(/<[^>]+>/g,' '))[0],cubU:[...document.querySelectorAll('#dd .ddC.u .es i')].filter(e=>e.textContent==='CUBIERTO').map(e=>e.dataset.tip.replace(/<[^>]+>/g,' '))[0],c:[DD_CARTAS.vigila.x,DD_CARTAS.sacos.x,DD_CARTAS.verde.x]}})()""")
        chk('lo que dicen sale de la carta que lo puso: VIGILA es el texto de Vigilancia y SACOS el de Sacos de arena',r['vig'] and r['c'][0] in r['vig'] and 'Vigilancia' in r['vig'] and r['c'][1] in r['sac'],[r['vig'],r['sac']])
        chk('el mismo letrero se explica distinto según de quién es: CUBIERTO en un enemigo (+3 de CA) y en un soldado (la Bengala verde); la hemorragia dice cuántos dados',r['cub'] and '+3 de CA' in r['cub'] and r['cubU'] and r['c'][2] in r['cubU'] and '2d8' in (r['hem'] or '') and '1d6' in (r['ven'] or ''),r)
        t,q=await sobre('.ddC.z .es i');chk('y sale al pasar el mouse sobre el letrerito',t and t['on'] and len(t['tx'])>20,t)
        await ev("DADOS.pinta()");await w(150);r=await ev(TIP);chk('si la pantalla se vuelve a pintar con el mouse encima, el letrero sigue ahí',r['on'],r)
        await ev("document.querySelector('#dd').dispatchEvent(new MouseEvent('mousedown',{bubbles:true}))");await w(80);r=await ev(TIP);chk('al hacer clic se quita (no estorba para arrastrar)',not r['on'],r)
        await g.mouse.move(640,300);await w(100)
        # --- arriba, abajo y la mano
        t,q=await sobre('#dd .fl .tn');chk('la fila de turnos: quién es y su iniciativa',t and t['on'] and 'iniciativa' in t['tx'] and 'izquierda a derecha' in t['tx'],t)
        t,q=await sobre('#dd .tb [data-dd=log]');r=await ev("document.querySelector('#dd .tb [data-dd=log]').hasAttribute('title')");chk('los botones de arriba usan el mismo letrero, ya no el del navegador',t and t['on'] and 'Registro' in t['tx'] and not r,[t,r])
        t,q=await sobre('#dd .ba .ddB');chk('el ataque base dice qué hace',t and t['on'] and re.search(r'\dd\d',t['tx']),t)
        t,q=await sobre('#dd .ba .ddO');chk('las órdenes de Sánchez también',t and t['on'] and 'HOLD THE LINE' in t['b'],t)
        t,q=await sobre('#dd .mn .ddA em');chk('en la carta: qué es ACCIÓN o RÁPIDA y quién la juega',t and t['on'] and t['b'] in('ACCIÓN','RÁPIDA') and 'turno' in t['tx'],t)
        t,q=await sobre('#dd .mn .ddA var.rz');t,q=await sobre('#dd .mn .ddA var.rz');t,q=await sobre('#dd .mn .ddA var.rz');chk('y la gema de rareza',t and t['on'] and 'rara' in t['tx'].lower(),t)
        await g.mouse.move(640,300);await w(100)
        # --- con el dedo no salen
        await ev("(()=>{const e=new Event('touchstart',{bubbles:true});e.touches=[{clientX:5,clientY:5}];document.querySelector('#dd').dispatchEvent(e);const f=new Event('touchend',{bubbles:true});document.querySelector('#dd').dispatchEvent(f)})()");t,q=await sobre('.ddC.z .ca');chk('con el dedo no salen (ahí se deja el dedo para ver la hoja)',t and not t['on'],t)
        await w(1000);chk('sin errores de la página en la pelea',E==[],E[:4])
        await ev("document.querySelector('[data-dd=fuera]')?.click();DADOS.cierra&&DADOS.cierra();0");await w(300)
        # ============ B. DESPERTAR EN EL BÚNKER ============
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def combatir():
            await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        async def acaba(js):
            await ev("(()=>{const D=DADOS.D;"+js+";DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1200)
        async def otra():
            await ev("(async()=>{const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(500)
        EST="(()=>{const P=CAMP.P;return {fase:CAMP.fase,fin:P.fin||'',dia:P.dia,salud:P.salud,rac:P.rac,mazo:P.mazo.length,desp:P.desp||{},n:CAMP.despN(),q:CAMP.despQueda(),hp:P.van.map(id=>P.plantel.find(s=>s.id===id)).map(s=>s.hp),caidos:P.plantel.filter(s=>s.caido).map(s=>s.id),bajas:P.stats.bajas,peleas:P.stats.peleas,premio:!!P.premio,nota:(P.nota||[]).map(n=>n.replace(/<[^>]+>/g,'')),dd:!!document.getElementById('dd'),limpios:P.limpios.length,de:P.despDe||{}}})()"
        tope0=await ev("CAMP.T.despMax");chk('el tope de despertares es 1 por mapa (v0.99.163; con 3 el bot casi nunca perdía por caer)',tope0==1,tope0)
        await ev("(async()=>{"+NUEVA+"CAMP.T.despMax=3;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(500)   # la mecánica se mide con 3
        pre=await ev("(()=>{const P=CAMP.P,viejo=P.plantel.filter(s=>!P.van.includes(s.id)&&!s.caido)[0];if(viejo){viejo.caido=P.mapa.n;viejo.hp=0}P.rac=10;P.salD={rac:10,mazo:P.mazo.slice()};P.salC=2;P.rac=14;P.mazo.push('d_ultimo','d_bazuca');return {van:P.van.slice(),viejo:viejo&&viejo.id,mazo:P.salD.mazo.length,desp:CAMP.despQueda(),lim:P.limpios.length}})()")
        await combatir();r=await ev("DADOS.D.camp.desp");chk('la pelea sabe que quedan 3 despertares en este mapa',r==3 and pre['desp']==3,[r,pre])
        await acaba("D.u[1].hp=0;D.u[1].muerto=1;D.u.forEach(u=>u.hp=0)");r=await ev(EST)
        chk('cae el pelotón entero: ya no se pierde la partida, despiertan en el búnker a la mañana siguiente',r['fin']=='' and r['fase']=='bunker' and r['dia']==2 and not r['dd'] and r['n']==1 and r['q']==2,r)
        chk('regla 1: todos los que salieron amanecen con 1 de vida, y el sargento también',r['hp']==[1]*len(r['hp']) and len(r['hp'])==len(pre['van']) and r['salud']==1,[r['hp'],r['salud']])
        chk('regla 2: se queda allá lo de esa salida (tenías 10 raciones, te comiste 2 y ganaste 6: quedan 8; las 2 cartas nuevas se van) y la casilla sigue sin limpiar',r['rac']==8 and r['mazo']==pre['mazo'] and r['limpios']==pre['lim'] and not r['premio'],[r['rac'],r['mazo'],pre['mazo'],r['limpios']])
        chk('regla 3: el que murió en esa pelea despierta con los demás; el que ya había muerto antes sigue muerto',r['caidos']==[pre['viejo']] and r['bajas']==0,[r['caidos'],pre['viejo'],r['bajas']])
        chk('el parte de la mañana lo cuenta sin decir que murieron: despiertan, no recuerdan cómo volvieron, qué se quedó allá y cuántos van',len(r['nota'])>=1 and r['nota'][0].startswith('Despiertas en tu catre.') and '6 raciones y 2 cartas' in r['nota'][0] and 'Despertar 1 de 3 en este mapa.' in r['nota'][0] and not re.search(r'muri|muert|infierno',' '.join(r['nota'])) and not any('No recuerdas el camino' in n or 'arena en las botas' in n for n in r['nota']),r['nota'])
        pt=await ev("CAMP.PARTE");await ev("(document.querySelector('[data-a=parteOk]')||{click(){}}).click()");await w(400);await ev("CAMP.abrirEscena('pel')");await w(600);t=await ev("document.querySelector('#camp').innerText.replace(/\\s+/g,' ')");chk('el parte sale de una vez al despertar, y en la puerta la ficha del sargento dice cuántos despertares van en este mapa',pt==1 and re.search(r'DESPERTARES\s*1 de 3 en este mapa',t,re.I),[pt,t[:400]])
        # el sargento muere aunque los demás ganen la pelea
        await otra();await combatir();p0=await ev("CAMP.P.stats.peleas");await acaba("D.u[0].hp=0;D.u[0].muerto=1;D.z.forEach(z=>z.hp=0)");r=await ev(EST)
        chk('si muere el sargento aunque los demás ganen, también despiertan: esa pelea no cuenta (sin premio)',r['fin']=='' and r['fase']=='bunker' and r['n']==2 and r['salud']==1 and not r['premio'] and r['peleas']==p0,r)
        await otra();await combatir();await acaba("D.u.forEach(u=>u.hp=0)");r=await ev(EST)
        chk('el tercero avisa que ya no queda ninguno',r['fin']=='' and r['n']==3 and r['q']==0 and 'Despertar 3 de 3 en este mapa: si vuelven a caer aquí, ya no habrá mañana.' in r['nota'][0],r['nota'][:1])
        await otra();await combatir();r0=await ev("DADOS.D.camp.desp");await acaba("D.u.forEach(u=>u.hp=0)");r=await ev(EST)
        chk('regla 4: a la cuarta caída en el mismo mapa sí se pierde la partida',r0==0 and r['fin']=='caiste' and r['fase']=='fin' and r['n']==3,[r0,r['fin'],r['fase'],r['n']])
        # --- con el tope de verdad: una sola vez por mapa
        await ev("(async()=>{"+NUEVA+"CAMP.T.despMax=1;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(500);await combatir();d0=await ev("DADOS.D.camp.desp");await acaba("D.u.forEach(u=>u.hp=0)");r=await ev(EST)
        chk('con el tope en 1: la primera caída despierta y el parte avisa que ya no queda ninguno',d0==1 and r['fin']=='' and r['fase']=='bunker' and r['n']==1 and r['q']==0 and 'Despertar 1 de 1 en este mapa: si vuelven a caer aquí, ya no habrá mañana.' in r['nota'][0],[d0,r['fin'],r['n'],r['q'],r['nota'][:1]])
        await ev("(document.querySelector('[data-a=parteOk]')||{click(){}}).click()");await w(300);await otra();await combatir();await acaba("D.u.forEach(u=>u.hp=0)");r=await ev(EST)
        chk('…y a la segunda caída en el mismo mapa se pierde la partida',r['fin']=='caiste' and r['fase']=='fin' and r['n']==1,[r['fin'],r['fase'],r['n']])
        # contra un jefe queda apuntado quién fue (para lo que diga cuando vuelvan)
        r=await ev("(async()=>{"+NUEVA+"const n=P.mapa.N.find(x=>x.t==='jefe')||P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,n.t,false);return [n.t,CAMP.C.tipo]})()");await w(500);await combatir();await acaba("D.u.forEach(u=>u.hp=0)");e=await ev(EST)
        chk('si caen contra el jefe del mapa queda apuntado, para cuando vuelvan a verlo',e['fin']=='' and e['n']==1 and (e['de']=={'j:1':1} if r[1]=='jefe' else e['de']=={}),[r,e['de']])
        # el interruptor: con 0 despertares es como antes
        await ev("(async()=>{"+NUEVA+"CAMP.T.despMax=0;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(500);await combatir();await acaba("D.u.forEach(u=>u.hp=0)");r=await ev(EST);await ev("CAMP.T.despMax=3")
        chk('con T.despMax en 0 se pierde a la primera, como antes',r['fin']=='caiste' and r['fase']=='fin',r)
        chk('al salir del búnker se apunta con qué salieron, y cada ración del camino se cuenta',"P.salD={rac:P.rac,mazo:P.mazo.slice()};P.salC=0;" in s and "P.rac--;P.salC=(P.salC||0)+1" in s)
        d=limpio(open(M+'dados.js',encoding='utf8').read())
        chk('el tutorial y la guía de campo ya dicen lo nuevo',"Si cae el pelotón entero, despiertan en el búnker con 1 de vida. Solo una vez por mapa." in d and "${D.camp.desp>1?'Quedan':'Queda'} ${D.camp.desp} en este mapa." in d and "Si cae el pelotón entero, se pierde la partida." not in d)
        chk('sin errores de la página',E==[],E[:4])
        print(f'\nTOTAL {OK} bien, {MAL} mal');await b.close()
asyncio.run(main())
