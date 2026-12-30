# t464 · v0.99.195 · LOS QUE NO USAN LAS GARRAS TAMBIÉN SE SALEN DE SU CARTA. Raúl, 28-dic 16:05:
# «con enemigos que no usan las garras para ver cómo se verían los demás ataques de ellos».
#   Una clase de ataque por enemigo: Perro infectado (mordida), Enterrador (palazo), Francotirador infectado (disparo), Corneta (cornetazo) y Gaseado (escupitajo).
#   1) cada quien sale de su carta, le da a su blanco (de los dos lados), y al terminar todo queda como estaba; si falla o se lo paran no deja marca ni mueve al blanco;
#   2) la bala sale de la boca del fusil y el fusil apunta al blanco; la corneta suena cuando sopla, no antes;
#   3) sus ataques especiales de la misma clase también; los demás enemigos y los ataques que no saben, como siempre;
#   4) es solo dibujo: ni una regla ni un número cambia.
# Corre contra :8766 (o el puerto que se le pase).
# v0.99.204: con parry el enemigo ya viene en camino («si») y, si se lo paran, ahí mismo cambia a «para»; al que dispara le rebota la bala.
import asyncio,os,re,sys,struct
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.path.join(AQUI,'..')
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
E5=['Perro infectado','Enterrador','Francotirador infectado','Corneta','Gaseado']
NOM={'Perro infectado':'el Perro muerde','Enterrador':'el Enterrador da el palazo','Francotirador infectado':'el Francotirador dispara','Corneta':'el Corneta toca','Gaseado':'el Gaseado escupe'}
FR=['Sánchez','Dupree','Luján']
# deja en el campo solo a estos (índices), cada uno en su fila
PON="""([ix,di,F])=>{const D=DADOS.D;if(!window.__Z){__Z=D.z.slice();__O=D.ord.slice()}D.z=ix.map(i=>__Z[i]);D.ord=__O.filter(i=>D.u.some(u=>u.id===i)||D.z.some(z=>z.id===i));D.z.forEach((z,i)=>{z.dist=di[i];z.est={};z.hp=z.max});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0});D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n==='Kaminski').id);document.querySelectorAll('.ddC.z').forEach(e=>{if(!D.z.some(z=>z.id===+e.dataset.id))e.remove()});DADOS.pinta()}"""
# un golpe con el reloj a mano; mide lo que se ve en cada instante. sw(selector) = lo que esté pintado de verdad
GOLPE="""async([nz,un,modo,tp,T])=>{const D=DADOS.D,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un),q=i=>document.querySelector(`.ddC[data-id="${i}"]`),e=q(z.id),b=q(u.id),re=DSALTO.reloj;let t=0,sono=-1;DSALTO.reloj=()=>t;const r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),o={pega:0,fin:0,L:[]};
 const B=b.getBoundingClientRect(),A=e.getBoundingClientRect(),g=DSALTO.golpe({id:z.id,carta:e,blanco:b,capa:document.querySelector('.ddP'),img:z.img,tp,vel:1,modo,zumba:()=>{sono=t}});o.PEGA=g.PEGA;o.CASA=g.CASA;o.propio=g.propio;g.pega.then(()=>o.pega=o.pega||t);g.fin.then(()=>o.fin=t);
 const ve=x=>+getComputedStyle(x).opacity>.05,cho=r=>Math.min(r.right,B.right)-Math.max(r.left,B.left)>6&&Math.min(r.bottom,B.bottom)-Math.max(r.top,B.top)>6,ce=r=>[(r.left+r.right)/2,(r.top+r.bottom)/2],den=p=>p[0]>B.left&&p[0]<B.right&&p[1]>B.top&&p[1]<B.bottom;
 for(t of T.filter(x=>x<g.PEGA-10).concat([g.PEGA+8,g.PEGA+60])){await r2();const S=document.querySelector('.salC');if(!S){o.L.push({t,no:1});continue}const K=S.querySelector('.salK').getBoundingClientRect(),im=[...S.querySelectorAll('.salY img')],P=im.map(i=>i.getBoundingClientRect()),X=n=>[...S.querySelectorAll('.salT')].filter(i=>i.src.includes(n)&&ve(i)).map(i=>i.getBoundingClientRect()),J=S.querySelector('.salJ');
  o.L.push({t,op:getComputedStyle(e).opacity,alto:+(Math.max(...P.map(r=>r.height))/K.height).toFixed(2),toca:P.some(cho),ondas:X('onda').length,ondaDa:X('onda').some(r=>den(ce(r))),mancha:X('mancha').map(ce).map(den),vapor:X('vapor').length,chorro:!!J&&ve(J),marca:[...S.querySelectorAll('.salM:not(.salA)')].some(s=>[...s.children].some(ve)),mueve:b.getAnimations().filter(a=>a.playState==='running'&&!a.animationName&&!a.transitionProperty).length})}
 const bo=g.boca();if(bo){const f=DSALTO.FIG[z.img];o.boca=[bo.x,bo.y];o.ang=Math.abs(Math.atan2(B.top+B.height*.4-bo.y,B.left+B.width/2-bo.x))*180/Math.PI}
 t=99999;await r2();await new Promise(r=>setTimeout(r,60));o.queda=document.querySelectorAll('.salC').length;o.op=getComputedStyle(e).opacity;o.act=Object.keys(DSALTO.ACT).length;o.sono=sono;o.lado=Math.sign(B.left+B.width/2-A.left-A.width/2);DSALTO.reloj=re;b.getAnimations().forEach(a=>{if(!a.animationName&&!a.transitionProperty)a.cancel()});return o}"""
