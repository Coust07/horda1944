# t479 · v0.99.210 · LA CARTA QUE USAS SE QUEDA A LA VISTA Y LAS CARTAS DE APOYO HACEN LO SUYO EN EL CAMPO. Raúl, 30-dic 10:15: «Si dale con todas».
#   1) los archivos: sus dibujos (sin pérdida), el orden en que se cargan y que TODA carta que no ataca tiene su momento;
#   2) es solo dibujo: con los mismos dados, la vida, los estados, las cartas, lo que queda puesto y lo que dice el registro quedan idénticos con el momento y sin él; empieza, da su golpe, acaba y no deja nada;
#   3) la carta se queda quieta a un lado mientras pasa lo suyo, sin tapar a nadie ni al montón, y luego cae al descarte (o se hace ceniza si es de una vez por pelea); también las de ataque, con clic y arrastrándola; y el aviso de abajo no tapa a los nuestros ni se queda el de la jugada anterior;
#   4) lo que dura se queda puesto: sacos, barricada con lo que le falta, tierra, alambre, minas, foso y el círculo del blanco marcado; y se quita cuando se acaba;
#   5) en RÁPIDO corre más, en el teléfono y en los otros escenarios cabe, con menos movimiento o sin los dibujos se ve como antes;
#   6) en la campaña, con los cuatro de Sánchez.
# v0.99.213 · ya no hay frente ni atrás (t482): los sacos van delante de toda la línea y dan +2 de CA a todos; «Cambio de frente» se retiró (quedan 180 cartas).
# t479 … <puerto> <parte>; sin parte, todas. VER=1 enseña cada carta · SOLO=id,id
import asyncio,os,re,sys,struct,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '123456'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'));SOLO=[x for x in os.environ.get('SOLO','').split(',') if x];VER=os.environ.get('VER')
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1400],flush=True)
SUYO={'gancho','exor','aguab','cepo','lomio','jalon','empujon','vaciar','naves','ronda'}   # ya tenían lo suyo y no se tocan
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
# deja la pelea como estaba, con lo que cada carta necesita, y la usa. o.sin = sin su momento
JUEGA=r"""async([id,di,o])=>{const D=DADOS.D,A=DADOS._,F=window.__F,re=(x,s)=>{const f=x.f,h=x.h;for(const k in x)if(k!=='f'&&k!=='h')delete x[k];Object.assign(x,JSON.parse(JSON.stringify(s)));if(f)x.f=f;if(h)x.h=h},R0=window.__R||(window.__R=Math.random),S0=window.__S0||(window.__S0=DAPO.sabe);
 for(const k in D)if(!/^(u|z)$/.test(k)&&!(k in F.d)&&typeof D[k]!=='function')delete D[k];for(const k in F.d)D[k]=F.d[k]===undefined?undefined:JSON.parse(JSON.stringify(F.d[k]));D.u.forEach((x,i)=>re(x,F.u[i]));D.z.forEach((x,i)=>re(x,F.z[i]));
 D.z.forEach((z,i)=>{z.dist=di[i];z.hp=z.max=300;z.rea=1;z.volvio=1;z.oc=0;z.est={}});D.u.forEach(u=>{u.hp=u.max;u.est={};u.acc=u.rap=0;Object.keys(u.cg).forEach(k=>u.cg[k]=6)});
 const c=A.copia(id),u=D.u.find(q=>q.n===(c.de||'Sánchez'))||D.u.find(q=>q.n==='Miller'),a=A.acDe(u,c),otro=D.u.find(q=>q.n===(u.n==='El Viejo'?'Luján':'El Viejo')),z=D.z[0];
 if(/^(cura|curat|suero|transf|hospital)$/.test(a.k))D.u.forEach(q=>{if(q!==u)q.hp=Math.round(q.max*.45)});if(/^(limpiar|calma|cauter)$/.test(a.k))D.u.forEach(q=>{q.est.san=1});if(a.ko||a.k==='levtodos')otro.hp=0;
 if(a.k==='rastro'||a.k==='malamed')z.est.san={n:2,k:1};if(a.k==='sopla')D.z.forEach(q=>q.est.que={n:2,d:'1d6'});if(a.k==='correc')D.caen.push({q:2,a:A.copia('fuego'),de:u.id});if(/^(muni|munit|cinta)$/.test(a.k))D.u.forEach(q=>Object.keys(q.cg).forEach(k=>q.cg[k]=0));
 D.mano=[A.copia('casco'),c,A.copia('sacos')];while(D.mz.length<8)D.mz.push(A.copia('mk2'));D.desc=[A.copia('casco')];D.ultC=a.k==='segaire'||a.k==='espejo'?D.desc[0]:null;D.i=D.ord.indexOf(u.id);u.xa=1;D.sel=null;DADOS.pinta();MANOD.pinta();
 DAPO.sabe=o.sin?()=>false:S0;DAPO.log.length=0;DADOS.vel=o.vel||3;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 const L0=D.log.length;DADOS.forza([15,15,15,15,15,15]);let nn=0;Math.random=()=>++nn>300?(nn=0,R0()):.55;const Z1=['marca','mueve','malamed','nombre','pega','botin','puertae','discrec'],DOS=()=>[a.k==='relevo'?D.u.find(q=>q!==u&&q!==otro)||u:u,otro];let er='',f,fuera=0,vis=0;
 if(a.k==='cmarca')f=()=>A.apoyo(u,a,[D.mano.find(q=>q!==c)]);else if(a.k==='canal')f=()=>A.apoyo(u,a,[D.mz[0]]);else if(a.a==='u')f=()=>A.apoyo(u,a,a.dos?DOS():otro);else if(Z1.includes(a.k))f=()=>A.apoyo(u,a,z);else if(A.sola(a))f=()=>A.apoyo(u,a,u);else {const q=a.k==='obus'?1:0;f=()=>A.apoyo(u,a,q)}
 const ojo=setInterval(()=>{const e=document.querySelector('.ddA[data-sal]');if(e){vis++;if(+getComputedStyle(e).opacity<.05)fuera++}},15);
 try{await Promise.race([A.usa(u,{a,c},f),new Promise((r,x)=>setTimeout(()=>x('no acabó'),18000))])}catch(e){er=String(e&&e.stack||e)}
 const sim=x=>JSON.stringify(x,(k,v)=>['f','h','i','rcc','mCo','mt'].includes(k)?undefined:v),W=()=>({z:sim(D.z.map(z=>[z.hp,z.dist,z.est,z.peg,z.oc])),u:sim(D.u.map(u=>[u.hp,u.tmp,u.fila,u.est,u.cg,u.acc,u.rap,u.rev,u.mun,u.nomb])),l:sim(D.log.slice(L0).map(x=>x[0])),m:sim([D.mano.map(c=>c.id),D.desc.map(c=>c.id),D.mz.length,D.unaU]),
  d:sim(['sacos','barr','trin','foso','minas','minaX','alam','verde','rel','humo','marca','luz','cub','cbr','puerta','muro','cort','arde','bcal','nido','hosp','suelo','medio','rezo','prov','aqui','agach','cob','ntv','cfr','botinX','xtR','corta','ojo'].map(k=>[k,D[k]])),c:sim(D.caen.map(q=>[q.q,q.n]))}),e=W();
 let q=0;for(;q<200;q++){if(!DMOM.vivas&&!document.querySelector('.momL,.mn [data-sal]'))break;await new Promise(r=>setTimeout(r,25))}clearInterval(ojo);Math.random=R0;DAPO.sabe=S0;const g=DAPO.log.map(l=>[l[0],Math.round(l[2]),Math.round(l[3])]);
 return {n:c.n,k:a.k,e,g,er,vis,fuera,queda:[DMOM.vivas,document.querySelectorAll('.momL').length,document.querySelectorAll('.mn [data-sal]').length,MANOD.mesa()?1:0]}}"""
