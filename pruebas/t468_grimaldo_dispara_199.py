# t468 · v0.99.199 · LA PRUEBA CON GRIMALDO: SE ASOMA DE SU CARTA Y DISPARA. Raúl, 28-dic 17:28: «si lo calamos con sachesz»; su dibujo de espaldas llegó el 29-dic.
#   1) desde que se tiran los dados está afuera, de espaldas y apuntándole a su blanco, y ahí se espera; 2) la bala sale de la boca de su fusil, con el fogonazo pegado;
#   3) regresa y no deja nada; 4) con los mismos dados hace el mismo daño que antes: es solo dibujo; 5) si falla también tira; si es pifia se mete sin tirar;
#   6) la carta que le tira a varios no lo mete entre un tiro y otro, y cambia de lado si hace falta; 7) lo que grita sale arriba del casco y enfrente de él;
#   8) los demás tiran como siempre, y él también si no han bajado sus piezas, si trae otra arma o con menos movimiento.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,os
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700],flush=True)
PON="""([F,di,t])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i];z.hp=z.max;z.est={};z.oc=0});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0;u.pifT=0;u.pierde=0;u.vacio=0;Object.keys(u.cg).forEach(k=>u.cg[k]=8)});D.sel=null;D.fin=null;if(t)D.i=D.ord.indexOf(D.u.find(q=>q.n===t).id);DADOS.pinta()}"""
# una acción de verdad; cada 15 ms se apunta cómo va
VE="""async([js,un])=>{const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.n===un),L=[],B=[],q=s=>document.querySelector(s);const b0=A.suena;const an=DSALTO.golpe,G=[];DSALTO.golpe=o=>{const g=an(o);if(o.id===u.id)G.push({ya:!!o.ya,bl:+o.blanco.dataset.id,g});return g};
 const iv=setInterval(()=>{const s=[...document.querySelectorAll('.salC')].find(c=>c.querySelector('img[src*="sanchez-"]')),g=G.length&&G[G.length-1].g,e=q(`.ddC[data-id="${u.id}"]`),t=q('.ddTr'),bz=s&&[...s.querySelectorAll('.salY img')].find(i=>/brazos/.test(i.src)),fl=s&&[...s.querySelectorAll('.salT')].find(i=>/flash/.test(i.src)&&+i.style.opacity>0),gl=q(`.ddGl.on[data-de="${u.id}"]`);
  L.push({sal:s?1:0,op:e?+getComputedStyle(e).opacity:1,bz:bz?bz.getBoundingClientRect().toJSON():null,d20:!!q('.ddT,.ddYa,canvas.ddD,.ddMes')||0,fl:fl?fl.getBoundingClientRect().toJSON():null});
  if(t&&!B.length&&g){const r=t.getBoundingClientRect(),m=g.boca();B.push({x:parseFloat(t.style.left),y:parseFloat(t.style.top),m})}
  if(gl&&!B.gl){const c=s?s.querySelector('.salK').getBoundingClientRect():null,r=gl.getBoundingClientRect();B.gl={y:r.bottom,z:+getComputedStyle(gl).zIndex,nu:gl.classList.contains('nu'),ca:c&&c.top,fuera:!!s}}},15);
 const er=await Promise.resolve(eval(js)(D,A,u)).then(()=>'',e=>String(e));const fuera=0;await new Promise(r=>setTimeout(r,1300));clearInterval(iv);DSALTO.golpe=an;
 const V=L.map(x=>x.sal);return {er,G:G.map(x=>({ya:x.ya,bl:x.bl,s:x.g.C.s,gb:x.g.C.gb,ga:x.g.C.ga,sin:x.g.sin})),pri:V.indexOf(1),veces:V.reduce((n,v,i)=>n+(v&&!V[i-1]?1:0),0),n:V.filter(Boolean).length,esc:L.filter(x=>x.sal).every(x=>x.op===0),bala:B[0]||null,gl:B.gl||null,flash:L.some(x=>x.fl),queda:document.querySelectorAll('.salC').length,op:+getComputedStyle(q(`.ddC[data-id="${u.id}"]`)).opacity,hp:D.z.map(z=>z.max-z.hp),fuera}}"""
