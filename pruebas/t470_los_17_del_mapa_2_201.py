# t470 · v0.99.201 · LOS 17 DEL MAPA 2 QUE SE ASOMAN AL MAPA 1 TAMBIÉN SE SALEN DE SU CARTA. Raúl, 29-dic 01:43: «y también a los 17 que dices que se asoman, igual sigue con esos».
#   Corredor, Artillero blindado, Emboscador, Paracaidista, Comando, Sargento, Experimento, Adiestrador, Camillero, Alambrado, Oficial, Carroñero, Pagador, Cortacables, Ladrón de botas, Usurero y Furriel: 48 ataques. Y el que le faltaba al Francotirador.
#   1) cada ataque, pedido por su nombre, tiene su coreografía: su carta se esconde, él sale, le llega a cada blanco que le toca y al terminar todo queda como estaba;
#   2) los golpes normales, si fallan o se los paran, ni marcan ni mueven al blanco;
#   3) en la pelea hacen lo mismo de siempre: es solo dibujo y sonido. Los apoyos (dar la orden, esconderse, levantar, repartir cascos y cortar la línea) también se actúan y hacen lo suyo;
#   4) si se cierra a medias no deja nada; con menos movimiento o sin las piezas, atacan como siempre;
#   5) a NINGÚN enemigo que pueda salir en el mapa 1 le falta un ataque por actuar, tampoco a los que se asoman del 2.
# Corre contra :8766 (o el puerto que se le pase). t470 … <puerto> <parte>: 1 = coreografías, 2 = pelea; sin parte, las dos.
# v0.99.207: si el tiro de regreso lo mata, su caída (sin nombre) no cuenta como ataque; y al que le dan la orden no le sale un 1 natural.
# v0.99.204: con parry el enemigo ya viene en camino («si») y, si se lo paran, ahí mismo cambia a «para»; al que dispara le rebota la bala.
import asyncio,os,re,sys,struct
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '12'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
TODOS=['Sánchez','Dupree','Luján','Kaminski','El Viejo','Miller'];FR=['Sánchez','Dupree','Luján'];DOS=['Dupree','Luján']
COR,ART,EMB,PAR,COM,SAR,EXP,ADI,CAM,ALA,OFI,CRR,PAG,CBL,LAD,USU,FUR,FRA='Corredor','Artillero blindado','Emboscador','Paracaidista infectado','Comando infectado','Sargento infectado','Experimento fugado','Adiestrador','Camillero infectado','Alambrado','Oficial infectado','Carroñero','Pagador','Cortacables','Ladrón de botas','Usurero','Furriel infectado','Francotirador infectado'
SINDA={'Fuego de contención','Embargo','Te tiene en la mira'}      # no quitan vida: uno los deja lentos, otro les embarga lo suyo y el del Francotirador nada más lo marca
# grupo de pelea → quién, su ataque, clase, tipo (b normal · s especial · g apoyo), a quiénes
G=[([COR,ART,EMB,PAR],[(COR,'Embestida','golpe','b',1),(COR,'Dentellada al paso','mordida','b',1),(ART,'Culatazo','golpe','b',1),(ART,'Ráfaga de MG 42','bala','s',DOS),(ART,'Fuego de contención','bala','s',FR),(EMB,'Cuchillo de trinchera','filo','b',1),(EMB,'Se pierde en el humo','oculta','g','yo'),(PAR,'Navaja de salto','filo','b',1),(PAR,'Cuerdas del paracaídas','golpe','b',1),(PAR,'Cae encima','golpe','s',1)]),
   ([COM,SAR,EXP,ADI],[(COM,'Puñal','filo','b',1),(COM,'Sten con silenciador','bala','b',1),(COM,'Garrote por la espalda','golpe','s',1),(SAR,'Bastonazo','golpe','b',1),(SAR,'¡Tú, ataca!','orden','g','otro'),(SAR,'Grito de instrucción','psíquico','s',FR),(EXP,'Garra','filo','b',1),(EXP,'Tentáculo','golpe','b',1),(EXP,'Desgarrar','filo','s',1),(ADI,'Correa con púas','filo','b',1),(ADI,'Silbato','psíquico','s',1),(ADI,'¡Muérdelo!','orden','g','otro')]),
   ([CAM,ALA,OFI,CRR],[(CAM,'Barra de camilla','golpe','b',1),(CAM,'Lo levanta','levanta','g','yo'),(CAM,'Lo amarra a la camilla','golpe','s',1),(ALA,'Abrazo de púas','filo','b',1),(ALA,'Látigo de alambre','filo','s',DOS),(OFI,'Luger','bala','b',1),(OFI,'Sable','filo','b',1),(OFI,'Orden de fuego','orden','g','otro'),(OFI,'Sentencia','psíquico','s',1),(OFI,'Los fusilo a todos','psíquico','s',TODOS),(CRR,'Picotazo','mordida','b',1),(CRR,'A los ojos','mordida','s',1)]),
   ([PAG,CBL,LAD,USU],[(PAG,'Caja fuerte','golpe','b',1),(PAG,'Te cobra la paga','necrótico','s',1),(PAG,'Lluvia de monedas','filo','s',FR),(CBL,'Pinzas','filo','b',1),(CBL,'Alambre al cuello','filo','s',1),(CBL,'Corta la línea','corta','g','yo'),(LAD,'Tirón','golpe','b',1),(LAD,'Te deja descalzo','golpe','s',1),(USU,'Pluma envenenada','veneno','b',1),(USU,'Interés','necrótico','s',1),(USU,'Embargo','psíquico','s',DOS)]),
   ([FUR,COR],[(FUR,'Casco volador','golpe','b',1),(FUR,'Reparte cascos','blinda','g','yo'),(FUR,'Caja de granadas','expl','s',FR)]),
   ([FRA,COR],[(FRA,'Te tiene en la mira','psíquico','s',1)])]   # al Francotirador nada más le faltaba este
