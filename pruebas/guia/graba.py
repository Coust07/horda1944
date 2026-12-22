# Filma la guía: python3 graba.py [id ...]  (sin ids, los que falten en SAL). Necesita el juego en :8766. El tiempo corre K veces más lento al filmar y se regresa a su velocidad al armar el video.
import asyncio,sys,os,json,base64,subprocess,shutil
from playwright.async_api import async_playwright
sys.path.insert(0,os.path.dirname(__file__));from guion import G,S,SQ
K=3;SAL=os.environ.get('SAL','/tmp/gu/v');TMP='/tmp/gu/t';IDI=os.environ.get('IDI','es');PU=os.environ.get('PUERTO','8766')
INI="""try{localStorage.setItem('horda1944_idioma','%s')}catch(e){}
(()=>{let s=%d;Math.random=()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
let k=1;const pn=performance.now.bind(performance),st=setTimeout.bind(window),si=setInterval.bind(window),ra=requestAnimationFrame.bind(window);let r0=pn(),v0=r0;const D0=1.8e12;const now=()=>v0+(pn()-r0)/k;performance.now=now;Date.now=()=>D0+now();window.setTimeout=(f,ms,...a)=>st(f,(ms||0)*k,...a);window.setInterval=(f,ms,...a)=>si(f,(ms||0)*k,...a);window.requestAnimationFrame=f=>ra(()=>f(now()));window.__lento=q=>{v0=now();r0=pn();k=q};window.__st=st;
const c=document.createElement('div');c.id='gCur';c.innerHTML='<svg width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="15" fill="rgba(255,240,200,.28)" stroke="#fff3cf" stroke-width="3"/><circle cx="23" cy="23" r="4" fill="#fff3cf"/></svg>';c.style.cssText='position:fixed;left:-90px;top:0;z-index:2147483647;pointer-events:none;margin:-23px 0 0 -23px;filter:drop-shadow(0 2px 3px #000);transition:transform .12s';addEventListener('DOMContentLoaded',()=>document.documentElement.appendChild(c));
addEventListener('pointermove',e=>{if(!e.isTrusted)return;c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'},true);addEventListener('pointerdown',()=>c.style.transform='scale(.72)',true);addEventListener('pointerup',()=>c.style.transform='',true)})();"""
PON="""async(o)=>{CAMP.turbo=true;CAMP.arena();const A=CAMP.ARN.cfg;A.tab='zombis';A.zs=['Caminante'];A.noche=0;A.he=o.he||'medico';A.sq=o.sq.map(c=>[c,'C']);A.mz=null;A.pri=[];CAMP.T.azar=0;CAMP.T.pactos=0;CAMP.T.gusto=0;CAMP.T.quim=0;await CAMP.arVa();const C=CAMP.C,P=CAMP.P;
 const mk=([n,hp,a])=>{const z=CAMP.zom(n);z.hp=z.max=hp;z.atq=a;z.quema=0;return z};window.G=o.gs.map(g=>g.map(mk));C.grupos=G.slice();C.olas=[C.grupos,o.olas?[o.olas.map(mk)]:[]];C.ola=1;if(o.olas)CAMP.T.ola2=2;
 P.plantel.forEach(s=>{s.car=null;s.pr=[];s.hp=s.hpMax=8});CAMP.C.mesa.forEach(u=>{});while(C.cola.length)await CAMP.entra(C.cola.shift());P.ident={};for(const k in CAMP.REGLA)CAMP.REGLA[k]=()=>false;C.mesa.sort((a,b)=>a.pos-b.pos);C.grupos=G.map(g=>g.slice()).filter(g=>g.length);C.olas[0]=C.grupos;C.guiaB=0;
 C.mesa.forEach(u=>{u.usado=false;u.blind=0;if(u.cl!=='tirador')u.oculto=false;else u.oculto=true});G.flat().forEach(z=>{z.prov=0;z.supr=0;z.marca=0;z.quema=0});for(const k in o.herido||{})C.mesa.find(u=>u.pos===+k).s.hp=o.herido[k];
 C.zVis={};G.flat().forEach(z=>{z.vioR=0;C.zVis[z.id]=1});C.mando=3;C.mando0=3;C.muni=o.muni||60;C.mano=(o.mano||[]).slice();C.tr=[];C.sel=null;C.msg='';C.mazo=(o.mazo||[]).slice();C.desc=[];P.sin={};CAMP.turbo=false;CAMP.pintar();return [C.mesa.map(u=>[u.cl,u.pos,u.s.hp]),C.grupos.map(g=>g.length)]}"""
