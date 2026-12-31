# t476 · v0.99.207 · LOS ENEMIGOS DAN PASOS, LOS CUATRO DETALLES Y LA FRANJA DE LOS ESTADOS. Raúl, 29-dic 21:20: «Si» a los puntos 10 y 11 de la auditoría de animaciones y a mover la franja.
#   1) pasos: todos los enemigos tienen su modo de andar (Mammon no: sus manos van por su cuenta); caminan, llegan exactamente a donde llegaban y con lo mismo; no tardan de más ni dejan nada en pantalla;
#   2) casos: los que avanzan dos filas, «A la carga», «Señuelo» y «Carnada», la mina, el foso, el alambre y el muro de fuego (que truenan cuando ya llegó); sin el archivo, con menos movimiento o en un navegador que no sabe de linear() se desliza como antes; RÁPIDO; cerrar a medias; teléfono;
#   3) los cuatro detalles (Gaseado, Zapador, Centinela ciego y El Pánico): se dibujan sobre cada uno al que le pegan y quitan lo mismo que antes;
#   4) la franja que explica los estados no tapa ninguna carta, ni las suyas ni las de ellos. (La de Sánchez va arriba, porque abajo trae sus órdenes: en un tablero plano con seis enemigos en la misma fila puede tocarle la esquina al de la orilla, nunca a los suyos.)
# Corre contra :8766 (o el puerto que se le pase). t476 … <puerto> <parte>; sin parte, todas.
import asyncio,os,re,sys,struct,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '1234'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1300],flush=True)
async def abre(b,vp=None,mov=None,ruta=None,ini='',**k):
    c=await b.new_context(viewport=vp or dict(width=1280,height=720),reduced_motion=mov or 'no-preference',**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and re.search('paso|momento|salto|muerte|estado',m.text) else None)
    if ruta:await c.route(ruta,lambda r:r.abort())
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}"+ini)
    return c,g,E
async def pelea(g,L,di,fr=('Sánchez','Dupree','El Viejo'),lug='trinchera'):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L,lug])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug=lug;DADOS.pinta();DADOS.modo(1)}",[L,lug])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(300)
    await g.evaluate("([di,fr])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i]});D.u.forEach(u=>{u.fila=fr.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0});D.sel=null;DADOS._.FRV.t=1e12;DADOS.pinta()}",[list(di),list(fr)]);await g.wait_for_timeout(700)
# deja a todos como nuevos, corre algo con los dados fijos y regresa cómo quedó todo. sin = sin pasos (como antes)
CORRE="""async([js,sin,vel,antes])=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms)),R0=window.__R||(window.__R=Math.random),q=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height].map(v=>Math.round(v*10)/10)};
 D.z.forEach(z=>{z.hp=z.max;z.est={};z.rea=1;z.oc=0;z.volvio=1;z.lev=0;z.av=0});D.u.forEach(u=>{u.hp=u.max;u.est={};u.rev=0});D.muertos=[];D.arde=null;D.minas=[];D.minaX=null;D.foso=0;D.muro=null;D.cort=0;D.alam=0;D.gua=0;D.fin=0;eval(antes||'0');DADOS.vel=1;DADOS.pinta();await w(750);
 const an=DPASO&&DPASO.anda;if(sin&&DPASO)DPASO.anda=()=>null;let nn=0;Math.random=()=>++nn>3000?(nn=0,R0()):.55;DADOS.vel=vel||1;DLET.limpia();DLET.log.length=0;if(DPASO)DPASO.log.length=0;const L0=D.log.length,t0=performance.now();let er='',gi={},vivo=1;
 const f=()=>{if(!vivo)return;nn=0;/* el azar de verdad nada más sale si algo se quedó dando vueltas en el mismo cuadro */for(const z of D.z){const e=document.querySelector(`.ddC[data-id="${z.id}"]`);if(!e)continue;const r=parseFloat(getComputedStyle(e).rotate)||0,k=gi[z.id]||(gi[z.id]={g:0,n:0});k.g=Math.max(k.g,Math.abs(r));if(DPASO&&DPASO.va(e)){k.n++;k.t=performance.now()-t0}}requestAnimationFrame(f)};requestAnimationFrame(f);
 try{await (0,eval)('(async(D,A,w)=>{'+js+'})')(D,A,w)}catch(e){er=String(e&&e.stack||e).slice(0,400)}
 const ms=Math.round(performance.now()-t0),est=JSON.stringify([D.z.map(z=>[z.n,z.dist,z.hp,z.est]),D.u.map(u=>[u.n,u.hp]),D.log.slice(L0).map(l=>l[0])]),ll=DLET.log.map(l=>[l[1],Math.round(l[3]-t0)]);vivo=0;await w(40);const ya=D.z.map(z=>{const e=document.querySelector(`.ddC[data-id="${z.id}"]`);return e?q(e):0});await w(sin?800:1500);const luego=D.z.map(z=>{const e=document.querySelector(`.ddC[data-id="${z.id}"]`);return e?q(e):0});
 const cu=D.z.map(z=>{const e=document.querySelector(`.ddC[data-id="${z.id}"]`);return e?e.getAnimations().filter(a=>a.playState==='running'&&!a.animationName).length:0});if(DPASO)DPASO.anda=an;Math.random=R0;DADOS.vel=1;
 return {ms,est,er,ll,ya,luego,cu,gi:D.z.map(z=>gi[z.id]&&[+gi[z.id].g.toFixed(1),gi[z.id].n,Math.round(gi[z.id].t||0)]),log:DPASO?DPASO.log.slice():[],queda:[DMOM.vivas,document.querySelectorAll('.momL').length]}}"""
