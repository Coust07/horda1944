# 23-dic (v0.99.118) · BETA 2 · COMBATE CON DADOS: las voces de los seis y sus globos de cómic
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,120);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=20000):
            for _ in range(ms//100):
                if await ev(js):return True
                await w(100)
            return False
        await ev("DADOS.abre();DADOS.ojos=0;DADOS.cfg.mano=0;DADOS.cfg.L=['Bruto','Bruto','Caminante'];DADOS.pinta();DADOS.vel=4;window._oi=[];{const v=vozTramo;window.vozTramo=(s,a,b)=>{_oi.push([s,a,b]);return v(s,a,b)}}0");await g.click('[data-dd=arma]');await g.click('[data-dd=va]');await hasta("!!DADOS.D&&!DADOS.ocup&&!DADOS.D.ini")
        r=await ev("(()=>{const n=Object.keys(FRASES_D).filter(k=>k!=='russo').map(k=>Object.entries(FRASES_D[k]).filter(([q])=>q!=='p'&&q!=='b').flatMap(x=>x[1]).length),L=DADOS.D.u.flatMap(u=>['d','m','k','f','j','c','h','g','l'].map(q=>[u.n+q,DADOS._.frL(u,q).length]));return [n.reduce((a,b)=>a+b),L.filter(x=>x[1]<2),L.length]})()");chk(r==[179,[],54],'179 frases nuevas y los seis tienen algo que decir en los nueve momentos '+str(r))
        r=await ev("(()=>{const L=Object.values(FRASES_D).flatMap(k=>Object.values(k).flat());return [L.filter(l=>!l.es||!l.en||/[\\[\\]|]/.test(l.es+l.en)||!(l.tm[1]-l.tm[0]>.35)).length,new Set(L.map(l=>l.src+l.es)).size-L.length,L.filter(l=>/infierno|muert[oa]s? ya|hell\\b|Hitler|nazi/i.test(l.es+l.en)).map(l=>l.es)]})()");chk(r==[0,0,[]],'todas con texto en los dos idiomas, sin repetidas y sin revelar la historia '+str(r))
        r=await ev("Promise.all(Object.keys(FRASES_D).map(k=>new Promise(s=>{const a=new Audio('voz/fd-'+k+'.mp3');a.onloadedmetadata=()=>s([k,a.duration-Math.max(...Object.values(FRASES_D[k]).flat().map(l=>l.tm[1]))]);a.onerror=()=>s([k,-9])})))");chk(len(r)>=6 and all(0<=x[1]<1.2 for x in r),'los seis audios cargan y los tiempos caben '+str([[x[0],round(x[1],2)] for x in r]))
        lim="DADOS._.FRV.t=-1e9;DADOS._.FRV.fin=0;DADOS._.FRV.i=0;"
        async def mide(u,q):
            await ev(f"{{{lim}const u=DADOS.D.u.find(u=>u.n==='{u}');DADOS._.dice(u,'{q}',1)}}0");await w(420);return await ev("(()=>{const g=document.querySelector('.ddGl.on');if(!g)return null;const r=g.getBoundingClientRect();return [g.className,r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,g.innerText,g.querySelector('span').scrollWidth<=g.offsetWidth,document.querySelectorAll('.ddGl').length]})()")
        for tam in ((1280,720),(844,390)):
            await g.set_viewport_size(dict(width=tam[0],height=tam[1]));await w(300);m=[]
            for n in ('Sánchez','El Viejo','Dupree','Kaminski','Miller','Luján'):
                for q in 'kfjchgl':
                    r=await mide(n,q)
                    if not r or not r[1] or not r[3] or r[4]!=1:m.append([n,q,r])
                if n in ('Sánchez','Kaminski','Luján'):await g.screenshot(path=f'/tmp/gl-{tam[0]}-{n[0]}.png')
            chk(m==[],f'{tam[0]}×{tam[1]}: el globo cabe entero y solo hay uno a la vez '+str(m)[:300])
        await g.set_viewport_size(dict(width=1280,height=720))
        # cuándo hablan
        async def tiro(n,quien='Miller',a='colt',hp=None,extra=''):
            await hasta("!DADOS.ocup");await ev(f"(()=>{{const D=DADOS.D,m=D.u.find(u=>u.n==='{quien}');D.i=D.ord.indexOf(m.id);m.acc=0;m.rap=0;m.hp=m.max;Object.keys(m.cg).forEach(k=>m.cg[k]=5);D.sel=null;D.z.forEach(z=>{{z.dist=1;z.rea=1;z.hp={hp or 'z.max'};z.f=Object.assign({{}},z.f,{{ras:[]}})}});D.z.slice(1).forEach(z=>z.hp=z.max);{extra}DADOS.pinta();DADOS.forza([{n}]);{lim}DADOS._.FRV.log.length=0;const x=m.h.ac.find(q=>q.id==='{a}');return DADOS._.ataca(m,x,D.z[0])}})()");await w(300);return await ev("DADOS._.FRV.log")
        0
        async def con(n,**k):
            await ev("window._fp=window._fp||Object.assign({},DADOS._.FRP);Object.keys(_fp).forEach(k=>DADOS._.FRP[k]=1);0");x=await tiro(n,**k);await ev("Object.assign(DADOS._.FRP,_fp);0");return x
        x=await con(20);chk(any(q[1]=='k' and q[0]=='Miller' for q in x),'20 natural: lo grita '+str(x))
        x=await con(2);chk(any(q[1]=='f' for q in x),'si falla, se queja '+str(x))
        await ev("DADOS.forzaP([12])");x=await con(1);await ev("DADOS.D.u.forEach(u=>u.pifT=0)");chk(any(q[1]=='j' for q in x),'1 natural y pifia de perder turno con arma de fuego: dice su frase de «se trabó» '+str(x))
        x=await con(17,hp=1);chk(len(x)==1 and x[0][1] in 'dm','dispara o mata: usa sus frases de la campaña '+str(x))
        x=await con(17,quien='Sánchez',a='garand',hp=1);chk(any(q[0]=='Sánchez' and q[1] in 'dm' for q in x),'Sánchez ya tiene las suyas '+str(x))
        x=await ev(f"(async()=>{{{lim}DADOS._.FRV.log.length=0;const u=DADOS.D.u.find(u=>u.n==='Dupree');u.hp=5;await DADOS._.hiereU(u,50,'golpe');await new Promise(r=>setTimeout(r,400));return DADOS._.FRV.log}})()");chk(len(x)==1 and x[0][1]=='c' and x[0][0]!='Dupree','cae Dupree: lo grita otro, no él '+str(x))
        x=await ev(f"(async()=>{{{lim}DADOS._.FRV.log.length=0;const D=DADOS.D,u=D.u.find(u=>u.n==='Luján'),v=D.u.find(u=>u.n==='Dupree');D.i=D.ord.indexOf(u.id);u.acc=0;u.rap=0;D.sel=null;DADOS.pinta();return [v.hp,u.h.ac.findIndex(a=>a.id==='vend')]}})()");await g.locator('.ddB').nth(x[1]).click();await ev("DADOS._.FRP.l=1;0");await g.locator('.ddC.ap',has_text='Dupree').click(force=True);await hasta("!DADOS.ocup");await w(300);x=await ev("DADOS._.FRV.log");chk(any(q[0]=='Dupree' and q[1]=='l' for q in x),'Luján lo levanta y Dupree le contesta '+str(x))
        # los efectos: estuvieron mudos de la 0.99.114 a la 0.99.117 porque sfx no se ve desde dados.js; se pide por HORDA
        await ev("window._sfxLog=[];0");await con(20);await con(2);x=await ev("_sfxLog");chk('arma-colt' in x and any(q.startswith('zv-') for q in x) and 'dado-g-bala' in x,'disparo y zombi suenan de verdad '+str(sorted(set(x))))
        await ev("window._sfxLog=[];DTIRO&&0");r=await ev("(async()=>{const N=[...new Set(DD_H.flatMap(h=>[h.son,...h.ac.map(a=>a.son)]).filter(Boolean).concat('arma-bengala,arma-granada,arma-kar98k,cam1-chifla,dados-agitar,dados-tirar,radio-estatica,sacar,voltear,golpe,zarpazo,mam-latido,mam-aire,mam-metal,mam-hueso,z-carne,z-carne-pesada,caer'.split(',')))],m=[];for(const n of N){const a=HORDA.sfx(n);if(a&&a.buffer)continue;if(!a){m.push(n);continue}const f=await fetch(a.src.split('#')[0]);if(!f.ok)m.push(n)}return m})()");chk(r==[],'todos los sonidos que pide el combate existen '+str(r))
        r=await ev("(async()=>{const D=DADOS.D,o={};for(const t of ['golpe','mordida','filo','bala','veneno','expl','psíquico','necrótico','ácido','fuego']){_sfxLog.length=0;const u=D.u.find(u=>u.n==='El Viejo');u.tmp=0;u.hp=u.max;await DADOS._.hiereU(u,6,t);await new Promise(r=>setTimeout(r,120));const a=_sfxLog.filter(q=>/dado-(g|e)-/.test(q)).join('+');_sfxLog.length=0;const z=D.z[2];z.hp=z.max;z.f=Object.assign({},z.f,{ras:[]});await DADOS._.hiereZ(z,6,t);await new Promise(r=>setTimeout(r,120));o[t]=[a,_sfxLog.filter(q=>/dado-(g|e)-/.test(q)).join('+')]}return o})()");chk(all(a and a==b for a,b in r.values()) and len({a for a,b in r.values()})>=5,'cada golpe suena, y suena igual en un zombi que en un soldado '+str({k:v[0] for k,v in r.items()}))
        r=await ev("(async()=>{const D=DADOS.D,z=D.z[2],u=D.u.find(u=>u.n==='El Viejo'),o=[];for(const t of ['golpe','mordida','filo'])for(const n of [2,19]){_sfxLog.length=0;u.hp=u.max;u.tmp=0;u.est={};z.hp=z.max;z.est={};z.oc=0;DADOS.forza([n]);await DADOS._.pega(z,{n:'x',b:n===2?0:30,d:'1d4',al:0,t,ef:[]},{u,re:1});o.push(t+n+':'+_sfxLog.filter(q=>!/^dados|^zv/.test(q)).join('+'))}return o})()");chk(all(bool(__import__('re').search('g-(golpe|mordida|filo)',q))==q.split(':')[0].endswith('19') and len(q.split(':')[1])>3 for q in r),'cuando un zombi falla se oye el aire y cuando pega se oye la carne '+str(r))
        # sin cansar
        r=await ev(f"(()=>{{{lim}const u=DADOS.D.u.find(u=>u.n==='Miller'),L=[];L.push(DADOS._.dice(u,'f',1),DADOS._.dice(u,'f',1),DADOS._.dice(u,'c',1),DADOS._.dice(u,'k',1));return L}})()");chk(r==[True,False,True,False],'no se enciman: solo algo más importante corta al que habla '+str(r))
        r=await ev(f"(()=>{{const u=DADOS.D.u.find(u=>u.n==='Sánchez'),L=[];DADOS._.FRV.log.length=0;for(let i=0;i<24;i++){{{lim}DADOS._.dice(u,'d',1)}}const x=DADOS._.FRV.log.map(q=>q[2]);return [new Set(x.slice(7,15)).size,x.some((q,i)=>i&&q===x[i-1])]}})()");chk(r==[8,False],'no repite hasta gastar todas '+str(r))
        r=await ev(f"(()=>{{{lim}LANG='en';const u=DADOS.D.u.find(u=>u.n==='Sánchez');DADOS._.dice(u,'d',1);const t=document.querySelector('.ddGl span').innerText;LANG='es';return FRASES_D.sanchez.d.some(l=>l.en===t)}})()") if await ev("typeof LANG!=='undefined'") else True;chk(r,'en inglés el globo sale en inglés')
        n=await ev("(()=>{const n=_oi.length;DADOS.simula(['Bruto','Bruto']);return n===_oi.length})()");chk(n,'los bots pelean callados')
        await ev("DADOS.cierra()");await w(200);chk(await ev("!document.querySelector('.ddGl')"),'al salir se calla y no queda ningún globo')
        chk(E==[],'sin errores '+str(E));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
