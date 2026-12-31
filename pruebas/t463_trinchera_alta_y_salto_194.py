# t463 · v0.99.194 · PILOTO: LA TRINCHERA VISTA DE MÁS ARRIBA Y EL CORREDOR QUE SE SALE DE SU CARTA. Raúl, 28-dic:
# 13:47 «¿se pueden hacer modificaciones? un lugar alto donde se pondría el sniper para ambos lados y una mirada más inclinada de arriba» ·
# 13:48 «que los enemigos se salgan de su carta, la mitad, y golpeen así» · 14:15 «sí, y me gusta mucho cómo se ve; ¿la cabeza se puede mover de forma natural un poco como para ver a quién golpea?».
#   1) en la Trinchera: fondo nuevo, torre para el francotirador de ellos (si está LEJOS) y puesto alto para tu Tirador (si está ATRÁS). Es solo lugar: las reglas no cambian;
#   2) nada se encima ni se tapa, con cualquier formación y de 1 a 6 enemigos; los demás tableros quedan exactamente como estaban;
#   3) el Corredor voltea a ver a quién le va a pegar, brinca medio cuerpo fuera de su carta, pega y regresa; si falla no marca, si lo paran rebota. Los demás pegan como siempre;
#   4) «Probar enemigos» trae LUGAR. Los jefes de mapa siguen saliendo en el suyo.
# v0.99.213 · ya no hay frente ni atrás (t482): los soldados van en una sola línea y el Tirador se dibuja siempre en el puesto alto de la Trinchera. Aquí «f» = 1 si está en el puesto alto.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
E6=['Corredor','Caminante','Francotirador infectado','Soldado infectado','Bruto','Rezagado']
# n enemigos (los primeros de la pelea), dónde está cada uno, quién va al frente y a quién le toca
PON="""([n,di,F,t])=>{const D=DADOS.D;if(!window.__Z){__Z=D.z.slice();__O=D.ord.slice()}D.z=__Z.slice(0,n);D.ord=__O.filter(i=>D.u.some(u=>u.id===i)||D.z.some(z=>z.id===i));D.z.forEach((z,i)=>{z.dist=di[i];z.est={};z.hp=z.max});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0});D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n===t).id);document.querySelectorAll('.ddC.z').forEach(e=>{if(!D.z.some(z=>String(z.id)===e.dataset.id))e.remove()});DADOS.pinta()}"""
MIDE="""()=>{const D=DADOS.D,R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}},cho=(a,b,m=2)=>Math.min(a.r,b.r)-Math.max(a.l,b.l)>m&&Math.min(a.b,b.b)-Math.max(a.t,b.t)>m,den=(a,c)=>a.l>=c.l-1&&a.r<=c.r+1&&a.t>=c.t-1&&a.b<=c.b+1,W=innerWidth,H=innerHeight;
 const U=D.u.map(u=>{const e=document.querySelector(`.ddC.u[data-id="${u.id}"]`);return {n:u.n,f:(DADOS._.enNido()||{}).id===u.id?1:0,q:R(e)}}),Z=D.z.filter(z=>z.hp>0).map(z=>{const e=document.querySelector(`.ddC.z[data-id="${z.id}"]`),v=e.querySelector('.vi').getBoundingClientRect(),q=document.elementFromPoint(v.left+v.width/2,v.top+v.height/2);return {n:z.n,d:z.dist,q:R(e),vida:!!q&&e.contains(q)}});
 const F=[...document.querySelectorAll('.fm')].map(e=>({v:!e.classList.contains('no')&&+getComputedStyle(e).opacity>.95,t:e.textContent,q:R(e),b:e.querySelector('b')?R(e.querySelector('b')):null}));
 const pares=(L,m)=>{const o=[];L.forEach((a,i)=>L.slice(i+1).forEach(b=>{if(cho(a.q,b.q,m))o.push([a.n,b.n])}));return o},marcas=[...document.querySelectorAll('.ddC.u>.gp,.ddC.u>.q,.ddC.u>.ca')].map(R),bs=document.querySelector('.ba .bs'),yo=document.querySelector('.ba .yo'),mo=document.querySelector('.mn .mo.d'),to=[...document.querySelectorAll('.ddP .to button,.ddP .to .ddMo')].map(R);
 const K=U.find(u=>u.n==='Kaminski'),fz=Z.find(z=>z.n==='Francotirador infectado'),cx=q=>(q.l+q.r)/2/W;
 return {uu:pares(U,2),zz:pares(Z,W*.012),vida:Z.filter(z=>!z.vida).map(z=>z.n),let_:F.filter(f=>f.v&&f.b).filter(f=>marcas.some(m=>cho(f.b,m,1))).length,col:[bs,yo].filter(Boolean).map(R).flatMap(b=>U.filter(a=>cho(a.q,b)).map(a=>a.n)),der:Math.max(...U.map(a=>a.q.r))<=(mo?R(mo).l:9999),bot:Z.filter(z=>to.some(b=>cho(z.q,b))).map(z=>z.n),
  cajas:F.map(f=>f.v),lets:F.map(f=>f.t),frente:!U.some(a=>!a.f)||F[0].v&&U.every(a=>a.f?!cho(a.q,F[0].q):den(a.q,F[0].q)),atras:U.filter(a=>a.f).every(a=>F.slice(1,4).filter(f=>f.v&&den(a.q,f.q)).length===1),nido:[K.f,+cx(K.q).toFixed(3),+(K.q.b/H).toFixed(3)],torre:fz?[fz.d,+cx(fz.q).toFixed(3),+(fz.q.b/H).toFixed(3)]:null}}"""