async def abre(b,vp=dict(width=1280,height=720),**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}");return c,g,E
async def pelea(g,L,rap=0):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1600)
    await g.evaluate("([L,r])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug='trinchera';DADOS.pinta();DADOS.modo(r);DADOS.cfg.mano=0}",[L,rap])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(500)
TIRA="(D,A,u)=>{DADOS.forza([%s]);const r=Math.random;let s=918273;Math.random=()=>{s=(s*48271)%%2147483647;return s/2147483647};return A.ataca(u,u.h.ac[0],D.z[%d]).finally(()=>Math.random=r)}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c,g,E=await abre(b);ev=g.evaluate;w=g.wait_for_timeout
        await pelea(g,['Caminante','Bruto','Rezagado']);FR=['Sánchez','Dupree','Luján']
        for _ in range(100):
            if await ev("DSALTO.listo('h-fusilero.jpg','bala')"):break
            await w(100)
        chk('al armar la pelea ya van bajando sus piezas',await ev("DSALTO.listo('h-fusilero.jpg','bala')"));await ev("DADOS._.FRV.t=1e12")
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,[TIRA%('15,15',1),'Sánchez']);d1=r['hp']
        chk('sale una sola vez, desde que se tiran los dados, y su carta de verdad se esconde mientras',r['er']=='' and r['veces']==1 and r['pri']<20 and r['esc'] and len(r['G'])==1,r)
        chk('la bala sale de la boca de su fusil y se ve el fogonazo',r['bala'] and abs(r['bala']['x']-r['bala']['m']['x'])<14 and abs(r['bala']['y']-r['bala']['m']['y'])<14 and r['flash'],r['bala'])
        chk('le apunta para arriba al del fondo (gira el cuerpo y los brazos)',r['G'][0]['s']==1 and r['G'][0]['gb']<-8 and r['G'][0]['ga']<-10,r['G'])
        chk('le pega y al terminar no queda nada afuera: su carta vuelve',r['hp'][1]>0 and r['queda']==0 and r['op']==1,r)
        # v0.99.213: ya no hay frente ni atrás y Grimaldo es el primero de la línea por la izquierda: no le queda ningún enemigo a ese lado. Para ver el tiro volteado se le pasa un momento al otro extremo.
        await ev("(()=>{const D=DADOS.D;D.u.push(D.u.splice(D.u.findIndex(u=>u.n==='Sánchez'),1)[0]);DADOS.pinta()})()");await w(1100)
        await ev(PON,[FR,[0,2,1],'Sánchez']);await w(300);r=await ev(VE,[TIRA%('15,15',0),'Sánchez']);chk('al que está a su izquierda le tira volteado',r['G'][0]['s']==-1 and r['hp'][0]>0 and r['queda']==0,r)
        await ev("(()=>{const D=DADOS.D;D.u.unshift(D.u.pop());DADOS.pinta()})()");await w(1100)
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,[TIRA%('3,3',1),'Sánchez']);chk('si falla también se asoma y dispara',r['hp']==[0,0,0] and r['veces']==1 and r['bala'] and not r['G'][0]['sin'] and r['queda']==0,r)
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{DADOS.forza([1,1]);DADOS.forzaP([10]);return A.ataca(u,u.h.ac[0],D.z[1])}",'Sánchez']);chk('con pifia (se le traba) se mete sin tirar',r['veces']==1 and r['G'][0]['sin'] and not r['bala'] and r['queda']==0 and r['op']==1,r)
        # --- a varios
        await ev(PON,[FR,[1,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{DADOS.forza([15,15,16,16]);return A.multi(u,Object.assign({},u.h.ac[0],{cg:0,nb:2,n:'Dos en fila',d:'1d10+2',carta:1}),D.z[0])}",'Sánchez'])
        chk('«Dos en fila»: los dos tiros sin meterse a su carta, cada quien con su lado',r['veces']==1 and len(r['G'])==2 and r['G'][1]['ya'] and not r['G'][0]['ya'] and r['G'][0]['bl']!=r['G'][1]['bl'] and r['hp'][0]>0 and r['hp'][2]>0 and r['queda']==0,r)
        # --- vigilancia: sale, apunta y tira de una vez
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{D.vig=u.id;return A.pega(D.z[0],D.z[0].f.atq[0],{u:D.u.find(q=>q.n==='Dupree'),re:1})}",'Sánchez']);chk('vigilando: sale y tira',r['er']=='' and r['veces']==1 and r['bala'] and r['hp'][0]>0 and r['queda']==0,r)
        # --- lo que grita
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{DADOS.forza([15,15]);A.FRV.t=-1e12;A.FRV.fin=0;const f=A.dice;return new Promise(async s=>{const p=A.ataca(u,u.h.ac[0],D.z[1]);await new Promise(r=>setTimeout(r,700));A.dice(u,'k',1);await p;s()})}",'Sánchez']);await ev("DADOS._.FRV.t=1e12")
        chk('lo que grita mientras anda afuera va arriba de su casco y enfrente de él',r['gl'] and r['gl']['fuera'] and r['gl']['nu'] and r['gl']['z']==46 and r['gl']['y']<r['gl']['ca']+10,r['gl'])
        # --- los demás, igual que siempre
        await ev(PON,[FR,[0,2,1],'Kaminski']);r=await ev(VE,["(D,A,u)=>{DADOS.forza([15,15]);return A.ataca(u,u.h.ac[0],D.z[1])}",'Kaminski']);chk('Kaminski tira como siempre',r['veces']==0 and r['G']==[] and r['hp'][1]>0,r)
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{DADOS.forza([15,15]);const h=u.h;u.h=Object.assign({},h,{ac:[Object.assign({},h.ac[0],{id:'colt',n:'Colt 1911'}),h.ac[1]]});const cg=u.cg;u.cg={colt:7};return A.ataca(u,u.h.ac[0],D.z[1]).finally(()=>{u.h=h;u.cg=cg})}",'Sánchez']);chk('si trae otra arma en la mano no sale con el Garand',r['veces']==0 and r['hp'][1]>0,r)
        await ev(PON,[FR,[0,2,1],'Sánchez']);r=await ev(VE,["(D,A,u)=>{const f=DSALTO.FIG['h-fusilero.jpg'];delete DSALTO.FIG['h-fusilero.jpg'];const r0=Math.random;let s=918273;DADOS.forza([15,15]);Math.random=()=>{s=(s*48271)%2147483647;return s/2147483647};return A.ataca(u,u.h.ac[0],D.z[1]).finally(()=>{Math.random=r0;DSALTO.FIG['h-fusilero.jpg']=f})}",'Sánchez'])
        chk('con los mismos dados hace el mismo daño que sin salirse (es solo dibujo)',r['veces']==0 and r['hp'][1]==d1[1] and d1[1]>0,[d1,r['hp']])
        chk('sin errores',not E,E);await c.close()
        # --- rápido, menos movimiento y celular
        c,g,E=await abre(b);await pelea(g,['Caminante','Bruto'],1);await g.wait_for_timeout(1500);await g.evaluate(PON,[FR,[0,2],'Sánchez']);r=await g.evaluate(VE,[TIRA%('15,15',1),'Sánchez']);chk('en RÁPIDO también se asoma y no estorba',r['er']=='' and r['veces']==1 and r['bala'] and r['hp'][1]>0 and r['queda']==0 and not E,r);await c.close()
        c,g,E=await abre(b,reduced_motion='reduce');await pelea(g,['Caminante','Bruto']);await g.evaluate(PON,[FR,[0,2],'Sánchez']);r=await g.evaluate(VE,[TIRA%('15,15',1),'Sánchez']);chk('con menos movimiento tira como siempre',r['veces']==0 and r['hp'][1]>0 and not E,r);await c.close()
        c,g,E=await abre(b,dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True);await pelea(g,['Caminante','Bruto']);await g.wait_for_timeout(1500);await g.evaluate(PON,[FR,[0,2],'Sánchez']);r=await g.evaluate(VE,[TIRA%('15,15',1),'Sánchez']);chk('en el celular también',r['er']=='' and r['veces']==1 and r['bala'] and r['queda']==0 and not E,r);await c.close()
        await b.close();print(f'\n{len(OK)} bien, {len(MAL)} mal');[print('  FALLÓ:',m) for m in MAL]
asyncio.run(main())
