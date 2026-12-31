# t473 · v0.99.204 · EL ARO SE CIERRA CUANDO TE LLEGA EL GOLPE. Raúl, 29-dic 08:36: «si empieza» (puntos 2 y 9 de la auditoría de animaciones: «El aro se cierra justo cuando la garra te alcanza, y si le atinas, ahí mismo rebota. El tiempo para atinarle y la dificultad no cambian»).
#   1) la velocidad del aro, sus ventanas y la dificultad son las de siempre;
#   2) el golpe de cada enemigo del mapa 1 llega a la misma hora en que se cierra el aro, y ahí se queda quieto hasta saber cómo le fue;
#   3) si le atinas, rebota desde donde estaba (sin brincar a otro lado); si no, sigue y pega;
#   4) exacto = no le quita vida y le contestan · a medias = la mitad · tarde o sin tocar = completo;
#   5) los dados de daño caen fuera de su carta; el tiro de regreso de Grimaldo ya es el nuevo; el que no sabe salirse de su carta lo hace como antes; si se cierra la pelea a medio aro no queda nada colgado.
# v0.99.212: los jefes (El Sacristán, Mammon) ya pegan en dos tiempos; aquí la hora del golpe se compara con el cierre del PRIMER aro, y el toque de prueba vale para los dos (los dos tiempos los revisa t481).
# Corre contra :8766 (o el puerto que se le pase). t473 … <puerto> <parte>: 1 = coreografías con el reloj a mano, 2 = en la pelea; sin parte, las dos.
import asyncio,os,re,sys
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '12'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1500],flush=True)
LEJOS={'Escupitajo','Jeringa','Cornetazo','Caja fuerte','Mordida','Mil brazos','Incensario','Frío en la nuca'}      # los que pegan sin acercarse (o con algo que avientan): ellos casi no se mueven de su lugar
PON="""([F,di])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i];z.est={};z.hp=z.max;z.oc=0;z.volvio=1});D.muertos=[];D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0;u.regalo=null});D.cub=null;D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n==='Kaminski').id);DADOS.pinta()}"""
# un golpe normal con el reloj a mano: llega a la hora pedida, espera, y las dos versiones (le pega o se lo paran) están en la misma postura
JUNTO="""async([nz,na,un])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un),a=z.f.atq.find(a=>a.n===na),r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const o={},q=i=>document.querySelector(`.ddC[data-id="${i}"]`);
 const g=A.saltaZ(z.id,u.id,a.t,'si',null,null,na,{freno:1});if(!g){DSALTO.reloj=re;return null}const X=1500;g.aLas(X);let pega=0;g.pega.then(()=>pega=pega||t||1);
 const pose=()=>{const S=g===gg?S1:gg.C.kk.closest('.salC');return [...S.querySelectorAll('.salY img')].map(i=>{const r=i.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})};let gg=g;const S1=g.C.kk.closest('.salC');
 const bl=()=>{const r=q(u.id).getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]},B0=bl(),mv=()=>Math.max(...bl().map((v,i)=>Math.abs(v-B0[i])));t=X-g.PEGA-40;await r2();const p0=pose();t=X-60;await r2();const pa=pose();t=X;await r2();const p1=pose();t=X+90;await r2();const p2=pose();o.antes=pega;o.blanco=mv();o.quieto=Math.max(...p1.map((r,i)=>Math.max(...r.map((v,j)=>Math.abs(v-p2[i][j])))));o.vino=Math.max(...p0.map((r,i)=>Math.abs(r[0]-p1[i][0])+Math.abs(r[1]-p1[i][1])));
 const w=q(z.id).offsetWidth;
 if(a.t!=='bala'){gg=A.saltaZ(z.id,u.id,a.t,'para',null,null,na,{como:g.C});g.corta();const p3=pose();o.igual=p3.length===p2.length?Math.max(...p3.map((r,i)=>p2[i][2]-p2[i][0]<3&&r[2]-r[0]<3?0:Math.max(...r.map((v,j)=>Math.abs(v-p2[i][j])))/w)):9;o.son=(gg.C.q.sones||[]).filter(s=>s[0]<gg.C.q.PEGA-13).length;t+=8;await r2();t+=180;await r2();const p4=pose();o.rebota=Math.max(...p4.map((r,i)=>Math.max(...r.map((v,j)=>Math.abs(v-p3[i][j])))/w));o.uno=document.querySelectorAll('.salC').length;o.blanco=Math.max(o.blanco,mv())}
 else{g.sigue();await r2();t+=40;await r2();o.pega=pega}
 t+=9000;await r2();await new Promise(r=>setTimeout(r,40));o.queda=document.querySelectorAll('.salC').length;o.act=Object.keys(DSALTO.ACT).length;o.op=getComputedStyle(q(z.id)).opacity;DSALTO.reloj=re;return o}"""