lejos=lambda a,b:max(abs(x-y) for x,y in zip(a,b)) if a and b else 999
async def pasos(b):
    c,g,E=await abre(b);await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    r=await g.evaluate("()=>({F:DD_Z.map(f=>[f.n,DPASO.de(f.n,f),!!DPASO.AN[DPASO.de(f.n,f)],DPASO.QUIEN[f.n]||'']),Q:Object.keys(DPASO.QUIEN),A:Object.keys(DPASO.AN)})")
    N=[x[0] for x in r['F']];sin=[x[0] for x in r['F'] if not x[2]];chk(f'los {len(N)} enemigos tienen su modo de andar, menos Mammon',sin==['Mammon'] and len(N)>40,sin);chk('no hay nombres mal escritos en la lista de quién anda cómo',not [q for q in r['Q'] if q not in N],[q for q in r['Q'] if q not in N]);usa={x[1] for x in r['F']}
    chk(f'hay {len(r["A"])} modos de andar y todos se usan',len(r['A'])>=12 and set(r['A'])<=usa,set(r['A'])-usa)
    # el camino de cada modo: empieza en 0, llega a 1, no se regresa; y la carta acaba derecha y en su lugar
    r=await g.evaluate("()=>Object.entries(DPASO.AN).map(([k,M])=>{const P=Array.from({length:201},(_,i)=>DPASO._.camino(M,i/200)),q=DPASO._.pose(M,1,1,100,150,19,0);return [k,P[0],P[200],Math.min(...P.slice(1).map((v,i)=>v-P[i])),P[192],Math.max(...q.slice(0,3).map(Math.abs)),M.ms]})")
    chk('el camino de todos empieza en 0, llega completo, no se regresa y ya casi está ahí cuando sigue el turno',all(x[1]==0 and abs(x[2]-1)<1e-6 and x[3]>=-1e-6 and x[4]>.985 and x[5]<1.2 and 400<=x[6]<=1000 for x in r),r)
    M1=['Caminante','Bruto','Corredor','Rezagado','Aullador','Sargento infectado','Perro infectado','Soldado infectado','Médico infectado','Mula de carga','Cavador','Camillero infectado','Ratas de trinchera','El Zancudo','El Payaso','El Susurrador','Gaseado','Zapador infectado','Centinela ciego','El Pánico','La Barricada','El Sacristán','La Comadrona','El Carnicero']
    M1=[n for n in M1 if n in N];BAD=[];T={};KG=await g.evaluate("L=>L.map(n=>DPASO.de(n,DD_Z.find(f=>f.n===n)))",M1);PL=await g.evaluate("Object.fromEntries(Object.entries(DPASO.AN).map(([k,M])=>[k,M.v?0:M.P.length]))");await c.close()
    for i in range(0,len(M1),6):
        G=M1[i:i+6];K=KG[i:i+6];c,g,E=await abre(b);await pelea(g,G,[2]*len(G))
        js="for(const z of D.z)await A.avanzaZ(z,1)";a=await g.evaluate(CORRE,[js,0,1,'D.z.forEach(z=>z.dist=2)']);s=await g.evaluate(CORRE,[js,1,1,'D.z.forEach(z=>z.dist=2)'])
        if a['er'] or s['er'] or a['est']!=s['est']:BAD.append(('no queda igual',G,a['er'],s['er'],a['est'][:300],s['est'][:300]))
        for n,k,x,y,z,gi,cu in zip(G,K,a['ya'],a['luego'],s['luego'],a['gi'],a['cu']):
            if lejos(y,z)>1:BAD.append((n,'no llegó a donde llegaba',y,z))
            if gi[1]<8 or (gi[0]<(1.2 if k in('enjambre','flota') else 2.2)):BAD.append((n,k,'no se vio caminar',gi))
            if cu:BAD.append((n,'se quedó animándose'))
            pl=[l for l in a['log'] if l[0]==n]
            if len(pl)!=PL[k]:BAD.append((n,k,'pisadas',len(pl),PL[k]))
            T[n]=round(pl[0][3]) if pl else 0
        if lejos(a['ya'][-1],s['luego'][-1])>5:BAD.append((G[-1],'siguió el turno antes de que llegara',a['ya'][-1],s['luego'][-1]))
        if any(a['queda']) or any(l[1] for l in s['gi']) or E:BAD.append(('queda algo o hay errores',a['queda'],s['gi'],E))
        if a['ms']>len(G)*1080:BAD.append(('tardan de más',G,a['ms']))
        await c.close()
    chk(f'{len(M1)} enemigos avanzan una fila con pasos: llegan exactamente a donde llegaban, con el mismo estado y el mismo registro, y no dejan nada en pantalla',not BAD,BAD[:6])
    chk('cuánto tarda cada uno: entre 0.4 y 1 segundo; el perro y el corredor, los más rápidos; el rezagado, el más lento',all(400<=v<=1000 for v in T.values() if v) and T['Perro infectado']<T['Caminante']<T['Rezagado'] and T['Corredor']<T['Caminante']<T['Bruto'],T)
