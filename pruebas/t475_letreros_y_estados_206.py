# t475 · v0.99.206 · EL FUEGO, LA SANGRE Y EL VENENO SE VEN, LOS LETREROS NO SE ENCIMAN Y EL GLOBO SE QUITA DEL GOLPE. Raúl, 29-dic 16:45: «dale» (puntos 7 y 8 de la auditoría de animaciones).
#   1) letreros: en cada carta el número va arriba y lo demás abajo, de uno en uno y en orden; ninguno tapa a otro, ni al de la carta de al lado; todos alcanzan a verse y el número sale en cuanto pega;
#   2) el globo nunca tapa a quien le pegan ni su número, sea quien sea el que habla, y si sale un letrero debajo, el globo se mueve;
#   3) estados: el que arde, sangra o está envenenado lo enseña al empezar su turno, uno después del otro, sin tapar su vida ni su escudo; con los mismos dados quita lo mismo que antes, también a los nuestros, con «Mala medicina» y con «Tierra quemada»;
#   4) si no bajan los dibujos o se pidió menos movimiento, sale el letrero de siempre; en RÁPIDO corre más; no queda nada en pantalla;
#   5) nadie le da las gracias a Luján si lo curó otro, y el que se cura solo no le da las gracias a nadie.
# Corre contra :8766 (o el puerto que se le pase). t475 … <puerto> <parte>: 1 = letreros, 2 = globo, 3 = estados, 4 = lo demás; sin parte, todas.
import asyncio,os,re,sys,struct,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '1234'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1100],flush=True)
async def abre(b,vp=None,mov=None,ruta=None,**k):
    c=await b.new_context(viewport=vp or dict(width=1280,height=720),reduced_motion=mov or 'no-preference',**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and re.search('momento|salto|muerte|estado',m.text) else None)
    if ruta:await c.route(ruta,lambda r:r.abort())
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L,di,fr=('Sánchez','Dupree','El Viejo')):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[L])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(300)
    await g.evaluate("([di,fr])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i]});D.u.forEach(u=>{u.fila=fr.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0});D.sel=null;DADOS._.FRV.t=1e12;DADOS.pinta()}",[list(di),list(fr)])
    # v0.99.213: si un enemigo alcanzó a pegar antes del primer turno, su último letrero («SANGRA») seguía en pantalla al empezar a medir y contaba como uno de 46 ms. Se espera a que no quede ninguno.
    for _ in range(80):
        if await g.evaluate("!document.querySelector('.ddLt')&&!(window.DLET&&DLET.hay)"):break
        await g.wait_for_timeout(100)
    await g.wait_for_timeout(700)
async def baja(g):
    await g.evaluate("DEST.trae();DMUE.trae();0")
    for _ in range(120):
        if await g.evaluate("['que','san','tox'].every(k=>DEST.sabe(k))&&DMUE.sabe()"):return True
        await g.wait_for_timeout(100)
    return False
# mira los letreros cada cuadro: lo que se ve (opacidad > .35), dónde y desde cuándo
OJO="""()=>{const V=window.__V={T:{},ch:[],n:0,vivo:1},cr=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>3&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>3;const f=()=>{if(!V.vivo)return;V.n++;const L=[...document.querySelectorAll('.ddLt .i')].map(e=>({e,r:e.getBoundingClientRect(),o:+getComputedStyle(e).opacity,va:e.classList.contains('va'),de:e.closest('.ddLt').dataset.de,t:e.textContent,num:e.parentNode.className==='n'}));
 for(const q of L){const k=q.de+'|'+q.t+'|'+(q.e.__k||(q.e.__k=Math.random()));const x=V.T[k]||(V.T[k]={de:q.de,t:q.t,num:q.num,t0:performance.now(),t1:0});if(q.o>.35)x.t1=performance.now()}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.o<.35||b.o<.35||a.va||b.va)continue;if(cr(a.r,b.r))V.ch.push([a.de,a.t,b.de,b.t,[a.r,b.r].map(r=>[r.left,r.top,r.right,r.bottom].map(Math.round))])}requestAnimationFrame(f)};requestAnimationFrame(f)}"""
