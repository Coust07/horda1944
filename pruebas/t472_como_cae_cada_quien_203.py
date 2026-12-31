# t472 · v0.99.203 · CÓMO CAE CADA QUIEN. Raúl, 29-dic 08:36: «si empieza» (puntos 1 y 6 de la auditoría de animaciones).
#   1) cada enemigo muere según con qué lo mataron: bala = de espaldas · filo y mordida = la carta se parte · golpe = sale dando la vuelta · granada = vuela en pedazos · fuego = se quema · agua bendita = se deshace en luz ·
#      veneno, ácido y gas = se derrite · lo demás = se vence solo. Y a su modo: las ratas se desbandan, la Barricada y el Obús se desarman, el Susurrador se vuelve humo, el Portador y el Zapador revientan;
#   2) los élites pesan más y los mini jefes se resisten antes; Mammon conserva su muerte de siempre;
#   3) los nuestros se doblan, se les cae el casco (a El Viejo, la pala) y acaban justo en la pose de su carta de caído; al levantarlos quedan justo en la de siempre;
#   4) es solo dibujo: nadie espera a que acabe, no queda nada colgado, y si faltan sus imágenes, se pidió menos movimiento o caen más de seis a la vez, se desvanecen como antes.
# Corre contra :8766 (o el puerto que se le pase). t472 … <puerto> <parte>: 1 = todos con el reloj a mano, 2 = los nuestros, 3 = en la pelea; sin parte, las tres.
import asyncio,os,re,sys,struct
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '123'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
CLA={'bala':'muBala','filo':'muFilo','golpe':'muGolpe','trueno':'muGolpe','mordida':'muFilo','expl':'muExpl','fuego':'muFuego','sagrado':'muFuego','ácido':'muDerrite','veneno':'muDerrite','gas':'muDerrite','sangre':'muVence','psíquico':'muVence'}
SUYO={'Ratas de trinchera':'muRatas','La Barricada':'muExpl','El Obús':'muExpl','Portador':'muExpl','Zapador infectado':'muExpl'}
def cual(n,tp):return SUYO.get(n) or ('muFuego' if n=='El Susurrador' else CLA[tp])
# v0.99.213: ya no hay atrás. Al matar Kaminski al primero, el Sargento infectado (CERCA) ahora sí lo alcanza y gastaba aquí su reacción «venganza»: su golpe se cruzaba con el reloj a mano de la prueba y dejaba una figura colgada. Aquí se mide solo la muerte: a todos se les da la reacción por gastada (z.rea=1).
PON="""([F])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=i%2;z.est={};z.hp=z.max;z.oc=0;z.volvio=1;z.rea=1});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0});D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n==='Kaminski').id);DADOS.pinta()}"""
# una muerte por el camino de verdad (hiereZ), con el reloj del dibujo a mano
MATA="""async([nz,tp,cri,uq,N])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===uq),q=()=>document.querySelector(`.ddC[data-id="${z.id}"]`),r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 z.hp=z.max;z.est={};z.volvio=1;z.oc=0;D.muertos=D.muertos.filter(i=>i!==z.id);D.fin=0;DADOS.pinta();await r2();const B=q().getBoundingClientRect(),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;let listo=0;const ba=D.bajas;A.hiereZ(z,99999,tp,{u,cri,sinM:1,plano:1}).then(()=>listo=1,e=>listo=String(e));await r2();
 const a=DSALTO.ACT['m'+z.id],o={sale:!!a,co:a&&a.C.o.co,len:a&&a.C.o.len,jefe:!!(a&&a.C.o.jefe),CASA:a&&a.C.q.CASA,real:!!q(),bajas:D.bajas-ba,mu:0,vi:''};if(!a){DSALTO.reloj=re;return o}const K=a.C.kk,S=K.closest('.salC');
 o.vi=(K.querySelector('.vi')||{}).textContent;const foto=()=>{const r=K.getBoundingClientRect();return [r.left,r.top,r.width,r.height,+getComputedStyle(K).opacity,getComputedStyle(K).visibility==='hidden'?0:1,...[...S.children,...K.querySelectorAll('img,.salCr')].filter(x=>+getComputedStyle(x).opacity>.05&&getComputedStyle(x).visibility!=='hidden').flatMap(x=>{const r=x.getBoundingClientRect();return [r.left,r.top,r.height]})].map(x=>Math.round(x)).join()};const V=new Set;
 for(let i=0;i<=N;i++){t=o.CASA*o.len*i/N*.985;await r2();V.add(foto())}o.mu=V.size;for(let i=0;i<60&&!listo;i++)await new Promise(r=>setTimeout(r,50));o.listo=listo;t=1e9;await r2();await new Promise(r=>setTimeout(r,40));o.queda=document.querySelectorAll('.salC').length;o.act=Object.keys(DSALTO.ACT).length;o.viv=DMUE.vivas;o.vuelve=!!q();DSALTO.reloj=re;return o}"""
