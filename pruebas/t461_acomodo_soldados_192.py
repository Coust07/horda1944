# t461 · v0.99.192 · EL ACOMODO DE LOS SOLDADOS. Raúl, 28-dic 10:44, con la foto de la opción 2 («una línea, separada»):
# «va, nos esperamos a Fable; primero lo primero, pon esa opción que me diste para el acomodo de los soldados».
#   1) el frente en su recuadro al centro; los de atrás más chicos y más oscuros, a los lados, en recuadros con su letrero ATRÁS;
#   2) nada se tapa: ni las cartas entre ellas, ni el letrero con las marcas, ni la vida de los enemigos de CERCA, ni la columna ATAQUE BASE (también con 3 ataques);
#   3) los recuadros siguen a los soldados cuando cambian de fila, y las reglas de frente y atrás NO cambian.
# Desde la 0.99.194 la Trinchera tiene su propio acomodo (t463): aquí se pelea en las Ruinas, que sigue con el de siempre.
# Corre contra :8766 (o el puerto que se le pase).
# RETIRADA en la v0.99.213 (30-dic-2026): se quitaron el frente y el atrás. Lo que cuidaba esta prueba lo cuida ahora t482_sin_frente_ni_atras_213.py. Se deja escrita como historia.
import sys;print('t461: retirada en la v0.99.213 (ya no hay frente ni atrás); ver t482');sys.exit(0)
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
# pone a los primeros kf al frente, le da el turno a uno y deja a los enemigos en CERCA. Las cartas se deslizan: se mide después de esperar
PON="""([kf,t])=>{const D=DADOS.D;D.z.forEach(z=>z.dist=0);D.u.forEach((u,i)=>{u.fila=i<kf?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0});D.sel=null;if(t)D.i=D.ord.indexOf(D.u.find(q=>q.n===t).id);DADOS.pinta()}"""
MIDE="""()=>{const D=DADOS.D,R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}},cho=(a,b,m=2)=>Math.min(a.r,b.r)-Math.max(a.l,b.l)>m&&Math.min(a.b,b.b)-Math.max(a.t,b.t)>m,den=(a,c)=>a.l>=c.l-1&&a.r<=c.r+1&&a.t>=c.t-1&&a.b<=c.b+1;
 const E=u=>document.querySelector(`.ddC.u[data-id="${u.id}"]`),U=D.u.map(u=>({n:u.n,f:u.fila,q:R(E(u)),w:E(u).offsetWidth,h:E(u).offsetHeight,atr:E(u).classList.contains('atr')})),em=parseFloat(getComputedStyle(document.querySelector('.ddP')).fontSize);
 const F=[...document.querySelectorAll('.fm')].map(e=>({v:!e.classList.contains('no')&&+getComputedStyle(e).opacity>.95,q:R(e),b:e.querySelector('b')?{t:e.querySelector('b').textContent,q:R(e.querySelector('b'))}:null}));
 const enc=[];U.forEach((a,i)=>U.slice(i+1).forEach(b=>{if(cho(a.q,b.q))enc.push([a.n,b.n])}));
 const marcas=[...document.querySelectorAll('.ddC.u>.gp,.ddC.u>.q,.ddC.u>.ca')].map(R),let_=F.filter(f=>f.v&&f.b).filter(f=>marcas.some(m=>cho(f.b.q,m,1))).length;
 const vid=[...document.querySelectorAll('.ddC.z .vi')].map(e=>{const r=e.getBoundingClientRect(),q=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!q&&(q===e||e.contains(q)||e.parentNode.contains(q))});
 const bs=document.querySelector('.ba .bs'),col=bs?U.filter(a=>cho(a.q,R(bs))).map(a=>a.n):null,yo=document.querySelector('.ba .yo');
 return {em,enc,let_,vid,col,yo:yo?U.filter(a=>cho(a.q,R(yo))).map(a=>a.n):[],W:innerWidth,izq:Math.min(...U.map(a=>a.q.l)),der:Math.max(...U.map(a=>a.q.r)),mon:document.querySelector('.mn .mo.d')?R(document.querySelector('.mn .mo.d')).l:9999,
  fr:U.filter(a=>!a.f).map(a=>[+(a.w/em).toFixed(2),+(a.h/em).toFixed(2),a.atr]),at:U.filter(a=>a.f).map(a=>[+(a.w/em).toFixed(2),+(a.h/em).toFixed(2),a.atr]),
  caja:{vis:F.map(f=>f.v),let:F.map(f=>f.b&&f.b.t),frente:F[0].v&&U.every(a=>a.f?!cho(a.q,F[0].q):den(a.q,F[0].q)),atras:U.filter(a=>a.f).every(a=>F.slice(1).filter(f=>f.v&&den(a.q,f.q)).length===1),entre:F.some((a,i)=>a.v&&F.slice(i+1).some(b=>b.v&&cho(a.q,b.q,1)))}}}"""
