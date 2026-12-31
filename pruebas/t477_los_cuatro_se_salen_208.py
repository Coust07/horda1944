# t477 · v0.99.208 · MILLER, RUSSO Y EL VIEJO SE SALEN DE SU CARTA. Raúl mandó las cuatro imágenes el 30-dic (02:25 y 02:29).
#   1) los tres disparan su Colt como Grimaldo su Garand: salen desde que se tiran los dados, apuntan, la bala sale de la boca de su pistola, la corredera corre y regresa, y se meten; la antena de Miller baila;
#   2) El Viejo pega con su pala: sale, la aguanta en alto mientras caen los dados y la deja caer justo en el otro: su golpe de siempre, Palazo y Pala en la cabeza; si falla, la entierra a sus pies y el otro se hace para atrás; si se la paran, rebota. Grimaldo hace lo mismo con la bayoneta: su golpe de siempre y Bayoneta calada;
#   3) es solo dibujo: con los mismos dados, la vida, las distancias, los estados y el registro quedan idénticos con y sin él; pifia, golpe de regreso, otra arma, otro retrato, sin sus piezas y con menos movimiento;
#   4) en la campaña: Russo con su retrato de practicante, Miller y El Viejo; en RÁPIDO y en el celular.
# Corre contra :8766 (o el puerto que se le pase). t477 … <puerto> <parte>: 1 la Colt · 2 la pala · 3 las reglas · 4 la campaña · 5 la bayoneta; sin parte, todas.
import asyncio,sys,os,re
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '12345'
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1100],flush=True)
MI,RU,VI,PA,GR='s-radio.jpg','h-medico.jpg','ret/s-zapador-h3.jpg','ret/s-zapador-h3.jpg#pala','h-fusilero.jpg'
PON="""([F,di,t,o])=>{o=o||{};const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i];z.hp=z.max=o.vz||400;z.est={};z.oc=0;z.rea=1;z.volvio=1;z.rcc=null;z.mk3=0});D.marca=null;D.u.forEach(u=>{if(o.img&&u.n===t)u.img=o.img;u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0;u.pifT=0;u.pierde=0;u.vacio=0;u.muerto=0;Object.keys(u.cg).forEach(k=>u.cg[k]=8)});D.sel=null;D.fin=null;D.i=D.ord.indexOf(D.u.find(q=>q.n===t).id);D.u.find(q=>q.n===t).xa=1;DADOS.pinta()}"""
# una acción de verdad: cada 12 ms se apunta cómo va la figura, y al final cómo quedó la pelea
VE="""async([js,un,o])=>{o=o||{};const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.n===un),L=[],B=[],q=s=>document.querySelector(s),an=DSALTO.golpe,G=[],R0=window.__R||(window.__R=Math.random),L0=D.log.length,f0={};
 if(o.sin)for(const k of ['s-radio.jpg','h-medico.jpg','ret/s-zapador-h3.jpg','ret/s-zapador-h3.jpg#pala','h-fusilero.jpg']){f0[k]=DSALTO.FIG[k];delete DSALTO.FIG[k]}
 DADOS.forza(o.d||[15,15]);let nn=0;const rs=setInterval(()=>nn=0,3);Math.random=()=>++nn>5000?R0():.55;/* siempre lo mismo; el azar de verdad solo entra para romper las vueltas de «que no se repita» */const SN=[],su=DSON.toca,T0=performance.now();
 DSALTO.golpe=x=>{const g=an(x);if(x.id===u.id&&g){const n={t:performance.now()-T0,img:x.img,tipo:x.tipo,modo:x.modo,ya:!!x.ya,mudo:x.mudo||0,g,c:x.blanco};G.push(n);g.pega.then(()=>{n.p=performance.now()-T0;if(/fusilero/.test(x.img)&&x.tp==='filo'){const b=n.g.C.T[0],f=n.g.C.abs('brazos',[842,121],n.g.C.q.PEGA);n.f=[(f[0]-b.x)/b.w,(f[1]-b.y)/b.h]}const i=[...document.querySelectorAll('.salC .salY img')].find(i=>/viejopala-pala/.test(i.src)&&+i.closest('.salW').style.opacity!==.13),b=n.g.C.T[0];if(i&&b){const f=n.g.C.abs('pala',[758,100],n.g.C.q.PEGA);n.f=[(f[0]-b.x)/b.w,(f[1]-b.y)/b.h]}})}return g};
 const iv=setInterval(()=>{const S=[...document.querySelectorAll('.salC')],s=S.find(c=>c.querySelector('img[src*="miller-"],img[src*="russo-"],img[src*="viejo"],img[src*="sanchez-"]')),e=q(`.ddC[data-id="${u.id}"]`),im=n=>s&&[...s.querySelectorAll('.salY img')].find(i=>i.src.includes('-'+n+'.')),t=q('.ddTr'),g=G.length&&G[G.length-1].g,mt=i=>i?new DOMMatrix(getComputedStyle(i).transform):null,bz0=mt(im('brazos')),co0=mt(im('corredera')),co=bz0&&co0&&bz0.a?bz0.inverse().multiply(co0):null,a2=mt(im('antena2')),b=e&&G.length&&G[G.length-1].c;
  L.push({t:performance.now()-T0,sal:s?1:0,n:S.length,en:S.length>1&&s&&s.querySelector('img[src*="viejopala-"],img[src*="sanchez-bayoneta"]')?(S.indexOf(s)===S.length-1?1:0):null,op:e?+getComputedStyle(e).opacity:1,co:co&&co.a?[co.e,co.f]:null,a2:a2&&a2.a>.1?Math.atan2(a2.b,a2.a)*57.3:null,fl:s?[...s.querySelectorAll('.salT')].some(i=>/flash/.test(i.src)&&+i.style.opacity>0):false,alto:g?g.C&&g.C.tv||0:0,ar:Object.keys(DMOM._.AF).length});
  if(t&&!B.length&&g){B.push({x:parseFloat(t.style.left),y:parseFloat(t.style.top),m:g.boca()})}},12);
 let er='';try{await Promise.race([eval('(async()=>{'+js+'})()'),new Promise((r,x)=>setTimeout(()=>x('no acabó'),15000))])}catch(e){er=String(e&&e.stack||e)}
 const W=JSON.stringify({z:D.z.map(z=>[z.hp,z.dist,z.est,z.ca]),u:D.u.map(u=>[u.hp,u.fila,u.est,u.cg]),l:D.log.slice(L0).map(x=>x[0])});let k=0;for(;k<200;k++){if(!DMOM.vivas&&!q('.salC,.momL')&&!Object.keys(DSALTO.ACT).length)break;await new Promise(r=>setTimeout(r,25))}await new Promise(r=>setTimeout(r,350));
 clearInterval(iv);clearInterval(rs);DSALTO.golpe=an;Math.random=R0;for(const k in f0)DSALTO.FIG[k]=f0[k];const V=L.map(x=>x.sal),bz=q(`.ddC[data-id="${D.z[0].id}"]`);
 return {er,W,G:G.map(x=>({t:Math.round(x.t),p:Math.round(x.p||0),img:x.img,tipo:x.tipo,modo:x.modo,ya:x.ya,mudo:x.mudo,s:x.g.C.s,gb:x.g.C.gb,ga:x.g.C.ga,sin:x.g.sin,f:x.f})),veces:V.reduce((n,v,i)=>n+(v&&!V[i-1]?1:0),0),n:V.filter(Boolean).length,pri:L[V.indexOf(1)]?Math.round(L[V.indexOf(1)].t):-1,esc:L.filter(x=>x.sal).every(x=>x.op===0),bala:B[0]||null,flash:L.some(x=>x.fl),co:[Math.max(...L.map(x=>x.co?Math.hypot(...x.co):0)),(L.filter(x=>x.co).slice(-1)[0]||{}).co],ant:[Math.min(...L.map(x=>x.a2==null?0:x.a2)),Math.max(...L.map(x=>x.a2==null?0:x.a2))],alto:Math.round(Math.max(...L.map(x=>x.alto))),ar:Math.max(...L.map(x=>x.ar)),en:[L.filter(x=>x.en===1).length,L.filter(x=>x.en===0).length],
  queda:document.querySelectorAll('.salC,.momL').length+Object.keys(DSALTO.ACT).length+Object.keys(DMOM._.AF).length,op:+getComputedStyle(q(`.ddC[data-id="${u.id}"]`)).opacity,hp:D.z.map(z=>z.max-z.hp),hu:D.u.map(x=>[x.n,x.max-x.hp]),tz:bz?bz.getAnimations().filter(a=>a.effect&&a.effect.getKeyframes().some(k=>k.transform)&&a.playState==='running'&&a.effect.getTiming().duration<5000).length:0}}"""