# un soldado que cae o se levanta
CAE="""async([un,cae,N])=>{const D=DADOS.D,u=D.u.find(u=>u.n===un),q=()=>document.querySelector(`.ddC[data-id="${u.id}"]`),r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;D.ultP=D.z[0].id;u.hp=cae?0:7;DADOS.pinta();await r2();const a=DSALTO.ACT['k'+u.id];if(!a){DSALTO.reloj=re;return {sale:false}}
 const K=a.C.kk,S=K.closest('.salC'),o={sale:true,co:a.C.o.co,cosa:a.C.o.cosa,CASA:a.C.q.CASA,ko:q().classList.contains('ko'),tapa:getComputedStyle(q()).opacity},V=new Set,V0=cae?979:639;
 q().getAnimations().filter(x=>x.transitionProperty).forEach(x=>x.finish());const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]};
 for(let i=0;i<=N;i++){t=V0*i/N;await r2();V.add(R(K).map(x=>Math.round(x)).join())}t=V0;await r2();const A=R(K),B=R(q());o.dif=Math.max(...A.map((x,i)=>Math.abs(x-B[i])))/B[2];o.mu=V.size;o.vi=K.querySelector('.vi').textContent;const im=[...S.querySelectorAll('img')].map(i=>i.src.split('/').pop());o.im=[...new Set(im)];
 t=1e9;await r2();await new Promise(r=>setTimeout(r,40));o.queda=document.querySelectorAll('.salC').length;o.act=Object.keys(DSALTO.ACT).length;o.op=getComputedStyle(q()).opacity;DSALTO.reloj=re;return o}"""