async def pelea(b,vp,L):
    c=await b.new_context(viewport=vp);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800)
    await g.evaluate("(L)=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.cfg.lug='ruinas';DADOS.pinta()}",L)
    await g.evaluate("DADOS.modo(1);0");await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(400);return c,g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(AQUI+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.192 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=192)
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c,g,E=await pelea(b,vp,['Caminante','Bruto','Rezagado','Médico infectado','Soldado infectado']);ev=g.evaluate;w=g.wait_for_timeout
            n=await ev("DADOS.D.u.length");R={}
            for kf in range(1,n+1):
                await ev(PON,[kf,'Kaminski']);await w(950);R[kf]=await ev(MIDE)
            r=R[3]
            chk(f'{nom}: 3 y 3 · el frente sigue a 5.7×7.3 y los de atrás van más chicos (4.8×6.15), marcados como «atr»',all(abs(a[0]-5.7)<.12 and abs(a[1]-7.3)<.12 and not a[2] for a in r['fr']) and all(abs(a[0]-4.8)<.12 and abs(a[1]-6.147)<.12 and a[2] for a in r['at']),[r['fr'],r['at']])
            chk(f'{nom}: tres recuadros: el del frente sin letrero y los dos de atrás con «ATRÁS»',r['caja']['vis']==[True,True,True,False,False] and r['caja']['let'][:3]==[None,'ATRÁS','ATRÁS'],r['caja'])
            chk(f'{nom}: con cualquier reparto (de 1 a {n} al frente) cada soldado queda dentro de su recuadro, y el del frente no agarra a ninguno de atrás',all(v['caja']['frente'] and v['caja']['atras'] for v in R.values()),{k:v['caja'] for k,v in R.items() if not(v['caja']['frente'] and v['caja']['atras'])})
            chk(f'{nom}: los recuadros nunca se enciman entre ellos',not any(v['caja']['entre'] for v in R.values()),{k:v['caja'] for k,v in R.items()})
            chk(f'{nom}: ninguna carta de soldado se encima con otra, ni con los {n} al frente',not any(v['enc'] for v in R.values()),{k:v['enc'] for k,v in R.items()})
            chk(f'{nom}: si no hay nadie atrás, sus recuadros no salen',R[n]['caja']['vis']==[True]+[False]*4,R[n]['caja'])
            chk(f'{nom}: el letrero ATRÁS no tapa la marca de fila, el «?» ni el escudo',not any(v['let_'] for v in R.values()),{k:v['let_'] for k,v in R.items()})
            chk(f'{nom}: la vida de los 5 enemigos de CERCA se ve completa: ningún soldado la tapa',all(len(v['vid'])==5 and all(v['vid']) for v in R.values()),{k:v['vid'] for k,v in R.items()})
            chk(f'{nom}: nadie se mete al retrato, ni a ATAQUE BASE, ni al montón, ni se sale',all(not v['yo'] and not v['col'] and v['der']<=v['mon'] and v['izq']>=0 for v in R.values()),{k:[v['yo'],v['col'],round(v['der']),round(v['mon'])] for k,v in R.items()})
            # los tonos
            await ev(PON,[3,'Kaminski']);await w(900)
            t=await ev("""()=>{const D=DADOS.D,U=n=>D.u.find(q=>q.n===n),f=n=>getComputedStyle(document.querySelector(`.ddC.u[data-id="${U(n).id}"]>.cu`)).filter,o={};o.turno=f('Kaminski');o.atras=f('Miller');o.frente=f('Dupree');U('Miller').hp=0;DADOS.pinta();o.caido=f('Miller');U('Miller').hp=U('Miller').max;
              const L=U('Luján');D.i=D.ord.indexOf(L.id);U('Kaminski').hp=9;D.sel={a:L.h.ac.find(a=>a.k==='cura')};DADOS.pinta();o.puede=f('Kaminski');o.nopuede=f('Miller');D.sel=null;U('Kaminski').hp=U('Kaminski').max;DADOS.pinta();return o}""")
            chk(f'{nom}: los de atrás más oscuros; el del turno y los del frente, con su luz de siempre',t['turno']=='none' and t['frente']=='none' and 'brightness(0.78)' in t['atras'],t)
            chk(f'{nom}: ese tono no estorba a los otros: el caído sigue en gris, al que puedes escoger se le ve bien y al que no, apagado',"grayscale(1)" in t['caido'] and t['puede']=='none' and 'brightness(0.5)' in t['nopuede'],t)
            # tres ataques base
            await ev(PON,[3,'Luján']);await w(900)
            q=await ev(MIDE);z=await ev("""()=>{const B=[...document.querySelectorAll('.ba .bs .ddB')].map(e=>{const r=e.getBoundingClientRect();return {n:e.querySelector('b').textContent,w:r.width,h:r.height,t:r.top,cabe:[...e.querySelectorAll('b,span')].every(x=>{const q=x.getBoundingClientRect();return q.left>=r.left-1&&q.right<=r.right+1&&q.top>=r.top-1&&q.bottom<=r.bottom+1})}});return {B,alto:document.querySelector('.ba .bs').getBoundingClientRect().height}}""")
            await ev(PON,[3,'Kaminski']);await w(300);z2=await ev("document.querySelector('.ba .bs').getBoundingClientRect().height")
            chk(f'{nom}: con 3 ataques base (Luján) la columna mide lo mismo que con 2 y ya no se sube sobre los soldados',len(z['B'])==3 and q['col']==[] and abs(z['alto']-z2)<3,[z,z2,q['col']])
            chk(f'{nom}: el arma ocupa el renglón de arriba y los otros dos comparten el de abajo, con su nombre y sus dados completos',z['B'][1]['t']>z['B'][0]['t']+4 and abs(z['B'][1]['t']-z['B'][2]['t'])<1 and all(x['cabe'] for x in z['B']) and z['B'][0]['w']>z['B'][1]['w']*1.8,z['B'])
            await ev(PON,[3,'Luján']);await w(400);sel=[]
            for i in (2,0):
                await g.click(f'.ba .bs .ddB[data-i="{i}"]');await w(250);sel.append(await ev("DADOS.D.sel&&DADOS.D.sel.a&&DADOS.D.sel.a.n"));await ev("DADOS.D.sel=null;DADOS.pinta();0")
            chk(f'{nom}: los botones partidos se tocan y escogen su ataque',sel==['Puñetazo','Colt 1911'],sel)
            # los estados más largos y las revividas, en una carta de atrás
            await ev(PON,[3,'Kaminski']);await w(300)
            h=await ev("""()=>{const D=DADOS.D,M=D.u.find(q=>q.n==='Miller');M.est={san:{k:2}};M.rev=1;DADOS.pinta();const e=document.querySelector(`.ddC.u[data-id="${M.id}"]`),c=e.querySelector('.cu').getBoundingClientRect(),i=e.querySelector('.es i'),g=document.createRange();g.selectNodeContents(i);const r=[...g.getClientRects()],v=e.querySelector('.rv').getBoundingClientRect(),L=[...document.querySelectorAll('.fm:not(.no) b')].map(b=>b.getBoundingClientRect());
              const o={tx:i.textContent,cabe:Math.max(...r.map(q=>q.right))<=c.right&&Math.min(...r.map(q=>q.left))>=c.left,rv:v.top>=c.top-2&&L.every(q=>q.bottom<=v.top||q.right<=v.left||q.left>=v.right)};M.est={};M.rev=0;DADOS.pinta();return o}""")
            chk(f'{nom}: «HEMORRAGIA» cabe en la carta chica y las revividas quedan dentro de la carta, sin chocar con el letrero','HEMORRAGIA' in h['tx'] and h['cabe'] and h['rv'],h)
            # cambiar de fila con el botón de verdad: los recuadros lo siguen y la regla es la de siempre
            await ev(PON,[2,'Kaminski']);await w(900);a=await ev(MIDE)
            await g.click('[data-dd=fila]');await w(1100)
            d=await ev(MIDE);k=await ev("(()=>{const u=DADOS.D.u.find(q=>q.n==='Kaminski');return [u.fila,u.rap,u.acc]})()")
            chk(f'{nom}: IR AL FRENTE con el botón: gasta la rápida como siempre, crece y entra al recuadro del frente',k==[0,1,0] and len(a['fr'])==2 and len(d['fr'])==3 and d['caja']['frente'] and d['caja']['atras'] and not d['enc'],[k,d['caja'],d['fr']])
            g2=await ev("(()=>{const P=document.querySelector('.ddP');P.classList.add('gue');return new Promise(r=>setTimeout(()=>{const o=getComputedStyle(document.querySelector('.fms')).opacity;P.classList.remove('gue');r(o)},450))})()")
            chk(f'{nom}: en la guerra de «Hold the line» los recuadros se quitan de la escena',float(g2)<.05,g2)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