async def abre(b,vp,L,lug=None,**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L,lug=None,refl=0):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L,l,r])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=r;DADOS.cfg.dif=1;DADOS.cfg.L=L;if(l)DADOS.cfg.lug=l;DADOS.pinta();DADOS.modo(1)}",[L,lug,refl])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(400)
FR=[['Sánchez'],['Sánchez','Dupree'],['Sánchez','Dupree','Luján'],['Sánchez','Dupree','Luján','El Viejo'],['Sánchez','Dupree','Luján','El Viejo','Miller'],['Sánchez','Dupree','Luján','El Viejo','Miller','Kaminski'],['Kaminski'],['Sánchez','Kaminski'],['Sánchez','Dupree','Kaminski'],['Sánchez','Dupree','Luján','Kaminski'],['Sánchez','Dupree','Luján','El Viejo','Kaminski']]
# un golpe con el reloj a mano: regresa lo que mide cada instante. La barbilla: hacia dónde apunta la cabeza en la pantalla, contra dónde está la cara del blanco
GOLPE="""async([zi,un,modo,T])=>{const D=DADOS.D,z=D.z[zi],u=D.u.find(u=>u.n===un),q=i=>document.querySelector(`.ddC[data-id="${i}"]`),e=q(z.id),b=q(u.id),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),o={pega:0,fin:0,L:[]};
 const g=DSALTO.golpe({id:z.id,carta:e,blanco:b,capa:document.querySelector('.ddP'),img:z.img,vel:1,modo});g.pega.then(()=>o.pega=o.pega||t);g.fin.then(()=>o.fin=t);
 const mat=n=>{let m=new DOMMatrix();const L=[];for(let x=n;x&&!x.classList.contains('salC');x=x.parentNode)L.unshift(getComputedStyle(x).transform);L.forEach(s=>{if(s!=='none')m=m.multiply(new DOMMatrix(s))});return Math.atan2(m.b,m.a)*180/Math.PI};
 for(t of T){await r2();const S=document.querySelector('.salC');if(!S){o.L.push({t,no:1});continue}const im=[...S.querySelectorAll('.salY img')],ca=im.find(i=>i.src.includes('cabeza')),cu=im.find(i=>i.src.includes('cuerpo')),br=im.filter(i=>i.src.includes('brazo')).map(i=>i.getBoundingClientRect()),cr=ca.getBoundingClientRect(),B=b.getBoundingClientRect(),X=S.querySelector('.salX'),K=S.querySelector('.salK').getBoundingClientRect(),A=e.getBoundingClientRect();
  o.L.push({t,cab:mat(ca),cue:mat(cu),op:getComputedStyle(e).opacity,gar:X?+getComputedStyle(X).opacity:-1,lado:Math.sign(B.left+B.width/2-A.left-A.width/2),sale:+(br.reduce((m,r)=>Math.max(m,r.right-r.left),0)/K.width).toFixed(2),toca:br.some(r=>Math.min(r.right,B.right)-Math.max(r.left,B.left)>10&&Math.min(r.bottom,B.bottom)-Math.max(r.top,B.top)>10)})}
 t=99999;await r2();await new Promise(r=>setTimeout(r,60));o.queda=document.querySelectorAll('.salC').length;o.op=getComputedStyle(e).opacity;o.act=Object.keys(DSALTO.ACT).length;DSALTO.reloj=re;return o}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(AQUI+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.194 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=194)
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular'),(dict(width=1024,height=768),'tableta')):
            c,g,E=await abre(b,vp,E6);await pelea(g,E6);ev=g.evaluate;w=g.wait_for_timeout
            f=await ev("[DADOS.cfg.lug,DADOS.D.tab,document.querySelector('.cam').style.backgroundImage,document.querySelector('.ddP').classList.contains('alta')]")
            chk(f'{nom}: «Probar enemigos» entra en la Trinchera, con su fondo nuevo',f[:2]==['trinchera','trinchera'] and 'tab-trinchera-alta.png' in f[2] and f[3],f)
            await w(2600);await ev("(()=>{const e=document.createElement('style');e.id='yaesta';e.textContent='.ddC,.fm{transition:none!important}';document.head.append(e)})()");R={}   # sin esperar a que se deslicen
            for i,F in enumerate(FR):
                await ev(PON,[6,[0,0,2,0,0,0],F,'Kaminski']);await w(90);R[f"{len(F)}{'k' if 'Kaminski' in F else ''}"]=(F,await ev(MIDE))
            V={k:v[1] for k,v in R.items()};mal=lambda q:{k:v[q] for k,v in V.items() if v[q]}
            chk(f'{nom}: ningún soldado se encima con otro (los cinco en la línea y el Tirador arriba)',not mal('uu'),mal('uu'))
            chk(f'{nom}: cada quien queda dentro de su recuadro',all(v['frente'] and v['atras'] for v in V.values()),{k:[v['frente'],v['atras'],v['cajas']] for k,v in V.items() if not(v['frente'] and v['atras'])})
            chk(f'{nom}: los letreros no tapan marcas, «?» ni escudos',not mal('let_'),mal('let_'))
            chk(f'{nom}: con 5 enemigos CERCA y el francotirador en la torre, a todos se les ve su vida y ninguno se encima',not mal('vida') and not mal('zz'),[mal('vida'),mal('zz')])
            chk(f'{nom}: nadie se mete al retrato, a ATAQUE BASE ni al montón; la torre no queda bajo los botones de arriba',not mal('col') and not mal('bot') and all(v['der'] for v in V.values()),[mal('col'),mal('bot'),{k:v['der'] for k,v in V.items() if not v['der']}])
            chk(f'{nom}: el Tirador sale en el puesto alto, con su letrero EN ALTO',all(v['nido'][0]==1 and abs(v['nido'][1]-.2)<.006 and abs(v['nido'][2]-.68)<.006 and v['cajas'][1] for v in V.values()) and V['3']['lets'][1]=='EN ALTO',{k:[v['nido'],v['cajas']] for k,v in V.items()})
            Z={}
            for n in range(1,7):
                for q,di in (('cerca',[0,0,2,0,0,0]),('medio',[1,1,1,1,1,1]),('lejos',[2]*6),('mezcla',[0,1,0,2,1,0])):
                    await ev(PON,[n,di,FR[2],'Kaminski']);await w(90);Z[f'{n} {q}']=await ev(MIDE)
            chk(f'{nom}: de 1 a 6 enemigos, en cualquier fila: ninguno se encima con otro y a todos se les ve su vida',not any(v['zz'] or v['vida'] or v['bot'] for v in Z.values()),{k:[v['zz'],v['vida'],v['bot']] for k,v in Z.items() if v['zz'] or v['vida'] or v['bot']})
            chk(f'{nom}: su francotirador está en la torre solo cuando está LEJOS, y el letrero EN ALTO lo sigue',all((v['torre'][0]==2)==(abs(v['torre'][1]-.885)<.006 and abs(v['torre'][2]-.324)<.012)==v['cajas'][2] for v in Z.values() if v['torre']) and not any(v['cajas'][2] for v in Z.values() if not v['torre']),{k:[v['torre'],v['cajas']] for k,v in Z.items() if v['torre']})
            if nom=='pantalla':
                # dos francotiradores: arriba solo cabe uno; si cae, sube el otro
                t=await ev("""async()=>{const D=DADOS.D,a=D.z.find(z=>z.n==='Francotirador infectado'),b=D.z[1],n=b.n;b.n=a.n;a.dist=b.dist=2;const T=()=>{const q=DADOS._.enTorre();return q&&q.id};const o=[T()===b.id];b.hp=0;o.push(T()===a.id);a.hp=0;o.push(T()==null);a.hp=a.max;b.hp=b.max;b.n=n;return o}""")
                chk('en la torre cabe uno: con dos francotiradores sube el primero, y si cae, el otro',t==[True,True,True],t)
                # solo es lugar: con lo mismo en otro tablero, el escudo y los porcentajes son los mismos
                q=await ev("""([P])=>{(0,eval)('('+P+')')([6,[0,1,2,2,1,0],['Sánchez','Dupree','Luján'],'Kaminski']);const D=DADOS.D,k=D.u.find(u=>u.n==='Kaminski'),a=k.h.ac.find(a=>a.k==='atq'&&a.t==='bala'),M=()=>JSON.stringify([D.z.map(z=>[DADOS.probab(k,a,z),DADOS.caDe(z)]),D.u.map(u=>DADOS.caDe(u)),D.u.map(u=>u.fila)]),A=M();D.tab='ruinas';const B=M();D.tab='trinchera';return [A===B,A]}""",[PON])
                chk('estar en alto no cambia ninguna regla: escudos y porcentajes iguales que en otro tablero',q[0],q)
                # las zonas (granadas) caen sobre sus tablas y no se enciman
                q=await ev("""()=>{const D=DADOS.D,a=DD_CARTAS.mk2;D.sel={a:Object.assign({},a)};DADOS.pinta();const L=[...document.querySelectorAll('.zn')].map(e=>{const r=e.getBoundingClientRect(),k=+e.className.match(/z(\\d)/)[1],P=DADOS._.ALTA.PIE[k]*innerHeight;return [k,r.top<P&&r.bottom>P,r.top,r.bottom]});D.sel=null;DADOS.pinta();return L}""")
                L=sorted(q);chk('las tres zonas pisan donde pisan los enemigos de cada fila y no se enciman',len(L)==3 and all(x[1] for x in L) and L[1][3]<=L[0][2]+1 and L[2][3]<=L[1][2]+1,L)
            # los demás tableros, como en la 0.99.193
            q=await ev("""([P])=>{(0,eval)('('+P+')')([6,[0,1,2,2,1,0],['Sánchez','Dupree','Luján'],'Kaminski']);const D=DADOS.D;D.tab='ruinas';DADOS.pinta();const G=DADOS._.puestos(),u=Math.min(innerWidth/66.7,innerHeight/37.5),W=innerWidth/u,H=innerHeight/u,PIE=[.557,.443,.305],T=[7.5,6.4,5.1],C=[.135,.281,.427,.573,.719,.865];
              const z=D.z.every((z,i)=>{const w=T[z.dist],h=w*1.3,x=.5+(C[i]-.5)*[1.02,1,.93][z.dist],E=[x*W-w/2,Math.max(4.7,PIE[z.dist]*H-h+(z.dist?0:-.95)),w,h];return E.every((v,k)=>Math.abs(v-G[z.id][k])<1e-6)}),f=DADOS._.lineaX(D.u.length),s=D.u.every((q,i)=>{const w=5.7,h=7.3,E=[f[i]*W-w/2,.745*H-h,w,h];return E.every((v,j)=>Math.abs(v-G[q.id][j])<1e-6)});
              const o=[z,s,DADOS._.cajasF(G).map(c=>!!c),document.querySelector('.cam').style.backgroundImage,document.querySelector('.ddP').classList.contains('alta'),DADOS._.enTorre(),DADOS._.enNido(),[...document.querySelectorAll('.fm')].map(e=>!e.classList.contains('no'))];D.tab='trinchera';DADOS.pinta();return o}""",[PON])
            chk(f'{nom}: en los demás tableros los enemigos quedan donde estaban y los seis soldados van en la línea: mismo fondo, un recuadro y nada de torre ni puesto alto',q[0] and q[1] and q[2]==[True,False,False] and 'tab-ruinas.png' in q[3] and not q[4] and q[5] is None and q[6] is None and q[7]==[True,False,False],q)
            await ev("document.querySelector('#yaesta').remove()")
            if nom!='tableta':
                # ---- el golpe, cuadro por cuadro
                await ev(PON,[2,[0,0],FR[2],'Kaminski']);await w(900);T=[0,60,230,465,560,600,720,900,1100]
                chk(f'{nom}: las piezas del Corredor están cargadas',await ev("DSALTO.listo('z-corredor.jpg')"))
                for zi,un,lado in ((0,'Luján','la derecha'),(0,'Sánchez','abajo'),(1,'Sánchez','la izquierda')):
                    if zi:await ev("(()=>{const D=DADOS.D;D.z.reverse();DADOS.pinta()})()");await w(900)
                    r=await ev(GOLPE,[zi,un,'si',T]);L={x['t']:x for x in r['L']}
                    chk(f'{nom}: hacia {lado} ({un}) · la carta de verdad se esconde mientras, pega a su tiempo y al final todo queda como estaba',all(x['op']=='0' for x in r['L']) and 565<=r['pega']<=600 and r['fin']>1200 and r['queda']==0 and r['op']=='1' and r['act']==0,r)
                    chk(f'{nom}: hacia {lado} · al pegar sale de su carta (más del doble de grande), el brazo le cae encima y deja las garras; antes no',L[0]['sale']<1.4 and L[600]['sale']>2.2 and L[600]['toca'] and L[600]['gar']>.8 and L[465]['gar']==0,[L[0],L[465],L[600]])
                    if lado!='abajo':
                        k=1 if lado=='la derecha' else -1
                        chk(f'{nom}: hacia {lado} · primero voltea la cabeza hacia su blanco, con el cuerpo todavía en la carta; luego sigue viéndolo aunque el cuerpo se eche para atrás',abs(L[0]['cab'])<1 and -k*L[230]['cab']>9 and L[230]['sale']<1.5 and -k*L[465]['cab']>7,[L[0]['cab'],L[230],L[465]['cab']])
                    chk(f'{nom}: hacia {lado} · al pegar la cabeza no se va tiesa con el cuerpo: el cuello da, sin pasarse de lo que da un cuello',10<abs(L[600]['cab']-L[600]['cue'])<=34.5 and abs(L[600]['cab'])<26,[L[600]['cab'],L[600]['cue']])
                await ev("(()=>{DADOS.D.z.reverse();DADOS.pinta()})()");await w(700)
                r=await ev(GOLPE,[0,'Dupree','falla',T]);r2=await ev(GOLPE,[0,'Dupree','para',T])
                chk(f'{nom}: si falla o se lo paran, no deja garras',all(x['gar']==-1 for x in r['L']+r2['L']) and r['queda']==r2['queda']==0,[r,r2])
            if nom=='pantalla':
                # ---- en la pelea de verdad
                await ev("()=>{window.__L=[];window.__g0=DSALTO.golpe;DSALTO.golpe=q=>{__L.push(q.modo);return __g0(q)}}")
                PEGA="""async([zi,a,f])=>{const D=DADOS.D,z=D.z[zi],u=D.u.find(u=>u.n==='Dupree');u.hp=u.max;u.est={};__L.length=0;DADOS.forza(f);let vio=0,ma=0;const iv=setInterval(()=>{const s=document.querySelector('.salC'),e=document.querySelector(`.ddC[data-id="${z.id}"]`);if(s){vio++;if(getComputedStyle(e).opacity!=='0')ma++}},25);await DADOS._.pega(z,z.f.atq[a],{u,re:1});const h=u.max-u.hp;await new Promise(r=>setTimeout(r,1300));clearInterval(iv);return {L:__L.slice(),h,vio,ma,queda:document.querySelectorAll('.salC').length}}"""
                await ev("()=>{delete DSALTO.FIG['z-caminante.jpg']}")      # desde la v0.99.197 ya tiene piezas: se le quitan para ver que sin ellas pega como siempre
                await ev(PON,[2,[0,0],FR[2],'Kaminski']);await w(800)
                r=[await ev(PEGA,x) for x in ([0,0,[15]],[0,1,[15]],[0,0,[2]],[1,0,[15]])]
                chk('en la pelea: Embestida y Dentellada lo sacan de su carta y quitan vida; si falla también sale, pero no quita',[x['L'] for x in r[:3]]==[['si'],['si'],['falla']] and r[0]['h']>0 and r[1]['h']>0 and r[2]['h']==0 and all(x['vio']>3 and x['ma']==0 and x['queda']==0 for x in r[:3]),r)
                chk('el Caminante, si no tiene sus piezas, pega como siempre',r[3]['L']==[] and r[3]['vio']==0 and r[3]['h']>0,r[3])
                r=await ev("""async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(u=>u.n==='Dupree');u.hp=u.max;__L.length=0;DADOS.refl=1;DADOS._.parBot=()=>0;DADOS.forza([15]);await DADOS._.pega(z,z.f.atq[0],{u,re:1});DADOS._.parBot=null;DADOS.refl=0;await new Promise(r=>setTimeout(r,1300));return [__L.slice(),u.max-u.hp,DADOS._.parUlt&&DADOS._.parUlt.r,document.querySelectorAll('.salC').length]}""")
                chk('con parry exacto el brazo rebota y no hay daño',r[0]==['si','para'] and r[1]==0 and r[2]==2 and r[3]==0,r)      # v0.99.204: ya viene en camino («si») y ahí mismo cambia a «para»
                r=await ev("""async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(u=>u.n==='Dupree');u.hp=u.max;u.est={};DADOS.refl=1;DADOS.forza([15]);const L=[];let f=0;const it=()=>{const A=document.querySelector('.ddPy .pA'),B=document.querySelector('.ddPy .pB'),K=document.querySelector(`.ddC[data-id="${u.id}"]`);if(A&&B&&!document.querySelector('.ddPy.no,.ddPy.ex,.ddPy.ve')){const c=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]},a=c(A),b=c(B),k=c(K);L.push(Math.max(...[0,1].flatMap(i=>[Math.abs(a[i]-b[i]),Math.abs(b[i]-k[i])])))}if(!f)requestAnimationFrame(it)};it();await DADOS._.pega(z,z.f.atq[0],{u,re:1});f=1;DADOS.refl=0;await new Promise(r=>setTimeout(r,1300));return [L.length,Math.max(...L)]}""")
                chk('el aro del parry se cierra centrado en el soldado (salía corrido desde la 0.99.181)',r[0]>3 and r[1]<2,r)      # mientras está abierto: desde la v0.99.204 el golpe llega con el aro y mueve su carta en cuanto se resuelve
                # cae a medio golpe, y se cierra la pelea a medio golpe
                await ev(PON,[2,[0,0],FR[2],'Kaminski']);await w(800)
                r=await ev("""async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(u=>u.n==='Dupree'),e=document.querySelector(`.ddC[data-id="${z.id}"]`),q=i=>document.querySelector(`.ddC[data-id="${i}"]`);const g=__g0({id:z.id,carta:e,blanco:q(u.id),capa:document.querySelector('.ddP'),img:z.img,vel:1,modo:'si'});await new Promise(r=>setTimeout(r,250));e.classList.add('sale');const t=performance.now();await g.pega;const a=performance.now()-t;await g.fin;const f=performance.now()-t;e.classList.remove('sale');return [Math.round(a),Math.round(f),document.querySelectorAll('.salC').length]}""")
                chk('si el Corredor cae a medio golpe, la figura se va con su carta y la pelea no se queda esperando',r[0]<250 and r[1]<900 and r[2]==0,r)
                r=await ev("""async()=>{const D=DADOS.D,z=D.z[0],u=D.u.find(u=>u.n==='Dupree');u.hp=u.max;DADOS.forza([15]);const p=DADOS._.pega(z,z.f.atq[0],{u,re:1}).catch(e=>'E '+e);let h=0;for(let i=0;i<300&&!h;i++){await new Promise(r=>setTimeout(r,15));h=!!document.querySelector('.salC')}DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),3000))]);await new Promise(r=>setTimeout(r,300));return [h,String(x),document.querySelectorAll('.salC').length,Object.keys(DSALTO.ACT).length]}""")
                chk('si se cierra la pelea a medio golpe no queda nada colgado',r[0] and not r[1].startswith('E') and r[1]!='sigue' and r[2]==0 and r[3]==0,r)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        # ---- quien pidió menos movimiento, y si no bajan las piezas: el golpe de siempre
        for nom,k,corta in (('menos movimiento',dict(reduced_motion='reduce'),0),('sin las piezas',{},1)):
            c,g,E=await abre(b,dict(width=1280,height=720),E6[:2],**k)
            if corta:await g.route('**/fx/salto/**',lambda r:r.abort())
            await pelea(g,E6[:2]);r=await g.evaluate("""async([P])=>{(0,eval)('('+P+')')([2,[0,0],['Sánchez','Dupree','Luján'],'Kaminski']);const D=DADOS.D,z=D.z[0],u=D.u.find(u=>u.n==='Dupree');DADOS.forza([15]);let v=0;const iv=setInterval(()=>{if(document.querySelector('.salC'))v++},20);await DADOS._.pega(z,z.f.atq[0],{u,re:1});await new Promise(r=>setTimeout(r,500));clearInterval(iv);return [DSALTO.listo(z.img),v,u.max-u.hp>0]}""",[PON])
            chk(f'{nom}: el Corredor pega con la animación de siempre',r==[False,0,True] and not E,[r,E]);await c.close()
        # ---- LUGAR
        c,g,E=await abre(b,dict(width=1280,height=720),E6);await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);await g.evaluate("document.querySelector('#intro').style.display='none';DADOS.abre();0");V=[]
        for _ in range(12):
            V.append(await g.evaluate("document.querySelector('[data-dd=lug]').textContent"));await g.click('[data-dd=lug]')
        chk('LUGAR recorre los 11 tableros y AL AZAR, y da la vuelta',len(set(V))==12 and V[0]=='LUGAR: TRINCHERA' and V[-1]=='LUGAR: AL AZAR' and await g.evaluate("document.querySelector('[data-dd=lug]').textContent")==V[0],V)
        await g.click('[data-dd=lug]');await g.click('[data-dd=lug]');k=await g.evaluate("JSON.parse(localStorage.getItem('nmd1944_dados')).lug");await pelea(g,['Corredor']);k2=await g.evaluate("[DADOS.cfg.lug,DADOS.D.tab]")
        chk('lo que escoges se guarda y ahí se pelea',k=='loma' and k2==['loma','loma'],[k,k2])
        await pelea(g,['Mammon']);k=await g.evaluate("[DADOS.cfg.lug,DADOS.D.tab]");chk('un jefe de mapa sigue saliendo en su lugar',k==['loma','mammon'],k)
        T=set()
        for _ in range(1):
            await g.evaluate("DADOS.cfg.lug='azar';0");T=set(await g.evaluate("""()=>{const L=[];DADOS._.sim(true);const o=Math.random;for(let i=0;i<60;i++){DADOS.empieza(['Caminante']);L.push(DADOS.D.tab)}DADOS._.sim(false);return L}"""))
        chk('AL AZAR sigue dando cualquiera de los 11',len(T)>5,T);chk('LUGAR: sin errores de página',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
