# t490 · v0.99.219 · EL MAPA 1, MÁS LARGO Y MÁS DIFÍCIL (Raúl, 2-ene 04:40: «el juego es muy fácil… el mapa 1 está súper corto») y las cartas que se ganan peleando.
# El mapa largo solo nace en una campaña nueva del capítulo 1; una partida guardada sigue con su mapa. Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700],flush=True)
INIT="""try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{"todo":1}')}catch(e){}"""
# una campaña como nace al picarle a JUGAR, ya con Russo y sin cómics pendientes
NUEVA="(()=>{CAMP.c1Nueva();const P=CAMP.P;CAMP.c1Russo();P.c1.p=10;P.c1.cs=3;P.dia=2;P.parteD=2;P.cfD=2;P.nota=[];P.cm=P.cm||{};P.cm.h1=1;P.van=P.plantel.map(s=>s.id);CAMP.guardar();return 0})()"
FORMA="""(()=>{const M=CAMP.P.mapa,N=M.N,ady={};M.E.forEach(e=>{(ady[e[0]]=ady[e[0]]||[]).push(e[1])});const v=new Set(['ini']),q=['ini'];while(q.length)(ady[q.pop()]||[]).forEach(z=>{if(!v.has(z)){v.add(z);q.push(z)}});const pel=n=>['combate','elite','guarida'].includes(n.t);
 const cam=[0,1,2,3].map(b=>{const R=[];let id=M.E.filter(e=>e[0]==='ini').map(e=>N.find(n=>n.id===e[1])).find(n=>n.b===b);while(id){R.push(id);const s=(ady[id.id]||[]).map(x=>N.find(n=>n.id===x)).find(n=>n.b===b&&n.sl===id.sl);id=s}return R});
 const L=N.concat((M.S||[]).map(s=>s.n)).map(q=>{const p=CAMP.mxy(q);return [p[0]*CAMP.PAP.w/100,p[1]*CAMP.PAP.h/100]});let enc=0;for(let a=0;a<L.length;a++)for(let b=a+1;b<L.length;b++)if(Math.abs(L[a][0]-L[b][0])<4.4&&Math.abs(L[a][1]-L[b][1])<4)enc++;
 return {lar:M.lar,se:M.se,largos:cam.map(c=>c.length),fin:cam.map(c=>c[c.length-1].t),rem:cam.every(c=>c[c.length-1].rem)&&N.filter(n=>n.rem).length===4,pri:cam.map(c=>c[0].t),pelC:cam.map(c=>c.filter(pel).length),pel:N.filter(pel).length,solas:N.filter(n=>!v.has(n.id)).length,jefe:N.find(n=>n.id==='jefe').c,enc,n:N.length,w:+CAMP.PAP.w.toFixed(1),h:+CAMP.PAP.h.toFixed(1),fuera:L.filter(p=>p[0]<3||p[0]>CAMP.PAP.w-3||p[1]<3||p[1]>CAMP.PAP.h-3).length}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();E=[]
        async def pag(l='es',vp=(1280,720)):
            c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),has_touch=vp[0]<900);await c.add_init_script(INIT%l);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await g.goto(U+'index.html',wait_until='load');await g.wait_for_timeout(1000);await g.evaluate("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");return c,g
        c,g=await pag();ev=g.evaluate;w=g.wait_for_timeout
        # ============ 1. LA FORMA DEL MAPA ============
        R=[]
        for i in range(40):await ev(NUEVA);R.append(await ev(FORMA))
        chk('la campaña que nace de JUGAR trae el mapa largo: se pide limpiar 3 caminos',all(r['lar']==1 and r['se']==3 for r in R),R[0])
        chk('40 mapas: los 4 caminos son de 7 casillas y Mammon está en el anillo 8',all(r['largos']==[7,7,7,7] and r['jefe']==8 for r in R),[r['largos'] for r in R][:4])
        chk('los 4 caminos terminan en pelea fuerte, y una es la guarida de La Comadrona',all(sorted(r['fin'])==['elite','elite','elite','guarida'] and r['rem'] for r in R),[r['fin'] for r in R][:3])
        chk('todos empiezan con una pelea (la primera es la de la bengala)',all(r['pri']==['combate']*4 for r in R),[r['pri'] for r in R][:3])
        chk('cada camino trae 5 peleas: con 3 caminos son 15 antes de Mammon (antes, 6 o 7)',all(r['pelC']==[5,5,5,5] for r in R),[r['pelC'] for r in R][:4])
        chk('en todo el mapa hay de 20 a 26 peleas y ninguna casilla queda sin camino',all(20<=r['pel']<=26 and r['solas']==0 for r in R),[(r['pel'],r['solas']) for r in R][:8])
        chk('el papel creció lo mismo que los caminos y nada se sale ni se encima',all(r['w']==169.8 and r['h']==81.5 and r['fuera']==0 and r['enc']==0 for r in R),[(r['w'],r['h'],r['fuera'],r['enc']) for r in R if r['enc'] or r['fuera']][:5] or R[0])
        r=await ev("(()=>{CAMP.T.mapaLargo=0;CAMP.c1Nueva();const M=CAMP.P.mapa,o={lar:!!M.lar,se:CAMP.selN(),w:CAMP.PAP.w,h:CAMP.PAP.h,jefe:M.N.find(n=>n.id==='jefe').c,d:+CAMP.mxy({id:'x',t:'combate',c:3,an:90})[1].toFixed(1)>0};CAMP.T.mapaLargo=1;return o})()")
        chk('un mapa de antes se sigue jugando igual: 2 caminos, su papel y Mammon en el anillo 7',r=={'lar':False,'se':2,'w':150,'h':72,'jefe':7,'d':True},r)
        # ============ 2. MAMMON SE ABRE CON 3 ============
        await ev(NUEVA);LIM="(k=>{const P=CAMP.P;P.limpios=['ini'].concat(P.mapa.N.filter(n=>n.rem).slice(0,k).map(n=>n.id));return [CAMP.remN(),CAMP.jefeCerrado()]})(%d)"
        chk('con 2 caminos limpios Mammon sigue cerrado; con 3 se abre',[await ev(LIM%k) for k in (0,2,3,4)]==[[0,True],[2,True],[3,False],[4,False]])
        await ev(LIM%0);await ev("CAMP.salir()")
        for _ in range(120):
            if await ev("!!document.querySelector('.cPie .cch')&&CAMP.estado().fase==='mapa'"):break
            await w(100)
        await w(600)
        tx=lambda s:ev("(document.querySelector('%s')||{}).textContent||''"%s)
        chk('abajo dice CAMINOS 0/3',(await ev("[...document.querySelectorAll('.cPie .cch')].map(e=>e.textContent)")).count('CAMINOS 0/3')==1,await ev("[...document.querySelectorAll('.cPie .cch')].map(e=>e.textContent)"))
        LET="(k=>{const P=CAMP.P;P.limpios=['ini'].concat(P.mapa.N.filter(n=>n.rem).slice(0,k).map(n=>n.id));CAMP.MAPA.remAv={n:k};CAMP.pintar();return (document.querySelector('.cRemD')||{}).textContent})(%d)"
        t=[await ev(LET%k) for k in (1,2,3,4)]
        chk('el letrero de camino limpio cuenta sobre 3 y avisa que lo que falta se pone más duro',t[0]=='CAMINO LIMPIO · 1/3Limpia 2 más para abrir el camino al demonio. Lo que falta del mapa se pone más duro.' and 'Limpia 1 más' in t[1] and 'está abierto' in t[2] and 'se pone más duro' in t[2] and t[3]=='CAMINO LIMPIO · 4/3Otro camino limpio. El demonio sigue esperando.',t)
        chk('y el pie pasa a DEMONIO ABIERTO',await ev("[...document.querySelectorAll('.cPie .cch')].some(e=>e.textContent==='DEMONIO ABIERTO')"))
        chk('la ayuda del mapa dice cuántos pide',await ev("CAMP.ddAyuda().includes('solo se abre cuando limpias 3 remates')"),await ev("(CAMP.ddAyuda().match(/su camino[^.]*\\./)||[''])[0]"))
        # ============ 3. MÁS DIFÍCIL ============
        await ev(NUEVA);P0="(k=>{const P=CAMP.P;P.limpios=['ini'].concat(P.mapa.N.filter(n=>n.rem).slice(0,k).map(n=>n.id));return [CAMP.ddPres(1,'combate',4,false),CAMP.ddPres(6,'combate',4,false),CAMP.ddPres(7,'elite',4,false)]})(%d)"
        a=[await ev(P0%k) for k in (0,1,2)];viejo=await ev("(()=>{const q=CAMP.P.mapa.lar;CAMP.P.mapa.lar=0;const r=[CAMP.ddPres(1,'combate',4,false),CAMP.ddPres(6,'combate',4,false),CAMP.ddPres(7,'elite',4,false)];CAMP.P.mapa.lar=q;return r})()")
        L=await ev("[CAMP.T.ddL,CAMP.T.ddLs]");chk('cada pelea pesa más que antes, y más por cada camino limpio',all(abs(a[k][i]/viejo[i]-L[0]*(1+L[1]*k))<.01 for k in range(3) for i in range(3)) and L[0]>=1.3 and L[1]>=.1,[a,viejo,L])
        r=await ev("""(()=>{let n=0,t=0,mx=0;for(let i=0;i<25;i++){CAMP.c1Nueva();CAMP.c1Russo();const P=CAMP.P;P.van=P.plantel.map(s=>s.id);P.mapa.N.filter(q=>q.t==='combate').forEach(q=>{const z=CAMP.ddNodoZ(q,4).Z.length;n++;t+=z;mx=Math.max(mx,z)})}return {m:+(t/n).toFixed(2),mx}})()""")
        chk('las peleas normales traen 4 o 5 enemigos en promedio (antes 2.9), y nunca más de 6',r['m']>=3.6 and r['mx']<=6,r)
        r=await ev("""(async()=>{%s;const c0=DADOS.campana,o={};DADOS.campana=O=>{o[O.Z[0]]=[+O.zEsc.toFixed(2),+O.zDan.toFixed(2),O.U.length];return new Promise(()=>{})};for(const t of ['jefe','guarida','combate']){const n=CAMP.P.mapa.N.find(q=>q.t===t);CAMP.turbo=true;CAMP.prepararPelea(n,t==='guarida'?'oculto':t,false);CAMP.turbo=false;CAMP.ddEmpezar();o.t=(o.t||[]).concat(t+':'+CAMP.C.dd.Z[0])}DADOS.campana=c0;CAMP.noSalir&&0;return o})()"""%NUEVA)
        chk('Mammon y La Comadrona salen enteros contra cuatro (antes al 60 %); las peleas normales, igual',r.get('Mammon')==[1,1,4] and r.get('La Comadrona')==[1,1,4] and [v for k,v in r.items() if k not in('Mammon','La Comadrona','t')]==[[1,1,4]],r)
        await ev(NUEVA);r=await ev("(()=>{const P=CAMP.P,o=P.plantel.map(s=>{const b=CAMP.xpNec(s),l=P.lar;P.lar=0;const a=CAMP.xpNec(s);P.lar=l;return [a,b]});return o})()")
        chk('subir de nivel pide la mitad más de experiencia, porque hay más del doble de peleas',len(r)==3 and all(abs(b-a*1.5)<=1 for a,b in r),r)
        # ============ 4. LA META DE DÍAS ============
        r=await ev("(()=>{const P=CAMP.P,o=[];P.lar=1;for(const d of [6,14,15]){P.dia=d;P.parteD=d;P.fuera=true;CAMP.pintar();o.push(0)}return [CAMP.metaN(1),CAMP.metaN(2),CAMP.metaN(5)]})()")
        chk('Mammon se espera para el día 14 (antes el 6), y los demás cada 4 días hasta el 30',r==[14,18,30],r)
        # ============ 5. LAS CARTAS SE GANAN PELEANDO ============
        await ev(NUEVA);SU="(()=>{const m=CAMP.P.plantel.find(s=>s.nom==='Thomas Miller');m.ar.pend=1;m.ar.of=['c:ame:1','c:gra:1','p:linea'];const n0=CAMP.P.mazo.length;CAMP.arbToma(m,'c:ame:1');return {mas:CAMP.P.mazo.slice(n0),fal:CAMP.ddFaltan(),ab:CAMP.P.ddAb}})()"
        r=await ev(SU);chk('la competencia da 1 carta (la primera de la familia) y las otras 5 quedan para el botín',r['mas']==['d_rafaga'] and len(r['fal'])==5 and 'd_rafaga' not in r['fal'] and r['ab']=={'Whitaker':1},r)
        r=await ev("(()=>{let c=0,f=0,d=0,t=0;const F=CAMP.ddFaltan();for(let i=0;i<300;i++){const b=CAMP.ddBotin('combate');t++;if(b[0].t==='cartas'&&b[0].ks.length===3&&new Set(b[0].ks).size===3)c++;const k=b[0].ks.filter(x=>F.includes(x)).length;f+=k>0;d=Math.max(d,k);if(b[1].t!=='rac'||b[2].t!=='vendas')c=-999}return {c,f,d,t}})()")
        chk('cada pelea ganada deja escoger 1 de 3 cartas distintas, raciones o vendas; 2 de las cartas son de las que faltan',r=={'c':300,'f':300,'d':2,'t':300},r)
        r=await ev("(()=>{const P=CAMP.P;P.premio={botin:CAMP.ddBotin('combate')};CAMP.tomarBotin(0);const e=P.premio.elige3,F=CAMP.ddFaltan(),k=e.find(x=>F.includes(x)),n=P.mazo.length;CAMP.tomar3(e.indexOf(k));return {n:P.mazo.length-n,ya:P.mazo.includes(k),q:CAMP.ddFaltan().length,e:P.premio.elige3}})()")
        chk('la que escoges entra a la baraja y ya no vuelve a faltar',r=={'n':1,'ya':True,'q':4,'e':None},r)
        r=await ev("(()=>{const P=CAMP.P;CAMP.ddFaltan().forEach(k=>P.mazo.push(k));const b=CAMP.ddBotin('combate');return {q:CAMP.ddFaltan().length,t:b[0].t,n:b[0].ks.length}})()");chk('con las 6 ya ganadas, las 3 cartas salen de las de tienda',r=={'q':0,'t':'cartas','n':3},r)
        r=await ev("(()=>{const b=CAMP.ddBotin('elite');return b.map(o=>o.t)})()");chk('el botín de las élites sigue igual',r[0]=='cartas' and len(r)==3,r)
        # Russo trae completas las suyas, aunque El Viejo ya se hubiera hecho competente en Sanitario
        r=await ev("""(()=>{CAMP.c1Nueva();const P=CAMP.P,v=P.plantel.find(s=>s.nom==='El Viejo');v.ar.pend=1;v.ar.of=['c:san:1'];CAMP.arbToma(v,'c:san:1');const a=[P.mazo.filter(k=>CAMP.ddBas('Luján').some(c=>'d_'+c.id===k)).length,CAMP.ddFaltan().length];CAMP.c1Russo();CAMP.ddSync();return {a,b:CAMP.ddBas('Luján').map(c=>P.mazo.filter(k=>k==='d_'+c.id).length),f:CAMP.ddFaltan().length}})()""")
        chk('Russo llega con las 6 suyas, sin repetir la que El Viejo ya tenía',r=={'a':[1,5],'b':[1]*6,'f':0},r)
        # lo que dice el árbol
        ARB="(()=>{const m=CAMP.P.plantel.find(s=>s.nom===%r);m.ar.pend=1;m.ar.of=%s;CAMP.abrir();return 0})()"
        for l,quien,of,clave,h5 in (('es','Thomas Miller',"['c:ame:1','c:gra:1','p:linea']",'Juega las 6 cartas básicas del Ametrallador y usa sus armas sin desventaja. Te llevas «Ráfaga»; las otras 5 salen en el botín de las peleas que ganes.','La primera ya es tuya; las demás, en el botín'),('en','Thomas Miller',"['c:ame:1','c:gra:1','p:linea']",'Plays the 6 basic Machine gunner cards and uses its weapons without disadvantage. You take “Burst” now; the other 5 come up as loot in the fights you win.','The first one is yours now; the rest, as loot'),('es','El Viejo',"['c:san:1','c:esc:1','p:pala']",'Juega las 6 cartas básicas del Sanitario, que ya están en tu baraja, y usa sus armas sin desventaja.','Las 6 cartas que juega')):
            c2,q=await pag(l);await q.evaluate(NUEVA);await q.evaluate(ARB%(quien,of));await q.wait_for_timeout(1300);f=of.split("'")[1]
            await q.evaluate("(document.querySelector('#camp .arbTo[data-id2=\"%s\"]')||{click(){}}).click()"%f);await q.wait_for_timeout(500)
            r=await q.evaluate("({t:(document.querySelector('#camp .arbTo[data-id2=\"%s\"] em')||{}).textContent,h:(document.querySelector('#camp .arbGa h5')||{}).textContent,g:[...document.querySelectorAll('#camp .arbGc')].map(e=>e.classList.contains('bot')),cabe:(()=>{const e=document.querySelector('#camp .arbDet');return e.scrollHeight<=e.clientHeight+2})()})"%f)
            chk(f'el árbol ({l}, {quien}): dice cuál te llevas y cuáles se ganan',r['t']==clave and r['h']==h5 and r['g']==([False]*6 if quien=='El Viejo' else [False]+[True]*5) and r['cabe'],r);await c2.close()
        # ============ 6. EN PANTALLA ============
        for l,vp in (('es',(1280,720)),('en',(844,390)),('es',(667,375))):
            c2,q=await pag(l,vp);await q.evaluate(NUEVA);await q.evaluate("CAMP.salir()");await q.wait_for_timeout(3000)
            M="(()=>{const S=document.querySelector('.cMapS'),W=document.querySelector('.cMapW'),f=document.querySelector('.cMapa').getBoundingClientRect(),d=[...document.querySelectorAll('.cMapW .nd')].map(e=>e.getBoundingClientRect());return {r:+(W.clientWidth/W.clientHeight).toFixed(2),em:+(W.clientWidth/CAMP.MAPA.u).toFixed(1),n:d.length,dentro:d.filter(r=>r.left>=f.left-2&&r.right<=f.right+2&&r.top>=f.top-8&&r.top<=f.bottom).length,lejos:!!CAMP.MAPA.lejos}})()"
            ay=await q.evaluate("CAMP.ddAyuda()");chk(f'la ayuda ({l}): 3 remates, guaridas y élites, y el cuarto es opcional',('una guarida o un élite. ' in ay and 'cuando limpias 3 remates</b>; el otro es opcional' in ay) if l=='es' else ('a lair or an elite. ' in ay and 'once you clear 3 capstones</b>; the other one is optional' in ay and 'T.' not in ay[:600]),ay[:700])
            a=await q.evaluate(M);await q.evaluate("document.querySelector('[data-a=mapaLejos]').click()");await q.wait_for_timeout(1500);z=await q.evaluate(M)
            chk(f'{vp[0]}×{vp[1]}: el papel mide 169.8 × 81.5 y con VER TODO caben las {z["n"]} casillas',abs(a['em']-169.8)<.6 and a['r']==2.08 and z['lejos'] and z['dentro']==z['n'] and z['n']>=34,[a,z]);await c2.close()
        # ============ 7. EL ROBOT LO JUEGA DE PRINCIPIO A FIN ============
        r=await ev("""(async()=>{CAMP.T.c1Siempre=1;CAMP.T.botTope=1;DADOS.simPar=[.5,.4];const o=[];for(let i=0;i<8;i++){CAMP.turbo=true;CAMP.nueva();let e='';try{await CAMP.auto(700)}catch(x){e=String(x&&x.stack||x).slice(0,300)}const P=CAMP.P,L=P.stats.ddLog||[];o.push({fin:P.fin,e,n:L.filter(q=>q[0]!=='jefe').length,rem:CAMP.remN()})}CAMP.turbo=false;return o})()""")
        gan=[x for x in r if x['fin']=='demo'];chk('8 campañas del robot sin errores: las que tumban a Mammon pelearon 11 o más veces antes y limpiaron 3 caminos o más',all(x['e']=='' for x in r) and len(gan)>=3 and all(x['n']>=11 and x['rem']>=3 for x in gan),r)
        chk('sin errores',not E,E[:3]);await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