async def casos(b):
    c,g,E=await abre(b);await pelea(g,['Corredor','Perro infectado','Caminante','Bruto','Aullador','Corneta'],[2]*6);await g.evaluate("D=>0");R=[]
    LE='D.z.forEach(z=>z.dist=2);';CA=[
     ('dos filas de un jalón','const z=D.z[0];await A.avanzaZ(z,2);await A.avanzaZ(D.z[1],2)',LE,0),
     ('una mina en medio','await A.avanzaZ(D.z[2],2)',LE+'D.minas=[1];',1),('el foso','await A.avanzaZ(D.z[3],1)',LE+'D.foso=2;',1),('el alambre',"await A.avanzaZ(D.z[2],1)",'D.z.forEach(z=>z.dist=1);D.alam=1;',1),('el muro de fuego',"await A.avanzaZ(D.z[4],1)","D.z.forEach(z=>z.dist=1);D.muro={d:'2d6'};",1),('la tierra quemada',"await A.avanzaZ(D.z[2],1)",LE+"D.arde={q:1,n:3,d:'1d8',de:0};",1)]
    for n,js,an,pi in CA:
        a=await g.evaluate(CORRE,[js,0,1,an]);s=await g.evaluate(CORRE,[js,1,1,an])
        if a['er'] or s['er'] or a['est']!=s['est']:R.append((n,'no queda igual',a['er'],s['er'],a['est'][:500],s['est'][:500]))
        if any(a['queda']):R.append((n,'queda algo',a['queda']))
        if pi:
            t=[x for x in a['ll'] if re.search('MINA|FOSO|ATORA|MURO|ARDE|TIERRA|SE QUEMA|QUEMADA|−',x[0])]
            if not t or not a['log'] or t[0][1]<a['log'][0][3]*.9:R.append((n,'tronó antes de que llegara',a['ll'],a['log']))
        elif a['ms']>2500:R.append((n,'tarda',a['ms']))
    chk('dos filas de un jalón, la mina, el foso, el alambre, el muro de fuego y la tierra quemada: pasa lo mismo que antes, y pasa cuando ya llegó',not R,R)
    # todos a la vez
    R=[];O={}
    for n,js in(('A la carga',"const z=D.z.find(z=>z.n==='Corneta');await A.apoyaZ(z,z.f.hab.find(h=>h.g==='avanza'))"),('Señuelo',"const u=D.u.find(u=>u.n==='Miller'),c=A.copia('senue');D.i=D.ord.indexOf(u.id);u.xa=1;await A.apoyo(u,A.acDe(u,c),u)"),('Carnada',"const u=D.u.find(u=>u.n==='Dupree'),c=A.copia('carnada');D.i=D.ord.indexOf(u.id);u.xa=1;await A.apoyo(u,A.acDe(u,c),D.z[3])")):
        a=await g.evaluate(CORRE,[js,0,1,LE]);s=await g.evaluate(CORRE,[js,1,1,LE]);O[n]=(a['ms'],s['ms'])
        if a['er'] or s['er'] or a['est']!=s['est']:R.append((n,'no queda igual',a['er'],s['er'],a['est'][:500],s['est'][:500]))
        if max(lejos(x,y) for x,y in zip(a['luego'],s['luego']))>1:R.append((n,'no llegaron a donde llegaban',a['luego'],s['luego']))
        if max(lejos(x,y) for x,y in zip(a['ya'],a['luego']))>5:R.append((n,'siguió antes de que llegaran todos',a['ya'],a['luego']))
        if sum(1 for k in a['gi'] if k[1]>5)!=(1 if n=='Carnada' else 6 if n=='Señuelo' else 6):R.append((n,'no caminaron todos',a['gi']))
        if n!='Carnada' and a['ms']>s['ms']:R.append((n,'tarda más que antes',a['ms'],s['ms']))
    chk(f'«A la carga», «Señuelo» y «Carnada»: vienen caminando, arrancan uno tras otro, quedan igual que antes y no tardan más ({O})',not R,R)
    # con una mina en el camino no se enciman: el que la pisa la truena al llegar
    a=await g.evaluate(CORRE,["const u=D.u.find(u=>u.n==='Miller'),c=A.copia('senue');D.i=D.ord.indexOf(u.id);u.xa=1;await A.apoyo(u,A.acDe(u,c),u)",0,1,LE+'D.minas=[1];']);s=await g.evaluate(CORRE,["const u=D.u.find(u=>u.n==='Miller'),c=A.copia('senue');D.i=D.ord.indexOf(u.id);u.xa=1;await A.apoyo(u,A.acDe(u,c),u)",1,1,LE+'D.minas=[1];'])
    chk('«Señuelo» con una mina en el camino: la pisa el mismo y al llegar',a['est']==s['est'] and not a['er'] and [x for x in a['ll'] if 'MINA' in x[0]] and [x for x in a['ll'] if 'MINA' in x[0]][0][1]>480+a['log'][0][3]*.85,[a['ll'][:4],a['log'][:2],a['est'][:400],s['est'][:400]])
    v=[(await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",0,k,LE]))['ms'] for k in(1,2,3)];chk(f'en RÁPIDO caminan más rápido: seis enemigos en {v[0]} ms, {v[1]} al doble y {v[2]} al triple',v[1]<v[0]*.68 and v[2]<v[1]*.9,v)
    # en el turno de verdad: camina y luego pega, y pega igual
    a=await g.evaluate(CORRE,["for(const z of D.z.slice(0,3))await A.turnoZ(z)",0,1,LE+"D.u.forEach(u=>u.max=u.hp=300);"]);chk('tres turnos completos de verdad (avanzan y pegan) sin errores y sin nada colgado',not a['er'] and not any(a['queda']) and sum(1 for k in a['gi'] if k[1]>5)>=3,[a['er'],a['queda'],a['gi']])
    # Mammon se desliza como siempre
    chk('sin errores de página con los pasos',not E,E);await c.close()
    c,g,E=await abre(b);await pelea(g,['Mammon','Caminante'],[1,1]);a=await g.evaluate(CORRE,["await A.avanzaZ(D.z[0],1)",0,1,'D.z.forEach(z=>z.dist=1);']);chk('Mammon se queda como estaba',not a['er'] and a['gi'][0][1]==0 and not a['log'] and not E,[a['gi'],a['log'],E])
    r=await g.evaluate("async()=>{const D=DADOS.D,A=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms)),z=D.z[1];z.dist=2;z.hp=z.max;z.est={};DADOS.vel=1;DADOS.pinta();await w(700);const p=A.avanzaZ(z,1);await w(260);z.hp=0;DADOS.pinta();await p;await w(900);z.hp=z.max;z.dist=2;DADOS.pinta();await w(700);A.avanzaZ(z,1).catch(()=>0);await w(300);DADOS.cierra();await w(1300);return [document.querySelectorAll('.momL,.ddC').length,DMOM.vivas,DPASO.van]}");chk('si se muere caminando o se cierra la pelea a medio paso no truena ni queda nada',r[1:]==[0,0] and not E,[r,E]);await c.close()
    for n,kw in(('no baja el archivo',dict(ruta='**/dados-pasos.js')),('se pidió menos movimiento',dict(mov='reduce'))):
        c,g,E=await abre(b,**kw);await pelea(g,['Bruto','Caminante'],[2,2]);a=await g.evaluate("async()=>{const D=DADOS.D,A=DADOS._;DADOS.vel=1;const t=performance.now();await A.avanzaZ(D.z[0],1);const ms=performance.now()-t;await new Promise(r=>setTimeout(r,900));return [D.z[0].dist,Math.round(ms),typeof DPASO==='undefined'||!DPASO?0:DPASO.log.length]}");chk(f'si {n}, se desliza como antes',a[0]==1 and 380<a[1]<700 and a[2]==0 and not [e for e in E if 'ERR_FAILED' not in e],[a,E]);await c.close()
    c,g,E=await abre(b,ini="const u0=AnimationEffect.prototype.updateTiming;AnimationEffect.prototype.updateTiming=function(o){if(o&&/^linear\\(/.test(o.easing||''))throw new TypeError('no sé');return u0.call(this,o)};");await pelea(g,['Bruto','Caminante'],[2,2]);a=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",0,1,LE]);s=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",1,1,LE]);chk('en un navegador que no sabe de linear() también camina y llega',not a['er'] and a['gi'][0][1]>8 and lejos(a['luego'][0],s['luego'][0])<1 and lejos(a['ya'][1],a['luego'][1])<14 and not E,[a['gi'],a['ya'],a['luego'],E]);await c.close()
    c,g,E=await abre(b,dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True);await pelea(g,['Bruto','Rezagado','Perro infectado','El Payaso'],[2]*4);a=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",0,1,LE]);s=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",1,1,LE]);chk('en el teléfono: igual',not a['er'] and a['est']==s['est'] and all(lejos(x,y)<1 for x,y in zip(a['luego'],s['luego'])) and all(k[1]>5 for k in a['gi']) and not any(a['queda']) and not E,[a['er'],a['gi'],a['luego'],s['luego'],E]);await c.close()
    c,g,E=await abre(b);await pelea(g,['Bruto','Corredor'],[2,2],lug='ruinas');a=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",0,1,LE]);s=await g.evaluate(CORRE,["for(const z of D.z)await A.avanzaZ(z,1)",1,1,LE]);chk('en un tablero de los planos: igual',not a['er'] and a['est']==s['est'] and all(lejos(x,y)<1 for x,y in zip(a['luego'],s['luego'])) and all(k[1]>5 for k in a['gi']) and not E,[a['er'],a['gi'],a['luego'],s['luego'],E]);await c.close()
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
# un ataque de área con los dados fijos: cuánto les quita, y qué tanto pinta sobre la carta de cada uno al que le pega
AREA="""async([n,hab,sin,vel])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===n),h=z.f.hab.find(h=>h.n===hab),w=ms=>new Promise(r=>setTimeout(r,ms)),R0=window.__R||(window.__R=Math.random);D.u.forEach(u=>{u.max=u.hp=90;u.est={};u.rev=0});D.z.forEach(z=>{z.hp=z.max;z.est={};z.oc=0});D.fin=0;DADOS.vel=1;DADOS.pinta();await w(700);
 const sl=DSALTO.listo;if(sin)DSALTO.listo=()=>false;let nn=0;Math.random=()=>++nn>200?(nn=0,R0()):.45;DADOS.vel=vel||1;const L0=D.log.length,t0=performance.now();let er='',fin=0;const P={},cs=()=>[...document.querySelectorAll('.salC canvas,.momL')];
 const p=A.areaZ(z,h,1).then(()=>fin=1,e=>{er=String(e&&e.stack||e).slice(0,300);fin=1});
 while(!fin){await w(26);if(sin)continue;for(const u of D.u){const e=document.querySelector(`.ddC[data-id="${u.id}"]`);if(!e)continue;const r=e.getBoundingClientRect();let s=0;for(const c of cs()){const q=c.getBoundingClientRect();if(!q.width||q.width>innerWidth*1.6)continue;const dp=c.width/q.width,x=(r.left+r.width*.2-q.left)*dp,y=(r.top+r.height*.2-q.top)*dp,a=r.width*.6*dp,b=r.height*.6*dp;if(a<2||b<2)continue;try{const d=c.getContext('2d').getImageData(x,y,a,b).data;let k=0;for(let i=3;i<d.length;i+=16)if(d[i]>60)k++;s=Math.max(s,k/(d.length/16))}catch(e){}}P[u.n]=Math.max(P[u.n]||0,+s.toFixed(3))}}
 await p;const ms=Math.round(performance.now()-t0),est=JSON.stringify([D.u.map(u=>[u.n,u.hp,u.est]),D.log.slice(L0).map(l=>l[0])]);Math.random=R0;DSALTO.listo=sl;DADOS.vel=1;await w(1700);return {er,ms,est,P,queda:[DMOM.vivas,document.querySelectorAll('.salC,.momL').length]}}"""