SOLO=os.environ.get('SOLO')            # SOLO='Corredor,Usurero': nada más los grupos donde salen
if SOLO:G=[g for g in G if set(SOLO.split(','))&set(g[0])]
NUEVOS={'corredor','artillero','emboscador','paracaidista','comando','sargento','experimento','adiestrador','camillero','alambrado','oficial','carronero','pagador','cortacables','ladron','usurero','furriel'}
PON="""([ix,di,F])=>{const D=DADOS.D;if(!window.__Z){__Z=D.z.slice();__O=D.ord.slice()}D.z=ix.map(i=>__Z[i]);D.ord=__O.filter(i=>D.u.some(u=>u.id===i)||D.z.some(z=>z.id===i));D.z.forEach((z,i)=>{z.dist=di[i];z.est={};z.hp=z.max;z.oc=0;z.lev=0});D.muertos=[];D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0});D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n==='Kaminski').id);document.querySelectorAll('.ddC.z').forEach(e=>{if(!D.z.some(z=>z.id===+e.dataset.id))e.remove()});DADOS.pinta()}"""
# un ataque con el reloj a mano. En cada instante: cuánto mide la figura contra su carta, qué hay pintado aparte y qué cae sobre cada blanco
GOLPE="""async([nz,L,modo,tp,nom,T])=>{const D=DADOS.D,z=D.z.find(z=>z.n===nz),U=L==='yo'?[z]:L==='otro'?[D.z.find(q=>q!==z)]:L.map(n=>D.u.find(u=>u.n===n)),q=i=>document.querySelector(`.ddC[data-id="${i}"]`),e=q(z.id),me=U[Math.floor((U.length-1)/2)],bl=U.map(u=>q(u.id)),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),o={pega:0,fin:0,son:[],L:[]};
 const R=bl.map(b=>b.getBoundingClientRect()),g=DSALTO.golpe({id:z.id,carta:e,blanco:q(me.id),blancos:bl,capa:document.querySelector('.ddP'),img:z.img,tp,nom,vel:1,modo,zumba:()=>o.son.push(['zumba',t]),suena:(n,r,v)=>o.son.push([n,t])});o.PEGA=g.PEGA;o.CASA=g.CASA;o.propio=g.propio;g.pega.then(()=>{o.pega=o.pega||t;try{const b=g.boca&&g.boca();if(b){const R0=document.querySelector('.ddP').getBoundingClientRect(),Y=document.querySelector('.salY').getBoundingClientRect();o.boca=[b.x+R0.left,b.y+R0.top,Y.left,Y.top,Y.width,Y.height]}}catch(e){o.boca=String(e)}});g.fin.then(()=>o.fin=t);
 const ve=x=>+getComputedStyle(x).opacity>.05,pisa=(r,B)=>Math.min(r.right,B.right)-Math.max(r.left,B.left)>5&&Math.min(r.bottom,B.bottom)-Math.max(r.top,B.top)>5;
 const tinta=(S,B)=>[...S.querySelectorAll('canvas')].reduce((n,c)=>{const C=c.getBoundingClientRect(),k=c.width/C.width,x=Math.round((B.left-C.left)*k),y=Math.round((B.top-C.top)*k),w=Math.round(B.width*k),h=Math.round(B.height*k);const d=c.getContext('2d').getImageData(x,y,w,h).data;let a=0;for(let i=3;i<d.length;i+=16)if(d[i]>60)a++;return n+a/(d.length/16)},0);
 for(t of [...new Set([0,.42*g.PEGA,.72*g.PEGA,.95*g.PEGA].concat(T||[]).filter(x=>x<g.PEGA-10).concat([g.PEGA+8,g.PEGA+70,g.PEGA+200]))]){await r2();const S=document.querySelector('.salC');if(!S){o.L.push({t,no:1});continue}const K=S.querySelector('.salK').getBoundingClientRect(),P=[...S.querySelectorAll('.salY img')].map(i=>i.getBoundingClientRect()),X=[...S.querySelectorAll('.salT')].filter(ve).map(i=>[i.src.split('/').pop().replace('.webp',''),i.getBoundingClientRect()]),J=[...S.children].filter(c=>c.tagName==='DIV'&&c.querySelector(':scope>img')&&ve(c)).map(c=>c.getBoundingClientRect()),M=[...S.querySelectorAll('.salM:not(.salA),.salX:not(.salA)')].filter(s=>ve(s)&&[...s.querySelectorAll('path')].some(ve));
  o.L.push({t,op:getComputedStyle(e).opacity,fuera:Math.max(...P.map(r=>Math.max(K.left-r.left,r.right-K.right,K.top-r.top)))/K.width,cosas:[...new Set(X.map(x=>x[0]))],n:X.length,llega:R.map(B=>P.some(r=>pisa(r,B))||X.some(x=>pisa(x[1],B))||J.some(r=>pisa(r,B))||tinta(S,B)>.004),marca:M.length,mueve:bl.map(b=>b.getAnimations().filter(a=>a.playState==='running'&&!a.animationName&&!a.transitionProperty).length)})}
 t=99999;await r2();await new Promise(r=>setTimeout(r,60));o.queda=document.querySelectorAll('.salC').length;o.op=getComputedStyle(e).opacity;o.act=Object.keys(DSALTO.ACT).length;DSALTO.reloj=re;bl.forEach(b=>b.getAnimations().forEach(a=>{if(!a.animationName&&!a.transitionProperty)a.cancel()}));return o}"""