# lo que grita mientras pega de cerca: el globo no lo tapa ni a él ni al que recibe el golpe
GLO="""async([js,un,z])=>{const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.n===un),an=DSALTO.golpe;let g=null,R=null;DADOS.forza([15,15]);DSALTO.golpe=x=>{const q=an(x);if(x.id===u.id&&q&&!g){g=q;setTimeout(()=>A.globo(u.id,'Detrás de mí, sargento.','',9000),300);q.pega.then(()=>{const e=document.querySelector('.ddGl'),x=parseFloat(e.style.left),y=parseFloat(e.style.top),b={left:x,top:y,right:x+e.offsetWidth,bottom:y+e.offsetHeight,width:e.offsetWidth,height:e.offsetHeight},/* v0.99.213: dónde quedó puesto, no a medio brinco: al salir, el globo rebota un instante (se pasa de tamaño) y, pegado a la orilla, ese rebote se salía unos píxeles de la pantalla justo al medirlo */c=q.cuadros(),k=document.querySelector(`.ddC[data-id="${D.z[z].id}"]`).getBoundingClientRect(),o=k=>Math.max(0,Math.min(b.right,k.r)-Math.max(b.left,k.l))*Math.max(0,Math.min(b.bottom,k.b)-Math.max(b.top,k.t))/(b.width*b.height);R=[...c.map(o),o({l:k.left,t:k.top,r:k.right,b:k.bottom}),b.left>=0&&b.right<=innerWidth&&b.top>=0].map(x=>typeof x==='number'?+x.toFixed(2):x)})}return q};await eval('(async()=>{'+js+'})()');DSALTO.golpe=an;await new Promise(r=>setTimeout(r,900));document.querySelectorAll('.ddGl').forEach(e=>e.remove());return R}"""
async def abre(b,vp=dict(width=1280,height=720),**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and re.search('momento|salto|muerte',m.text) else None)
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}");return c,g,E
async def pelea(g,L,rap=0,lug='trinchera'):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1600)
    await g.evaluate("([L,r,l])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug=l;DADOS.pinta();DADOS.modo(r);DADOS.cfg.mano=0}",[L,rap,lug])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(500);await g.evaluate("DADOS._.FRV.t=1e12")