async def abre(b,vp,**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and 'salto' in m.text else None)
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[L])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.evaluate("DADOS.modo(0);DADOS.cfg.mano=0;0");await g.wait_for_timeout(400)
async def listos(g):
    await g.evaluate("DMUE.trae()")
    for _ in range(100):
        if await g.evaluate("DMUE.sabe()&&DADOS.D.z.every(z=>!DSALTO.FIG[z.img]||DSALTO.listo(z.img))"):return
        await g.wait_for_timeout(100)
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
async def todos(b):
    c,g,E=await abre(b,dict(width=1280,height=720));await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    Z=await g.evaluate("DD_Z.filter(z=>z.n!=='Mammon').map(z=>({n:z.n,jefe:!!z.jefe,px:DD_CR[z.cr],ras:z.ras||[]}))");await c.close();J=[z for z in Z if z['jefe']];T=[z for z in Z if not z['jefe']]
    G=[T[i:i+5] for i in range(0,len(T),5)]+[J[i:i+3] for i in range(0,len(J),3)];n0=0;todo=['bala','filo','golpe','expl','fuego','sagrado','veneno','sangre'];R=[]
    for k,L in enumerate(G):
        vp=dict(width=844,height=390) if k%4==3 else dict(width=1280,height=720);c,g,E=await abre(b,vp);await pelea(g,[z['n'] for z in L]);await listos(g);await g.evaluate(PON,[['Sánchez','Dupree','Luján']]);await g.wait_for_timeout(500)
        for j,z in enumerate(L):
            TP=list(CLA) if k==0 and j<2 else [todo[(k+j+i*3)%8] for i in range(4)]
            for tp in TP:
                cri=1 if tp=='bala' and (k+j)%2 else 0;uq=['Dupree','Sánchez','El Viejo','Kaminski'][(k+j)%4];r=await g.evaluate(MATA,[z['n'],tp,cri,uq,7]);n0+=1;rg=2 if z['jefe'] else 1 if z['px']>=1100 else 0
                bien=r['sale'] and r['co']==cual(z['n'],tp) and r['len']=={0:1,1:1.14,2:1.3}[rg] and r['jefe']==(rg==2) and not r['real'] and r['bajas']==1 and r['vi']=='0' and r['mu']>=6 and r['queda']==0 and r['act']==0 and r['viv']==0 and r['listo']==1 and not r['vuelve']
                if not bien:R.append((z['n'],tp,cri,r));print('  ·',z['n'],tp,cri,r,flush=True)
        if E:R.append((', '.join(z['n'] for z in L),E))
        await c.close()
    chk(f'{n0} muertes de {len(Z)} enemigos: cada quien muere según con qué lo mataron, se mueve hasta el final, no deja nada colgado y nadie espera a que acabe',not R,R)
async def nuestros(b):
    R=[];n=0
    for vp in(dict(width=1280,height=720),dict(width=844,height=390)):
        c,g,E=await abre(b,vp);await pelea(g,['Caminante','Soldado infectado']);await listos(g)
        for F in(['Sánchez','Dupree','El Viejo'],['Miller','Luján','Kaminski']):
            await g.evaluate(PON,[F]);await g.wait_for_timeout(700)
            for q in(['Sánchez','Dupree','El Viejo','Miller','Luján','Kaminski']):
                for cae in(1,0):
                    r=await g.evaluate(CAE,[q,cae,14]);n+=1;await g.wait_for_timeout(330)
                    if not(r['sale'] and r['co']==('nuCae' if cae else 'nuPara') and r['cosa']==('zapador-pala' if q=='El Viejo' else 'casco-us') and r['cosa']+'.webp' in r['im'] and r['ko']==bool(cae) and r['tapa']=='0' and r['dif']<.03 and r['mu']>=7 and r['vi']==('0' if cae else '7') and r['queda']==0 and r['act']==0 and r['op']!='0'):R.append((vp['width'],F,q,cae,r))
        if E:R.append(E)
        await c.close()
    chk(f'{n} caídas y levantadas de los seis, al frente y atrás, en pantalla y en celular: se les cae lo suyo, acaban justo en la pose de su carta y no dejan nada',not R,R)
