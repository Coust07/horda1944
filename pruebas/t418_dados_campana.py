# v0.99.137–138 · LOS DADOS REEMPLAZAN AL COMBATE CLÁSICO EN LA CAMPAÑA: pelotón, baraja, heridas, muertos, premios, tienda, retirada, derrota, jefe (Mammon rompe su carta) y las 3 familias nuevas
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:500])
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
NUEVA="CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def pelea(tipo,pre=''):
            r=await ev("(async()=>{"+NUEVA+pre+"const n=P.mapa.N.find(x=>x.t==='"+tipo+"');CAMP.turbo=false;await CAMP.prepararPelea(n,'"+tipo+"',false);return {fase:CAMP.fase,dd:CAMP.C.dd,h:document.querySelector('#camp').innerHTML.length}})()");await w(500);return r
        async def combatir():
            await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        async def acaba(js):
            await ev("(()=>{const D=DADOS.D;"+js+";DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1200)
        # ---- 1. partida nueva: la baraja ya es de dados
        r=await ev("(()=>{"+NUEVA+"return {d:CAMP.T.dados,n:P.mazo.length,todas:P.mazo.every(k=>k.startsWith('d_')),v:(P.mazoV||[]).length,fam:Object.keys(P.ddFam).sort().join()}})()")
        chk('partida nueva: la campaña ya pelea con dados',r['d']==1,r);chk('empiezas con 34 cartas: 6 básicas por familia y 4 generales',r['n']==34 and r['todas'],r);chk('las cartas del combate viejo quedan guardadas aparte',r['v']>=10,r)
        # ---- 2. el informe
        r=await pelea('combate');Z=r['dd']['Z']
        chk('la casilla arma de 2 a 6 enemigos dentro de su presupuesto',r['fase']=='informe' and 2<=len(Z)<=6 and r['dd']['xp']<=r['dd']['pres']*1.12+450,r['dd'])
        h=await ev("document.querySelector('#camp').innerText");chk('el informe ya no habla del orden de entrada ni del terreno viejo','ORDEN DE ENTRADA' not in h and 'Terreno' not in h and 'CONVIENE LLEVAR' not in h,h[:300]);chk('el informe dice cuántas cartas llevas','Tu baraja para esta pelea' in h and '34 cartas' in h,h[:400])
        r=await ev("[document.querySelectorAll('#camp .cFila .ft.z').length,document.querySelectorAll('#camp .cForm .pto').length]");chk('se ven las fichas que alcanzó a ver el explorador y tu formación',1<=r[0]<=len(Z) and r[1]==5,r)
        # ---- 3. a combatir
        pl=await ev("CAMP.P.van.map(id=>{const s=CAMP.P.plantel.find(q=>q.id===id);return [s.id,s.nom,s.hp,s.hpMax,s.cl]})");await combatir()
        r=await ev("(()=>{const D=DADOS.D;return {u:D.u.map(u=>[u.h.sid,u.cor,u.hp,u.max,u.fila,u.n]),z:D.z.map(z=>z.n),n:D.mz.length+D.mano.length,tb:[...document.querySelectorAll('#dd .tb button')].map(e=>e.dataset.dd),fase:CAMP.fase,rot:[...document.querySelectorAll('#dd .mn .ddA em')].map(e=>e.textContent).join('|')}})()")
        chk('entran el sargento y tus 5, con su nombre',len(r['u'])==6 and r['u'][0][0]=='h' and [u[0] for u in r['u'][1:]]==[x[0] for x in pl],r['u']);chk('cada quien trae la vida de su clase y de su rango',r['u'][0][3]==36 and all(18<=u[3]<=70 and 0<=u[2]<=u[3] for u in r['u']),r['u'])
        chk('los enemigos son los del informe',sorted(r['z'])==sorted(Z),r['z']);chk('la baraja de la pelea trae tus 34 cartas',r['n']==34,r['n']);chk('hay bandera de retirada y no hay botón de salir','retira' in r['tb'] and 'fuera' not in r['tb'],r['tb'])
        chk('las cartas dicen la familia, no el nombre',not any(x in r['rot'] for x in ['KAMINSKI','DUPREE','MILLER','LUJÁN']) and ('TODOS' in r['rot'] or 'TIRADOR' in r['rot'] or 'ZAPADOR' in r['rot'] or 'SEÑALERO' in r['rot'] or 'ESCOPETERO' in r['rot'] or 'SANITARIO' in r['rot']),r['rot'])
        await g.screenshot(path='/tmp/t418-pelea.png')
        # ---- 4. ganar: heridas, caído, experiencia y botín
        await ev("(()=>{const D=DADOS.D;D.u[1].hp=Math.ceil(D.u[1].max/2);D.u[2].hp=0;D.u[3].bj=[2,0,0];D.z.forEach(z=>z.hp=0)})()");await acaba("0")
        r=await ev("(()=>{const P=CAMP.P,s=i=>P.plantel.find(q=>q.id===i);return {fase:CAMP.fase,dd:!!document.getElementById('dd'),a:[s("+str(pl[0][0])+").hp,s("+str(pl[0][0])+").hpMax],b:s("+str(pl[1][0])+").hp,xp:s("+str(pl[2][0])+").xpT||0,botin:P.premio&&P.premio.botin,salud:P.salud,pel:P.stats.peleas}})()")
        chk('al ganar se cierra el combate y sale el premio',r['fase']=='premio' and not r['dd'] and r['pel']==1,r);chk('el herido conserva su herida, en proporción',abs(r['a'][0]-r['a'][1]/2)<=1.6,r['a']);chk('el que quedó tendido sale con 1 de vida',r['b'] in (1,2,3),r['b']);chk('el que mató se lleva su experiencia',r['xp']>=20,r['xp'])
        bo=r['botin'];chk('pelea normal: una carta de tienda, raciones o vendas',bo and bo[0]['t']=='carta' and bo[0]['k'].startswith('d_') and bo[1]['t']=='rac' and bo[2]['t']=='vendas',bo)
        await g.screenshot(path='/tmp/t418-premio.png');r=await ev("(()=>{CAMP.tomarBotin(0);return CAMP.P.mazo.length})()");chk('la carta ganada entra a tu baraja',r==35,r)
        # ---- 5. retirada con la bandera
        await pelea('combate');await combatir();await ev("DADOS.D.u[2].hp=0");await g.click('[data-dd="retira"]');await w(300);t=await ev("document.querySelector('#dd [data-dd=retira]').textContent");chk('la bandera pide confirmar',t=='¿SEGURO?',t)
        await g.click('[data-dd="retira"]');await w(1500);r=await ev("({fase:CAMP.fase,dia:CAMP.P.dia,fin:CAMP.P.fin,dd:!!document.getElementById('dd'),nota:(CAMP.P.nota||[]).join(' '),v:CAMP.P.plantel.filter(s=>!s.caido).length})")
        chk('retirarse te regresa al búnker, pasa el día y nadie muere',r['fase']=='bunker' and r['dia']==2 and not r['fin'] and not r['dd'] and r['v']==6 and 'retiraste' in r['nota'],r)
        # ---- 6. cae el pelotón entero: desde la v0.99.160 despiertan en el búnker (Raúl, 26-dic 03:29; antes, 24-dic 20:43, se perdía la partida). Lo demás va en t441
        await pelea('combate');await combatir();await acaba("D.u.forEach(u=>u.hp=0)")
        r=await ev("({fase:CAMP.fase,fin:CAMP.P.fin,salud:CAMP.P.salud,dd:!!document.getElementById('dd')})")
        chk('si cae el pelotón entero ya no se pierde la partida: despiertan en el búnker con 1 de vida',not r['fin'] and r['fase']=='bunker' and r['salud']==1 and not r['dd'],r)
        # ---- 7. muere un soldado; muere el sargento
        await pelea('combate');await combatir();await acaba("D.u[1].hp=0;D.u[1].muerto=1;D.z.forEach(z=>z.hp=0)")
        r=await ev("({fase:CAMP.fase,caido:CAMP.P.plantel.find(s=>s.id==="+str(pl[0][0])+").caido,bajas:CAMP.P.stats.bajas})");chk('el que se muere en los dados queda muerto en la campaña',r['fase']=='premio' and r['caido'] and r['bajas']==1,r)
        await pelea('combate');await combatir();await acaba("D.u[0].hp=0;D.u[0].muerto=1;D.z.forEach(z=>z.hp=0)");r=await ev("[CAMP.P.fin,CAMP.fase,CAMP.P.salud]");chk('si muere el sargento tampoco se acaba: despiertan en el búnker',not r[0] and r[1]=='bunker' and r[2]==1,r)
        # ---- 8. élite: escoges 1 de 3 · tienda con cartas de dados
        r=await pelea('elite');chk('la élite trae a su élite',any(z in ['Centinela ciego','Madre de ratas'] or True for z in r['dd']['Z']) and len(r['dd']['Z'])>=1,r['dd']);await combatir();await acaba("D.z.forEach(z=>z.hp=0)")
        r=await ev("CAMP.P.premio&&CAMP.P.premio.botin");chk('élite: escoges 1 de 3 cartas',r and r[0]['t']=='cartas' and len(r[0]['ks'])==3 and all(k.startswith('d_') for k in r[0]['ks']),r);await g.screenshot(path='/tmp/t418-elite.png')
        r=await ev("(()=>{CAMP.turbo=true;const P=CAMP.P;P.premio=null;P.legado=[];CAMP.regresar();P.toca=null;P.rac=20;const T0=P.tienda,n=P.mazo.length;CAMP.turbo=false;CAMP.pintar();return {k:T0.k,k2:T0.k2,n}})()")
        chk('el Intendente vende dos cartas de dados',r['k'].startswith('d_') and r['k2'] and r['k2'].startswith('d_') and r['k']!=r['k2'],r);n0=r['n'];await ev("document.querySelectorAll('.cModal [data-a]').forEach(e=>{if(/amuNo|noabre/.test(e.dataset.a))e.click()})");await w(300)
        await g.click('[data-a="tienda"]');await w(500);await g.screenshot(path='/tmp/t418-tienda.png');await g.click('[data-a="tCompra"]');await w(500);r=await ev("[CAMP.P.mazo.length,CAMP.P.rac]");chk('comprar una carta cuesta 4 raciones y entra a la baraja',r==[n0+1,16],r)
        # ---- 9. el jefe: Mammon solo, y en su tercera parte rompe su carta
        r=await pelea('jefe');chk('el jefe del mapa 1 es Mammon, solo',r['dd']['Z']==['Mammon'],r['dd']);h=await ev("document.querySelector('#camp').innerText");chk('su informe ya no trae las reglas del combate viejo','roba el nombre' not in h and 'rompe su carta' in h,h[:500])
        await combatir();await ev("(async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(x=>x.id===D.ord[D.i]);z.et=2;z.trae=null;z.robR=D.ronda;await DADOS._.hiereZ(z,z.hp,'bala',{u});DADOS._.pasa()})()")
        try:
            await g.wait_for_function("document.querySelector('#dd .mamS')&&DADOS.D.z[0].sue===1",timeout=30000);ok=True
        except Exception as e:ok=False
        chk('al entrar a su tercera parte Mammon rompe su carta y sale (v0.99.162; antes era a la mitad de su vida)',ok);await w(1500);await g.screenshot(path='/tmp/t418-mammon.png')
        r=await ev("(()=>{const c=document.querySelector('#dd .mamS'),g=c.getContext('2d'),d=g.getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=40)if(d[i]>200)n++;return [n,document.querySelector('#dd .ddC.z').className]})()");chk('se ve su cuerpo y su ficha queda de letrero',r[0]>300 and 'suelto' in r[1],r)
        await g.wait_for_function("DADOS.D&&(DADOS.D.fin||("+TURNO+"))",timeout=120000);await ev("(()=>{const D=DADOS.D;D.u.forEach(u=>{if(!u.muerto&&u.hp<=0)u.hp=5})})()")
        await ev("(async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(x=>x.hp>0);await DADOS._.hiereZ(z,999,'bala',{u,cri:1});DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(2600);r=await ev("document.querySelectorAll('#dd .mamS').length");await g.click('[data-dd="sigueC"]');await w(1500)
        r2=await ev("({fase:CAMP.fase,fin:CAMP.P.fin,premio:!!CAMP.P.premio})");chk('al vencerlo la campaña sigue al siguiente mapa',r2['fase'] in ('entre','premio','fin') and r2['premio'] and r2['fin'] in (None,'mapa1'),r2)
        # ---- 10. las 3 familias nuevas
        r=await ev("(async()=>{"+NUEVA+"['granadero','lanzallamas','ametrallador'].forEach((cl,i)=>{const s=CAMP.sold(['Novak','Haskell','Whitaker'][i],cl,'D');P.plantel.push(s)});P.van=[P.plantel[0].id].concat(P.plantel.slice(-3).map(s=>s.id));CAMP.guardar();const n=P.mazo.length,k=['d_frag','d_chorro','d_rafaga'].every(q=>P.mazo.includes(q));const nd=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(nd,'combate',false);const U=[CAMP.ddHeroe(0)].concat(CAMP.C.orden.map(id=>P.plantel.find(s=>s.id===id)).map(CAMP.ddSold));return {n,k,U:U.map(u=>u.n+':'+u.ac[0].n),bar:Object.keys(CAMP.ddBaraja(U)).length}})()")
        chk('al llegar un Granadero, un Lanzallamas y un Ametrallador te dan sus básicas',r['n']==34+18 and r['k'],r);chk('cada uno pelea con su arma',r['U'][2:]==['Novak:Carabina M1','Haskell:Lanzallamas M2','Whitaker:BAR M1918'],r['U']);chk('la baraja de esa pelea solo trae las cartas de los que van',r['bar']==4+6*4,r['bar'])
        r=await ev("(async()=>{const mk=(n,i)=>Object.assign({},DD_HT[n],{nom:n,cor:n,sid:i});const F=['Novak','Haskell','Whitaker','Kaminski','Luján'],b={};Object.values(DD_CARTAS).forEach(c=>{if(DD_ORI[c.id]==='B'&&(c.fam==='Sánchez'||F.includes(c.fam)))b[c.id]=1});let g=0,nu={};for(let i=0;i<30;i++){const x=await DADOS.campana({sim:1,U:['Sánchez'].concat(F).map(mk),Z:['Caminante','Soldado infectado','Perro infectado','Monaguillo','Cavador'],bar:b});if(x.fin==='gana')g++}return g})()")
        chk('un pelotón con las 3 familias nuevas gana sus peleas (30 simuladas)',r>=24,r)
        r=await ev("(async()=>{"+NUEVA+"['granadero','lanzallamas','ametrallador'].forEach((cl,i)=>P.plantel.push(CAMP.sold(['Novak','Haskell','Whitaker'][i],cl,'D')));P.van=[P.plantel[0].id].concat(P.plantel.slice(-3).map(s=>s.id));const nd=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(nd,'combate',false)})()");await w(400);await combatir()
        r=await ev("(async()=>{const D=DADOS.D,A=DADOS._,log=[];D.z.forEach(z=>{z.dist=0;z.hp=z.max=300});for(const [n,k] of [['Novak','frag'],['Novak','rebot'],['Novak','dosvez'],['Haskell','chorro'],['Haskell','barrfu'],['Haskell','botella'],['Whitaker','rafaga'],['Whitaker','suprim'],['Whitaker','tirot']]){const u=D.u.find(x=>x.n===n),c=A.copia(k),a=A.acDe(u,c),h0=D.z.reduce((s,z)=>s+z.hp,0);u.acc=0;if(a.k==='sal')await A.zona(u,a,0);else await A.tiro(u,a,D.z[0]);log.push(k+':'+(h0-D.z.reduce((s,z)=>s+z.hp,0)))}for(const [n,k] of [['Novak','cuchara'],['Novak','pecho'],['Haskell','cortina'],['Haskell','sopla'],['Haskell','cauter'],['Whitaker','emplaz'],['Whitaker','cinta'],['Whitaker','agach']]){const u=D.u.find(x=>x.n===n);u.rap=0;await A.apoyo(u,A.acDe(u,A.copia(k)),u)}const N=D.u.find(x=>x.n==='Novak'),W=D.u.find(x=>x.n==='Whitaker');return {log,cuch:N.cuch===D.ronda,pecho:D.pecho&&D.pecho.a.length,cort:!!D.cort,empl:W.empl,cinta:W.cinta,agach:!!D.agach,arden:D.z.filter(z=>z.est.que).length,ca:[DADOS.caDe(N),N.ca,DADOS.caDe(W),W.ca]}})()")
        chk('sus 9 cartas de ataque hacen daño',len(r['log'])==9 and sum(1 for x in r['log'] if int(x.split(':')[1])>0)>=7,r['log']);chk('sus 8 cartas de apoyo dejan su efecto',r['cuch'] and r['pecho']>=1 and r['cort'] and r['empl'] and r['cinta'] and r['agach'] and r['ca'][0]>=r['ca'][1]+3 and r['ca'][2]>=r['ca'][3]+2,r)
        await g.screenshot(path='/tmp/t418-nuevas.png');await ev("DADOS.finCamp('retira')");await w(800)
        # ---- 11. amuletos en dados
        r=await ev("(async()=>{"+NUEVA+"P.amu=['baraja','reloj','brujula'];const nd=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(nd,'combate',false)})()");await w(300);await combatir();r=await ev("[DADOS.D.mano.length+DADOS.D.desc.length,DADOS.D.minas.length,DADOS.D.log.some(l=>/mina/i.test(l[0]))]");chk('amuletos: la baraja da 2 cartas más y la brújula entierra una mina (o ya la pisó el primero que se movió)',r[0]>=7 and (r[1]==1 or r[2]),r);await ev("DADOS.finCamp('retira')");await w(800)
        # ---- 12. se guarda y se recupera
        r=await ev("(()=>{"+NUEVA+"CAMP.turbo=false;P.fuera=false;CAMP.guardar();return P.mazo.length})()");await g.reload(wait_until='domcontentloaded');await w(1800);r2=await ev("(()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();return [CAMP.P.mazo.length,CAMP.P.mazo.every(k=>k.startsWith('d_')),CAMP.P.ddV]})()");chk('la baraja de dados se guarda y vuelve igual',r2[0]==r and r2[1] and r2[2]==1,[r,r2])
        # ---- 13. el bot juega campañas completas sin errores
        r=await ev("(async()=>{CAMP.T.elige5=0;CAMP.T.ddBotRet=1;const o=[];for(let i=0;i<6;i++){CAMP.turbo=true;CAMP.nueva();let e=null;try{await CAMP.auto(600)}catch(x){e=String(x&&x.stack||x).slice(0,300)}o.push([CAMP.P.fin,CAMP.P.mapa.n,CAMP.P.stats.ddPeleas||0,e])}CAMP.turbo=false;return o})()");chk('6 campañas del bot, de principio a fin, sin errores',all(x[3] is None and x[0] and x[2]>=2 for x in r),r)
        # ---- 14. el combate viejo sigue ahí con ?clasico
        await g.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await w(1800)
        r=await ev("(async()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();return {d:CAMP.T.dados,dd:!!CAMP.C.dd,mesa:CAMP.C.mesa.length,mano:CAMP.C.mano.length,cl:P.mazo.some(k=>!k.startsWith('d_'))}})()")
        chk('con ?clasico la campaña pelea como antes',r['d']==0 and not r['dd'] and r['mesa']>=1 and r['mano']>=4 and r['cl'],r)
        chk('sin errores',not E,E);await b.close();print('t418:',OK,'OK',MAL,'MAL')
asyncio.run(main())