async def baja(g,L):
    await g.evaluate("L=>{L.forEach(i=>DSALTO.trae(i));DMOM.trae(['palazo','pcab','venganza','cabeza','pico','bayo'])}",L)
    for _ in range(150):
        if await g.evaluate("L=>L.every(i=>DSALTO.listo(i,/pala/.test(i)?'filo':'bala'))&&['palazo','pcab','venganza','cabeza','pico','bayo'].every(id=>DMOM.sabe({id}))",L):return True
        await g.wait_for_timeout(100)
    return False
ATA=lambda i,z=0:"await A.ataca(u,u.h.ac.find(q=>q.id==='%s'),D.z[%d])"%(i,z)
CAR=lambda i,z=0:"const c=A.copia('%s'),a=A.acDe(u,c);await A.usa(u,{c},()=>A.tiro(u,a,D.z[%d]))"%(i,z)
REG="DADOS.refl=1;A.parBot=()=>0;DADOS.forza([19]);await A.pega(D.z[0],D.z[0].f.atq[0],{u,re:1});A.parBot=null;DADOS.refl=0"   # le para el golpe en el momento exacto y se lo devuelve
FR=['Sánchez','Dupree','El Viejo']
async def colt(b):
    c,g,E=await abre(b);ev=g.evaluate;await pelea(g,['Caminante','Bruto','Rezagado'])
    t=0
    for t in range(120):
        if await ev("DSALTO.listo('s-radio.jpg','bala')&&DSALTO.listo('ret/s-zapador-h3.jpg','bala')&&DSALTO.listo('ret/s-zapador-h3.jpg#pala','filo')"):break
        await g.wait_for_timeout(100)
    chk('al armar la pelea ya van bajando las piezas de Miller y las dos de El Viejo',t<119);chk('bajan las de Russo y las de las cartas',await baja(g,[MI,RU,VI,PA]))
    for un,im,id,fr in (('Miller',MI,'colt',FR),('Luján',RU,'colt',FR),('El Viejo',VI,'colt',FR)):
        q='Russo' if im==RU else un;o=dict(img=im)
        await ev(PON,[fr,[0,1,1],un,o]);r=await ev(VE,[ATA(id,1),un]);G=r['G']
        chk(f'{q}: sale una vez desde que se tiran los dados, su carta se esconde mientras, y espera apuntando',r['er']=='' and r['veces']==1 and r['pri']<260 and r['esc'] and len(G)==1 and G[0]['img']==im and r['alto']>400,{k:v for k,v in r.items() if k!='W'})
        chk(f'{q}: la bala sale de la boca de su Colt, con su fogonazo',r['bala'] and abs(r['bala']['x']-r['bala']['m']['x'])<14 and abs(r['bala']['y']-r['bala']['m']['y'])<14 and r['flash'],r['bala'])
        chk(f'{q}: la corredera se hace para atrás y regresa a su lugar',r['co'][0]>.7 and (r['co'][1] is None or abs(r['co'][1][0])+abs(r['co'][1][1])<.5),r['co'])
        chk(f'{q}: le pega, regresa y no deja nada',r['hp'][1]>0 and r['queda']==0 and r['op']==1,{k:v for k,v in r.items() if k!='W'})
        if un=='Miller':chk('la antena de Miller baila para los dos lados y no se le va',r['ant'][0]<-1.5 and r['ant'][1]>1.5 and r['ant'][0]>-28 and r['ant'][1]<28,r['ant'])
        await ev(PON,[fr,[0,1,1],un,o]);r2=await ev(VE,[ATA(id,1),un,dict(sin=1)]);chk(f'{q}: con los mismos dados queda todo igual que sin salirse',r2['veces']==0 and r2['W']==r['W'],[r['W'][:400],r2['W'][:400]])
        await ev(PON,[fr,[0,1,1],un,o]);r=await ev(VE,[ATA(id,0),un,dict(d=[2,2])]);chk(f'{q}: si falla también sale y dispara',r['hp']==[0,0,0] and r['veces']==1 and r['bala'] and r['queda']==0,{k:v for k,v in r.items() if k!='W'})
        await ev(PON,[fr,[0,1,1],un,o]);await ev("DADOS.forzaP([10])");r=await ev(VE,[ATA(id,1),un,dict(d=[1,1])]);chk(f'{q}: con pifia se mete sin tirar',r['veces']==1 and r['G'][0]['sin'] and not r['bala'] and r['queda']==0 and r['op']==1,{k:v for k,v in r.items() if k!='W'})
    # venganza la tira cualquiera: la tira él con lo que trae. Una carta de otra arma sigue sacando su arma
    await ev(PON,[FR,[0,1,1],'Miller',dict(img=MI)]);r=await ev(VE,["D.u.find(q=>q.n==='Dupree').hp=0;"+CAR('venganza',1),'Miller',dict(d=[15]*6)]);chk('«Venganza» con Miller: la tira él mismo con su Colt, dos tiros con uno caído',r['er']=='' and r['veces']==1 and r['ar']==0 and r['hp'][1]>0 and r['queda']==0 and len(r['G'])>=1,{k:v for k,v in r.items() if k!='W'})
    await ev(PON,[FR,[0,1,1],'Miller',dict(img=MI)]);r=await ev(VE,["const c=A.copia('cabeza');c.de=null;const a=A.acDe(u,c);await A.ataca(u,a,D.z[1])",'Miller',dict(d=[15]*6)]);chk('un tiro de Springfield en manos de Miller: sale el Springfield, no su Colt',r['er']=='' and r['veces']==0 and r['ar']==1 and r['hp'][1]>0,{k:v for k,v in r.items() if k!='W'})
    # los demás, igual que siempre
    await ev(PON,[FR,[0,1,1],'Luján',dict(img='s-camillero.jpg')]);r=await ev(VE,[ATA('colt',1),'Luján']);chk('Luján (que no es Russo) tira como siempre',r['veces']==0 and r['G']==[] and r['hp'][1]>0,{k:v for k,v in r.items() if k!='W'})
    await ev(PON,[FR,[0,1,1],'Miller',dict(img='ret/s-senalero-h3.jpg')]);r=await ev(VE,[ATA('colt',1),'Miller']);chk('otro señalero con otro retrato tira como siempre',r['veces']==0 and r['hp'][1]>0,{k:v for k,v in r.items() if k!='W'})
    chk('la Colt, sin errores',not E,E);await c.close()