# un ataque de verdad en la pelea
PEGA="""async([nz,q,f,un,par])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un),ot=D.z.find(x=>x!==z);D.corta=0;D.u.forEach(u=>{u.hp=u.max;u.est={};u.oculto=0});D.z.forEach(z=>{z.est={};z.oc=0;z.hp=z.max});const h=z.f.hab.find(h=>h.n===q),a=z.f.atq.find(a=>a.n===q);if(h&&h.g==='cura')ot.hp=Math.round(ot.max*.3);
 let mu=null;if(h&&h.g==='levanta'){mu=ot;mu.hp=0;mu.lev=0;D.muertos=[mu.id];DADOS.pinta();await new Promise(r=>setTimeout(r,200))}const di=D.z.map(z=>z.dist),h0=ot.hp;__L.length=0;if(f)DADOS.forza(f);if(par){DADOS.refl=1;A.parBot=()=>0}let vio=0,ma=0;const iv=setInterval(()=>{const s=document.querySelector('.salC');if(s){vio++;const e=document.querySelector(`.ddC[data-id="${__L[0]?__L[0].id:z.id}"]`);if(__L.length===1&&e&&getComputedStyle(e).opacity!=='0')ma++}},12);
 const mr=Math.random;if(h&&!h.g)Math.random=()=>.3+.69*mr();const er=await (h?(h.g?A.apoyaZ(z,h):A.areaZ(z,h)):A.pega(z,a,{u,re:1})).then(()=>0,e=>String(e));Math.random=mr;if(par){A.parBot=null;DADOS.refl=0}const para=mu?document.querySelector(`.ddC[data-id="${mu.id}"]`):null;await new Promise(r=>setTimeout(r,2300));clearInterval(iv);
 return {L:__L.filter(q=>q.nom).map(q=>[q.nom,q.modo,q.tp,(q.blancos||[]).length]),h:u.max-u.hp,co:D.corta||0,cuantos:D.u.filter(u=>u.hp<u.max).length,cura:ot.hp-h0,oc:z.oc,bl:D.z.filter(q=>q.bl===z.id).length,vivo:mu?mu.hp:0,esta:para?1:0,avanzo:D.z.some((z,i)=>z.dist<di[i]),vio,ma,queda:document.querySelectorAll('.salC').length,op:[...document.querySelectorAll('.ddC')].filter(e=>getComputedStyle(e).opacity==='0').length,er}}"""