# en la pelea, con el reloj de verdad: qué se usó, quién cayó y qué se animó
JUGADA="""async([js,un,baja])=>{const D=DADOS.D,A=DADOS._,u=D.u.find(q=>q.n===un);window.__M=[];baja.forEach(i=>{D.z[i].hp=1});D.z.forEach(z=>z.volvio=1);DADOS.pinta();let sale=0,mx=0;const iv=setInterval(()=>{sale=Math.max(sale,document.querySelectorAll('.ddC.z.sale').length);mx=Math.max(mx,document.querySelectorAll('.salC').length)},12),er=await Promise.resolve(eval(js)(D,A,D.z[0],u)).then(()=>0,e=>String(e));await new Promise(r=>setTimeout(r,1500));clearInterval(iv);return {co:__M,sale,mx,er,vivos:D.z.filter(z=>z.hp>0).length,cartas:document.querySelectorAll('.ddC.z').length,queda:document.querySelectorAll('.salC').length,viv:DMUE.vivas}}"""
async def enpelea(b):
    CA=lambda k,i,f='':"(D,A,z,u)=>{const c=A.copia('%s');%sreturn A.usa(u,{c},()=>A.ataca(u,A.acDe(u,c),D.z[%d]))}"%(k,f,i)
    ZO=lambda k,d:"(D,A,z,u)=>{const c=A.copia('%s');return A.usa(u,{c},()=>A.zona(u,c,%d))}"%(k,d)
    AT=lambda a,i:"(D,A,z,u)=>{DADOS.forza([15]);return A.ataca(u,u.h.ac[%d],D.z[%d])}"%(a,i)
    L=['Médico infectado','Aullador','Corneta','Enfermera infectada'];F=['Sánchez','Dupree','El Viejo']
    for nom,js,un,baja,di,co in(('un tiro de Springfield',AT(0,0),'Kaminski',[0],[1,1,2,2],['muBala']),('el cuchillo de Kaminski',AT(1,0),'Kaminski',[0],[0,1,2,2],['muFilo']),('la pala de El Viejo',AT(0,0),'El Viejo',[0],[0,1,2,2],['muFilo']),
        ('A quemarropa',CA('quema',0,'DADOS.forza([15]);'),'Dupree',[0],[0,1,2,2],['muBala']),('la granada, a tres de un jalón',ZO('mk2',1),'Dupree',[0,1,2],[1,1,1,2],['muExpl']*3),('el molotov, a dos',ZO('molo',1),'El Viejo',[0,1],[1,1,2,2],['muFuego']*2),('el agua bendita, a dos',ZO('aguab',1),'Luján',[0,1],[1,1,2,2],['muFuego']*2)):
        c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,L);await listos(g);await g.evaluate(PON,[F]);await g.evaluate("([d])=>{const D=DADOS.D;D.z.forEach((z,i)=>z.dist=d[i]);D.u.forEach(u=>{u.fila=0});['Miller','Luján','Kaminski'].forEach(n=>D.u.find(u=>u.n===n).fila=1);DADOS.pinta();const m=DMUE.mata;DMUE.mata=o=>{const r=m(o);__M.push(r?r.co||DSALTO.ACT['m'+o.id].C.o.co:0);return r}}",[di])
        if 'cuchillo' in nom:await g.evaluate("()=>{DADOS.D.u.find(u=>u.n==='Kaminski').fila=0;DADOS.pinta()}")
        await g.wait_for_timeout(500);r=await g.evaluate(JUGADA,[js,un,baja]);chk(f'en la pelea · {nom}: {co[0]}, nadie se desvanece a la antigüita y no queda nada',r['co'][:len(co)]==co and r['sale']==0 and r['mx']>=1 and not r['er'] and r['queda']==0 and r['viv']==0 and r['cartas']==r['vivos'] and not E,[r,E]);await c.close()
    c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,['Caminante','Rezagado','Aullador','Corneta']);await listos(g);await g.evaluate(PON,[F])
    r=await g.evaluate("""async()=>{const D=DADOS.D,e=document.querySelector('.ddC.z'),P=document.querySelector('.ddP'),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const L=[];for(let i=0;i<9;i++){const k=e.cloneNode(true);k.dataset.id='x'+i;P.append(k);L.push(!!DMUE.mata({id:'x'+i,carta:k,capa:P,img:D.z[0].img,vel:1,suena(){},tp:'bala',ras:[]}));k.remove()}const v=DMUE.vivas;t=1e9;await new Promise(r=>setTimeout(r,250));DSALTO.reloj=re;return [L.filter(x=>x).length,v,DMUE.vivas,document.querySelectorAll('.salC').length]}""");chk('si caen más de seis a la vez, los que siguen se desvanecen como antes',r==[6,6,0,0],r)
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._;D.z.forEach(z=>{z.dist=0});DADOS.pinta();const p=A.hiereZ(D.z[0],999,'expl',{u:D.u[0]}).then(()=>'bien',e=>String(e));A.hiereZ(D.z[2],999,'fuego',{u:D.u[0]});D.u[1].hp=0;DADOS.pinta();await new Promise(r=>setTimeout(r,120));const n=document.querySelectorAll('.salC').length;DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),4000))]);await new Promise(r=>setTimeout(r,300));return [n,x,document.querySelectorAll('.salC').length,Object.keys(DSALTO.ACT).length,DMUE.vivas]}""");chk('si se cierra la pelea a media muerte, no queda nada colgado ni truena',r==[3,'bien',0,0,0] and not E,[r,E]);await c.close()
    c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,['Tanquista infectado','Remendado chico','Mammon']);await listos(g);await g.evaluate(PON,[F])
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0];z.volvio=0;const m=DMUE.mata;let n=0;DMUE.mata=o=>{n++;return m(o)};await A.hiereZ(z,z.hp+3,'bala',{u:D.u[0]});const a=[z.hp>0,n,!!document.querySelector(`.ddC[data-id="${z.id}"]`)];await A.hiereZ(z,999,'bala',{u:D.u[0]});a.push(z.hp,n);DMUE.mata=m;return a}""");chk('el que se levanta solo la primera vez no hace su muerte hasta que cae de veras',r==[True,0,True,0,1],r)
    r=await g.evaluate("()=>{const D=DADOS.D,z=D.z[2],e=document.querySelector(`.ddC[data-id=\"${z.id}\"]`);return DADOS._.esMam(z)}");chk('Mammon conserva su muerte: DMUE no lo toca',r is True and "!(x.f&&esMam(x))" in open(JUEGO+'/dados.js',encoding='utf8').read(),r)
    await g.wait_for_timeout(2600)
    r=await g.evaluate("""()=>{const m=DMUE.mata;let n=0;DMUE.mata=o=>{n++;return m(o)};DADOS._.sim(true);for(let i=0;i<4;i++)DADOS.empieza(['Caminante','Bruto','Portador']);DADOS._.sim(false);DMUE.mata=m;return [n,document.querySelectorAll('.salC').length]}""");chk('en las cuentas simuladas nadie se dibuja',r==[0,0],r);await c.close()
    for nom,k,corta in(('menos movimiento',dict(reduced_motion='reduce'),0),('sin sus imágenes',{},1)):
        c,g,E=await abre(b,dict(width=1280,height=720),**k)
        if corta:await g.route('**/fx/salto/quema*',lambda r:r.abort())
        await pelea(g,['Médico infectado','Aullador']);await g.evaluate(PON,[F]);await g.wait_for_timeout(700)
        r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.n==='Dupree'),e=document.querySelector(`.ddC[data-id="${D.z[0].id}"]`);A.hiereZ(D.z[0],999,'bala',{u});u.hp=0;DADOS.pinta();await new Promise(r=>setTimeout(r,60));const a=[e.classList.contains('sale'),document.querySelectorAll('.salC').length,document.querySelector(`.ddC[data-id="${u.id}"]`).classList.contains('ko')];await new Promise(r=>setTimeout(r,1500));return [...a,document.querySelectorAll('.ddC.z').length]}""");chk(f'{nom}: se desvanecen y se apagan como antes',r==[True,0,True,1] and not E,[r,E]);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.203 o posterior y el juego carga las muertes después del motor',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=203 and ix.index('src="dados-salto.js"')<ix.index('src="dados-muerte.js"')<ix.index('src="campana.js"'))
    P=[JUEGO+'/fx/salto/'+n+'.webp' for n in('casco-us','quema','quema-b')];chk('sus tres imágenes nuevas están y no traen pérdida',all(os.path.exists(p) and sinperdida(p) for p in P),P)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await todos(b)
        if '2' in PARTE:await nuestros(b)
        if '3' in PARTE:await enpelea(b)
        await b.close()
    print(f'\n{len(OK)} ok · {len(MAL)} MAL');[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