async def pala(b):
    c,g,E=await abre(b);ev=g.evaluate;await pelea(g,['Caminante','Bruto','Rezagado']);chk('bajan sus piezas',await baja(g,[VI,PA]));VJ='El Viejo'
    for q,js,tipo,mu in (('su golpe de siempre',ATA('pala0'),'base',0),('Palazo',CAR('palazo'),'lado',1),('Pala en la cabeza',CAR('pcab'),'cab',1)):
        pre="D.z[0].est={tum:1};" if tipo=='cab' else ''
        await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,[pre+js,VJ]);G=r['G'];S={k:v for k,v in r.items() if k!='W'}
        chk(f'{q}: sale una vez desde que se tiran los dados y aguanta la pala en alto',r['er']=='' and r['veces']==1 and r['pri']<260 and r['esc'] and len(G)==1 and G[0]['img']==PA and G[0]['tipo']==tipo and G[0]['modo']=='si' and G[0]['mudo']==mu and r['alto']>400,S)
        chk(f'{q}: la hoja cae en el otro ('+('arriba, en la cabeza' if tipo=='cab' else 'en el pecho')+')',G and G[0]['f'] and abs(G[0]['f'][0])<.3 and (-.62<G[0]['f'][1]<-.15 if tipo=='cab' else -.32<G[0]['f'][1]<.12),G)
        chk(f'{q}: le pega, regresa y no deja nada (ni una pala suelta)',r['hp'][0]>0 and r['queda']==0 and r['op']==1 and r['ar']==0,S)
        chk(f'{q}: mientras el otro se duele, la pala se queda encima de su carta',r['en'][0]>5 and r['en'][1]==0,r['en'])
        await ev(PON,[FR,[0,0,1],VJ]);r2=await ev(VE,[pre+js,VJ,dict(sin=1)]);chk(f'{q}: con los mismos dados queda todo igual que sin salirse',r2['veces']==0 and r2['W']==r['W'],[r['W'][:500],r2['W'][:500]])
        await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,[pre+js,VJ,dict(d=[2,2])]);S={k:v for k,v in r.items() if k!='W'}
        chk(f'{q}: si falla, sale, la entierra a sus pies y no le hace nada',r['hp'][0]==0 and r['veces']==1 and len(r['G'])==1 and r['G'][0]['modo']=='falla' and r['queda']==0 and r['tz']==0 and r['ar']==0,S)
        await ev(PON,[FR,[0,0,1],VJ]);r2=await ev(VE,[pre+js,VJ,dict(d=[2,2],sin=1)]);chk(f'{q}: fallando, también queda igual que sin salirse',r2['W']==r['W'],[r['W'][:400],r2['W'][:400]])
    # se la paran: 7 + 6 = 13 contra CA 12 (la del Caminante es 10: se le sube) y él suma 3 con su reacción
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,["const z=D.z[0],ca=z.ca,f=z.f;z.ca=12;z.rea=0;z.f=Object.assign({},f,{rea:'parada'});await "+ATA('pala0')[6:]+";z.ca=ca;z.f=f",VJ,dict(d=[7,7])]);S={k:v for k,v in r.items() if k!='W'}
    chk('si se la paran, la pala rebota: una sola salida y sin daño',r['er']=='' and r['hp'][0]==0 and len(r['G'])==1 and r['G'][0]['modo']=='para' and r['queda']==0,S)
    # al de la derecha y al de la izquierda
    await ev(PON,[FR,[0,0,0],VJ]);l=[]
    for z in (0,1,2):r=await ev(VE,[ATA('pala0',z),VJ]);l.append([r['G'][0]['s'],r['G'][0]['f'],r['hp'][z]>0,r['queda']]);await ev(PON,[FR,[0,0,0],VJ])
    chk('le atina a los tres de enfrente, volteando para donde quede cada quien',len({x[0] for x in l})==2 and all(x[1] and abs(x[1][0])<.3 and x[2] and x[3]==0 for x in l),l)
    # pifias: pierde el turno (se mete sin pegar) · le pega a un compañero
    await ev(PON,[FR,[0,0,1],VJ]);await ev("DADOS.forzaP([10])");r=await ev(VE,[ATA('pala0'),VJ,dict(d=[1,1])]);S={k:v for k,v in r.items() if k!='W'};chk('con pifia que le quita el turno, se mete con la pala sin pegarle a nadie',r['veces']==1 and len(r['G'])==1 and r['G'][0]['sin'] and r['queda']==0 and r['op']==1 and sum(x[1] for x in r['hu'])==0,S)
    await ev(PON,[FR,[0,0,1],VJ]);await ev("DADOS.forzaP([90])");r=await ev(VE,[ATA('pala0'),VJ,dict(d=[1,1])]);S={k:v for k,v in r.items() if k!='W'};chk('con pifia que le pega a un compañero, el palazo es para él',r['er']=='' and any(x[1]>0 and x[0]!=VJ for x in r['hu']) and r['G'][-1]['modo']=='si' and not r['G'][-1]['sin'] and r['queda']==0,S)
    # dos seguidos: no se mete entre uno y otro
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,["u.serie=1;"+ATA('pala0')+";u.serie=0;"+ATA('pala0'),VJ,dict(d=[15,15])]);S={k:v for k,v in r.items() if k!='W'};chk('dos golpes seguidos: no se mete entre uno y otro',r['er']=='' and r['veces']==1 and len(r['G'])==2 and r['G'][1]['ya'] and r['queda']==0 and all(x['f'] and abs(x['f'][0])<.3 for x in r['G']),S)
    # otro se atraviesa: le cae al que se atravesó
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,["const q=D.z[1],f=q.f;q.rea=0;q.f=Object.assign({},f,{rea:'guardia'});await "+ATA('pala0')[6:]+";q.f=f",VJ]);S={k:v for k,v in r.items() if k!='W'};chk('si otro se le atraviesa, la pala le cae a ese y no deja nada',r['er']=='' and r['hp'][0]==0 and r['hp'][1]>0 and r['queda']==0 and r['G'][-1]['f'] and abs(r['G'][-1]['f'][0])<.3,S)
    # el golpe de pico no es con la pala, y otro zapador sigue como antes
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,[CAR('pico'),VJ]);chk('«Golpe de pico» sigue con su pico',r['er']=='' and r['veces']==0 and r['ar']==1 and r['hp'][0]>0 and r['queda']==0,{k:v for k,v in r.items() if k!='W'})
    await ev(PON,[FR,[0,0,1],VJ,dict(img='ret/s-zapador-h1.jpg')]);r=await ev(VE,[CAR('palazo'),VJ]);r2=await ev(VE,[ATA('pala0'),VJ]);chk('otro zapador, con otro retrato, pega como antes',r['veces']==0 and r['ar']==1 and r2['veces']==0 and r['hp'][0]>0 and r2['hp'][0]>r['hp'][0],[r['ar'],r['veces'],r2['veces']])
    l=[]
    for z in (0,1,2):await ev(PON,[FR,[0,0,0],VJ,dict(img=VI)]);l.append(await ev(GLO,[ATA('pala0',z),VJ,z]))
    chk('su globo no lo tapa a él ni al golpe, le pegue al que le pegue',all(x and x[1]<.25 and x[2]<.06 and x[3] for x in l),l)
    chk('la pala, sin errores',not E,E);await c.close()