async def abre(b,vp,**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[L])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(400)
async def listos(g):
    for _ in range(100):
        if await g.evaluate("DADOS.D.z.every(z=>DSALTO.listo(z.img))"):return
        await g.wait_for_timeout(100)
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
async def coreo(b):
    for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
        for Q,AT in G:
            c,g,E=await abre(b,vp);await pelea(g,Q);ev=g.evaluate;w=g.wait_for_timeout;await listos(g);O=await ev("DADOS.D.z.map(z=>z.n)")
            for n,na,tp,ti,a in AT:
                ac=O.index(next(x for x in O if x!=n))
                for lado in((('der','izq') if nom=='pantalla' else ('der',)) if a==1 else ('',)):
                    pone,un=([ac,O.index(n)],['Sánchez']) if lado=='izq' else ([O.index(n),ac],['Luján'] if a==1 else a)
                    await ev(PON,[pone,[1,1] if ti=='g' else [0,0],FR]);await w(520);await g.wait_for_function("!document.querySelector('.salC')");r=await ev(GOLPE,[n,un,'si',tp,na,[920,1000,1080,1160,1260,1340,1420,1500,1580,1660] if tp=='bala' and ti=='s' else []]);L=r['L'];Z=[x for x in L[-3:] if not x.get('no')]
                    chk(f"{nom}: {n} · «{na}»{' a su izquierda' if lado=='izq' else ''} · su carta se esconde, él se sale y al terminar todo queda como estaba",all(x.get('op')=='0' for x in L if not x.get('no')) and L[0]['fuera']<.12 and max(x['fuera'] for x in L if not x.get('no'))>(.05 if na in('Se pierde en el humo',) else .12) and r['PEGA']<=r['pega']<=r['PEGA']+20 and r['fin']>r['CASA'] and r['queda']==0 and r['op']=='1' and r['act']==0,r)
                    if tp=='bala' and ti=='b':chk(f"{nom}: {n} · «{na}»{' a su izquierda' if lado=='izq' else ''} · dice de dónde sale la bala",isinstance(r.get('boca'),list),r.get('boca'))
                    elif tp=='expl':chk(f"{nom}: {n} · «{na}» · lo que avienta cae sobre ellos antes de que truene",any(x['llega'][(len(un)-1)//2] and x['n']>0 for x in L if not x.get('no') and .7*r['PEGA']<x['t']<r['PEGA']),L)
                    elif tp=='bala':chk(f"{nom}: {n} · «{na}» · dispara él mismo: sus balas les llegan a los %d y los mueven"%len(un),r.get('boca') is None and all(any(x['mueve'][i]>0 for x in L if not x.get('no')) and any(x['llega'][i] for x in L if not x.get('no')) for i in range(len(un))),L)
                    elif ti!='g':chk(f"{nom}: {n} · «{na}»{' a su izquierda' if lado=='izq' else ''} · le llega a {'su blanco' if a==1 else 'cada uno de los %d'%len(a)} y lo mueve",len(Z)==3 and all(any(x['llega'][i] for x in Z) and any(x['mueve'][i]>0 for x in Z) for i in range(len(un))),Z)
                    if ti!='b':chk(f"{nom}: {n} · «{na}» trae su propio sonido",any(q[0]!='zumba' for q in r['son']),r['son'])
                if ti=='b' and nom=='pantalla':
                    for mo in('falla','para'):
                        r=await ev(GOLPE,[n,['Dupree'],mo,tp,na,[]]);chk(f"{n} · «{na}» y {'falla' if mo=='falla' else 'se lo paran'} · no le deja marca ni lo mueve",not any(x.get('marca') or any(x.get('mueve',[0])) for x in r['L']) and r['queda']==0 and r['op']=='1',r)
            chk(f'{nom}: sin errores de página con {", ".join(Q)}',not E,E);await c.close()
async def enpelea(b):
    for Q,AT in G:
        c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,Q);ev=g.evaluate;w=g.wait_for_timeout;await listos(g);O=await ev("DADOS.D.z.map(z=>z.n)");await ev("()=>{window.__L=[];window.__g0=DSALTO.golpe;DSALTO.golpe=q=>{__L.push(q);return __g0(q)}}")
        for n,na,tp,ti,a in AT:
            ac=O.index(next(x for x in O if x!=n));await ev(PON,[[O.index(n),ac],[0,0],FR]);await w(600)
            if ti=='b':
                r=[await ev(PEGA,[n,na,f,'Dupree',0]) for f in([15],[2])]+[await ev(PEGA,[n,na,[15],'Dupree',1])]
                chk(f'en la pelea: {n} · «{na}» · si le da quita vida, si falla no, y con parry exacto tampoco; siempre se ve y no queda nada colgado',[[q[:2] for q in x['L']] for x in r]==[[[na,'si']],[[na,'falla']],[[na,'si']] if tp=='bala' else [[na,'si'],[na,'para']]] and r[0]['h']>0 and r[1]['h']==r[2]['h']==0 and all(x['vio']>3 and x['ma']==0 and x['queda']==0 and x['op']==0 and not x['er'] for x in r),r)
            else:
                r=await ev(PEGA,[n,na,[15] if tp=='orden' else None,'Dupree',0]);cu=1 if a==1 else len(a) if isinstance(a,list) else 0;L=r['L']
                hizo={'cura':r['cura']>0,'orden':len(L)==2,'levanta':r['vivo']>0 and r['esta']==1,'oculta':r['oc']==1,'avanza':r['avanzo'],'blinda':r['bl']>=1,'corta':r['co']==1}.get(tp,r['cuantos']==(0 if na in SINDA else cu))
                chk(f"en la pelea: {n} · «{na}» se actúa y {'hace lo suyo' if ti=='g' or na in SINDA else 'hace su daño a %d'%cu}",len(L)==(2 if tp=='orden' else 1) and L[0][:3]==[na,'si',tp] and (ti=='g' or L[0][3]==cu) and hizo and r['vio']>3 and r['ma']==0 and r['queda']==0 and r['op']==0 and not r['er'],r)
        chk(f'en la pelea: sin errores de página con {", ".join(Q)}',not E,E);await c.close()
    c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,[COR,SAR,OFI,USU]);await g.wait_for_function("!document.querySelector('.salC')")
    r=await g.evaluate("""()=>{window.__L=[];const g0=DSALTO.golpe;DSALTO.golpe=q=>{__L.push(q);return g0(q)};DADOS._.sim(true);for(let i=0;i<3;i++)DADOS.empieza(['Corredor','Oficial infectado','Usurero','Cortacables']);DADOS._.sim(false);DSALTO.golpe=g0;return [__L.length,document.querySelectorAll('.salC').length]}""");chk('en las cuentas simuladas nadie se dibuja',r==[0,0],r);await c.close()
    c,g,E=await abre(b,dict(width=1280,height=720));V={}
    for Q,AT in G:
        for n,na,tp,ti,a in [x for x in AT if x[1] in('Ráfaga de MG 42','Cae encima','Garrote por la espalda','Grito de instrucción','Desgarrar','Silbato','Lo amarra a la camilla','Látigo de alambre','Sentencia','Los fusilo a todos','A los ojos','Te cobra la paga','Lluvia de monedas','Alambre al cuello','Corta la línea','Te deja descalzo','Interés','Embargo','Caja de granadas')]:
            await pelea(g,[n,'Caminante']);await g.evaluate("async()=>{await Promise.all(DADOS.D.z.map(z=>DSALTO.trae(z.img)));DADOS.D.z.forEach(z=>z.dist=0);DADOS.D.z[1].hp=9}")
            V[na]=await g.evaluate("""async([n,q])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===n),h=z.f.hab.find(h=>h.n===q);const p=(h.g?A.apoyaZ(z,h):A.areaZ(z,h)).then(()=>'bien',e=>'E '+e);let v=0;for(let i=0;i<400&&!v;i++){await new Promise(r=>setTimeout(r,15));v=!!document.querySelector('.salC')}await new Promise(r=>setTimeout(r,430));DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),4500))]);await new Promise(r=>setTimeout(r,300));return [v,x,document.querySelectorAll('.salC').length,Object.keys(DSALTO.ACT).length]}""",[n,na])
    chk('si se cierra la pelea a medio ataque, nadie deja nada colgado ni truena',all(v==[True,'bien',0,0] for v in V.values()) and not E,[V,E]);await c.close()
    for nom,k,corta in(('menos movimiento',dict(reduced_motion='reduce'),0),('sin las piezas',{},1)):
        c,g,E=await abre(b,dict(width=1280,height=720),**k);R={}
        if corta:await g.route('**/fx/salto/**',lambda r:r.abort())
        for Q,AT in G:
            await pelea(g,Q);await g.evaluate("window.__L=[];window.__Z=null;0");O=await g.evaluate("DADOS.D.z.map(z=>z.n)")
            for n,na,tp,ti,a in AT:
                if ti=='b' or tp in('blinda','oculta','corta') or na in('Cae encima','Grito de instrucción','Los fusilo a todos'):
                    await g.evaluate(PON,[[O.index(n),O.index(next(x for x in O if x!=n))],[0,0],FR]);R[na]=await g.evaluate(PEGA,[n,na,[15],'Dupree',0])
        chk(f'{nom}: atacan y se ayudan con la animación de siempre, y hacen lo suyo',all(x['vio']==0 and (x['h']>0 or x['cura']>0 or x['cuantos']>0 or x['oc'] or x['vivo']>0 or x['bl'] or x['co']) and not x['er'] for x in R.values()) and not E,[{k:v for k,v in R.items() if v['vio'] or v['er'] or not(v['h']>0 or v['cura']>0 or v['cuantos']>0 or v['oc'] or v['vivo']>0 or v['bl'] or v['co'])},E]);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.201 o posterior y el juego carga las diecisiete nuevas después de las de antes',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=201 and 'src="dados-salto-tropa3.js"' in ix and ix.index('src="dados-salto-tropa2.js"')<ix.index('src="dados-salto-tropa3.js"'))
    j=open(JUEGO+'/dados-salto-tropa3.js',encoding='utf8').read();PIDE=set();PZ={}
    j=j.replace("'z-corredor.jpg':{n:'corredor',","'z-corredor.jpg':F('corredor',").replace("ex:['polvo','fx/fx-golpe-expl.webp'],co:","},['polvo'],co:")
    for l in re.findall(r"^'z-[^']+':F\('.*$",j,re.M):
        n=re.match(r"'[^']+':F\('([a-z]+)'",l).group(1);PZ[n]=re.findall(r"\['([a-z0-9-]+)',(?:\[|null|SI\.)",l);PIDE|={n+'-sombra',n+'-fondo'}|{n+'-'+p for p in PZ[n]};x=re.search(r"\},\[([^\]]*)\]",l);PIDE|={q for q in re.findall(r"'([^']+)'",x.group(1)) if '/' not in q} if x else set();PIDE|={n+'-fondo2'} if 'fo2:1' in l else set();PIDE|={n+'-frente'} if "fija:'frente'" in l else set()
    PIDE|={'polvo'};HAY={f[:-5] for f in os.listdir(JUEGO+'/fx/salto') if f.endswith('.webp')};MIO={h for h in HAY if h.split('-')[0] in NUEVOS}
    chk('están los diecisiete enemigos nuevos con todas sus piezas y no sobra ninguna suya',set(PZ)==NUEVOS and PIDE<=HAY and MIO<=PIDE,[sorted(NUEVOS-set(PZ)),sorted(PIDE-HAY),sorted(MIO-PIDE)]);chk('ninguna va comprimida con pérdida',all(sinperdida(f'{JUEGO}/fx/salto/{x}.webp') for x in PIDE&HAY),[x for x in PIDE&HAY if not sinperdida(f'{JUEGO}/fx/salto/{x}.webp')])
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c,g,E=await abre(b,dict(width=1280,height=720));await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
        r=await g.evaluate("""(N)=>N.map(n=>{const z=DD_Z.find(z=>z.n===n),f=DSALTO.FIG[z&&z.img];if(!z)return [n,['no existe']];return [n,z.atq.concat(z.hab).filter(a=>!(f&&(f.co[a.n]||f.co[a.g||a.t]))).map(a=>a.n)]}).filter(x=>x[1].length)""",sorted({x[0] for _,A in G for x in A}));chk('a ninguno de los que se asoman del mapa 2 le falta un ataque por actuar',r==[],r);await c.close()
        if '1' in PARTE:await coreo(b)
        if '2' in PARTE:await enpelea(b)
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