# un ataque normal de verdad, tocando a dt ms de que se cierre (null = no tocar)
PEGA="""async([nz,ix,un,dt])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un),a=z.f.atq[ix];z.hp=z.max;z.est={};u.hp=u.max;u.est={};u.tmp=0;z.vta=null;DADOS.pinta();await new Promise(r=>setTimeout(r,250));const o={n:a.n,tp:a.t,L:[]};let tc=0,X=null;DADOS.refl=1;A.parBot=(u,z,q)=>{if(!tc){tc=q.tc;o.d=q.d;o.v=[q.an,q.ta,q.ea,q.ed].map(Math.round)}return dt};
 const g0=DSALTO.golpe;DSALTO.golpe=q=>{const g=g0(q);o.L.push([q.modo,q.freno?1:0,q.en?1:0,q.id===u.id?'u':'z']);if(g){const f=g.aLas;g.aLas=x=>{X=x;f(x)};if(q.id===z.id&&(q.freno||q.en))g.pega.then(()=>{o.llega=o.llega||performance.now()})}return g};
 const c=document.querySelector(`.ddC[data-id="${u.id}"]`).getBoundingClientRect();let xs=null;const d0=DTIRO.dados;DTIRO.dados=(L,q)=>{if(!xs)xs=q.x;return d0(L,q)};DADOS.forza([15]);
 const er=await A.pega(z,a,{u,re:1}).then(()=>0,e=>String(e));DSALTO.golpe=g0;DTIRO.dados=d0;A.parBot=null;DADOS.refl=0;o.er=er;o.hu=u.max-u.hp;o.hz=z.max-z.hp;o.junto=X==null?null:Math.round(X-tc);o.tarda=o.llega?Math.round(o.llega-tc):null;o.r=DADOS._.parUlt?DADOS._.parUlt.r:null;o.fuera=xs==null?null:(xs<c.left||xs>c.right);await new Promise(r=>setTimeout(r,900));o.queda=document.querySelectorAll('.salC,.ddPy').length;return o}"""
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
    await g.evaluate("DADOS.modo(0);DADOS.cfg.mano=0;0")
    for _ in range(100):
        if await g.evaluate("DADOS.D.z.every(z=>!DSALTO.FIG[z.img]||DSALTO.listo(z.img))"):break
        await g.wait_for_timeout(100)
    await g.wait_for_timeout(300)
async def junto(b):
    c,g,E=await abre(b,dict(width=1280,height=720));await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
    Z=await g.evaluate("DD_Z.filter(z=>DSALTO.FIG[z.img]&&z.n!=='Mammon').map(z=>({n:z.n,jefe:!!z.jefe,a:z.atq.map(a=>[a.n,a.t])}))");await c.close();J=[z for z in Z if z['jefe']];T=[z for z in Z if not z['jefe']]
    G=[T[i:i+5] for i in range(0,len(T),5)]+[J[i:i+3] for i in range(0,len(J),3)];R=[];n=0;SIN=[]
    for L in G:
        c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,[z['n'] for z in L]);await g.evaluate(PON,[['Sánchez','Dupree','El Viejo'],[0]*len(L)]);await g.wait_for_timeout(1500)
        for z in L:
            for na,tp in z['a']:
                for un in('Sánchez','El Viejo'):
                    r=await g.evaluate(JUNTO,[z['n'],na,un])
                    if r is None:SIN.append((z['n'],na));continue
                    n+=1;bien=r['antes']==0 and r['quieto']<=6 and r['blanco']<=1.5 and r['vino']>6 and r['queda']==0 and r['act']==0 and r['op']=='1' and (r.get('pega',0)>0 if tp=='bala' else r['igual']<(.35 if z['n'] in('Alambrado','El Carnicero') else .12) and (r['rebota']>.12 or na in LEJOS) and r['son']==0 and r['uno']==1)
                    if not bien:R.append((z['n'],na,tp,un,r));print('  ·',z['n'],na,tp,un,{k:round(v,3) if isinstance(v,float) else v for k,v in r.items()},flush=True)
        if E:R.append(E)
        await c.close()
    chk(f'{n} golpes normales de {len(Z)} enemigos: llegan a la hora del aro, ahí se quedan quietos sin mover todavía a su blanco y, si se lo paran, rebotan desde esa misma postura y no lo mueven',not R and not SIN,[R,SIN])