FOTO="""()=>{const D=DADOS.D,cl=o=>JSON.parse(JSON.stringify(o,(k,v)=>k==='f'||k==='h'||k==='rcc'||k==='mCo'||k==='mt'?undefined:v)),d={};for(const k in D)if(!/^(u|z)$/.test(k)&&typeof D[k]!=='function')try{d[k]=D[k]===undefined?undefined:JSON.parse(JSON.stringify(D[k]))}catch(e){}
 window.__F={d,u:D.u.map(cl),z:D.z.map(cl)}}"""
async def abre(b,vp=None,mov=None,ruta=None,idioma='es',**k):
    c=await b.new_context(viewport=vp or dict(width=1280,height=720),reduced_motion=mov or 'no-preference',**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and re.search('apoyo|momento|salto|muerte',m.text) else None)
    if ruta:await c.route(ruta,lambda r:r.abort())
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}"%idioma)
    return c,g,E
async def libre(g,n=600):
    for _ in range(n):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):return True
    return False
async def pelea(g,L,lug='trinchera',frente=('Sánchez','Dupree','El Viejo')):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L,l])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug=l;DADOS.pinta();DADOS.modo(1)}",[L,lug])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]');await libre(g);await g.wait_for_timeout(300)
    await g.evaluate("""F=>{const D=DADOS.D;D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0});D.sel=null;DADOS._.FRV&&(DADOS._.FRV.t=1e12);DADOS.pinta()}""",list(frente));await g.evaluate(FOTO)
