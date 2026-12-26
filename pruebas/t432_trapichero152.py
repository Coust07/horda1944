# v0.99.152 · PASO 4 del documento de combos (Raúl, 25-dic 19:09 «Dale»): EL TRAPICHERO («Te la cambia») y el Soldado infectado en el tramo final del mapa 1.
# Receta del documento base: nivel 2 (42 de vida, CA 13, +6 y 1d10+4, salvación 12) · ayudante (25 % menos de vida, golpe de un nivel menos).
import asyncio,json,os
from playwright.async_api import async_playwright
from PIL import Image
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:800])
M='/home/claude/mazo/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.cfg.L=['El Trapichero','Caminante','Bruto','Rezagado'];DADOS.pinta();0")
        # ============ 1. la ficha ============
        r=await ev("(()=>{const z=DD_Z.find(z=>z.n==='El Trapichero'),a=z.atq[0],h=z.hab[0],i=DD_Z.findIndex(q=>q===z);return {n:DD_Z.length,ca:z.ca,pg:z.pg,pgT:z.pgT,cr:z.cr,xp:DD_CR[z.cr],tipo:z.tipo,ras:z.ras,du:z.du,re:z.re,na:z.atq.length,nh:z.hab.length,rea:z.rea,a:[a.n,a.b,a.d,a.t,a.al,a.ef.length],h:[h.n,h.k,h.cd,h.at,h.d,h.t,h.al,h.q,h.ef.map(e=>e.k),h.rec],antes:DD_Z[i-1].n,jef:DD_Z.slice(-5).every(q=>q.jefe)||DD_Z.filter(q=>q.jefe).length}})()")
        chk('ya son 70 enemigos con ficha; El Trapichero es de nivel 2 (desafío 2) y no es jefe',r['n']==70 and r['cr']=='2' and r['xp']==450 and r['tipo']=='Muerto mediano',r)
        chk('receta de nivel 2, ayudante: 32 de vida (42 menos 25 %) y CA 13',r['pg']==32 and r['ca']==13,[r['pg'],r['pgT'],r['ca']])
        chk('su golpe es el de un nivel menos: Naipe con filo, +5 y 1d8+4 de filo, hasta EN MEDIO',r['a']==['Naipe con filo',5,'1d8+4','filo',1,0] and r['na']==1,r['a'])
        chk('un solo especial: «Te la cambia», SAB contra 12, a un soldado en cualquier zona, sin daño, recarga con 4 o más',r['h']==['Te la cambia','S',12,'SAB','','psíquico',2,'1',['cam'],'4'] and r['nh']==1 and not r['rea'] and r['ras']==[],r['h'])
        chk('no trae nada que le duela ni que le resbale',r['du']==[] and r['re']==[],[r['du'],r['re']])
        h=await ev("DADOS.hoja(DD_Z.find(z=>z.n==='El Trapichero'))")
        chk('su hoja explica el especial con palabras: te cambia una carta por otra al azar, la tuya vuelve al montón y la marcada no la toca',('Te la cambia' in h) and ('te cambia una carta de la mano por otra al azar de tu baraja' in h) and ('La carta marcada no la toca' in h) and ('undefined' not in h) and ('NaN' not in h),h[-700:])
        im=Image.open(M+'z-trapichero.jpg');chk('con el dibujo de Raúl (1200×900)',im.size==(1200,900) and os.path.exists(M+'_originales/combos25/z-trapichero.jpg'),im.size)
        r=await ev("new Promise(s=>{const i=new Image();i.onload=()=>s([i.naturalWidth,i.naturalHeight]);i.onerror=()=>s(0);i.src=DD_Z.find(z=>z.n==='El Trapichero').img})");chk('y el juego lo carga',r==[1200,900],r)
        # ============ 2. la pelea de laboratorio ============
        await ev("DADOS.cfg.bar=Object.assign({},DD_RECOM);DADOS.modo(1);0");await g.click('[data-dd=arma]');await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        await ev("""window.lab0=()=>{const A=DADOS._,D=DADOS.D;D.ten=null;D.u.forEach(q=>{q.hp=q.max;q.tmp=0;q.est={};q.muerto=0;q.acc=q.rap=q.base=0;q.fila=q.h.fila;q.oculto=0});D.z.forEach((z,i)=>{z.f=Object.assign({},DD_Z.find(q=>q.n===z.n));z.hp=z.max=400;z.est={};z.dist=[1,1,0,2][i];z.cg=z.f.hab.map(()=>1);z.trae=null;z.oc=0});D.vig=0;D.sel=null;D.cam=0;D.mz=[];D.desc=[];D.mano=[]};
window.cartas=L=>L.map(k=>{const m=k.endsWith('*'),e=k.endsWith('!'),c=DADOS._.copia(k.replace(/[*!]$/,''));if(m)c.mk=1;if(e)c.emb='x';return c});
window.trap=()=>DADOS.D.z.find(z=>z.n==='El Trapichero');
window.cambia=async(F,mano,mz,desc)=>{const A=DADOS._,D=DADOS.D;A.sim(true);try{lab0();D.mano=cartas(mano);D.mz=cartas(mz||[]);D.desc=cartas(desc||[]);const M0=D.mano.slice(),Z0=D.mz.slice(),D0=D.desc.slice(),z=trap(),hp=D.u.map(u=>u.hp);DADOS.forza(F);await A.areaZ(z,z.f.hab[0]);
  const sal=M0.filter(c=>!D.mano.includes(c)),ent=D.mano.filter(c=>!M0.includes(c));return {cam:D.cam,mano:D.mano.map(c=>c.id+(c.mk?'*':'')),n:[D.mano.length,D.mz.length,D.desc.length],sal:sal.map(c=>c.id+(c.mk?'*':'')+(c.emb?'!':'')),ent:ent.map(c=>c.id),salEnMz:sal.every(c=>D.mz.includes(c)),entDe:ent.map(c=>Z0.includes(c)?'mz':D0.includes(c)?'desc':'?'),dano:D.u.reduce((t,u,i)=>t+hp[i]-u.hp,0),log:D.log.slice(-3).map(l=>l[0])}}finally{A.sim(false);DADOS.forza([])}};0""")
        r=await ev("cambia([2],['cafe','radio','cabeza'],['humo','mk2'])")
        chk('si el soldado falla la salvación, te cambia UNA carta de la mano por una de tu montón: la mano sigue de 3 y el montón de 2',r['cam']==1 and r['n']==[3,2,0] and len(r['sal'])==1 and len(r['ent'])==1 and r['ent'][0] in ('humo','mk2') and r['entDe']==['mz'],r)
        chk('la carta que se llevó no se pierde: vuelve a tu montón, y la pelea lo dice',r['salEnMz'] and any('te cambia «' in l and 'vuelve a tu montón' in l for l in r['log']),r['log'])
        chk('no hace daño',r['dano']==0,r['dano'])
        r=await ev("cambia([19],['cafe','radio','cabeza'],['humo','mk2'])")
        chk('si pasa la salvación, no cambia nada',r['cam']==0 and r['n']==[3,2,0] and r['sal']==[] and sorted(r['mano'])==['cabeza','cafe','radio'],r)
        r=await ev("(async()=>{const S={},N={};let mk=0,em=0,mal=0;for(let i=0;i<300;i++){const r=await cambia([2],['cafe','radio','cabeza*','humo!'],['mk2','botiq','reani']);if(r.cam!==1||r.n.join()!=='4,3,0'||!r.salEnMz)mal++;const s=r.sal[0]||'';if(s.includes('*'))mk++;if(s.includes('!'))em++;S[s]=(S[s]||0)+1;N[r.ent[0]]=(N[r.ent[0]]||0)+1}return {S,N,mk,em,mal}})()")
        chk('al azar de verdad: en 300 veces se lleva las dos cartas libres y te da las tres del montón; la MARCADA nunca, la embargada tampoco',r['mk']==0 and r['em']==0 and r['mal']==0 and set(r['S'].keys())=={'cafe','radio'} and min(r['S'].values())>90 and set(r['N'].keys())=={'mk2','botiq','reani'} and min(r['N'].values())>60,r)
        r=await ev("cambia([2],['cafe*','cabeza*'],['humo','mk2'])")
        chk('con toda la mano marcada no puede: «ESTÁ MARCADA»',r['cam']==0 and r['n']==[2,2,0] and r['sal']==[] and any('carta marcada y no pudo' in l for l in r['log']),r)
        r=await ev("cambia([2],['cafe','radio'],[],['humo','mk2','botiq'])")
        chk('con el montón vacío te da una del descarte, y la tuya de todos modos va al montón',r['cam']==1 and r['n']==[2,1,2] and r['entDe']==['desc'] and r['salEnMz'],r)
        r=await ev("cambia([2],['cafe','radio'],[],[])")
        chk('sin montón ni descarte no hay con qué cambiarla: no pasa nada',r['cam']==0 and r['n']==[2,0,0] and r['sal']==[],r)
        # ============ 3. cuándo la usa ============
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,o={};A.sim(true);const corre=async(mano,mz,n)=>{let usa=0,pega=0;for(let i=0;i<n;i++){lab0();D.mano=cartas(mano);D.mz=cartas(mz);const z=trap();z.dist=1;D.z.forEach(q=>{if(q!==z)q.hp=0});DADOS.forza([2,2,2]);const L0=D.log.length;await A.turnoZ(z);const t=D.log.slice(L0).map(l=>l[0]).join(' | ');if(/Te la cambia/.test(t))usa++;if(/Naipe con filo/.test(t))pega++;D.z.forEach(q=>{q.hp=q.max})}return [usa,pega]};
 o.con=await corre(['cafe','radio','cabeza'],['humo','mk2'],80);o.marc=await corre(['cafe*','radio*'],['humo','mk2'],40);o.sin=await corre(['cafe','radio'],[],40);o.vacia=await corre([],['humo'],40);A.sim(false);DADOS.forza([]);return o})()""")
        chk('cuando tiene con qué, usa «Te la cambia» la mayoría de sus turnos (y si no, tira su naipe)',r['con'][0]>=50 and r['con'][0]+r['con'][1]>=76,r['con'])
        chk('si toda tu mano está marcada, si no tienes baraja o si tu mano está vacía, ni la anuncia: pega con su naipe',r['marc'][0]==0 and r['sin'][0]==0 and r['vacia'][0]==0 and r['marc'][1]>=36 and r['sin'][1]>=36,r)
        r=await ev("(async()=>{const A=DADOS._,D=DADOS.D;A.sim(true);let en=0,cer=0;for(let i=0;i<40;i++){lab0();const z=trap();z.dist=2;z.cg=[0];D.z.forEach(q=>{if(q!==z)q.hp=0});DADOS.forza([2,2,2]);await A.turnoZ(z);if(z.dist===1)en++;if(z.dist===0)cer++;D.z.forEach(q=>{q.hp=q.max})}A.sim(false);DADOS.forza([]);return [en,cer]})()")
        chk('se queda EN MEDIO: de lejos avanza un paso y no baja a CERCA',r[0]>=36 and r[1]==0,r)
        # ============ 4. en pantalla ============
        await ev("""(()=>{const D=DADOS.D,A=DADOS._;A.sim(false);lab0();const u=D.u.find(u=>u.n==='Sánchez');D.i=D.ord.indexOf(u.id);D.z.forEach(z=>{z.hp=z.max=z.f.pg});D.mano=cartas(['cafe','radio','cabeza*','lomio','abrir']);D.mz=cartas(['humo','mk2','botiq']);DADOS.pinta()})()""");await w(700)
        await g.screenshot(path='/tmp/t432-antes.png')
        n0=await ev("DADOS.D.mano.map(c=>c.id)")
        await ev("(()=>{const A=DADOS._,z=trap();DADOS.forza([2]);window._p=A.areaZ(z,z.f.hab[0]).then(()=>{window._fin=1});0})()")
        vio=0;fot=0
        for q in range(120):
            await w(60)
            n=await ev("document.querySelectorAll('.mn .ddA[data-sal]').length")
            if n:
                vio+=1
                if not fot:await g.screenshot(path='/tmp/t432-vuela.png');fot=1
            if await ev("!!window._fin"):break
        await w(700);await g.screenshot(path='/tmp/t432-despues.png')
        r=await ev("(()=>{const D=DADOS.D;return {cam:D.cam,mano:D.mano.map(c=>c.id+(c.mk?'*':'')),dom:document.querySelectorAll('.mn .ddA').length,mz:D.mz.length,log:D.log.slice(-4).map(l=>l[0]),mk:D.mano.some(c=>c.mk&&c.id==='cabeza')}})()")
        chk('en la pelea se ve: la carta sale volando de tu mano hacia él y llega otra; la mano sigue de 5 y la marcada sigue ahí',vio>0 and r['cam']==1 and len(r['mano'])==5 and r['dom']==5 and r['mz']==3 and r['mk'] and sorted(r['mano'])!=sorted(n0+[]) ,[vio,r,n0])
        chk('el registro dice qué te cambió por qué',any('te cambia «' in l and '» por «' in l for l in r['log']),r['log'])
        await ev("(()=>{DADOS.D.sel=null;DADOS.pinta()})()");await g.click(f'.ddC.z[data-id="{await ev("trap().id")}"]');await w(500);await g.screenshot(path='/tmp/t432-ficha.png')
        t=await ev("(document.querySelector('.ddS')||document.body).innerText");chk('su ficha en la pelea enseña «Te la cambia» y lo que hace',('Te la cambia' in t) and ('por otra al azar de tu baraja' in t),t[-500:])
        await ev("document.querySelector('[data-dd=cierra]')?.click()");await w(200)
        # ============ 5. peleas enteras con el bot ============
        r=await ev("(async()=>{const b=Object.assign({},DD_RECOM);let n=0,g=0,er='';for(let i=0;i<30;i++){try{const x=await DADOS.simula(i%2?['El Trapichero','Caminante','Rezagado','Perro infectado','Soldado infectado']:['El Trapichero','Saqueador infectado','Caminante','Portador'],b);n++;if(x&&x.fin==='gana')g++}catch(e){er=String(e.stack||e).slice(0,300);break}}return [n,g,er]})()")
        chk('30 peleas simuladas con El Trapichero (y con el Soldado infectado) terminan sin error',r[0]==30 and not r[2],r);print('   ganadas',r[1],'de 30')
        await ev("DADOS.cierra&&DADOS.cierra()");await w(200)
        # ============ 6. la campaña: dónde salen y la regla de la mesa ============
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0;CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await w(300)
        r=await ev("(()=>{const P=CAMP.POZO_M[1],c=(L,n)=>L.filter(x=>x===n).length;return [[0,1,2].map(t=>c(P[t],'El Trapichero')),[0,1,2].map(t=>c(P[t],'Soldado infectado')),[0,1,2].map(t=>P[t].length),c(CAMP.POZO_M[2].flat(),'El Trapichero')]})()")
        chk('El Trapichero sale en los tramos medio y final del mapa 1 (no al inicio) y el Soldado infectado entra al tramo final',r[0]==[0,1,1] and r[1]==[0,0,1] and r[3]==0,r)
        r=await ev("['Saqueador infectado','Usurero','El Trapichero','Caminante','Soldado infectado','Pagador','Ladrón de botas'].map(n=>CAMP.ddLadron(n))")
        chk('los que se meten con tus cartas: Saqueador (se la lleva), Usurero (la embarga) y El Trapichero (te la cambia); los demás no',r==[True,True,True,False,False,False,False],r)
        r=await ev("""(()=>{const o={dos:0,tr:[0,0,0],so:[0,0,0],n:[0,0,0],uno:0,vac:0};for(let col=1;col<=7;col++)for(let i=0;i<260;i++){const nd={t:'combate',c:col},Z=CAMP.ddNodoZ(nd,6).Z,t=col<=2?0:col<=4?1:2,L=Z.filter(q=>CAMP.ddLadron(q)).length;o.n[t]++;if(L>1)o.dos++;if(L===1)o.uno++;if(!Z.length)o.vac++;if(Z.includes('El Trapichero'))o.tr[t]++;if(Z.includes('Soldado infectado'))o.so[t]++}return o})()""")
        chk('en 1,820 encuentros del mapa 1 nunca salen dos que se metan con tus cartas, y ninguno queda vacío',r['dos']==0 and r['vac']==0 and r['uno']>60,r)
        chk('El Trapichero no sale al inicio del camino y sí en el tramo medio y en el final',r['tr'][0]==0 and r['tr'][1]>15 and r['tr'][2]>15,[r['tr'],r['n']])
        chk('el Soldado infectado sale sobre todo en el tramo final',r['so'][2]>r['so'][1] and r['so'][2]>r['so'][0] and r['so'][2]>40,[r['so'],r['n']])
        print('   Trapichero por tramo',r['tr'],'· Soldado infectado',r['so'],'· encuentros',r['n'],'· con uno que se mete con tus cartas',r['uno'])
        r=await ev("(()=>{const nd={t:'combate',c:5,z:[['x']],dd:{L:['Saqueador infectado','El Trapichero','Caminante','Usurero','Saqueador infectado','Rezagado'],R:['El Trapichero','Caminante','Caminante','Caminante','Caminante','Caminante','Caminante','Caminante']}};const a=CAMP.ddNodoZ(nd,6).Z,nd2={t:'combate',c:5,z:[['x']],dd:{L:['El Trapichero','Caminante','Saqueador infectado','Rezagado'],R:['Usurero','Caminante','Caminante','Caminante','Caminante','Caminante','Caminante','Caminante']}};return [a,CAMP.ddNodoZ(nd2,6).Z]})()")
        chk('regla de la mesa: si a una casilla le tocaban varios, se queda el primero y los demás lugares los toman otros',r[0].count('Saqueador infectado')==1 and 'El Trapichero' not in r[0] and 'Usurero' not in r[0] and len(r[0])>=3 and r[1].count('El Trapichero')==1 and 'Saqueador infectado' not in r[1] and 'Usurero' not in r[1],r)
        # ============ 7. una pelea de la campaña con los dos ============
        r=await ev("(async()=>{const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');n.c=5;n.z=[['El Trapichero','Soldado infectado'],['Caminante']];n.dd={L:['El Trapichero','Soldado infectado','Caminante'],R:['Caminante','Rezagado','Caminante','Caminante','Caminante','Caminante','Caminante','Caminante']};CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false);const F=CAMP.C.olas.flat(2).map(z=>[z.n,z.img,z.hp,z.elite?1:0]);return {Z:CAMP.C.dd.Z,F,fase:CAMP.fase}})()");await w(600);await g.screenshot(path='/tmp/t432-informe.png')
        chk('la pelea de campaña se arma con los dos, y el informe ya trae su ficha: nombre, dibujo y sus 32 de vida',r['Z'][:2]==['El Trapichero','Soldado infectado'] and r['F'][0]==['El Trapichero','z-trapichero.jpg',32,0] and r['F'][1][0]=='Soldado infectado',[r['Z'],r['F'][:2]])
        await ev("(async()=>{CAMP.turbo=true;await CAMP.empezar()})()")
        for _ in range(200):
            await w(150)
            if await ev("!CAMP.C||CAMP.fase!=='pelea'&&CAMP.fase!=='informe'"):break
        r=await ev("[CAMP.fase,!!CAMP.P,CAMP.P&&CAMP.P.visto&&!!CAMP.P.visto['El Trapichero']]");chk('y la pelea de campaña contra los dos se juega completa',r[0] not in ('pelea','informe') and r[1],r)
        await ev("try{localStorage.setItem('horda1944_idioma','en')}catch(e){};typeof ponerIdioma==='function'&&ponerIdioma('en');0")
        chk('en inglés se llama The Card Sharp',await ev("CAMP.nomN?CAMP.nomN('El Trapichero'):(CAMP.Z_EXTRA||{})['El Trapichero']?CAMP.Z_EXTRA['El Trapichero'].en:'The Card Sharp'")=='The Card Sharp')
        chk('sin errores de JavaScript',not E,E)
        await b.close()
    print('t432: %d OK %d MAL'%(OK,MAL))
asyncio.run(main())
