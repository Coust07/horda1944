# t488 · v0.99.218 · CADA QUIEN ATACA CON LO QUE TRAE (Raúl, 31-dic: «a Miller le faltan animaciones cuando ataca» · «la animación del Viejo cuando usa la escopeta no sale»).
# En la campaña se les puede dar un arma de otra familia. Con ella sale ESA arma (no la Colt); Miller y Russo ya salen a pegar a puño, con la cacha de la Colt.
# Solo es dibujo: con los mismos dados, la vida, los estados y el registro quedan igual con y sin él. Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
CAMPA="""async(W)=>{CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();
 const L=['Thomas Miller','El Viejo','Eddie Russo'].map(n=>P.plantel.find(s=>s.nom===n));L.forEach((s,i)=>{if(W[i]){if(s.ar)Object.keys(s.ar.cp).forEach(k=>s.ar.cp[k]=1);s.wp={fam:W[i],rg:'E',tp:1,rar:'com',q:[]}}});
 const U=L.map(s=>CAMP.ddSold(s));window.__fin=DADOS.campana({U,Z:['Caminante','Bruto','Rezagado'],bar:{palazo:2,pcab:2,mk2:2,fuego:2,cura:2,bayo:2},tab:'trinchera',mus:0});return U.map(u=>[u.nom,u.ac.map(a=>a.id)])}"""
# un ataque de verdad con los dados puestos: qué dibujo salió, con qué arma, y cómo quedó todo
VE="""async([nom,js,o])=>{o=o||{};const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.h.nom===nom||u.nom===nom),q=s=>document.querySelector(s),R0=window.__R||(window.__R=Math.random),L0=D.log.length;
 D.z.forEach((z,i)=>{z.hp=z.max=400;z.est={};z.rea=1;z.oc=0;z.volvio=1;z.dist=[0,1,1][i]});D.marca=null;D.u.forEach(x=>{x.est={};x.acc=x.rap=0;x.hp=x.max;x.tmp=0;x.pifT=0;x.pierde=0;x.vacio=0;x.ex=x.fa=0;x.muerto=0;x.oculto=0;if(x.cg)Object.keys(x.cg).forEach(k=>x.cg[k]=9)});D.fin=null;D.i=D.ord.findIndex(x=>(x.id||x)===u.id||x===u);DADOS.pinta();
 const sm=DMOM.sabe,f0={};if(o.sin){DMOM.sabe=()=>false;for(const k of Object.keys(DSALTO.FIG)){f0[k]=DSALTO.FIG[k];delete DSALTO.FIG[k]}}
 DADOS.forza(o.d||[15,15]);let nn=0;const rs=setInterval(()=>nn=0,3);Math.random=()=>++nn>5000?R0():.55;
 const L=[],M=new Set(),F=new Set(),iv=setInterval(()=>{const s=[...document.querySelectorAll('.salC')].find(c=>c.querySelector('img[src*="miller-"],img[src*="russo-"],img[src*="viejo"]'));if(s)[...s.querySelectorAll('.salY img')].forEach(i=>F.add(i.src.split('/').pop()));const ar=Object.keys(DMOM._.AF);L.push([s?1:0,q('.momL')?1:0,ar.length]);ar.forEach(k=>M.add(k))},16);
 const mk=DMOM.golpe||null,AR=[];const da=DMOM.da;if(da)DMOM.da=function(x){AR.push(x&&x.id);return da.apply(this,arguments)};
 let er='';const t0=performance.now();try{await Promise.race([eval('(async()=>{'+js+'})()'),new Promise((r,x)=>setTimeout(()=>x('no acabó'),15000))])}catch(e){er=String(e&&e.stack||e)}const ms=Math.round(performance.now()-t0);if(da)DMOM.da=da;
 const W=JSON.stringify({z:D.z.map(z=>[z.hp,z.dist,z.est]),u:D.u.map(u=>[u.hp,u.est,u.cg,u.pifT]),l:D.log.slice(L0).map(x=>x[0])});
 for(let k=0;k<200;k++){if(!DMOM.vivas&&!q('.salC,.momL')&&!Object.keys(DSALTO.ACT).length)break;await new Promise(r=>setTimeout(r,25))}await new Promise(r=>setTimeout(r,250));clearInterval(iv);clearInterval(rs);Math.random=R0;DMOM.sabe=sm;for(const k in f0)DSALTO.FIG[k]=f0[k];
 return {er,W,ms,fig:L.filter(x=>x[0]).length,piezas:[...F].sort(),lz:L.filter(x=>x[1]).length,hp:D.z.map(z=>z.max-z.hp),queda:document.querySelectorAll('.salC,.momL').length+Object.keys(DSALTO.ACT).length,op:+getComputedStyle(q(`.ddC[data-id="${u.id}"]`)).opacity,hu:D.u.map(x=>x.max-x.hp)}}"""