async def bayoneta(b):
    c,g,E=await abre(b);ev=g.evaluate;await pelea(g,['Caminante','Bruto','Rezagado']);chk('bajan las piezas de Grimaldo',await baja(g,[GR]));SA='Sánchez'
    for q,js,tipo,mu in (('la bayoneta de siempre',ATA('bay0'),'pica',0),('Bayoneta calada',CAR('bayo'),'cala',1)):
        await ev(PON,[FR,[0,0,1],SA]);r=await ev(VE,[js,SA]);G=r['G'];S={k:v for k,v in r.items() if k!='W'}
        chk(f'{q}: sale una vez desde que se tiran los dados y espera apuntándole',r['er']=='' and r['veces']==1 and r['pri']<260 and r['esc'] and len(G)==1 and G[0]['img']==GR and G[0]['tipo']==tipo and G[0]['modo']=='si' and G[0]['mudo']==mu and r['alto']>400,S)
        chk(f'{q}: se la mete en el pecho',G and G[0]['f'] and abs(G[0]['f'][0])<.3 and abs(G[0]['f'][1])<.25,G)
        chk(f'{q}: le pega, regresa y no deja nada, y no sale un fusil suelto ni se oye un tiro',r['hp'][0]>0 and r['queda']==0 and r['op']==1 and r['ar']==0 and not r['bala'] and not r['flash'],S)
        chk(f'{q}: mientras el otro se duele, el fusil se queda encima de su carta',r['en'][0]>3 and r['en'][1]==0,r['en'])
        await ev(PON,[FR,[0,0,1],SA]);r2=await ev(VE,[js,SA,dict(sin=1)]);chk(f'{q}: con los mismos dados queda todo igual que sin salirse',r2['veces']==0 and r2['W']==r['W'],[r['W'][:500],r2['W'][:500]])
        await ev(PON,[FR,[0,0,1],SA]);r=await ev(VE,[js,SA,dict(d=[2,2])]);S={k:v for k,v in r.items() if k!='W'};chk(f'{q}: si falla, el otro se hace a un lado y no le hace nada',r['hp'][0]==0 and r['veces']==1 and len(r['G'])==1 and r['G'][0]['modo']=='falla' and r['queda']==0 and r['tz']==0,S)
    await ev(PON,[FR,[0,0,1],SA]);await ev("DADOS.forzaP([10])");r=await ev(VE,[ATA('bay0'),SA,dict(d=[1,1])]);S={k:v for k,v in r.items() if k!='W'};chk('con pifia se mete sin picar a nadie',r['veces']==1 and r['G'][0]['sin'] and r['queda']==0 and r['op']==1 and sum(x[1] for x in r['hu'])==0,S)
    await ev(PON,[FR,[0,0,1],'Miller']);r=await ev(VE,[CAR('bayo'),'Miller']);chk('«Bayoneta calada» en manos de otro: sigue saliendo el fusil de la carta',r['er']=='' and r['veces']==0 and r['ar']==1 and r['hp'][0]>0 and r['queda']==0,{k:v for k,v in r.items() if k!='W'})
    await ev(PON,[FR,[0,1,1],SA]);r=await ev(VE,[ATA('garand',1),SA]);chk('y con el Garand sigue disparando, sin bayoneta',r['er']=='' and r['veces']==1 and r['bala'] and r['hp'][1]>0 and r['queda']==0,{k:v for k,v in r.items() if k!='W'})
    l=[]
    for z in (0,1,2):await ev(PON,[FR,[0,0,0],SA]);l.append(await ev(GLO,[ATA('bay0',z),SA,z]))
    chk('el globo de Grimaldo no lo tapa a él ni al golpe',all(x and x[1]<.25 and x[2]<.06 and x[3] for x in l),l)
    chk('la bayoneta, sin errores',not E,E);await c.close()