async def cuatro(b):
    CU=[('Gaseado','Aliento de mostaza',.3),('Zapador infectado','Corta el alambre',.02),('Centinela ciego','Barre con la lanza',.02),('El Pánico','Todos a correr',0)]
    for nm,vp,k in(('compu',dict(width=1280,height=720),{}),('teléfono',dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True))):
        c,g,E=await abre(b,vp,**k);await pelea(g,[x[0] for x in CU],[0]*4,('Sánchez','El Viejo','Miller'));await g.evaluate("DADOS.D.z.forEach(z=>DSALTO.trae?DSALTO.trae(z.img):0);0");await g.wait_for_timeout(2600);R=[];T={}
        for n,h,mn in CU:
            a=await g.evaluate(AREA,[n,h,0,1]);s=await g.evaluate(AREA,[n,h,1,1]);r=await g.evaluate(AREA,[n,h,0,2]);T[n]=(a['ms'],r['ms'],a['P'])
            if a['er'] or s['er'] or r['er'] or a['est']!=s['est'] or r['est']!=s['est']:R.append((n,'no quita lo mismo',a['er'],s['er'],a['est'][:500],s['est'][:500]))
            if any(a['queda']) or any(r['queda']):R.append((n,'queda algo',a['queda'],r['queda']))
            vic=[x[0] for x in json.loads(a['est'])[0] if x[1]<90 or x[2]]   # v0.99.213: ya no le pegan a «los tres del frente» sino a la mitad del pelotón, al azar: se mira a los que de verdad les pegó
            if mn and (len(vic)<2 or any(a['P'].get(q,0)<mn for q in vic)):R.append((n,'no se dibuja sobre los que les pega',vic,a['P']))
            if r['ms']>a['ms']*.86:R.append((n,'RÁPIDO no corre',a['ms'],r['ms']))
        chk(f'{nm}: los cuatro ataques se dibujan sobre aquellos a los que les pega y quitan lo mismo que antes, también en RÁPIDO',not R,R[:5]+[T]);chk(f'{nm}: sin errores de página con los cuatro',not E,E);await c.close()
    r=open(JUEGO+'/dados-salto.js',encoding='utf8').read();chk('el Gaseado ya no escupe en «Aliento de mostaza»',"'Aliento de mostaza':'gasAliento'" in r)
