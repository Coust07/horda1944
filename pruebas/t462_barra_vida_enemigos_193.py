# t462 · v0.99.193 · LA BARRA DE VIDA DE LOS ENEMIGOS. Raúl, 28-dic 11:38: «si arregla eso».
# La barra existía pero medía 0 px en todos los enemigos con iconos de habilidad (69 de 70). Se revisan los 70, en las tres distancias, en pantalla y en tamaño de celular:
#   la barra se ve con su alto completo, va entre el nombre y los iconos, nada se encima, todo queda dentro de la abertura de su marco, y se vacía con el daño.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
# hasta dónde llega la abertura de cada marco (medido en fx/cz/marco-z-*.webp, en fracción del alto de la carta)
MARCO={'m-comun':.9415,'m-elite':.9478,'m-jefe':.9367,'m-demonio':.959}
LADO={'m-comun':.0856,'m-elite':.075,'m-jefe':.0878,'m-demonio':.0782}
MIDE="""()=>[...document.querySelectorAll('.ddC.z')].filter(e=>!e.classList.contains('sale')).map(e=>{const c=e.querySelector('.cu').getBoundingClientRect(),y=s=>{const n=e.querySelector(s);if(!n)return null;const r=n.getBoundingClientRect();return [(r.top-c.top)/c.height,(r.bottom-c.top)/c.height]},p=e.querySelector('.pg').getBoundingClientRect(),k=parseFloat(getComputedStyle(e).getPropertyValue('--k')),em=parseFloat(getComputedStyle(document.querySelector('.ddP')).fontSize);
 // la gota de la vida no debe tapar la punta de la barra: se pregunta qué hay justo en su orilla derecha
 const q=document.elementFromPoint(p.right-1.5,p.top+p.height/2),pun=!!q&&!!q.closest('.pg')&&e.contains(q);
 return {n:e.querySelector('.pi b').textContent,alto:p.height,debe:.4*em*k,ancho:p.width/c.width,b:y('.pi b'),pg:y('.pg'),hb:y('.hb'),im:y('.im'),pun,ni:e.querySelectorAll('.hb s').length,iz:(S=>S.length?(S[0].getBoundingClientRect().left-c.left)/c.width:.5)([...e.querySelectorAll('.hb s')]),st:[...e.querySelectorAll('.hb .le')].map(x=>{const r=x.getBoundingClientRect();return Math.round((e.querySelector('.vi').getBoundingClientRect().left-(r.left+r.width/2))*10)/10}),mz:[...e.classList].find(x=>x.startsWith('m-'))}})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(AQUI+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.193 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=193)
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c=await b.new_context(viewport=vp);g=await c.new_page();ev=g.evaluate;w=g.wait_for_timeout;E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
            await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
            # una pelea de 6 empezada desde «Probar enemigos»; ya en el turno de un soldado se les cambia la ficha de seis en seis para ver a los 70
            await ev("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=Array(6).fill('Rezagado');DADOS.pinta();0")
            await ev("DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
            for _ in range(600):
                await w(50)
                if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
            await ev("()=>{const D=DADOS.D;D.u.forEach(u=>{u.hp=u.max;u.est={}});window.__ficha=L=>D.z.forEach((z,i)=>{const f=DD_Z.find(q=>q.n===L[i%L.length]);z.f=f;z.n=z.nom=f.n;z.img=f.img;z.cg=f.hab.map(()=>1);z.hp=z.max=f.pg;z.lg=f.leg?f.leg.p:0;z.et=f.n==='Mammon'?1:0;z.est={};z.trae=[];z.oc=z.bl=z.sre=0})}")
            N=await ev("DD_Z.map(z=>z.n)");T=[]
            for i in range(0,len(N),6):
                await ev("(L)=>window.__ficha(L)",N[i:i+6])
                for d in (0,1,2):
                    await ev("(d)=>{DADOS.D.z.forEach(z=>z.dist=d);DADOS.pinta()}",d);await w(750)
                    for r in await ev(MIDE):r['d']=d;T.append(r)
            dig=lambda L:[(r['n'],r['d'],round(r['alto'],1),round(r['debe'],1)) for r in L][:8]
            chk(f'{nom}: se midieron los {len(N)} enemigos en las tres distancias',len(N)>=70 and len(T)>=len(N)*3,[len(N),len(T)])
            m=[r for r in T if r['alto']<r['debe']*.95];chk(f'{nom}: la barra de vida se ve con su alto completo en todos',not m,[len(m),dig(m)])
            m=[r for r in T if not(r['b'][1]<=r['pg'][0]+.002 and (not r['ni'] or r['pg'][1]<=r['hb'][0]+.002))];chk(f'{nom}: va entre el nombre y los iconos, sin encimarse',not m,[(r['n'],r['d'],r['b'],r['pg'],r['hb']) for r in m][:5])
            m=[r for r in T if r['ni'] and r['hb'][1]>MARCO[r['mz']]+.006];chk(f'{nom}: los iconos quedan completos dentro de su marco (antes el marco les tapaba el borde de abajo)',not m,[(r['n'],r['d'],r['mz'],round(r['hb'][1],3)) for r in m][:6])
            m=[r for r in T if not r['pun']];chk(f'{nom}: la gota de la vida no tapa la punta de la barra',not m,[(r['n'],r['d']) for r in m][:8])
            m=[r for r in T if r['iz']<LADO[r['mz']]-.006];chk(f'{nom}: el primer icono no queda bajo el marco',not m,[(r['n'],r['d'],round(r['iz'],3)) for r in m][:8])
            E2=[r for r in T if r['st']];m=[r for r in E2 if min(r['st'])<=0];chk(f'{nom}: las estrellas de los jefes no quedan bajo la gota ({len(set(r["n"] for r in E2))} con estrella)',len(E2)>=30 and not m,[len(E2)]+[(r['n'],r['d'],r['st']) for r in m][:8])
            m=[r for r in T if not(r['im'][1]<=r['b'][0]+.02)];chk(f'{nom}: el dibujo no se mete al nombre',not m,[(r['n'],r['im'],r['b']) for r in m][:5])
            # se vacía con el daño, y Mammon enseña las rayas de sus tres partes
            await ev("(L)=>{window.__ficha(L);DADOS.pinta()}",['Caminante','Mammon']);await w(200)
            r=await ev("""async()=>{const D=DADOS.D;const o=[];for(const h of [1,.5,.1]){D.z.forEach(z=>{z.dist=0;z.hp=Math.max(1,Math.round(z.max*h))});DADOS.pinta();await new Promise(r=>setTimeout(r,900));o.push([...document.querySelectorAll('.ddC.z')].map(e=>{const p=e.querySelector('.pg').getBoundingClientRect(),i=e.querySelector('.pg i').getBoundingClientRect();return Math.round(100*i.width/p.width)}))}
              const M=[...document.querySelectorAll('.ddC.z')].find(e=>/Mammon/.test(e.querySelector('.pi b').textContent)),p=M.querySelector('.pg').getBoundingClientRect();return {o,u:[...M.querySelectorAll('.pg u')].map(u=>{const q=u.getBoundingClientRect();return [Math.round(100*(q.left-p.left)/p.width),+(q.height/p.height).toFixed(2),+q.width.toFixed(2)]})}}""")
            chk(f'{nom}: con el daño la barra se vacía: llena, a la mitad y casi en cero',all(abs(a-100)<=1 for a in r['o'][0]) and all(abs(a-50)<=3 for a in r['o'][1]) and all(a<=14 for a in r['o'][2]),r)
            chk(f'{nom}: en Mammon ya se ven las dos rayas que marcan sus tres partes',len(r['u'])==2 and abs(r['u'][0][0]-33)<=1 and abs(r['u'][1][0]-67)<=1 and all(q[1]>.9 and q[2]>.4 for q in r['u']),r['u'])
            # los soldados, como estaban
            r=await ev("[...document.querySelectorAll('.ddC.u .pg')].map(e=>{const k=parseFloat(getComputedStyle(e.closest('.ddC')).getPropertyValue('--k')),em=parseFloat(getComputedStyle(document.querySelector('.ddP')).fontSize);return [parseFloat(getComputedStyle(e).height),.42*em*k]})")
            chk(f'{nom}: la barra verde de los soldados sigue igual',len(r)>=5 and all(abs(a-b)<.6 for a,b in r),r)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