async def letreros(b):
    for n,vp,k in(('compu',dict(width=1280,height=720),{}),('teléfono',dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True))):
        c,g,E=await abre(b,vp,**k);L=['Bruto','Caminante','Soldado infectado','Aullador','Corredor','Perro infectado'];await pelea(g,L,[1]*6)
        # 1) los letreros más largos del juego, a las seis cartas de una fila a la vez y también a los nuestros
        r=await g.evaluate("""async(OJO)=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms));eval('('+OJO+')')();DADOS.vel=1;const S=['EL VENENO NO LE ENTRA','AGUANTA (CON 17)','DES 15 · MITAD','LE ARRANCA: BARRIDA','PIERDE SU CORAZA','¡SANGRIENTO!'],P=[];
         D.z.forEach((z,i)=>{A.flota(z.id,'DES 1'+i+' · MITAD','no')});await w(90);D.z.forEach((z,i)=>{A.flota(z.id,i%2?'−'+(8+i)+' LE DUELE':'−1'+i,i===3?'cri':'');A.flota(z.id,S[i],'ora');A.flota(z.id,'HEMORRAGIA ×3','ora')});
         D.u.forEach((u,i)=>{A.flota(u.id,'−'+(4+i)+' BARRICADA','mal');A.flota(u.id,'TRINCHERA: NO LO MUEVEN','cu');A.flota(u.id,'CON 14 · YA NO ENVENENADO','cu')});await w(3600);__V.vivo=0;return {T:Object.values(__V.T),ch:__V.ch.slice(0,4),nc:__V.ch.length,n:__V.n,queda:document.querySelectorAll('.ddLt').length,hay:DLET.hay}}""",OJO)
        porc={}
        for x in r['T']:porc.setdefault(x['de'],[]).append(x)
        corto=[(x['de'],x['t'],round(x['t1']-x['t0'])) for x in r['T'] if x['t1']-x['t0']<(330 if not x['num'] else 700)]
        ord_ok=all([q['t'] for q in sorted([y for y in v if not y['num']],key=lambda y:y['t0'])][-1].startswith(('HEMORRAGIA','CON 14')) for v in porc.values())
        chk(f'{n}: seis enemigos y los seis nuestros con sus letreros más largos a la vez: ninguno tapa a otro en {r["n"]} cuadros',r['nc']==0 and len(porc)==12,[r['nc'],r['ch'],len(porc)])
        chk(f'{n}: todos alcanzan a verse (los de texto al menos un tercio de segundo y el número siete décimas), en el orden en que pasaron',not corto and ord_ok and len(r['T'])==12*3+6,[corto,ord_ok,len(r['T'])])
        chk(f'{n}: se quitan solos y no queda nada',r['queda']==0 and r['hay']==0,r['queda'])
        r=await g.evaluate("""async()=>{const A=DADOS._,z=DADOS.D.z[0],q=()=>{const e=document.querySelector(`.ddLt[data-de="${z.id}"] .n .i:not(.va)`);return e&&e.textContent},w=ms=>new Promise(r=>setTimeout(r,ms)),o={};DADOS.vel=1;for(let i=0;i<4;i++)A.flota(z.id,'LETRERO '+i,'ora');A.flota(z.id,'−9','');o.ya=q();await w(60);A.flota(z.id,'−3','');o.dos=q();await w(420);o.luego=q();await w(3200);o.n=document.querySelectorAll('.ddLt').length;
         const P=DLET._.parte;o.p=['−11 LE DUELE','−15 LE DUELE · NO BAJA MÁS','+9 SUERO','−4 MORFINA','+7','−2 CA','+1 CARTA','+3 CARTAS','−3 BALAS','+1d4','+2d8 · −4 CA','+3 PARA ATINAR','+2 A LA QUE SIGUE','FALLA','¡LO PARA!','DES 12'].map(t=>{const p=P(t,'');return p.n?(p.r?'R':'N')+p.n+(p.a?'/'+p.a:''):'T'});return o}""")
        chk(f'{n}: el número sale en cuanto pega aunque haya fila de letreros; si llegan dos golpes seguidos, el segundo espera a que se lea el primero',r['ya']=='−9' and r['dos']=='−9' and r['luego']=='−3' and r['n']==0,r)
        if n=='compu':chk('sabe cuál es un número de vida y cuál un letrero',r['p']==['N−11/LE DUELE','N−15/LE DUELE · NO BAJA MÁS','N+9/SUERO','N−4/MORFINA','N+7','T','T','T','T','T','T','T','T','RFALLA','R¡LO PARA!','T'],r['p'])
        # 2) en la pelea de verdad: área, golpe y enemigo que pega
        await baja(g);T=await g.evaluate("""async(OJO)=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms));DMOM.trae(['molo','barrer','mk2']);await w(900);eval('('+OJO+')')();DADOS.vel=1;const u=D.u.find(u=>u.n==='Sánchez');D.i=D.ord.indexOf(u.id);u.xa=9;for(const id of ['molo','barrer','mk2']){D.z.forEach((z,i)=>{z.hp=i%3===1?6:200;z.max=200;z.est={};z.volvio=1});D.muertos=[];DADOS.pinta();const c=A.copia(id);await A.zona(u,A.acDe(u,c),1);await w(1500)}__V.vivo=0;return {ch:__V.ch.slice(0,4),nc:__V.ch.length,n:Object.keys(__V.T).length,num:Object.values(__V.T).filter(x=>x.num&&x.t1-x.t0<450).map(x=>[x.t,Math.round(x.t1-x.t0)])}}""",OJO)
        chk(f'{n}: «Bomba molotov», «Barrer la trinchera» y «Granada» a seis: {T["n"]} letreros y ninguno tapa a otro',T['nc']==0 and T['n']>30 and not T['num'],T)
        chk(f'{n}: sin errores de página',not E,E);await c.close()