async def franja(b):
    KS=['env','mie','par','der','pre','cie','san','aci','que','atu','len','mar','mal','sus']
    for n,vp,k in(('compu',dict(width=1280,height=720),{}),('pantalla grande',dict(width=1920,height=1080),{}),('tableta',dict(width=1024,height=768),dict(has_touch=True)),('teléfono',dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True)),('teléfono chico',dict(width=667,height=375),dict(device_scale_factor=2,has_touch=True,is_mobile=True))):
        c,g,E=await abre(b,vp,**k);await pelea(g,['Bruto','Caminante','Soldado infectado','Aullador','Corredor','Perro infectado'],[0]*6)
        r=await g.evaluate("""async KS=>{const D=DADOS.D,w=ms=>new Promise(r=>setTimeout(r,ms)),R=[],q=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}},cr=(a,b)=>Math.max(0,Math.min(a.r,b.r)-Math.max(a.l,b.l))*Math.max(0,Math.min(a.b,b.b)-Math.max(a.t,b.t)),G=KS.map(k=>[k]).concat([['san','que'],['env','mie'],['pre','der'],['atu','cie'],['que','san','env'],['pre','san','que','env']]);let tot=0;const Z0=D.z.slice(),TX={},TS={};
         for(const tab of ['trinchera','ruinas','cementerio']){D.tab=tab;for(const nz of tab==='trinchera'?[1,3,6]:[3,6])for(const di of [0,1,2]){D.z=Z0.slice(0,nz);D.z.forEach(z=>z.dist=di);for(const nom of ['Kaminski','Dupree','Sánchez']){const u=D.u.find(u=>u.n===nom);D.i=D.ord.indexOf(u.id);G.forEach(()=>0);let pri=1;for(const e of G){if(tab!=='trinchera'&&e.length>2)continue;u.est={};e.forEach(k=>u.est[k]={t:0,cd:12});if(u.est.san)u.est.san=1;DADOS.pinta();await w(pri?620:6);pri=0;const el=document.querySelector('.ba .ds'),f=q(el),yo=q(document.querySelector('.ba .yo')),or=document.querySelector('.ba .or'),rd=document.querySelector('.ddP .rd');tot++;if((nom==='Sánchez')!==!!or)R.push([nom,'órdenes',!!or]);const otra=(or?cr(f,q(or)):0)+(rd?cr(f,q(rd)):0);if(tab==='trinchera'&&nz===1&&nom!=='Kaminski')(nom==='Dupree'?TX:TS)[e.join('+')]=el.textContent;
           const t=[...document.querySelectorAll('.ddC')].map(c=>{const p=q(c);return [c.dataset.id,+(cr(f,p)/Math.max(1,(p.r-p.l)*(p.b-p.t))).toFixed(3)]}).filter(x=>x[1]>(nom==='Sánchez'&&tab!=='trinchera'&&nz>5&&di<2?.165:.012));
           if(!el.textContent||t.length||f.l<0||f.t<0||f.r>innerWidth||f.b>innerHeight||el.scrollHeight>el.clientHeight+1||el.scrollWidth>el.clientWidth+1||cr(f,yo)>40||otra>2)R.push([tab,nz,di,nom,e.join('+'),Object.values(f).map(Math.round),t,Math.round(otra)])}u.est={}}}}
         D.z=Z0;D.tab='trinchera';DADOS.pinta();return {R,tot,TX,TS,EST:DD_EST}}""",KS)
        chk(f'{n}: la franja de los estados en {r["tot"]} casos (los 14 estados, solos y juntos; de uno a seis enemigos, en las tres filas): no tapa ninguna carta, ni las órdenes de Sánchez, ni la ronda; cabe y no se sale',not r['R'],[len(r['R']),r['R'][:8]])
        if n=='compu':
            chk('con un solo estado dice todo lo que decía',all(r['TX'][k]==f"{r['EST'][k][0]}. {r['EST'][k][1]}" for k in KS),r['TX']);chk('con dos o más, un renglón corto por cada uno',all(all(r['EST'][k][0]+'.' in t for k in e.split('+')) for e,t in r['TX'].items() if '+' in e) and '−1d4 PG' in r['TX']['san+que'],r['TX']);chk('la de Sánchez va arriba, siempre con el texto corto',all(r['TS'][k].startswith(r['EST'][k][0]+'. ') and len(r['TS'][k])<70 for k in KS) and '−1d4 PG' in r['TS']['san'],r['TS'])
            q=await g.evaluate("""async()=>{const D=DADOS.D,w=ms=>new Promise(r=>setTimeout(r,ms)),u=D.u.find(u=>u.n==='Sánchez'),R=[];D.i=D.ord.indexOf(u.id);u.est={san:1,que:{t:0,cd:12}};for(const f of [()=>{},()=>{D.medio={n:2}},()=>{D.naves=2},()=>{D.suelo=1}]){f();DADOS.pinta();await w(60);const a=document.querySelector('.ddP .rd').getBoundingClientRect(),b=document.querySelector('.ba .ds').getBoundingClientRect(),o=document.querySelector('.ba .or').getBoundingClientRect();R.push([document.querySelectorAll('.rd .lf').length,Math.round(b.top-a.bottom),Math.round(o.top-b.bottom)])}D.medio=null;D.naves=0;D.suelo=0;u.est={};DADOS.pinta();await w(60);return R}""");chk('si RONDA trae avisos debajo (LUZ DE MEDIODÍA, ATAQUES AL DOBLE, AL SUELO), la de Sánchez se recorre y no los tapa, ni llega a sus órdenes',[x[0] for x in q]==[0,1,2,3] and all(6<=x[1]<=26 and x[2]>10 for x in q),q)
            q=await g.evaluate("""async()=>{const D=DADOS.D,w=ms=>new Promise(r=>setTimeout(r,ms)),u=D.u.find(u=>u.n==='Dupree');D.i=D.ord.indexOf(u.id);u.est={san:1};u.acc=0;D.sel=null;DADOS.pinta();await w(200);const a=document.querySelector('.ba .ds').textContent;const x=[...document.querySelectorAll('.ddP .ba .bs [data-dd]')][0];if(x)x.click();await w(300);const b=D.sel?document.querySelector('.ba .ds').textContent:'x';D.sel=null;u.est={};DADOS.pinta();await w(200);return [!!a,b,document.querySelector('.ba .ds').textContent]}""");chk('al escoger un ataque la franja se quita, y sin estados no sale',q[0] and not q[1] and not q[2],q)
        chk(f'{n}: sin errores de página con la franja',not E,E);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.207 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=207)
    chk('dados-pasos.js se carga después de los momentos y los estados',0<ix.find('src="dados-momentos.js"')<ix.find('src="dados-estados.js"')<ix.find('src="dados-pasos.js"'))
    chk('los dibujos nuevos van sin comprimir',all(sinperdida(JUEGO+'/fx/est/'+f) for f in('gas-mostaza.webp','tajo-largo.webp')))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await pasos(b)
        if '2' in PARTE:await casos(b)
        if '3' in PARTE:await cuatro(b)
        if '4' in PARTE:await franja(b)
        await b.close()
    print(f'\n{len(OK)} ok · {len(MAL)} MAL');[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