ATA=lambda i,z:"await A.ataca(u,u.h.ac.find(q=>q.id==='%s'),D.z[%d])"%(i,z)
REG="DADOS.refl=1;A.parBot=()=>0;DADOS.forza([19]);await A.pega(D.z[0],D.z[0].f.atq[0],{u,re:1});A.parBot=null;DADOS.refl=0"
async def entra(b,W,vp=dict(width=1280,height=720),**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800);await g.evaluate("document.querySelector('#intro').style.display='none';DADOS.ojos=0;DADOS.refl=0");r=await g.evaluate(CAMPA,W)
    for _ in range(300):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
    await g.wait_for_timeout(2500);await g.evaluate("DADOS._.FRV.t=1e12;DADOS.cfg.mano=0");return c,g,E,r
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        # --- 1. con el arma prestada ---
        for W,L in ((['Whitaker','Dupree','Haskell'],[('Thomas Miller','bar0',1,'el BAR'),('El Viejo','m97',0,'la escopeta, de cerca'),('El Viejo','m97',1,'la escopeta, a media distancia'),('Eddie Russo','lanz0',0,'el lanzallamas')]),(['Novak',None,None],[('Thomas Miller','carab',1,'la carabina')]),(['Kaminski',None,None],[('Thomas Miller','spring',1,'el Springfield')])):
            c,g,E,r=await entra(b,W);ev=g.evaluate
            for nom,id,z,n in L:
                if not any(u[0]==nom and id in u[1] for u in r):chk(f'{nom} con {n}: lo trae',False,r);continue
                a=await ev(VE,[nom,ATA(id,z),{}]);chk(f'{nom} con {n}: sale el arma, sin la Colt, y todo regresa a su lugar',not a['er'] and a['lz']>12 and a['fig']==0 and a['queda']==0 and a['op']==1 and a['hp'][z]>0,a)
                a2=await ev(VE,[nom,ATA(id,z),{}]);s=await ev(VE,[nom,ATA(id,z),dict(sin=1)]);chk('  · solo es dibujo: sin él, la pelea queda idéntica',a2['W']==s['W'],[a2['W'][:400],s['W'][:400]])   # la primera vez no cuenta: hay pasivas que solo valen en el primer ataque de la pelea
                f=await ev(VE,[nom,ATA(id,z),dict(d=[3,3])]);chk('  · si falla, también sale y nadie se atora',not f['er'] and f['lz']>12 and f['fig']==0 and f['queda']==0 and f['op']==1,f)
                q=await ev(VE,[nom,ATA(id,z),dict(d=[1,1])]);chk('  · con pifia',not q['er'] and q['fig']==0 and q['queda']==0 and q['op']==1,q)
                x=await ev(VE,[nom,ATA(id,z),dict(d=[20,8,8])]);chk('  · con crítico',not x['er'] and x['lz']>12 and x['queda']==0 and x['hp'][z]>a['hp'][z],[x['hp'],a['hp'],x['er']])
            if W[1]=='Dupree':
                for nom in ('El Viejo','Thomas Miller'):
                    a=await ev(VE,[nom,REG,{}]);chk(f'{nom} para el golpe y contesta con su arma nueva, no con la Colt',not a['er'] and not any('miller-' in i or 'viejo-' in i for i in a['piezas']) and a['queda']==0 and a['op']==1 and a['hp'][0]>0,a)
                a=await ev(VE,['El Viejo',ATA('colt',1),{}]) if any(u[0]=='El Viejo' and 'colt' in u[1] for u in r) else None
                if a:chk('y si usa la Colt, sale él con la Colt como siempre',not a['er'] and a['fig']>12 and a['queda']==0,a)
            chk('sin errores ('+'/'.join(str(x) for x in W)+')',not E,E);await c.close()
        # --- 2. a puño ---
        c,g,E,r=await entra(b,[None]*3);ev=g.evaluate
        for nom,pz in (('Thomas Miller','miller'),('Eddie Russo','russo')):
            a=await ev(VE,[nom,ATA('pun0',0),{}]);chk(f'{nom} a puño: sale él, con sus piezas, y le pega',not a['er'] and a['fig']>20 and any(pz+'-brazos' in i for i in a['piezas']) and a['queda']==0 and a['op']==1 and a['hp'][0]>0,a)
            a2=await ev(VE,[nom,ATA('pun0',0),{}]);s=await ev(VE,[nom,ATA('pun0',0),dict(sin=1)]);chk('  · solo es dibujo: sin él, la pelea queda idéntica',a2['W']==s['W'],[a2['W'][:400],s['W'][:400]])
            for d,n in (([3,3],'si falla'),([1,1],'con pifia'),([20,8,8],'con crítico')):
                f=await ev(VE,[nom,ATA('pun0',0),dict(d=d)]);chk('  · '+n,not f['er'] and f['queda']==0 and f['op']==1 and (f['fig']>12 or d[0]==1),f)
        for nom,id,z,pz in (('Thomas Miller','colt',1,'miller'),('Eddie Russo','colt',1,'russo'),('El Viejo','pala0',0,'viejopala')):
            a=await ev(VE,[nom,ATA(id,z),{}]);chk(f'{nom} · {id}: como estaba',not a['er'] and a['fig']>20 and any(pz+'-' in i for i in a['piezas']) and a['queda']==0 and a['hp'][z]>0,a)
        chk('sin errores (con lo suyo)',not E,E);await c.close()
        # --- 3. en el celular ---
        c,g,E,r=await entra(b,['Whitaker','Dupree',None],dict(width=844,height=390),has_touch=True);ev=g.evaluate
        for nom,id,z,k in (('El Viejo','m97',0,'lz'),('Thomas Miller','bar0',1,'lz'),('Eddie Russo','pun0',0,'fig')):
            a=await ev(VE,[nom,ATA(id,z),{}]);chk(f'en el celular · {nom} · {id}',not a['er'] and a[k]>12 and a['queda']==0 and a['op']==1,a)
        chk('sin errores (celular)',not E,E);await c.close();await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