async def globo(b):
    TX=[['¡NO PASAN!','grito'],['Ya estuvo bueno.',''],['Tengo frío en las manos, pero ahí va.',''],['Los pagué yo. Se los presto. Los pagué yo.','susurro']]
    for n,vp in(('compu',dict(width=1280,height=720)),('teléfono',dict(width=844,height=390)),('pantalla grande',dict(width=1920,height=1080))):
        c,g,E=await abre(b,vp);tot=0;MA=[];SAL=[];PE=0
        for di in([0,0,0],[1,1,1],[0,1,2]):
            await pelea(g,['Bruto','Caminante','Soldado infectado'],di)
            r=await g.evaluate("""async(TX)=>{const D=DADOS.D,A=DADOS._,R=[],f=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));DADOS.vel=1;for(const u of D.u){D.i=D.ord.indexOf(u.id);DADOS.pinta();for(const z of D.z)for(const [t,e] of TX){u.blanco=z.id;A.FRV.n++;document.querySelectorAll('.ddGl').forEach(x=>x.remove());DLET.limpia();A.flota(z.id,'−24','');A.flota(z.id,'DES 15 · MITAD','no');await f();A.globo(u.id,t,e,9999);const G=A.GLB,b={l:G.x,t:G.y,r:G.x+G.w,b:G.y+G.h},q=document.querySelector(`.ddC[data-id="${z.id}"]`).getBoundingClientRect(),c={l:q.left,t:q.top,r:q.right,b:q.bottom},v=document.querySelector(`.ddC[data-id="${u.id}"]`).getBoundingClientRect(),k=v.left+v.width/2,y=v.top+v.height*.26;
              R.push([u.n,z.n,t.slice(0,12),+(DLET.cruza(b,c)/((c.r-c.l)*(c.b-c.t))).toFixed(3),b.l>=4&&b.t>=4&&b.r<=innerWidth-4&&b.b<=innerHeight-4,k>b.l&&k<b.r&&y>b.t&&y<b.b])}}return R}""",TX)
            tot+=len(r);MA+=[x for x in r if x[3]>.05 or x[5]];SAL+=[x for x in r if not x[4]];PE=max(PE,max(x[3] for x in r))
        chk(f'{n}: {tot} globos (los seis que hablan, contra cada enemigo, cerca y lejos): ninguno tapa a quien le pega ni su propia cara (lo más, {PE*100:.0f} %) y todos caben en la pantalla',not MA and not SAL,[MA[:6],SAL[:6]])
        r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms)),u=D.u.find(x=>x.n==='El Viejo');D.z.forEach(z=>z.dist=0);D.i=D.ord.indexOf(u.id);u.blanco=0;DADOS.pinta();await w(800);DLET.limpia();A.globo(u.id,'Detrás de mí, sargento, que aquí mando yo.','',9999);await w(400);const G0={...A.GLB},b0={l:G0.x,t:G0.y,r:G0.x+G0.w,b:G0.y+G0.h},L=D.z.map(z=>({z,q:document.querySelector(`.ddC[data-id="${z.id}"]`).getBoundingClientRect()})).map(o=>({z:o.z,k:DLET.cruza(b0,{l:o.q.left,t:o.q.top,r:o.q.right,b:o.q.bottom})})).sort((p,q)=>q.k-p.k);const z=L[0].z;A.flota(z.id,'−31','');A.flota(z.id,'¡AL SUELO!','ora');await w(300);const G=A.GLB,b={l:G.x,t:G.y,r:G.x+G.w,b:G.y+G.h},k=DLET.zonas().find(q=>q.id===z.id);return {antes:Math.round(L[0].k),mueve:Math.round(Math.hypot(G.x-G0.x,G.y-G0.y)),queda:k?+(DLET.cruza(b,k)/((k.r-k.l)*(k.b-k.t))).toFixed(3):0}}""")
        chk(f'{n}: si sale un letrero debajo del globo, el globo se quita',r['queda']<=.05 and (r['mueve']>0 or r['antes']==0),r);chk(f'{n}: sin errores de página con los globos',not E,E);await c.close()
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
# el turno de alguien con estados, con los dados fijos; con = con los dibujos, sin = como antes
TURNO="""async([q,est,sin,vel,que])=>{const D=DADOS.D,A=DADOS._,x=D.z.find(z=>z.n===q)||D.u.find(u=>u.n===q),z=x.lado==='z',S0=window.__S||(window.__S=DEST.sabe),R0=window.__R||(window.__R=Math.random),w=ms=>new Promise(r=>setTimeout(r,ms));D.z.forEach(y=>{y.hp=y.max;y.est={};y.rea=1;y.volvio=1});D.u.forEach(y=>{y.hp=y.max;y.est={};y.rev=0});D.muertos=[];D.arde=null;D.fin=0;x.est=JSON.parse(JSON.stringify(est));if(que==='baja')x.hp=3;if(z&&que!=='sigue')x.est.ent=1;DADOS.pinta();DEST.log.length=0;DLET.limpia();DLET.log.length=0;DADOS.vel=vel||1;await w(80);
 const sabe=DEST.sabe;let nn=0;Math.random=()=>++nn>300?(nn=0,R0()):.55;if(sin)DEST._no=1;const tic=DEST.tic;if(sin)DEST.tic=()=>null;const L0=D.log.length,t0=performance.now();let er='',mx=0;const iv=setInterval(()=>{const c=document.querySelector('.momL');if(c)mx++},20);
 try{if(que==='medicina'){const u=D.u.find(u=>u.n==='Luján'),c=A.copia('malamed');D.i=D.ord.indexOf(u.id);u.xa=1;await A.apoyo(u,A.acDe(u,c),x)}else if(que==='tierra'){D.arde={q:x.dist,n:3,d:'1d8',de:0};await A.turnoZ(x)}else if(z)await A.turnoZ(x);else await A.abreTurno(x)}catch(e){er=String(e&&e.stack||e)}
 const ms=Math.round(performance.now()-t0),est1=JSON.stringify([x.hp,x.est,D.log.slice(L0).map(l=>l[0])]),fl=DLET.log.map(l=>l[1]);DEST.tic=tic;await w(1500/(vel||1)+700);clearInterval(iv);Math.random=R0;return {e:est1,ms,er,fl,log:DEST.log.map(l=>[l.n,Math.round(l.t0-t0),Math.round(l.pega)]),lienzo:mx,queda:[DMOM.vivas,document.querySelectorAll('.momL,.ddLt').length]}}"""
async def estados(b):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Mammon'],[1,1,0]);chk('los dibujos de los estados bajan',await baja(g));R=[];T={}
    CA=[('Bruto',dict(que=dict(n=3)),''),('Bruto',dict(san=dict(n=3,k=1)),''),('Bruto',dict(san=dict(n=2,k=3)),''),('Bruto',dict(tox=dict(n=3)),''),('Caminante',dict(que=dict(n=1),san=dict(n=1,k=2),tox=dict(n=1)),''),('Mammon',dict(que=dict(n=3),san=dict(n=3,k=1)),''),
        ('Sánchez',dict(san=1),''),('Dupree',dict(que=dict(t=0,cd=12)),''),('Kaminski',dict(san=1,que=dict(t=0,cd=12)),''),('Bruto',dict(que=dict(n=3),tox=dict(n=3)),'medicina'),('Bruto',{},'tierra'),('Caminante',dict(que=dict(n=3)),'baja')]
    for q,est,que in CA:
        r=await g.evaluate(TURNO,[q,est,0,1,que]);s=await g.evaluate(TURNO,[q,est,1,1,que]);k=(q,'+'.join(est) or que,que);K=[x for x in('san','tox','que') if x in est] or ['que']
        if r['er'] or s['er'] or r['e']!=s['e'] or any(r['queda']):R.append((k,'no queda igual o deja algo',r,s['e'][:400]))
        if [l[0] for l in r['log']]!=K or not r['lienzo']:R.append((k,'no se vieron en orden',r['log'],K))
        T[str(k)]=[l[1:] for l in r['log']]
        if any(b2[1]-(a[1]+a[2])<180 for a,b2 in zip(r['log'],r['log'][1:])) or any(not 180<l[2]<700 for l in r['log']):R.append((k,'los tiempos',r['log']))
        if que not in('medicina','tierra') and any(t in('ARDE','SANGRA','VENENO','SE QUEMA','HEMORRAGIA') for t in r['fl']):R.append((k,'sobra el letrero',r['fl']))
    chk(f'{len(CA)} turnos con fuego, sangre y veneno (enemigos, Mammon, los nuestros, «Mala medicina», «Tierra quemada» y uno que se muere de eso): se ven uno después del otro y quitan lo mismo que antes',not R,R)
    r=await g.evaluate(TURNO,['Bruto',dict(que=dict(n=3),san=dict(n=3,k=2),tox=dict(n=3)),0,1,'']);s=await g.evaluate(TURNO,['Bruto',dict(que=dict(n=3),san=dict(n=3,k=2),tox=dict(n=3)),0,3,'']);chk(f"los tres juntos tardan {r['ms']} ms y en RÁPIDO {s['ms']}",r['ms']<3400 and s['ms']<r['ms']*.8 and len(s['log'])==3,[r,s])
    # que no tape su vida ni su escudo: qué tanto de esos dos huecos llega a pintarse (una chispa o una gota que pasa volando, nada más)
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],w=ms=>new Promise(r=>setTimeout(r,ms)),R={};for(const [k,e] of [['que',{que:{n:3}}],['san',{san:{n:3,k:3}}],['tox',{tox:{n:3}}]]){z.hp=z.max;z.est={...e,ent:1};D.z[0].dist=1;DADOS.pinta();await w(700);DADOS.vel=1;A.turnoZ(z);let m=[0,0,0];for(let i=0;i<34;i++){await w(24);const c=document.querySelector('.momL');if(!c)continue;const P=c.getBoundingClientRect(),dp=c.width/P.width,x=c.getContext('2d'),q=document.querySelector(`.ddC[data-id="${z.id}"]`),pi=(r,f)=>{const cx=(r.left+r.width/2-P.left)*dp,cy=(r.top+r.height/2-P.top)*dp,s=Math.max(2,Math.min(r.width,r.height)*f*dp),d=x.getImageData(cx-s/2,cy-s/2,s,s).data;let a=0;for(let j=3;j<d.length;j+=4)if(d[j]>50)a++;return Math.round(a/(d.length/4)*100)};m[0]=Math.max(m[0],pi(q.querySelector('.vi').getBoundingClientRect(),.5));m[1]=Math.max(m[1],pi(q.querySelector('.ca').getBoundingClientRect(),.5));m[2]=Math.max(m[2],pi(q.getBoundingClientRect(),.4))}R[k]=m;await w(1200)}return R}""")
    chk('el fuego, la sangre y el veneno pintan la carta pero dejan limpios su vida y su escudo',all(v[0]<=15 and v[1]<=15 and v[2]>45 for v in r.values()),r)
    # el turno de verdad de uno de los nuestros que sangra y se quema: mientras se ve, la franja que explica los estados no le tapa la carta; luego regresa
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms)),u=D.u.find(u=>u.n==='Dupree'),s=D.u.find(x=>x.n==='Sánchez');D.u.forEach(y=>{y.hp=y.max;y.est={};y.rev=0});DADOS.vel=1;D.ord=D.ord.filter(x=>x!==u.id);const k=D.ord.indexOf(s.id);D.ord.splice(k+1,0,u.id);D.i=k;u.est={san:1,que:{t:0,cd:12}};DADOS.pinta();await w(300);DEST.log.length=0;A.pasa();let ma=0,vio=0;for(let j=0;j<62;j++){await w(50);const d=document.querySelector('.ddP .ba .ds'),v=d&&getComputedStyle(d),o=v&&v.display!=='none'?+v.opacity:0,l=DEST.log[DEST.log.length-1];if(DEST.log.length===2&&performance.now()-l.t0>l.pega+330)break;ma=Math.max(ma,o);if(document.querySelector('.momL'))vio++}await w(900);const d=document.querySelector('.ddP .ba .ds');return {ma,vio,q:DEST.log.map(l=>l.n),fin:d?+getComputedStyle(d).opacity:-1,tx:d?d.textContent.slice(0,20):''}}""")
    chk('en el turno de verdad de Dupree se le ve la sangre y luego el fuego, sin que la franja que los explica le tape la carta; al acabar, la franja regresa',r['q']==['san','que'] and r['ma']<.1 and r['vio']>10 and r['fin']>.95 and r['tx'],r)
    # Mammon ya sin carta: arde en su jaula, detrás de la fila de turnos, y quita lo mismo
    await g.evaluate("async()=>{const A=DADOS._,z=DADOS.D.z.find(z=>z.n==='Mammon');z.et=2;z.trae=[];z.mud=1;z.est={};z.hp=Math.ceil(z.max/3);DADOS.vel=1;DADOS.pinta();await A.mamParte(z);await new Promise(r=>setTimeout(r,2600))}")
    ES=dict(que=dict(n=3),san=dict(n=3,k=2),tox=dict(n=3));o=await g.evaluate("()=>{const o=window.__O={R:[],z:0};o.t=DEST.tic;DEST.tic=a=>{const r=a.donde();o.R.push([!!r.R,a.libres().length]);const k=o.t(a);setTimeout(()=>{const c=document.querySelector('.momL');if(c)o.z=getComputedStyle(c).zIndex},120);return k};return !!DADOS._.MSD&&DADOS._.MSD.fuera}")
    r=await g.evaluate(TURNO,['Mammon',ES,0,1,'']);q=await g.evaluate("()=>{DEST.tic=__O.t;return [__O.R,__O.z]}");s=await g.evaluate(TURNO,['Mammon',ES,1,1,''])
    chk('Mammon ya sin carta: el fuego, la sangre y el veneno van en su jaula, detrás de la fila de turnos, y le quitan lo mismo',o and not r['er'] and not s['er'] and r['e']==s['e'] and [l[0] for l in r['log']]==['san','tox','que'] and q==[[[True,2]]*3,'44'] and not any(r['queda']),[o,q,r,s['e'][:300]])
    chk('sin errores de página con los estados',not E,E);await c.close()
async def demas(b):
    for n,kw in(('no bajan sus dibujos',dict(ruta='**/fx/est/**')),('se pidió menos movimiento',dict(mov='reduce'))):
        c,g,E=await abre(b,**kw);await pelea(g,['Bruto','Caminante'],[1,1]);await g.evaluate("DEST.trae();0");await g.wait_for_timeout(1200)
        r=await g.evaluate(TURNO,['Bruto',dict(tox=dict(n=3),san=dict(n=3,k=1)),0,1,'']);chk(f'si {n}, sale el letrero de siempre y quita lo mismo',not r['er'] and {'SANGRA'}<=set(r['fl']) and ('VENENO' in r['fl']) and not E,[r,E]);await c.close()
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante'],[1,1])
    r=await g.evaluate("""()=>{const D=DADOS.D,A=DADOS._,R=[],q=n=>D.u.find(u=>u.n===n);for(const u of D.u)for(const de of D.u)for(let i=0;i<24;i++){const l=A.frBolsa(u,'l',de);R.push([u.n,de.n,l?l.es:'',0])}const m=q('Luján'),c0=m.cor,n0=m.nom;m.cor='Russo';m.nom='Eddie Russo';for(const u of D.u)for(let i=0;i<24;i++){const l=A.frBolsa(u,'l',m);R.push([u.n,'Russo',l?l.es:'',1])}m.cor=c0;m.nom=n0;return R}""")
    mal=[x for x in r if (re.search('Luj[aá]n',x[2]) and x[1]!='Luján') or (x[0]==x[1] and re.search('Gracias|Doctor|invito|Buenas manos|en mí|santo|Suéltame',x[2]))];solo={x[0]:sorted({y[2] for y in r if y[0]==x[0] and y[1]==x[0]}) for x in r}
    chk('las gracias: a Luján solo si fue Luján (en la campaña cura Russo), y el que se cura solo no se las da a nadie',not mal and any('Luján' in x[2] for x in r if x[1]=='Luján') and solo['Miller']==['¡YA ESTOY LISTO!'],[mal[:6],solo])
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms));A.flota(D.z[0].id,'−5','');A.flota(D.z[0].id,'ARDE','ora');D.z[0].est={que:{n:3}};A.turnoZ(D.z[0]).catch(()=>0);await w(420);DADOS.cierra();await w(700);return [document.querySelectorAll('.ddLt,.momL').length,DLET.hay,DMOM.vivas]}""");chk('si se cierra la pelea a medias no queda nada colgado',not any(r) and not E,[r,E]);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.206 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=206)
    chk('los archivos nuevos se cargan después de los momentos',0<ix.find('src="dados-momentos.js"')<ix.find('src="dados-letreros.js"')<ix.find('src="dados-estados.js"'))
    F=os.listdir(JUEGO+'/fx/est');chk('los dibujos nuevos van sin comprimir',len(F)>=3 and all(sinperdida(JUEGO+'/fx/est/'+f) for f in F),F)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await letreros(b)
        if '2' in PARTE:await globo(b)
        if '3' in PARTE:await estados(b)
        if '4' in PARTE:await demas(b)
        await b.close()
    print(f'\n{len(OK)} ok · {len(MAL)} MAL');[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