# un ataque de verdad en la pelea: a = índice del ataque, o su especial si esp
PEGA="""async([nz,esp,f,un,par])=>{const D=DADOS.D,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un);D.u.forEach(u=>{u.hp=u.max;u.est={};u.oculto=0});z.hp=z.max;z.est={};__L.length=0;if(f)DADOS.forza(f);if(par){DADOS.refl=1;DADOS._.parBot=()=>0}let vio=0,ma=0,tra=null;const e=document.querySelector(`.ddC[data-id="${z.id}"]`),iv=setInterval(()=>{const s=document.querySelector('.salC');if(s){vio++;if(getComputedStyle(e).opacity!=='0')ma++}const k=document.querySelector('.ddTr');if(k&&!tra)tra=[parseFloat(k.style.left),parseFloat(k.style.top)]},12);
 const er=await (esp?DADOS._.areaZ(z,z.f.hab.find(h=>h.n===esp)):DADOS._.pega(z,z.f.atq[0],{u,re:1})).then(()=>0,e=>String(e));if(par){DADOS._.parBot=null;DADOS.refl=0}await new Promise(r=>setTimeout(r,1500));clearInterval(iv);const S=q=>q.map(u=>u.max-u.hp);
 return {L:__L.map(q=>q.modo),boca:__L.length&&__L[0].boca,tra,h:u.max-u.hp,to:S(D.u).reduce((a,b)=>a+b,0),est:D.u.map(u=>Object.keys(u.est)).flat(),vio,ma,queda:document.querySelectorAll('.salC').length,op:getComputedStyle(e).opacity,er}}"""