LIB="""window.gU=n=>{const m=/^(.*?)(\\d?)$/.exec(n);return CAMP.C.mesa.findIndex(u=>u.cl===m[1]&&(m[2]===''||u.pos===+m[2]))};window.gC=e=>{if(!e)return null;const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
window.gEl=(t,x)=>{if(t==='z'){const z=x==='prov'?CAMP.vivos().filter(z=>z.prov>0)[1]:G[x[0]][x[1]];return document.querySelector(`.cZ [data-a="z"][data-id="${z.id}"]`)}if(t==='u')return [...document.querySelectorAll('.cS [data-a="u"]')].find(e=>+e.dataset.i===gU(x));const M=CAMP.C.mano;if(t==='w')x=M.findIndex(k=>(CAMP.CARTAS[k].base||k).startsWith(x==='arma'?'garand':x)||k.startsWith(x==='arma'?'garand':x));else x=M.findIndex(k=>k===x||k.startsWith(x+'+'));return document.querySelector(`.cMano .ct[data-i="${x}"]`)};
window.gP=(t,x)=>gC(gEl(t,x));window.gQ=()=>!!CAMP.C&&!CAMP.ocupado&&!CAMP.C.turnoZ;window.gE=()=>CAMP.C?JSON.stringify({z:CAMP.C.grupos.map(g=>g.map(z=>[z.hp,z.quema||0,z.supr||0,z.marca||0,z.prov||0])),u:CAMP.C.mesa.map(u=>[u.cl,u.s.hp,(u.blind||0)+(u.fijo||0),u.oculto?1:0,u.gran]),m:CAMP.C.mando,b:CAMP.C.muni,k:CAMP.C.mano}):'fin'"""
async def uno(p,o,sem):
  async with sem:
    b=await p.chromium.launch()   # uno por video: así no se acaba la memoria
    d=f'{TMP}/{o["id"]}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d);E=[];o=dict(o);o.setdefault('sq',SQ)
    c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script(INI%(IDI,o.get('sem',7)));pg=await c.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
    await pg.goto(f'http://localhost:{PU}/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2500);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");await ev(LIB)
    log=[await ev(PON,{k:v for k,v in o.items() if k!='pasos'})];await pg.add_style_tag(content='#nmdVer{display:none!important}');await pg.wait_for_timeout(2500)
    cl=await c.new_cdp_session(pg);fr=[];pos=[880,560]
    async def on(e):
        fr.append((e['metadata']['timestamp'],));open(f'{d}/{len(fr)-1:05d}.jpg','wb').write(base64.b64decode(e['data']));await cl.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
    cl.on('Page.screencastFrame',lambda e:asyncio.ensure_future(on(e)))
    await cl.send('Animation.enable');await cl.send('Animation.setPlaybackRate',{'playbackRate':1/K});await ev(f'__lento({K})');esp=lambda s:pg.wait_for_timeout(s*K*1000)
    await cl.send('Page.startScreencast',{'format':'jpeg','quality':92,'everyNthFrame':1})
    async def va(q,s):
        n=max(3,int(s*K*24));x,y=pos;t0=asyncio.get_event_loop().time()
        for i in range(1,n+1):
            f=i/n;f=f*f*(3-2*f);await pg.mouse.move(x+(q[0]-x)*f,y+(q[1]-y)*f);r=t0+s*K*i/n-asyncio.get_event_loop().time()
            if r>0:await asyncio.sleep(r)
        pos[:]=q
    async def listo():
        for _ in range(900):
            if await ev("gQ()||!CAMP.C"):return
            await pg.wait_for_timeout(100)
        E.append('no quedó libre')
    async def arrastra(a,bb):
        await va(a,.45);await esp(.12);await pg.mouse.down();await va([a[0],a[1]-40],.1);await va(bb,.5);await esp(.28);await pg.mouse.up()
    await pg.mouse.move(*pos);await esp(.5);txt=[];now=lambda:fr[-1][0] if fr else 0;import time
    for p in o['pasos']:
        if p[0]:txt.append((time.time(),p[0]))
        if p[0]:await esp(.55)
        a=p[1]
        if a=='carta':
            t=p[3];q=await ev("k=>gP('c',k)",p[2])
            if not q:E.append('sin carta '+p[2]);break
            q[1]=min(q[1],650);des=[640,350] if t is None else await ev("([t,x])=>gP(t,x)",['w' if t=='arma' or p[2].startswith('ac_') else 'u' if isinstance(t,str) and t!='prov' else 'z',t]);await arrastra(q,des)
        elif a=='ataca':await arrastra(await ev("x=>gP('u',x)",p[2]),await ev("([t,x])=>gP(t,x)",['z',p[3]]))
        elif a=='reparte':   # apuntar entre dos zombis de la misma agrupación
            q1=await ev("([t,x])=>gP(t,x)",['z',p[3]]);q2=await ev("([t,x])=>gP(t,x)",['z',p[4]]);await arrastra(await ev("x=>gP('u',x)",p[2]),[(q1[0]+q2[0])/2,(q1[1]+q2[1])/2])
        elif a=='cura':   # se cura tocando: primero al que cura y luego al herido (arrastrarlo lo cambia de puesto)
            for x in p[2:4]:await va(await ev("x=>gP('u',x)",x),.5);await pg.mouse.down();await esp(.1);await pg.mouse.up();await esp(.5)
        elif a=='fin':
            await va(await ev("gC(document.querySelector('[data-a=fin]'))"),.5);await pg.mouse.down();await esp(.1);await pg.mouse.up();await esp(.5)
            q=await ev("(()=>{const b=[...document.querySelectorAll('#camp button')].find(b=>/^(LISTO|DONE)/.test(b.textContent));return b?gC(b):null})()")
            if q:await va(q,.3);await pg.mouse.down();await esp(.08);await pg.mouse.up();await esp(.3)
        elif a=='espera':await esp(p[2])
        await esp(.15);await listo();await esp(.35);log.append([p[1:],await ev('gE()')])
    await esp(2);fin=time.time();await cl.send('Page.stopScreencast');await pg.wait_for_timeout(200);await b.close()
    t0=fr[0][0];L=[]
    for i,(t,) in enumerate(fr):
        sig=fr[i+1][0] if i+1<len(fr) else max(fin,t+.1);L.append(f"file '{d}/{i:05d}.jpg'\nduration {max(.0005,(sig-t)/K):.5f}")
    L.append(f"file '{d}/{len(fr)-1:05d}.jpg'");open(d+'/l.txt','w').write('\n'.join(L));os.makedirs(SAL,exist_ok=True);dur=(fin-t0)/K
    pr=await asyncio.create_subprocess_exec('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','26','-preset','slow','-movflags','+faststart','-an',f'{SAL}/{o["id"]}.mp4');await pr.wait()
    json.dump(dict(dur=round(dur,2),t=[[round((t-t0)/K,2),x] for t,x in txt],log=log,err=E),open(f'{SAL}/{o["id"]}.json','w'),ensure_ascii=False);print(o['id'],len(fr),'cuadros',round(dur,1),'s',os.path.getsize(f'{SAL}/{o["id"]}.mp4')//1024,'KB',E,flush=True)
    if not os.environ.get('DEJA'):shutil.rmtree(d,ignore_errors=True)
async def main():
    q=sys.argv[1:];L=[o for o in G+S if (o['id'] in q if q else not os.path.exists(f'{SAL}/{o["id"]}.json'))];sem=asyncio.Semaphore(2)
    async with async_playwright() as p:
        await asyncio.gather(*[uno(p,o,sem) for o in L])
if __name__=='__main__':asyncio.run(main())