async def reglas(b):
    # el golpe de regreso del parry: con su Colt (llega) o con la pala si no trae Colt
    c,g,E=await abre(b);ev=g.evaluate;await pelea(g,['Caminante','Bruto','Rezagado'],lug='ruinas');await baja(g,[MI,RU,VI,PA]);VJ='El Viejo'
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,[REG,VJ]);S={k:v for k,v in r.items() if k!='W'};chk('el tiro de regreso de El Viejo sale de su Colt',r['er']=='' and r['veces']==1 and r['G'][0]['img']==VI and r['hp'][0]>0 and r['queda']==0,S)
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,["const h=u.h;u.h=Object.assign({},h,{ac:h.ac.map(q=>q.id==='colt'?Object.assign({},q,{k:'nada'}):q)});"+REG+";u.h=h",VJ]);S={k:v for k,v in r.items() if k!='W'};chk('si nada más trae la pala, el golpe de regreso es con la pala',r['er']=='' and r['veces']==1 and r['G'][0]['img']==PA and r['hp'][0]>0 and r['queda']==0,S)
    await ev(PON,[FR,[0,0,1],VJ]);r=await ev(VE,["const h=u.h;u.h=Object.assign({},h,{ac:h.ac.map(q=>q.id==='pala0'?Object.assign({},q,{id:'cuch'}):q)});"+CAR('palazo')+";u.h=h",VJ]);chk('si no trae pala, no sale la figura de la pala',r['er']=='' and r['veces']==0 and r['hp'][0]>0,{k:v for k,v in r.items() if k!='W'})
    await ev(PON,[FR,[0,0,1],VJ,dict(vz=8)]);r=await ev(VE,[CAR('palazo'),VJ]);S={k:v for k,v in r.items() if k!='W'};chk('si lo mata, regresa a su carta igual',r['er']=='' and r['hp'][0]>=8 and r['queda']==0 and r['op']==1,S)
    # Mammon suelto no está en su carta
    chk('sin errores',not E,E);await c.close()
    c,g,E=await abre(b,reduced_motion='reduce');await pelea(g,['Caminante','Bruto','Rezagado']);await g.evaluate(PON,[FR,[0,0,1],VJ]);r=await g.evaluate(VE,[ATA('pala0'),VJ]);await g.evaluate(PON,[FR,[0,0,1],'Miller']);r2=await g.evaluate(VE,[ATA('colt',1),'Miller']);chk('con menos movimiento, como siempre',r['veces']==0 and r['hp'][0]>0 and r2['veces']==0 and r2['hp'][1]>0 and not E,[r['veces'],r2['veces'],E]);await c.close()
    # sus piezas no bajaron
    c,g,E=await abre(b);await c.route(re.compile(r'fx/salto/(miller|viejo|viejopala)-'),lambda r:r.abort());await pelea(g,['Caminante','Bruto','Rezagado']);await g.evaluate("DMOM.trae(['palazo'])");await g.wait_for_timeout(900);await g.evaluate(PON,[FR,[0,0,1],VJ]);r=await g.evaluate(VE,[ATA('pala0'),VJ]);await g.evaluate(PON,[FR,[0,0,1],VJ]);r3=await g.evaluate(VE,[CAR('palazo'),VJ]);await g.evaluate(PON,[FR,[0,0,1],'Miller']);r2=await g.evaluate(VE,[ATA('colt',1),'Miller']);chk('si no han bajado sus piezas, se ve como antes',r['er']==r2['er']==r3['er']=='' and r['veces']==r2['veces']==r3['veces']==0 and r3['ar']==1 and r['hp'][0]>0 and r2['hp'][1]>0 and r3['hp'][0]>0,[r['veces'],r2['veces'],r3['veces'],r3['ar'],r['er'],r2['er'],r3['er']]);await c.close()