async def enpelea(b):
    R=[];n=0
    for Q,A in((['Caminante','Bruto','Soldado infectado'],[('Caminante',0),('Bruto',0),('Soldado infectado',0)]),(['Francotirador infectado','Perro infectado','El Sacristán'],[('Francotirador infectado',0),('Perro infectado',0),('El Sacristán',0)]),(['Oficial infectado','Mammon'],[('Oficial infectado',0),('Mammon',0)])):
        c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,Q);await g.evaluate(PON,[['Sánchez','Dupree','El Viejo'],[0]*len(Q)]);await g.wait_for_timeout(500)
        for nz,ix in A:
            V={}
            for dt in(0,-90,90,None):
                r=await g.evaluate(PEGA,[nz,ix,'Sánchez',dt]);V[dt]=r;n+=1
            x=V[0];lleno=V[None]['hu']
            chk(f"{nz} · «{x['n']}»: el golpe está citado a la misma hora en que se cierra el aro",all(v['junto'] is not None and abs(v['junto'])<=1 for v in V.values()),{k:(v['junto'],v['tarda'],v['L']) for k,v in V.items()})
            chk(f"{nz} · «{x['n']}»: exacto no le quita nada y le contestan con el tiro nuevo; verde, la mitad; sin tocar, completo",x['r']==2 and x['hu']==0 and x['hz']>0 and any(q[3]=='u' for q in x['L']) and V[-90]['r']==1 and V[90]['r']==1 and V[-90]['hu']>0 and V[90]['hz']==0 and V[None]['r']==0 and lleno>0,{k:(v['r'],v['hu'],v['hz'],v['L']) for k,v in V.items()})
            chk(f"{nz} · «{x['n']}»: los dados caen a un lado de su carta, no truena y no queda nada",all(v['fuera'] and not v['er'] and v['queda']==0 for v in V.values()),{k:(v['fuera'],v['er'],v['queda']) for k,v in V.items()})
        chk('sin errores de página con '+', '.join(Q),not E,E);await c.close()
    c,g,E=await abre(b,dict(width=1280,height=720));await pelea(g,['El Trapero','Caminante']);await g.evaluate(PON,[['Sánchez','Dupree','El Viejo'],[0,0]]);await g.wait_for_timeout(500)
    r=await g.evaluate(PEGA,['El Trapero',0,'Dupree',0]);chk('el que no sabe salirse de su carta lo hace como antes: primero el aro y luego el golpe',r['r']==2 and r['junto'] is None and r['hu']==0 and r['hz']>0 and not r['er'] and r['queda']==0,r)
    r=await g.evaluate(PEGA,['Caminante',0,'Dupree',0]);chk('el que no tiene su dibujo de espaldas contesta como siempre',r['r']==2 and r['hz']>0 and not any(q[3]=='u' for q in r['L']) and r['queda']==0,r)
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[1],u=D.u.find(u=>u.n==='Dupree');DADOS.refl=1;A.parBot=()=>null;DADOS.forza([15]);const p=A.pega(z,z.f.atq[0],{u,re:1}).then(()=>'bien',e=>String(e));for(let i=0;i<200&&!document.querySelector('.ddPy');i++)await new Promise(r=>setTimeout(r,20));const v=!!document.querySelector('.ddPy')&&!!document.querySelector('.salC');DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),4000))]);await new Promise(r=>setTimeout(r,400));A.parBot=null;DADOS.refl=0;return [v,x,document.querySelectorAll('.salC,.ddPy').length,Object.keys(DSALTO.ACT).length]}""");chk('si se cierra la pelea a medio aro, no queda nada colgado ni truena',r==[True,'bien',0,0] and not E,[r,E]);await c.close()
    for vp in(dict(width=1280,height=720),dict(width=844,height=390),dict(width=1920,height=1080)):
        c,g,E=await abre(b,vp);await pelea(g,['Caminante','Aullador']);r=await g.evaluate("""()=>{const D=DADOS.D,L=[];for(const f of [0,1]){D.u.forEach((u,i)=>u.fila=(i%2===f)?0:1);DADOS.pinta();for(const u of D.u){const e=document.querySelector(`.ddC[data-id="${u.id}"]`).getBoundingClientRect();for(const n of [1,2,4,7]){const T={L:Array.from({length:n},()=>({d:6,v:3}))},o=DADOS._.parLado(u,T);L.push([u.n,n,o.x<e.left-4||o.x>e.right+4,o.x>0&&o.x<innerWidth])}}}return L.filter(q=>!q[2]||!q[3])}""");chk(f"a {vp['width']} de ancho los dados siempre caben a un lado de cualquiera de los seis",not r and not E,[r,E]);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();d=limpio(open(JUEGO+'/dados.js',encoding='utf8').read())
    chk('la versión es la 0.99.204 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=204)
    chk('la velocidad del aro, sus ventanas y la dificultad son las de siempre',"const PAR_VEL={3:1000,6:850,9:700,12:580,15:480,18:400},PAR_V=[[205,145,75,60],[165,120,65,55],[125,95,50,40]],PAR_K=[1.3,1,.75]" in d and "w=(1+.05*Math.max(-2,des))*(tac?1.2:1)" in d and "pri?1.25:1" in d)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await junto(b)
        if '2' in PARTE:await enpelea(b)
        await b.close()
    print(f'\n{len(OK)} ok · {len(MAL)} MAL');[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