async def abre(b,vp,**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L,lug='trinchera'):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L,l])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug=l;DADOS.pinta();DADOS.modo(1)}",[L,lug])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(400)
def webp(p):   # (sin pérdida, ancho, alto)
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':
            b=struct.unpack('<I',d[i+9:i+13])[0];return True,(b&0x3fff)+1,((b>>14)&0x3fff)+1
        if t==b'VP8 ':return False,0,0
        i+=8+n+(n&1)
    return False,0,0
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read()
    chk('la versión es la 0.99.195 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=195)
    j=open(JUEGO+'/dados-salto.js',encoding='utf8').read();T={}
    for l in re.findall(r"^'z-[^\n]+$",j,re.M):
        n=re.search(r"n:'([^']+)'",l).group(1);T[n]=[n+'-'+p for p in ['sombra','fondo']+re.findall(r"\['([a-z-]+)'[,\]]",l.split('pz:')[1].split('co:')[0])]+[x for x in re.findall(r"'([^']+)'",(re.search(r"ex:\[([^\]]*)\]",l) or ['',''])[1]) if '/' not in x]
    HAY={f[:-5] for f in os.listdir(JUEGO+'/fx/salto') if f.endswith('.webp')};PIDE={x for v in T.values() for x in v};SUYO={h for h in HAY if h.startswith(tuple(n+'-' for n in T))}
    chk('las piezas de los seis están completas y no sobra ninguna suya',len(T)>=6 and PIDE<=HAY and SUYO<=PIDE,[sorted(PIDE-HAY),sorted(SUYO-PIDE)])
    m={x:webp(f'{JUEGO}/fx/salto/{x}.webp') for x in sorted(HAY)};chk('ninguna va comprimida con pérdida',all(v[0] for v in m.values()),{k:v for k,v in m.items() if not v[0]})
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c,g,E=await abre(b,vp);await pelea(g,E5+['Caminante']);ev=g.evaluate;w=g.wait_for_timeout
            Q=await ev("DADOS.D.z.map(z=>z.n)");I={n:Q.index(n) for n in Q};TI=await ev("Object.fromEntries(DADOS.D.z.map(z=>[z.n,[z.img,z.f.atq[0].t]]))")
            for _ in range(60):
                if await ev("([T])=>Object.values(T).filter(q=>DSALTO.FIG[q[0]]).every(q=>DSALTO.listo(q[0],q[1]))",[TI]):break
                await w(100)
            r=await ev("([T])=>Object.fromEntries(Object.entries(T).map(([n,q])=>[n,DSALTO.listo(q[0],q[1])]))",[TI]);chk(f'{nom}: los cinco saben salirse con su ataque; el Caminante, no',all(r[n] for n in E5) and not r['Caminante'],r)
            for n in E5:
                tp=TI[n][1];fr=n=='Francotirador infectado';ce=0 if n in('Perro infectado','Enterrador') else 2 if fr else 1
                for pone,un,lado in (([I[n],I['Caminante']],'Luján','der'),([I['Caminante'],I[n]],'Sánchez','izq')):
                    if fr and lado=='der':continue        # él siempre está a la derecha: en la torre
                    await ev(PON,[pone,[ce,0] if lado=='der' else [0,ce],FR]);await w(650)
                    r=await ev(GOLPE,[n,un,'si',tp,[0,300,500,710]]);L=r['L'];d=L[-1];a=L[-2]
                    chk(f"{nom}: {NOM[n]} a su {'derecha' if lado=='der' else 'izquierda'} · su carta se esconde mientras, sale más grande que su carta, y al terminar todo queda como estaba",r['lado']==(1 if lado=='der' else -1) and all(x['op']=='0' for x in L) and L[0]['alto']<1.15 and max(x['alto'] for x in L)>(1.1 if fr else 1.2) and r['PEGA']<=r['pega']<=r['PEGA']+20 and r['fin']>r['CASA'] and r['queda']==0 and r['op']=='1' and r['act']==0,r)
                    if n in('Perro infectado','Enterrador'):chk(f'{nom}: {NOM[n]} · al pegar le cae encima a su blanco',a['toca'] and not L[0]['toca'],[L[0],a])
                    if n=='Perro infectado':chk(f'{nom}: {NOM[n]} · le deja los colmillos marcados (y no la marca de siempre)',d['marca'] and r['propio'],d)
                    if n=='Corneta':chk(f'{nom}: {NOM[n]} · las ondas llegan hasta él y lo cimbran; suena al soplar, no antes',a['ondas']>=3 and any(x['ondaDa'] for x in L[-2:]) and d['mueve']>0 and L[2]['ondas']==0 and 600<r['sono']<720,[a,d,r['sono']])
                    if n=='Gaseado':chk(f'{nom}: {NOM[n]} · el chorro sale y la mancha le cae encima (y no la nube de siempre, que la taparía)',r['propio'] and a['chorro'] and d['mancha']==[True] and L[2]['mancha']==[] and not L[2]['chorro'],[L[2],a,d])
                for mo in('falla','para'):
                    r=await ev(GOLPE,[n,'Dupree',mo,tp,[0,500]]);L=r['L']
                    chk(f"{nom}: {NOM[n]} y {'falla' if mo=='falla' else 'se lo paran'} · no le deja marca ni lo mueve",not any(x['marca'] or x['mueve'] for x in L) and (mo=='para' or True not in L[-1]['mancha']) and r['queda']==0 and r['op']=='1',r)
            # el fusil apunta a quien le va a tirar: la línea de la culata a la boca pasa por él
            await ev(PON,[[I['Caminante'],I['Francotirador infectado']],[0,2],FR]);await w(650);O=[]
            for un in('Sánchez','Luján','Miller'):
                O.append(await ev("""async([un])=>{const D=DADOS.D,z=D.z[1],u=D.u.find(u=>u.n===un),q=i=>document.querySelector(`.ddC[data-id="${i}"]`),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const g=DSALTO.golpe({id:z.id,carta:q(z.id),blanco:q(u.id),capa:document.querySelector('.ddP'),img:z.img,tp:'bala',vel:1,modo:'si'});t=880;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
                  const i=[...document.querySelectorAll('.salY img')].find(i=>i.src.includes('fusil')),L=[];for(let x=i;x&&!x.classList.contains('salC');x=x.parentNode)L.unshift(x);const B=q(u.id).getBoundingClientRect(),K=document.querySelector('.salK').getBoundingClientRect(),R=document.querySelector('.ddP').getBoundingClientRect(),bo=g.boca(),k=i.offsetWidth/880;
                  // la culata, por la misma cadena de transformaciones
                  let m=new DOMMatrix();L.forEach(x=>{const s=getComputedStyle(x),o=s.transformOrigin.split(' ').map(parseFloat),T=s.transform==='none'?new DOMMatrix():new DOMMatrix(s.transform);let l=x.offsetLeft,a=x.offsetTop;if(x.classList.contains('salK')){l=parseFloat(s.left)||0;a=parseFloat(s.top)||0}m=m.multiply(new DOMMatrix().translate(l+o[0],a+o[1])).multiply(T).multiply(new DOMMatrix().translate(-o[0],-o[1]))});const P=(x,y)=>{const p=m.transformPoint(new DOMPoint(x*k,y*k));return [p.x+R.left,p.y+R.top]},M=P(193,551),C=P(404,217);
                  const a1=Math.atan2(M[1]-C[1],M[0]-C[0]),a2=Math.atan2(B.top+B.height*.4-M[1],B.left+B.width/2-M[0]);t=99999;await new Promise(r=>setTimeout(r,80));DSALTO.reloj=re;return {n:un,des:Math.abs((a1-a2)*180/Math.PI),boca:Math.hypot(M[0]-bo.x,M[1]-bo.y),sale:Math.max(0,K.left-M[0])}}""",[un]))
            chk(f'{nom}: el fusil apunta a quien le tira (Sánchez, Luján y Miller, casi debajo de él) y la bala nace en su boca',all(x['des']<9 and x['boca']<14 for x in O),O)
            if nom=='pantalla':
                # ---- en la pelea de verdad
                await ev("()=>{window.__L=[];window.__g0=DSALTO.golpe;DSALTO.golpe=q=>{const g=__g0(q);__L.push({modo:q.modo,boca:g.boca()});return g}}")
                for n in E5:
                    fr=n=='Francotirador infectado';await ev(PON,[[I['Caminante'],I[n]],[0,0 if n in('Perro infectado','Enterrador') else 2 if fr else 1],FR]);await w(700);u='Dupree'
                    r=[await ev(PEGA,[n,None,f,u,0]) for f in([15],[2,2])]+[await ev(PEGA,[n,None,[15],u,1])]
                    chk(f'en la pelea: {NOM[n]} · si le da quita vida, si falla no, y con parry exacto tampoco; siempre se ve y no queda nada colgado',[x['L'] for x in r]==[['si'],['falla'],['si'] if fr else ['si','para']] and r[0]['h']>0 and r[1]['h']==r[2]['h']==0 and all(x['vio']>3 and x['ma']==0 and x['queda']==0 and x['op']=='1' and not x['er'] for x in r),r)
                    if fr:chk('en la pelea: la bala nace en la boca de su fusil y no en su carta',all(x['tra'] and abs(x['tra'][0]-x['boca']['x'])<16 and abs(x['tra'][1]-x['boca']['y'])<16 for x in r[:2]),r[:2])
                for n,h in(('Perro infectado','No suelta'),('Francotirador infectado','Bala explosiva'),('Corneta','Toque de degüello'),('Gaseado','Nube de cloro'),('Gaseado','Aliento de mostaza')):
                    await ev(PON,[[I['Caminante'],I[n]],[0,0 if h in('No suelta','Aliento de mostaza') else 2 if n[0]=='F' else 1],FR]);await w(700);r=await ev(PEGA,[n,h,None,'Dupree',0])
                    chk(f'en la pelea: «{h}» también lo saca de su carta y hace su daño',r['L']==['si'] and r['to']>0 and r['vio']>3 and r['ma']==0 and r['queda']==0 and not r['er'],r)
                await ev("()=>{delete DSALTO.FIG['z-caminante.jpg'];const f=DSALTO.FIG['z-enterrador.png'];if(f)delete f.co['Tierra a los ojos']}")      # desde la v0.99.197 ya la tienen: se les quita para ver que sin ella todo sale como siempre
                await ev(PON,[[I['Caminante'],I['Enterrador']],[0,0],FR]);await w(700);r=[await ev(PEGA,['Enterrador','Tierra a los ojos',None,'Dupree',0]),await ev(PEGA,['Caminante',None,[15],'Dupree',0])]
                chk('lo que no tiene su coreografía (se la quito a Tierra a los ojos y al Caminante) sale como siempre',all(x['L']==[] and x['vio']==0 and not x['er'] for x in r) and r[1]['h']>0,r)
                # lo que grita el herido no tapa al que lo está mordiendo: el globo espera atrás y, cuando el enemigo se quita, vuelve al frente
                await ev(PON,[[I['Perro infectado'],I['Caminante']],[0,0],FR]);await w(700)
                r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>u.n==='Dupree'),q=i=>document.querySelector(`.ddC[data-id="${i}"]`),re=DSALTO.reloj,r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));let t=0;DSALTO.reloj=()=>t;__g0({id:z.id,carta:q(z.id),blanco:q(u.id),capa:document.querySelector('.ddP'),img:z.img,tp:'mordida',vel:1,modo:'si'});t=700;await r2();A.FRV.fin=0;A.FRV.i=0;A.FRV.t=-1e9;A.dice(u,'h',1);await r2();const G=document.querySelector('.ddGl'),S=document.querySelector('.salC'),Z=e=>+getComputedStyle(e).zIndex,o=[!!G&&G.parentNode===S.parentNode,!!G&&Z(G)<Z(S)];t=99999;await r2();o.push(!!G&&Z(G)>60&&!document.querySelector('.salC'));DSALTO.reloj=re;return o}""");chk('el globo de lo que grita queda atrás del que lo muerde, y al frente cuando se quita',r==[True,True,True],r)
                # en las simulaciones no se dibuja nada
                r=await ev("""()=>{const D0=DADOS.D;__L.length=0;DADOS._.sim(true);let n=0;for(let i=0;i<4;i++){DADOS.empieza(['Perro infectado','Corneta','Gaseado','Enterrador','Francotirador infectado']);n++}DADOS._.sim(false);return [n,__L.length,document.querySelectorAll('.salC').length]}""");chk('en las cuentas simuladas nadie se dibuja',r==[4,0,0],r)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        # ---- se cierra la pelea a medio ataque: ninguno deja nada colgado
        c,g,E=await abre(b,dict(width=1280,height=720));V={}
        for n in E5:
            await pelea(g,[n]);await g.wait_for_timeout(500)
            V[n]=await g.evaluate("""async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(u=>!u.fila);DADOS.forza([15]);const p=DADOS._.pega(z,z.f.atq[0],{u,re:1}).then(()=>'bien',e=>'E '+e);let h=0;for(let i=0;i<400&&!h;i++){await new Promise(r=>setTimeout(r,15));h=!!document.querySelector('.salC')}await new Promise(r=>setTimeout(r,320));DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),4000))]);await new Promise(r=>setTimeout(r,300));return [h,x,document.querySelectorAll('.salC,.ddTr').length,Object.keys(DSALTO.ACT).length]}""")
        chk('si se cierra la pelea a medio ataque, ninguno de los cinco deja nada colgado ni truena',all(v==[True,'bien',0,0] for v in V.values()) and not E,[V,E]);await c.close()
        # ---- quien pidió menos movimiento, y si no bajan las piezas
        for nom,k,corta in(('menos movimiento',dict(reduced_motion='reduce'),0),('sin las piezas',{},1)):
            c,g,E=await abre(b,dict(width=1280,height=720),**k)
            if corta:await g.route('**/fx/salto/**',lambda r:r.abort())
            await pelea(g,E5);await g.evaluate("window.__L=[];0");R={}
            for n in E5:R[n]=await g.evaluate(PEGA,[n,None,[15],'Dupree',0])
            chk(f'{nom}: los cinco atacan con la animación de siempre y hacen su daño',all(x['vio']==0 and x['h']>0 and not x['er'] for x in R.values()) and not E,[R,E]);await c.close()
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
