# v0.99.162 · MAMMON EN 3 PARTES (en dados) Y LAS FRASES DE «¿VOLVISTE?»
# Raúl, 26-dic 06:22: «Sí y ve las etapas de mammon por que se supone que son 3 y cuando lo jugué nomás fue la última donde se sale de la carta».
# Su diseño del 21-dic: 1/3 pega dos veces, se cura y llama a los suyos · 2/3 te roba cartas y las usa de escudo; la primera que rompes se pierde ·
# 3/3 se sale de la carta, pega con todos sus brazos y se cura. «Sí» = grabar las 19 frases de los jefes al volver a verte y conectarlas.
import asyncio,json,os,re,subprocess
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,'::',str(x)[:700])
M='/home/claude/mazo/'
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
NUEVA="CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;"
AYU=r"""window.A=DADOS._;window.U=n=>DADOS.D.u.find(q=>q.n===n);
// pelea de laboratorio contra Mammon solo; s = sin animación
window.mam=async(s)=>{A.sim(!!s);const p=DADOS.empieza(['Mammon'],{frag:2,traz:2,humo:2,botiq:2,cafe:2,mk2:2,sacos:2},{U:['Sánchez','Kaminski','Dupree','El Viejo','Miller','Luján'].map((n,j)=>Object.assign({},DD_HT[n],{sid:j?j:'h'}))});if(s)await p;return DADOS.D.z[0]};
window.pega0=(z,d,o)=>A.hiereZ(z,d,'bala',Object.assign({u:DADOS.D.u[0]},o||{}));
window.vivos=()=>DADOS.D.u.forEach(u=>{u.hp=u.max;u.est={};u.muerto=0});0"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0");await ev(AYU)
        s=open(M+'campana.js',encoding='utf8').read();chk('la versión es la 0.99.162 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=162)
        # ================= A. LA PELEA (sin animación) =================
        r=await ev("(async()=>{const z=await mam(1),D=DADOS.D;return {et:z.et,max:z.max,hp:z.hp,piso:A.mamPiso(z),techo:A.mamTecho(z),solo:D.z.length,MAM:A.MAM}})()");MX=r['max'];P1=-(-MX*2//3);P2=-(-MX//3);MAM=r['MAM']
        chk('Mammon empieza en la parte 1 de 3, solo, con la vida partida en tercios',r['et']==1 and r['solo']==1 and r['hp']==MX and r['piso']==P1 and r['techo']==MX,r)
        # --- parte 1: su vida no baja más allá de su tercio
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0];const d=await pega0(z,500);const o={d,hp:z.hp,mud:z.mud,et:z.et};o.d2=await pega0(z,30);o.hp2=z.hp;return o})()")
        chk('un golpe enorme lo deja en el piso de su parte (no se salta ninguna) y de ahí no baja hasta que cambie',r['hp']==P1 and r['d']==MX-P1 and r['mud']==1 and r['et']==1 and r['d2']==0 and r['hp2']==P1,r)
        # --- parte 1: se cura 6 por turno, nunca arriba de su vida; el fósforo no lo deja
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],o={};z.mud=0;D.fase=0;D.ronda=2;z.hp=z.max-20;await A.mamTurno(z);o.a=z.hp-(z.max-20);z.hp=z.max-2;await A.mamTurno(z);o.b=z.hp;z.hp=z.max-20;z.est.que={n:2,fos:1};await A.mamTurno(z);o.c=z.hp-(z.max-20);z.est={};return o})()")
        chk(f"parte 1: al empezar su turno se cura {MAM['c1']}, sin pasar de su vida completa; con fósforo encima no se cura",r['a']==MAM['c1'] and r['b']==MX and r['c']==0,r)
        # --- parte 1: cada 3 rondas llama a los suyos
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],o={};z.hp=z.max;D.ronda=2;await A.mamTurno(z);o.r2=D.z.length;D.ronda=3;await A.mamTurno(z);o.r3=D.z.map(q=>[q.n,q.dist,q.hp>0,q.col]);o.ord=D.z.every(q=>D.ord.includes(q.id));await A.mamTurno(z);o.otra=D.z.length;D.ronda=6;await A.mamTurno(z);o.r6=D.z.filter(q=>q.hp>0).length;D.ronda=9;await A.mamTurno(z);o.r9=D.z.filter(q=>q.hp>0).length;return o})()")
        chk('parte 1: en la ronda 3 llegan 2 de los suyos, de lejos y a los lados; no repite en la misma ronda',r['r2']==1 and len(r['r3'])==3 and all(q[0] in MAM['suyos'] and q[1]==2 and q[2] and q[3] for q in r['r3'][1:]) and r['r3'][1][3]!=r['r3'][2][3] and r['ord'] and r['otra']==3,r)
        chk(f"…y nunca hay más de {MAM['tope']} en pie contándolo a él",r['r6']==MAM['tope'] and r['r9']==MAM['tope'],r)
        # --- el cambio a la parte 2: después del turno del soldado; te arranca 3 cartas
        r=await ev("(async()=>{const z=await mam(1),D=DADOS.D,o={};D.mano=['frag','traz','humo','botiq','cafe'].map(k=>A.copia(k));D.mano[0].mk=1;const m0=D.mano.map(c=>c.i);await pega0(z,500);o.antes=[z.et,z.mud];await A.legendaria();o.et=z.et;o.mud=z.mud||0;o.trae=(z.trae||[]).map(c=>c.id);o.mano=D.mano.map(c=>c.id);o.marc=D.mano.some(c=>c.mk);o.hp=z.hp;o.log=D.log.slice(-2).map(l=>l[0]).join(' | ');return o})()")
        chk('al llegar al piso de la parte 1 cambia en cuanto acaba el turno del soldado: parte 2, y te arranca 3 cartas de la mano',r['antes']==[1,1] and r['et']==2 and r['mud']==0 and len(r['trae'])==3 and len(r['mano'])==2 and 'PARTE 2 de 3' in r['log'] and 'te arranca' in r['log'],r)
        chk('la carta marcada no se la lleva',r['marc'] and 'frag' in r['mano'] and 'frag' not in r['trae'],r)
        # --- el escudo: mientras quede una carta no le entra daño; cada golpe rompe una; la primera se pierde, las demás al descarte
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],o={d:[],t:[]};const T0=z.trae.map(c=>c.id);o.tick=await A.hiereZ(z,9,'veneno',{tick:1});o.trasTick=z.trae.length;for(let i=0;i<3;i++){o.d.push(await pega0(z,25));o.t.push((z.trae||[]).length)}o.hp=z.hp;o.perd=(D.perd||[]).slice();o.desc=D.desc.map(c=>c.id);o.enMano=D.mano.map(c=>c.id);o.T0=T0;o.robR=z.robR;o.ronda=D.ronda;o.d4=await pega0(z,10);o.hp4=z.hp;return o})()")
        chk('con el escudo arriba no le entra nada: ni el golpe ni el veneno (y el veneno no rompe cartas)',r['d']==[0,0,0] and r['tick']==0 and r['trasTick']==3 and r['hp']==P1,r)
        chk('cada golpe rompe una carta: la primera se pierde para siempre y las otras dos van a tu descarte',r['t']==[2,1,0] and len(r['perd'])==1 and r['perd'][0] in r['T0'] and sorted(r['desc']+r['perd'])==sorted(r['T0']) and len(r['desc'])==2,r)
        chk('sin escudo ya le entra el daño',r['d4']==10 and r['hp4']==P1-10 and r['robR']==r['ronda'],r)
        # --- parte 2: 2 rondas después vuelve a robar; si la mano no alcanza, completa del montón
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],o={};const r0=D.ronda;D.ronda=r0+1;await A.mamTurno(z);o.r1=(z.trae||[]).length;D.ronda=r0+2;D.mano=D.mano.slice(0,1);D.mano[0].mk=0;const mz=D.mz.length;await A.mamTurno(z);o.r2=(z.trae||[]).length;o.mano=D.mano.length;o.mz=mz-D.mz.length;o.hpAntes=z.hp;await A.mamTurno(z);o.sinCura=z.hp===o.hpAntes;o.d=await pega0(z,20);o.perd=(D.perd||[]).length;return o})()")
        chk(f"parte 2: {MAM['otra']} rondas después de quedarse sin escudo vuelve a robar 3 (una de la mano y dos del montón), y la primera que rompas de ese robo también se pierde",r['r1']==0 and r['r2']==3 and r['mano']==0 and r['mz']==2 and r['d']==0 and r['perd']==2,r)
        chk('en la parte 2 no se cura',r['sinCura'],r)
        # --- el piso de la parte 2 y el cambio a la 3
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],o={};z.trae=null;z.robR=D.ronda;await pega0(z,500);o.hp=z.hp;o.mud=z.mud;const L0=D.log.length;await A.legendaria();o.et=z.et;o.log=D.log.slice(L0).map(l=>l[0]).join(' | ');o.hp3=z.hp;o.piso=A.mamPiso(z);o.techo=A.mamTecho(z);return o})()")
        chk('la parte 2 tampoco se salta: se queda en su piso y al acabar el turno pasa a la 3',r['hp']==P2 and r['mud']==1 and r['et']==3 and 'PARTE 3 de 3' in r['log'] and r['piso']==0 and r['techo']==P2,r)
        chk('al entrar a la parte 3 ya no suelta una habilidad gratis (era el «a la mitad de su vida» de antes; se quitó al medir la dificultad)','gratis' not in r['log'],r['log'])
        # --- parte 3: se cura 12 por turno con tope en su tercio, y pega con sus 8 brazos repartidos parejo
        r=await ev(r"(async()=>{const D=DADOS.D,z=D.z[0],o={};vivos();z.hp=10;await A.mamTurno(z);o.c=z.hp-10;z.hp=A.mamTecho(z)-3;await A.mamTurno(z);o.tope=z.hp;const hab=z.f.hab;z.f=Object.assign({},z.f,{hab:[]});z.cg=[];vivos();z.hp=30;z.dist=0;const h0=D.u.map(u=>u.hp),L0=D.log.length;DADOS.forza(Array(60).fill(12));await A.turnoZ(z);DADOS.forza([]);const L=D.log.slice(L0).map(l=>l[0]);o.brz=L.filter(t=>/ · Brazo a /.test(t)).length;o.ult=L.filter(t=>/El último brazo a /.test(t)).length;o.quien=D.u.map(u=>L.filter(t=>/brazo a /i.test(t)&&t.includes(' a '+u.nom+':')).length);o.dano=D.u.map((u,i)=>h0[i]-u.hp);o.cura=L.some(t=>/recupera \d+ de vida/.test(t));o.otros=L.filter(t=>/Garra de deuda|Puño de monedas/.test(t)).length;z.f=Object.assign({},z.f,{hab});z.cg=hab.map(()=>1);return o})()")
        chk(f"parte 3: se cura {MAM['c3']} por turno y nunca más arriba de su tercio",r['c']==MAM['c3'] and r['tope']==P2,r)
        chk('parte 3: pega con 8 brazos (7 y el último, más fuerte) en vez de sus dos golpes, repartidos parejo: a cada soldado le toca al menos uno',r['brz']==7 and r['ult']==1 and r['otros']==0 and sorted(r['quien'])==[1,1,1,1,2,2] and r['cura'],r)
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],C=[];for(let i=0;i<14;i++){vivos();z.hp=30;z.cg=z.f.hab.map(()=>1);z.est={};const L0=D.log.length;DADOS.forza(Array(80).fill(12));await A.turnoZ(z);DADOS.forza([]);const L=D.log.slice(L0).map(l=>l[0]);C.push([L.filter(t=>/brazo a /i.test(t)).length,L.some(t=>/Onda del cobro|Se cobra solo|Lo que más quieres/.test(t))?1:0])}return C})()")
        chk('parte 3: si en ese turno usa una habilidad, pega con 4 brazos; si no, con los 8',all((n==4 and h==1) or (n==8 and h==0) for n,h in r) and any(h for n,h in r),r)
        r=await ev("(async()=>{const z=await mam(1),D=DADOS.D,o=[];for(const e of [1,2,3]){z.et=e;z.mud=0;z.trae=null;z.robR=null;z.hp=e===1?z.max:A.mamTecho(z);z.f=Object.assign({},z.f,{hab:[]});z.cg=[];vivos();DADOS.forza(Array(60).fill(12));await A.turnoZ(z);DADOS.forza([]);o.push(z.lg)}return o})()")
        chk('fuera de su turno tiene 1 punto en las partes 1 y 2, y 2 en la 3',r==MAM['leg'] and r==[1,1,2],r)
        # --- muere en la parte 3 y la pelea se gana
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0];z.et=3;z.mud=0;z.est={};z.hp=20;const d=await pega0(z,500);return [d>0,z.hp,D.z.filter(q=>q.hp>0).length]})()")
        chk('en la parte 3 ya no hay piso: se le puede matar',r[0] and r[1]==0,r)
        # --- su hoja
        r=await ev("(async()=>{const z=await mam(1);return DADOS.hoja(z)})()")
        chk('su hoja explica las 3 partes (ya no dice «a la mitad de su vida»)','EN 3 PARTES' in (r or '') and 'A LA MITAD' not in (r or '') and 'se pierde para siempre' in (r or ''),str(r)[:300])
        # ================= B. CÓMO SE VE (con animación) =================
        await ev("DADOS.modo(1);mam(0);0")
        await g.wait_for_function(TURNO,timeout=60000);await w(400)
        r=await ev("(()=>{const e=document.querySelector('#dd .ddC.z');return {chips:[...e.querySelectorAll('.es i')].map(x=>x.textContent),tip:(e.querySelector('.es i')||{dataset:{}}).dataset.tip||'',rayas:e.querySelectorAll('.pg u').length}})()")
        chk('su ficha dice PARTE 1/3, con su letrero al pasar el mouse, y su vida trae las rayas de los tercios',r['chips']==['PARTE 1/3'] and '3 partes' in r['tip'] and r['rayas']==2,r)
        await ev("(async()=>{const D=DADOS.D,z=D.z[0];D.mano=['frag','traz','humo','botiq','cafe'].map(k=>A.copia(k));DADOS.pinta();await pega0(z,500);DADOS.pinta()})()");await w(500)
        r=await ev("[...document.querySelectorAll('#dd .ddC.z .es i')].map(x=>x.textContent)");chk('al tocar el piso su ficha avisa CAMBIA DE PARTE',r==['CAMBIA DE PARTE'],r)
        await ev("DADOS._.pasa()")
        await g.wait_for_function("DADOS.D&&DADOS.D.z[0].et===2&&(DADOS.D.z[0].trae||[]).length===3&&!document.querySelector('.ddBan')",timeout=60000);await w(900)
        r=await ev("(()=>{const e=document.querySelector('#dd .ddC.z');const B=[...e.querySelectorAll('.mOrb b')];return {chips:[...e.querySelectorAll('.es i')].map(x=>x.textContent),orb:B.length,img:B.map(b=>getComputedStyle(b.querySelector('i')).backgroundImage.replace(/.*\\//,'').replace(/\"?\\)$/,'')),x:B.map(b=>Math.round(b.querySelector('i').getBoundingClientRect().left)),tip:([...e.querySelectorAll('.es i')].find(x=>/ESCUDO/.test(x.textContent))||{dataset:{}}).dataset.tip||''}})()")
        chk('parte 2: su ficha dice PARTE 2/3 y ESCUDO ×3, y tus 3 cartas giran a su alrededor con su dibujo',set(r['chips'])=={'PARTE 2/3','ESCUDO ×3'} and r['orb']==3 and all(x.startswith('c-') and os.path.exists(M+x) for x in r['img']) and len(set(r['x']))==3 and 'se pierde para siempre' in r['tip'],r)
        x0=r['x'];await g.screenshot(path='/tmp/t442-parte2.png');await w(1300);x1=await ev("[...document.querySelectorAll('#dd .ddC.z .mOrb b i')].map(e=>Math.round(e.getBoundingClientRect().left))");chk('las cartas del escudo se mueven',x0!=x1,[x0,x1])
        await ev("(async()=>{const D=DADOS.D,z=D.z[0];for(let i=0;i<3;i++)await pega0(z,20);await pega0(z,500);DADOS._.pasa()})()")
        try:
            await g.wait_for_function("document.querySelector('#dd .mamS')&&DADOS.D.z[0].sue===1&&DADOS.D.z[0].et===3",timeout=60000);ok=True
        except Exception as e:ok=False
        chk('parte 3: rompe su carta y sale (antes pasaba a la mitad de su vida)',ok);await w(1600);await g.screenshot(path='/tmp/t442-parte3.png')
        r=await ev("(()=>{const e=document.querySelector('#dd .ddC.z');return [[...e.querySelectorAll('.es i')].map(x=>x.textContent),e.className,e.querySelectorAll('.mOrb b').length,(DADOS.D.perd||[]).length]})()") if ok else None
        chk('ya afuera su letrero dice PARTE 3/3 y no quedan cartas girando','PARTE 3/3' in (r or [[]])[0] and 'suelto' in (r or ['',''])[1] and (r or [0,0,1])[2]==0 and (r or [0,0,0,0])[3]==1,r)
        try:await g.wait_for_function("DADOS.D&&(DADOS.D.fin||("+TURNO+"))",timeout=90000)   # que acabe la Onda gratis antes de cerrar la pelea
        except Exception as e:pass
        await w(300);await ev("DADOS.cierra&&DADOS.cierra()");await w(400)
        # ================= C. EN LA CAMPAÑA =================
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def pelea(tipo,pre=''):
            r=await ev("(async()=>{"+NUEVA+pre+"const n=P.mapa.N.find(x=>x.t==='"+tipo+"');CAMP.turbo=false;CAMP.abrir();await CAMP.prepararPelea(n,'"+tipo+"',false);return {fase:CAMP.fase,dd:CAMP.C.dd}})()");await w(500);return r
        async def combatir():
            await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        r=await pelea('jefe');h=await ev("document.querySelector('#camp').innerText")
        chk('el informe de Mammon ya habla de sus 3 partes',r['dd']['Z']==['Mammon'] and '3 partes' in h and 'rompe su carta' in h and 'se pierde para siempre' in h and 'A la mitad' not in h,h[:600])
        chk('sin despertares, Mammon no tiene nada que decir al empezar',await ev("CAMP.vuelveCual()") is None)
        await combatir();await w(4200);chk('…y no sale ningún subtítulo de «volviste»',await ev("!document.getElementById('cDmSub')||document.getElementById('cDmSub').style.opacity!=='1'"))
        # una carta se pierde y la pelea se gana: sale de la baraja para siempre y la victoria lo dice
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[0],P=CAMP.P;const m0=P.mazo.slice();await pega0(z,500);await A.legendaria();const robo=(z.trae||[]).map(c=>c.id);await pega0(z,5);return {m0,robo,perd:(D.perd||[]).slice()}})()")
        chk('en la campaña el escudo sale de tu baraja de verdad',len(r['robo'])==3 and len(r['perd'])==1,r);m0=r['m0'];pq=r['perd'][0] if r['perd'] else ''
        await ev("(()=>{const D=DADOS.D;D.z.forEach(z=>{z.et=3;z.mud=0;z.trae=null;z.hp=0});DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1500)
        r=await ev("(()=>{const P=CAMP.P,c=k=>P.mazo.filter(q=>q===k).length;return {m:P.mazo.slice(),tx:document.querySelector('#camp').innerText,n:(CAMP.CARTAS['d_"+pq+"']||{n:['','']}).n[0],perd:(P.premio||{}).perd||null}})()")
        from collections import Counter
        d=Counter(m0)-Counter(r['m']);chk('al ganar, la carta que se perdió ya no está en la baraja de la campaña (y solo esa)',dict(d)=={'d_'+pq:1},[dict(d),pq])
        chk('la pantalla de victoria dice con cuál se quedó Mammon','Mammon se quedó con' in r['tx'] and r['n'] and r['n'] in r['tx'],r['tx'][:600])
        # --- «¿volviste?»: despertaron por culpa de Mammon
        r=await pelea('jefe',"P.despDe={'j:1':1};");q=await ev("CAMP.vuelveCual()")
        chk('tras un despertar contra Mammon, le toca su primera frase',q and q['n']=='Mammon' and q['i']==0 and q['k']=='mammon',q)
        await combatir();await w(3900)
        r=await ev("(()=>{const e=document.getElementById('cDmSub');return {tx:e?e.innerText:'',op:e?e.style.opacity:'',dicho:(CAMP.P.despDicho||{}).Mammon,otra:CAMP.vuelveCual()}})()")
        chk('al empezar la pelea sale el subtítulo «¿Volvieron? …» con su nombre, y queda apuntado que ya lo dijo','MAMMON' in r['tx'] and 'Volvieron' in r['tx'] and r['op']=='1' and r['dicho']==1 and r['otra'] is None,r)
        await g.screenshot(path='/tmp/t442-volviste.png')
        r=await ev("(()=>{const P=CAMP.P,o={};P.despDicho={};P.despDe={jefe:1,'j:1':4,'d:El Notario':2,'d:El Huésped':1};o.m=CAMP.vuelveCual();const Z=CAMP.C.dd.Z;CAMP.C.dd.Z=['El Notario'];o.n=CAMP.vuelveCual();CAMP.C.dd.Z=['El Huésped'];o.h=CAMP.vuelveCual();CAMP.C.dd.Z=['El Coro'];o.c=CAMP.vuelveCual();CAMP.C.dd.Z=['Caminante'];o.z=CAMP.vuelveCual();CAMP.C.dd.Z=Z;return o})()")
        chk('la frase sube con cada despertar (la 5.ª de Mammon es la última) y cada demonio menor tiene las suyas; el que no te ha tumbado no dice nada',r['m'] and r['m']['i']==4 and r['n'] and r['n']['i']==1 and r['n']['k']=='notario' and r['h'] and r['h']['i']==0 and r['c'] is None and r['z'] is None,r)
        # --- los 8 archivos y sus 19 tramos
        V=await ev("[CAMP.VUELVE_K,CAMP.VUELVE_L]");K,L=V;n=0;mal=[]
        for nom,k in K.items():
            f=M+f'voz/vuelve-{k}.mp3'
            if not os.path.exists(f):mal.append(nom);continue
            dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
            for a,z_,es,en in L[nom]:
                n+=1
                if not(0<a<z_<=dur+.05 and es and en):mal.append([nom,a,z_,dur])
        chk('están las 21 frases en sus 9 archivos (Mammon 5; los 7 demonios menores y El Sacristán, 2 cada uno), con subtítulo en español e inglés',n==21 and len(K)==9 and not mal and len(L['Mammon'])==5 and 'El Sacristán' in L and all(len(v)==2 for q,v in L.items() if q!='Mammon'),[n,mal])
        chk('ninguna frase dice que murieron ni que están en el infierno',not any(re.search(r'\b(dead|died|hell|muert|infierno|murieron)\b',es+' '+en,re.I) for v in L.values() for a,z_,es,en in v))
        # --- el despertar apunta el mapa del jefe
        r=await ev("(async()=>{"+NUEVA+"const n=P.mapa.N.find(x=>x.t==='jefe');CAMP.turbo=true;P.salD={rac:P.rac,mazo:P.mazo.slice()};await CAMP.prepararPelea(n,'jefe',false);CAMP.despertar();return CAMP.P.despDe})()")
        chk('caer contra el jefe apunta de qué mapa era (j:1), para que Mammon lo diga',r=={'j:1':1},r)
        # --- v0.99.164: caer en una guarida apunta a quién fue (demonio menor o jefe oculto), y a la siguiente él te reconoce
        for pre,clave,nom,k in (("n.dm='El Notario';",'d:El Notario','El Notario','notario'),("delete n.dm;n.jo='sacristan';",'o:sacristan','El Sacristán','sacristan')):
            r=await ev("(async()=>{"+NUEVA+"const n=Object.assign({},P.mapa.N.find(x=>x.t==='combate'),{t:'oculto'});"+pre+"CAMP.turbo=true;P.salD={rac:P.rac,mazo:P.mazo.slice()};await CAMP.prepararPelea(n,'oculto',false);const Z=(CAMP.C.dd||{}).Z;CAMP.despertar();const de=Object.assign({},CAMP.P.despDe);CAMP.P.fuera=true;await CAMP.prepararPelea(n,'oculto',false);return {Z,de,q:CAMP.vuelveCual()}})()")
            chk(f'caer contra {nom} queda apuntado ({clave}) y en la siguiente pelea contra él le toca su primera frase',r['Z']==[nom] and r['de']=={clave:1} and r['q'] and r['q']['n']==nom and r['q']['k']==k and r['q']['i']==0,r)
        chk('sin errores de JavaScript',not E,E[:3])
        await b.close()
    print(f'\n{OK} bien, {MAL} mal')
asyncio.run(main())
