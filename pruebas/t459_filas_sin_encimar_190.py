# t459 · v0.99.190 · Raúl (28-dic 02:33, con foto): «cuando muevo a un soldado yo se desacomodan así, eso está mal».
# Con 2 al frente y 4 atrás las cartas de los soldados se encimaban (cada fila se repartía por su lado). Ahora los de atrás van a los lados del bloque del frente.
# También: la marca de fila con 6 cuadros (02:16, «nomás hay 5 y somos 6»). Corre contra :8766 (o el puerto que se le pase).
# RETIRADA en la v0.99.213 (30-dic-2026): se quitaron el frente y el atrás. Lo que cuidaba esta prueba lo cuida ahora t482_sin_frente_ni_atras_213.py. Se deja escrita como historia.
import sys;print('t459: retirada en la v0.99.213 (ya no hay frente ni atrás); ver t482');sys.exit(0)
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
# pone a los primeros kf al frente y al resto atrás, repinta y mide las cartas de los soldados
PON="(kf=>{const D=DADOS.D;D.u.forEach((u,i)=>u.fila=i<kf?0:1);DADOS.pinta();0})"   # las cartas se deslizan a su lugar: se mide después de esperar
MIDE="""(kf=>{const D=DADOS.D;const R=D.u.map(u=>{const r=document.querySelector(`[data-dd="carta"][data-id="${u.id}"]`).getBoundingClientRect();return {n:u.n,f:u.fila,l:r.left,r:r.right,t:r.top,b:r.bottom}});
 const enc=[];for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i],b=R[j],w=Math.min(a.r,b.r)-Math.max(a.l,b.l),h=Math.min(a.b,b.b)-Math.max(a.t,b.t);if(w>2&&h>2)enc.push([a.n,b.n,Math.round(w)])}
 const pan=document.querySelector('#dd .yo'),mo=[...document.querySelectorAll('#dd *')].find(e=>e.textContent.trim()==='MONTÓN');return {enc,izq:Math.min(...R.map(r=>r.l)),der:Math.max(...R.map(r=>r.r)),pan:pan?pan.getBoundingClientRect().right:0,W:innerWidth,fr:R.filter(r=>!r.f).map(r=>Math.round(r.l)),at:R.filter(r=>r.f).map(r=>Math.round(r.l))}})"""
async def pelea(b,w_,h_):
    c=await b.new_context(viewport=dict(width=w_,height=h_));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800)
    await g.evaluate("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Rezagado'];DADOS.cfg.lug='ruinas';DADOS.pinta();0")
    await g.evaluate("DADOS.modo(1);0");await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(400):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
    for _ in range(400):
        if await g.evaluate("(()=>{const D=DADOS.D;return !DADOS.ocup&&!document.querySelector('.ddPy')&&D.u.some(u=>u.id===D.ord[D.i])&&!!document.querySelector('.ba .bs .ddB')})()"):break
        await g.wait_for_timeout(100)
    await g.wait_for_timeout(300);return c,g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(AQUI+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.190 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=190)
        for w_,h_,nom in ((1280,720,'pantalla'),(844,390,'celular')):
            c,g,E=await pelea(b,w_,h_);ev=g.evaluate
            R={}
            for kf in (1,2,3,4,5):
                await ev(PON,kf);await g.wait_for_timeout(900);R[kf]=await ev(MIDE,kf)
            chk(f'{nom}: con 2 al frente y 4 atrás (la foto de Raúl) ya no se encima ninguna carta de soldado',R[2]['enc']==[],R[2]['enc'])
            mal={k:v['enc'] for k,v in R.items() if v['enc']}
            chk(f'{nom}: ni con 1, 3, 4 o 5 al frente',not mal,mal)
            chk(f'{nom}: con 3 y 3 quedan donde siempre: dos de atrás a la izquierda, el frente al centro y uno de atrás a la derecha',len(R[3]['at'])==3 and R[3]['at'][1]<R[3]['fr'][0] and R[3]['at'][2]>R[3]['fr'][2] and abs(R[3]['at'][0]/w_-(.2-5.7/66.7/2))<.012,[R[3]['fr'],R[3]['at']])
            chk(f'{nom}: los de atrás siempre quedan a los lados del frente, nunca entre ellos',all(all(a<min(v['fr']) or a>max(v['fr']) for a in v['at']) for v in R.values()),{k:[v['fr'],v['at']] for k,v in R.items()})
            chk(f'{nom}: ninguna se sale de la pantalla ni se mete al retrato de la izquierda',all(v['izq']>=v['pan']-2 and v['der']<=v['W'] for v in R.values()),{k:[round(v['izq']),round(v['pan']),round(v['der'])] for k,v in R.items()})
            if nom=='pantalla':
                m=await ev("(()=>{const D=DADOS.D;D.u.forEach((u,i)=>u.fila=u.h.fila);DADOS.pinta();return [...document.querySelectorAll('#dd .ddC .gp')].map(e=>{const U=[...e.querySelectorAll('u')],r=U.map(x=>x.getBoundingClientRect());return [U.length,U.filter(x=>x.classList.contains('r')).length,r[0].top<r[3].top-2,Math.abs(r[0].top-r[2].top)<1,Math.abs(r[3].top-r[5].top)<1]})})()")
                chk('la marca de fila tiene 6 cuadros: 3 arriba (frente) y 3 abajo (atrás)',len(m)==5 and all(x==[6,3,True,True,True] for x in m),m)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