async def baja(g):
    await g.evaluate("DAPO.trae(Object.keys(DAPO.X));DMOM.trae(Object.keys(DMOM.M));0")
    for _ in range(160):
        if await g.evaluate("Object.keys(DAPO.X).every(k=>DAPO.sabe({id:k}))"):return True
        await g.wait_for_timeout(100)
    return False
def p1():
    ix=open(JUEGO+'/index.html',encoding='utf8').read();ca=open(JUEGO+'/campana.js',encoding='utf8').read();s=open(JUEGO+'/dados-apoyo.js',encoding='utf8').read()
    chk('la versión es la 0.99.210 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",ca).group(1))>=210)
    chk('dados-apoyo.js se carga después de los momentos y antes del combate',0<ix.index('src="dados-momentos.js"')<ix.index('src="dados-apoyo.js"') and ix.index('src="dados-salto.js"')<ix.index('src="dados-apoyo.js"'))
    F=sorted(os.listdir(JUEGO+'/fx/apo'));chk(f'sus {len(F)} dibujos van sin pérdida',len(F)>=23 and all(sinperdida(f'{JUEGO}/fx/apo/{f}') for f in F),[f for f in F if not sinperdida(f'{JUEGO}/fx/apo/{f}')])
async def p2(b):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Soldado infectado']);chk('los dibujos de todas bajan',await baja(g),await g.evaluate("Object.keys(DAPO.X).filter(k=>!DAPO.sabe({id:k}))"))
    r=await g.evaluate("""()=>({sin:Object.values(DD_CARTAS).filter(c=>!/^(atq|multi|sal|tres)$/.test(c.k)&&!DMOM.M[c.id]&&!DAPO.X[c.id]&&c.k!=='cura'&&c.k!=='reani').map(c=>c.id+':'+c.k),ajenas:Object.keys(DAPO.X).filter(k=>!DD_CARTAS[k]),n:Object.keys(DAPO.X).length})""")
    chk(f"todas las que no atacan tienen su momento ({r['n']}), menos las que ya tenían lo suyo",not [x for x in r['sin'] if x.split(':')[0] not in SUYO] and not r['ajenas'],r)
    R=[];T={};n=0;L=SOLO or await g.evaluate("Object.keys(DAPO.X)")
    for id in L:
        di=[0,1,2];r=await g.evaluate(JUEGA,[id,di,{}]);s=await g.evaluate(JUEGA,[id,di,{'sin':1}]);n+=1
        if VER:print('   ',id,r['g'],'' if r['e']==s['e'] else 'DISTINTO',r['er'][:120],r['queda'],flush=True)
        if r['er'] or s['er']:R.append((id,'truena',r['er'][:300],s['er'][:300]))
        if s['g']:R.append((id,'sin el momento no debía hacer nada',s['g']))
        for k in r['e']:
            if r['e'][k]!=s['e'][k]:R.append((id,'NO QUEDA IGUAL',k,r['e'][k][:420],s['e'][k][:420]))
        m=[q for q in r['g'] if q[0]==id]
        if not m or not m[0][1]:R.append((id,'no hizo su momento',r['g']))
        else:T[id]=m[0][1]
        if any(r['queda']):R.append((id,'se queda algo en pantalla',r['queda']))
    chk(f'{n} cartas de apoyo: cada una hace su momento, no truena, no deja nada en pantalla y todo queda igual que sin él',not R,R)
    lento=[(k,v) for k,v in T.items() if v*1.8>4500];chk(f'el letrero no tarda (de {round(min(T.values())*1.8)} a {round(max(T.values())*1.8)} ms en esta máquina, que pinta despacio)',not lento,lento)
    chk('sin errores de página con las cartas de apoyo',not E,E);await c.close()
# muestra la carta que está a la vista cada tantos ms, con velocidad normal
MIRA=r"""async([id,di,o])=>{const D=DADOS.D,A=DADOS._,c=A.copia(id),u=D.u.find(q=>q.n===(c.de||o.u||'Sánchez'))||D.u.find(q=>!q.muerto),a=A.acDe(u,c),z=D.z.find(q=>q.hp>0);D.z.forEach((q,i)=>{q.dist=di[i];q.hp=q.max=300;q.est={};q.rea=1});D.u.forEach(q=>{q.acc=q.rap=0;q.hp=q.max});D.sacos=0;D.unaU=[];D.mano=[A.copia('casco'),c,A.copia('traz')];D.desc=[A.copia('casco')];D.i=D.ord.indexOf(u.id);u.xa=1;D.sel=null;DADOS.vel=o.vel||1;DADOS.pinta();MANOD.pinta();await new Promise(r=>setTimeout(r,350));DADOS.forza([15,15,15,15]);
 const V=[],t0=performance.now(),tapa=(a,b)=>Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left))*Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top))/(b.width*b.height);let ap=0,pr=0;
 const iv=setInterval(()=>{const e=document.querySelector('.ddA[data-sal]');if(!e)return;const r=e.getBoundingClientRect(),C=[...document.querySelectorAll('.ddP .ddC[data-id]')].map(q=>tapa(r,q.getBoundingClientRect())),m=[...document.querySelectorAll('.mn .mo')].map(q=>tapa(r,q.getBoundingClientRect()));V.push([Math.round(performance.now()-t0),Math.round(r.left+r.width/2),Math.round(r.top+r.height/2),Math.round(r.width),+getComputedStyle(e).opacity,Math.max(...C),Math.max(...m),r.left<0||r.right>innerWidth||r.top<0?1:0])},12);
 const d0=D.desc.length,f=o.t?()=>A.tiro(u,a,z):()=>A.apoyo(u,a,a.a==='u'?D.u.find(q=>q!==u):['marca'].includes(a.k)?z:A.sola(a)?u:0);await A.usa(u,{a,c},f);const T=performance.now()-t0;for(let q=0;q<60&&document.querySelector('.mn [data-sal]');q++)await new Promise(r=>setTimeout(r,30));clearInterval(iv);
 // el rato quieto: sin moverse más de 2 px
 let q0=null,mej=[0,0];V.forEach((v,i)=>{if(q0&&Math.abs(v[1]-q0[1])<=7&&Math.abs(v[2]-q0[2])<=7&&v[4]>.95){if(v[0]-q0[0]>mej[0])mej=[v[0]-q0[0],i]}else q0=v});const S=V.filter((v,i)=>i<=mej[1]&&V[mej[1]]&&Math.abs(v[1]-V[mej[1]][1])<=7);
 return {T:Math.round(T),n:V.length,quieta:mej[0],donde:V[mej[1]],ancho:innerWidth,alto:innerHeight,tapaC:Math.max(0,...S.map(v=>v[5])),tapaM:Math.max(0,...S.map(v=>v[6])),fuera:S.some(v=>v[7]),ult:V[V.length-1],desc:D.desc.length-d0,una:(D.unaU||[]).includes(id),queda:!!document.querySelector('.mn [data-sal]'),mano:D.mano.length}}"""
# el aviso de abajo: qué dice mientras corre la acción y a quién tapa (con velocidad normal). base:1 = el ataque base
AVISO=r"""async([id,di,o])=>{const D=DADOS.D,A=DADOS._,c=id?A.copia(id):null,u=D.u.find(q=>q.n===(c&&c.de||'Sánchez'))||D.u.find(q=>!q.muerto),a=c?A.acDe(u,c):u.h.ac[0],z=D.z.find(q=>q.hp>0);D.z.forEach((q,i)=>{q.dist=di[i];q.hp=q.max=300;q.est={};q.rea=1});D.u.forEach(q=>{q.acc=q.rap=0;q.hp=q.max});D.sacos=D.alam=D.foso=0;D.unaU=[];D.mano=[A.copia('casco')].concat(c||[]);D.desc=[];D.i=D.ord.indexOf(u.id);D.sel=null;DADOS.vel=1;D.msg='AVISO DE ANTES';DADOS.pinta();MANOD.pinta();await new Promise(r=>setTimeout(r,450));DADOS.forza([15,15,15,15]);
 const V=[],t0=performance.now(),X=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>2&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2,iv=setInterval(()=>{const m=document.querySelector('.ddP .ms');if(!m||!m.textContent||+getComputedStyle(m).opacity<.3)return;const r=m.getBoundingClientRect();V.push([Math.round(performance.now()-t0),m.textContent,[...document.querySelectorAll('.ddP .ddC[data-id^="u"],.ddLt .i')].filter(e=>X(r,e.getBoundingClientRect())).length,r.left<0||r.right>innerWidth||r.bottom>innerHeight?1:0])},16);
 await A.usa(u,{a,c},c&&!A.enTiro(a)?()=>A.apoyo(u,a,a.a==='u'?u:a.k==='marca'?z:A.sola(a)?u:1):()=>A.tiro(u,a,z));clearInterval(iv);return {viejo:V.filter(v=>v[0]>80&&v[1]==='AVISO DE ANTES').length,dice:[...new Set(V.map(v=>v[1]))].filter(x=>x!=='AVISO DE ANTES'),tapa:V.filter(v=>v[2]).map(v=>[v[0],v[1]]).slice(0,3),fuera:V.some(v=>v[3])}}"""
async def avisos(g):
    R=[]
    for id,di in (('foso',[1,1,2]),('marca',[0,1,2]),('sacos',[0,1,2]),('arenga',[0,1,2]),('fuerte',[0,1,2]),(None,[0,1,2])):
        if id and not await g.evaluate("i=>!!DD_CARTAS[i]",id):continue
        r=await g.evaluate(AVISO,[id,di,{}])
        if VER:print('   ',id or 'ataque base',r)
        if r['viejo'] or r['tapa'] or r['fuera'] or not r['dice']:R.append((id or 'ataque base',r))
    return R
async def p3(b):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Soldado infectado']);await baja(g);R=[]
    for id,di,o in (('sacos',[0,1,2],{}),('marca',[0,1,2],{}),('radio',[0,1,2],{}),('mina',[0,1,2],{}),('fuerte',[0,1,2],{'t':1}),('cabeza',[1,1,2],{'t':1}),('palazo',[0,1,2],{'t':1})):
        if not await g.evaluate("i=>!!DD_CARTAS[i]",id):continue
        r=await g.evaluate(MIRA,[id,di,o]);bien=r['quieta']>330 and r['tapaC']<.02 and r['tapaM']<.02 and not r['fuera'] and not r['queda'] and r['mano']>=2 and (r['desc']==1 or r['una'])
        if VER:print('   ',id,r)
        if not bien:R.append((id,r))
    chk('la carta se queda quieta a un lado (más de 0.33 s), completa, sin tapar a nadie ni al montón, y acaba en el descarte',not R,R)
    un=await g.evaluate("(Object.values(DD_CARTAS).find(c=>c.una&&DAPO.X[c.id])||{}).id")
    r=await g.evaluate(MIRA,[un,[0,1,2],{}]);chk(f'la de una vez por pelea ({un}) se hace ceniza: no va al descarte y no queda nada',r['una'] and r['desc']==0 and not r['queda'] and r['ult'][4]<.6,r)
    # con el mouse de verdad: un clic y USAR, y arrastrándola
    for modo in ('clic','arrastra'):
        await g.evaluate("()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(q=>q.n==='El Viejo');D.sacos=0;D.sel=null;D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;D.mano=['casco','sacos','traz'].map(A.copia);D.desc=[];DAPO.log.length=0;DADOS.vel=1;DADOS.pinta();MANOD.pinta()}");await g.wait_for_timeout(700)
        x,y=await g.evaluate("()=>{const e=[...document.querySelectorAll('.mn .mc>.ddA')].sort((a,b)=>a._q-b._q)[1],r=e.getBoundingClientRect();return [r.left+r.width/2,Math.min(innerHeight-6,r.top+r.height*.45)]}")
        if modo=='clic':await g.mouse.click(x,y);await g.wait_for_timeout(400);await g.click('.ba [data-dd="usa"]')
        else:
            await g.mouse.move(x,y);await g.wait_for_timeout(120);await g.mouse.down();await g.mouse.move(x+4,y-60,steps=4);await g.mouse.move(640,330,steps=10);await g.wait_for_timeout(250);await g.mouse.up()
        await g.wait_for_timeout(620);m=await g.evaluate("(()=>{const e=document.querySelector('.ddA[data-sal]');if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.left+r.width/2),Math.round(r.top+r.height/2),Math.round(r.width)]})()")
        await libre(g,200);await g.wait_for_timeout(500);r=await g.evaluate("({s:!!DADOS.D.sacos,l:DAPO.log.map(x=>x[0]),d:DADOS.D.desc.map(c=>c.id),q:!!document.querySelector('.mn [data-sal]'),n:DADOS.D.mano.length,v:document.querySelectorAll('.ddA.vuelo').length})")
        chk(f"con el mouse ({modo}): la carta va a su lugar, hace lo suyo y cae al descarte",m and m[0]>1000 and r['s'] and r['l']==['sacos'] and r['d']==['sacos'] and not r['q'] and r['n']==2 and not r['v'],[m,r])
    # dos seguidas, sin esperar
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(q=>q.n==='El Viejo');D.sacos=0;D.alam=0;D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.xa=1;const c=A.copia('sacos'),k=A.copia('alam');D.mano=[c,k,A.copia('casco')];D.desc=[];DADOS.vel=1;DADOS.pinta();MANOD.pinta();await new Promise(r=>setTimeout(r,300));await A.usa(u,{c},()=>A.apoyo(u,A.acDe(u,c),u));u.rap=0;const p=A.usa(u,{c:k},()=>A.apoyo(u,A.acDe(u,k),u));await new Promise(r=>setTimeout(r,420));const n=document.querySelectorAll('.mn [data-sal]').length;await p;for(let q=0;q<50&&document.querySelector('.mn [data-sal]');q++)await new Promise(r=>setTimeout(r,30));return {n,q:document.querySelectorAll('.mn [data-sal]').length,d:D.desc.map(c=>c.id),s:!!D.sacos,a:!!D.alam}}""")
    chk('dos seguidas: no se enciman ni se queda ninguna',r['q']==0 and r['d']==['sacos','alam'] and r['s'] and r['a'],r)
    # lo que dice la carta se lee completo: el nombre no se mete debajo de la cara (uno o dos renglones) y el dato no se corta
    r=await g.evaluate("""()=>{const R=DADOS.raiz,h=document.createElement('div');h.className='ddS mt';h.innerHTML='<div class="ho"><div class="lm">'+Object.values(DD_CARTAS).map(c=>`<div class="ddA fijo" data-k="${c.id}">${MANOD.naipe(c)}</div>`).join('')+'</div></div>';R.append(h);const o=[];let n=0;h.querySelectorAll('.lm>.ddA').forEach(e=>{n++;const r=e.getBoundingClientRect(),b=e.querySelector('b'),w=document.createTreeWalker(b,4),L=[];while(w.nextNode()){const g=document.createRange();g.selectNodeContents(w.currentNode);L.push(...[...g.getClientRects()].filter(q=>q.width>3))}const u=e.querySelector(':scope>u'),x=u?u.getBoundingClientRect().right:r.left,s=e.querySelector(':scope>span'),l=Math.min(...L.map(q=>q.left)),d=Math.max(...L.map(q=>q.right)),k=new Set(L.map(q=>Math.round(q.top/3))).size;if(l<x-1.5||d>r.right+.5||k>2||s.scrollWidth>s.clientWidth+1)o.push([e.dataset.k,b.textContent,Math.round(l-x),Math.round(r.right-d),k,s.textContent,s.scrollWidth-s.clientWidth])});h.remove();return {n,o}}""")
    chk(f"en las {r['n']} cartas el nombre y el dato se leen completos",r['n']>=180 and not r['o'],r['o'])
    R=await avisos(g);chk('el aviso va en el hueco que deja la mano, sin tapar a los nuestros ni sus letreros, y el de antes se quita en cuanto usas algo',not R,R)
    chk('sin errores con la carta a la vista',not E,E);await c.close()
PUE="""()=>{const D=DADOS.D,p=document.querySelector('.pue'),B=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]},I=[...p.querySelectorAll('i')],n=k=>I.filter(e=>(e.style.backgroundImage||'').includes(k)).length;
 return {sacos:n('saco-'),tablas:n('tabla'),tierra:n('monton'),nb:(p.querySelector('.nb')||{}).textContent||'',al:!!p.querySelector('.al'),minas:[...document.querySelectorAll('.zo .mina')].map(B),foso:!!document.querySelector('.zo .fosoI'),mk:[...document.querySelectorAll('.ddC>.mkL')].map(e=>e.parentNode.dataset.id),z:+getComputedStyle(p).zIndex||0}}"""
async def p4(b):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Soldado infectado']);await baja(g);ev=g.evaluate
    async def pon(js):await ev("()=>{const D=DADOS.D;%s;DADOS.pinta()}"%js);await g.wait_for_timeout(80);return await ev(PUE)
    r=await pon("D.sacos=0;D.barr=0;D.trin=null;D.alam=0;D.minas=[];D.foso=0;D.marca=null");chk('al empezar no hay nada puesto',not any([r['sacos'],r['tablas'],r['tierra'],r['nb'],r['al'],r['minas'],r['foso'],r['mk']]),r)
    r=await pon("D.sacos=D.u[0].id");s=await pon("D.sacos=0");chk('los sacos se quedan mientras duran y se quitan',r['sacos']>=7 and s['sacos']==0,[r,s])
    r=await pon("D.barr=25");q=await pon("D.barr=9");s=await pon("D.barr=0");chk('la barricada dice cuánto le falta (25, luego 9) y se quita cuando se rompe',r['tablas']>=6 and r['nb']=='25' and q['nb']=='9' and s['tablas']==0 and s['nb']=='',[r,q,s])
    r=await pon("D.trin={n:2,de:D.u[0].id};D.alam=1");s=await pon("D.trin=null;D.alam=0");chk('la tierra de la trinchera doble y el alambre, igual',r['tierra']>=3 and r['al'] and not s['tierra'] and not s['al'],[r,s])
    r=await pon("D.minas=[0,1,1,2]");M=r['minas'];chk('cada mina se ve en su zona y dos en la misma no se enciman',len(M)==4 and len({m[1] for m in M})==3 and all(abs(a[0]-b_[0])>40 for i,a in enumerate(M) for b_ in M[i+1:] if a[1]==b_[1]),M)
    s=await pon("D.minas=[]");chk('y se quitan cuando truenan',not s['minas'],s)
    r=await pon("D.foso=3");s=await pon("D.foso=0");chk('el foso se queda abierto mientras dura',r['foso'] and not s['foso'],[r,s])
    r=await pon("D.marca={z:D.z[1].id,de:D.u[0].id}");i=await ev("String(DADOS.D.z[1].id)");s=await pon("D.marca=null");chk('el blanco marcado trae su círculo de lápiz, solo él',r['mk']==[i] and not s['mk'],[r,s])
    # en los demás escenarios, con el frente que toque: nada se sale ni tapa los números de vida
    R=[]
    for lug in ['trinchera','ruinas','loma','pinar','crateres','campanarios','muralla','granja','estacion','cementerio','canal']:
        await ev("l=>{DADOS.D.tab=l;DADOS.D.sacos=1;DADOS.D.barr=0;DADOS.D.minas=[0,1,1,2];DADOS.D.lugM=null;DADOS.pinta()}",lug);await g.wait_for_timeout(700)
        mi=await ev("""()=>{const B=e=>e.getBoundingClientRect(),C=[...document.querySelectorAll('.ddP .ddC.z[data-id]')].map(B);return [...document.querySelectorAll('.zo .mina')].map(e=>{const r=B(e);return Math.max(0,...C.map(c=>Math.max(0,Math.min(r.right,c.right)-Math.max(r.left,c.left))*Math.max(0,Math.min(r.bottom,c.bottom)-Math.max(r.top,c.top))/(r.width*r.height)))})}""")
        if len(mi)!=4 or max(mi)>.45:R.append((lug,'minas tapadas',mi))
        r=await ev("()=>{const F=DADOS.D.u.filter(u=>u.hp>0&&u!==DADOS._.enNido()).map(u=>document.querySelector(`.ddC[data-id=\"${u.id}\"]`).getBoundingClientRect()),I=[...document.querySelectorAll('.pue i')].map(e=>e.getBoundingClientRect());return {fr:[Math.min(...F.map(r=>r.left)),Math.max(...F.map(r=>r.right)),Math.min(...F.map(r=>r.top))],s:[Math.min(...I.map(r=>r.left)),Math.max(...I.map(r=>r.right)),Math.max(...I.map(r=>r.bottom))],e:innerWidth/66.7}}")
        if not(r['s'][0]>r['fr'][0]-5*r['e'] and r['s'][1]<r['fr'][1]+5*r['e'] and abs(r['s'][2]-r['fr'][2])<3.2*r['e']):R.append((lug,r))
    chk('en los 11 escenarios los sacos quedan delante de la línea de soldados y las minas se ven entre los enemigos',not R,R);chk('sin errores con lo que se queda puesto',not E,E);await c.close()
async def p5(b):
    # menos movimiento, sin los dibujos, RÁPIDO, el teléfono e inglés
    c,g,E=await abre(b,mov='reduce');await pelea(g,['Bruto','Caminante','Soldado infectado']);r=await g.evaluate(JUEGA,['sacos',[0,1,2],{}]);chk('con menos movimiento no se mueve nada y la carta hace lo suyo',not r['g'] and not r['er'] and not any(r['queda']) and '+2 de CA' in r['e']['l'],r);chk('sin errores (menos movimiento)',not E,E);await c.close()
    c,g,E=await abre(b,ruta='**/fx/apo/**');await pelea(g,['Bruto','Caminante','Soldado infectado']);r=await g.evaluate(JUEGA,['mina',[0,1,2],{}]);chk('si no han bajado los dibujos, se ve como antes y la mina se pone',not r['g'] and not r['er'] and '["minas",[0]]' in r['e']['d'],[r['g'],r['er'],r['e']['d'][:300]]);await c.close()
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Soldado infectado']);await baja(g);a=await g.evaluate(MIRA,['mina',[0,1,2],{'vel':1}]);f=await g.evaluate(MIRA,['mina',[0,1,2],{'vel':3}]);chk(f"en ×3 corre más ({a['T']} → {f['T']} ms)",f['T']<a['T']*.72 and not f['queda'],[a,f]);chk('sin errores en ×3',not E,E);await c.close()
    c,g,E=await abre(b,vp=dict(width=844,height=390),device_scale_factor=2,has_touch=True);await pelea(g,['Bruto','Caminante','Soldado infectado']);await baja(g);R=[]
    for id in ('sacos','mina','radio'):
        r=await g.evaluate(MIRA,[id,[0,1,2],{}])
        if not(r['quieta']>300 and r['tapaC']<.06 and not r['fuera'] and not r['queda']):R.append((id,r))
    chk('en el teléfono la carta cabe completa a un lado y no tapa a nadie',not R,R);R=await avisos(g);chk('en el teléfono el aviso tampoco tapa a los nuestros ni se queda el de antes',not R,R);chk('sin errores en el teléfono',not E,E);await c.close()
    c,g,E=await abre(b,idioma='en');await pelea(g,['Bruto','Caminante','Soldado infectado']);await baja(g);r=await g.evaluate(JUEGA,['marca',[0,1,2],{}]);chk('en inglés corre igual',r['g'] and r['g'][0][0]=='marca' and not r['er'] and not any(r['queda']) and not E,[r,E]);await c.close()
CAMPA="""async()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['El Viejo','Thomas Miller','Eddie Russo'].map(q),U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s))];U[0].fila=0;U[1].fila=0;U[2].fila=1;U[3].fila=1;const bar=CAMP.ddBaraja(U);window.__fin=DADOS.campana({U,Z:['Caminante','Soldado infectado'],bar,tab:'trinchera',mus:0});return {n:U.map(u=>u.n),bar}}"""
async def p6(b):
    for vp,k,q in ((None,{},'en compu'),(dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True),'en el celular')):
        c,g,E=await abre(b,vp=vp,**k);await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);r=await g.evaluate(CAMPA);ok=False
        for _ in range(700):
            await g.wait_for_timeout(50)
            if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):ok=True;break
        chk(f'campaña {q}: se abre una pelea con los cuatro y su baraja',ok and len(r['n'])==4 and sum(r['bar'].values())>=10,[r,E])
        if not ok:continue
        await g.evaluate("DADOS.modo(1);DADOS._.FRV&&(DADOS._.FRV.t=1e12);0");await baja(g);await g.evaluate("()=>{const D=DADOS.D;D.u.forEach(u=>{u.acc=u.rap=0;u.est={}});DADOS.pinta()}");await g.evaluate(FOTO);R=[];N=[x.split('~')[0] for x in r['bar']];L=[x for x in dict.fromkeys(N+['sacos','barri','alam','mina','marca','arenga','radio','rezo','morf','suero','calma','traz','casco','aqui','portunel']) if await g.evaluate("i=>!!DAPO.X[i]",x)]
        for id in L:
            x=await g.evaluate(JUEGA,[id,[0,1],{}]);m=[y for y in x['g'] if y[0]==id]
            if VER:print('   ',id,x['g'],x['er'][:100],x['queda'])
            if x['er'] or not m or any(x['queda']):R.append((id,x['er'][:300],x['g'],x['queda']))
        chk(f'campaña {q}: las {len(L)} de apoyo hacen lo suyo con ellos',not R,R);y=await g.evaluate(MIRA,['sacos',[0,1],{'u':'El Viejo'}]);chk(f'campaña {q}: la carta se ve completa y no tapa a nadie',y['tapaC']<.05 and y['quieta']>300 and not y['queda'] and not y['fuera'],y)
        chk(f'campaña {q}: sin errores',not E,E);await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:p1()
        for k,f in (('2',p2),('3',p3),('4',p4),('5',p5),('6',p6)):
            if k in PARTE:
                try:await f(b)
                except Exception as e:chk(f'parte {k} acaba',False,repr(e)[:900])
        await b.close()
    print('t479:',len(OK),'ok',len(MAL),'MAL');sys.exit(1 if MAL else 0)
asyncio.run(main())