CAMPA="""async()=>{CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['Thomas Miller','El Viejo','Eddie Russo'].map(q),U=L.map(s=>CAMP.ddSold(s));U[0].fila=1;U[2].fila=1;U[1].fila=0;window.__fin=DADOS.campana({U,Z:['Caminante','Bruto','Rezagado'],bar:{palazo:2,pcab:2,mk2:2,fuego:2,cura:2,bayo:2},tab:'trinchera',mus:0});return U.map(u=>[u.nom,u.cor,u.n,u.img,u.ac.map(a=>a.id)])}"""
async def campa(b):
    for vp,k,q in ((dict(width=1280,height=720),{},'en compu'),(dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True),'en el celular')):
        c,g,E=await abre(b,vp,**k);ev=g.evaluate;await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1600);await ev("document.querySelector('#intro').style.display='none'");U=await ev(CAMPA)
        chk(f'campaña {q}: Miller, El Viejo y Russo con sus retratos',[x[3] for x in U]==[MI,VI,RU] and [x[2] for x in U]==['Miller','El Viejo','Luján'],U)
        for _ in range(400):
            await g.wait_for_timeout(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        await ev("DADOS.modo(0);DADOS.cfg.mano=0;DADOS.ojos=0;DADOS.refl=0;DADOS._.FRV.t=1e12;0")
        t=0
        for t in range(150):
            if await ev("['s-radio.jpg','h-medico.jpg','ret/s-zapador-h3.jpg'].every(i=>DSALTO.listo(i,'bala'))&&DSALTO.listo('ret/s-zapador-h3.jpg#pala','filo')&&DMOM.sabe({id:'palazo'})"):break
            await g.wait_for_timeout(100)
        chk(f'campaña {q}: las piezas de los tres bajan solas al empezar',t<149,t)
        for un,js,im,z in (('Miller',ATA('colt',1),MI,1),('Luján',ATA('colt',1),RU,1),('El Viejo',ATA('colt',1),VI,1),('El Viejo',ATA('pala0'),PA,0),('El Viejo',CAR('palazo'),PA,0)):
            await ev(PON,[['El Viejo'],[0,1,1],un]);r=await ev(VE,[js,un]);S={k:v for k,v in r.items() if k!='W'};chk(f'campaña {q}: {"Russo" if im==RU else un} '+('pega con la pala' if im==PA else 'dispara su Colt'),r['er']=='' and r['veces']==1 and r['G'][0]['img']==im and r['hp'][z]>0 and r['queda']==0 and r['op']==1,S)
        chk(f'campaña {q}: sin errores',not E,E);await c.close()
    c,g,E=await abre(b);await pelea(g,['Caminante','Bruto','Rezagado'],1);await baja(g,[MI,VI,PA]);await g.evaluate(PON,[FR,[0,0,1],'El Viejo']);r=await g.evaluate(VE,[ATA('pala0'),'El Viejo']);await g.evaluate(PON,[FR,[0,1,1],'Miller']);r2=await g.evaluate(VE,[ATA('colt',1),'Miller']);chk('en RÁPIDO también, y no estorban',r['er']==r2['er']=='' and r['veces']==r2['veces']==1 and r['hp'][0]>0 and r2['hp'][1]>0 and r['queda']==r2['queda']==0 and not E,[r['er'],r2['er'],r['veces'],r2['veces'],r['queda'],r2['queda'],E]);await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await colt(b)
        if '2' in PARTE:await pala(b)
        if '5' in PARTE:await bayoneta(b)
        if '3' in PARTE:await reglas(b)
        if '4' in PARTE:await campa(b)
        await b.close();print(f'\n{len(OK)} bien, {len(MAL)} mal');[print('  FALLÓ:',m) for m in MAL]
asyncio.run(main())
