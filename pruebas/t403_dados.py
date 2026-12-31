# 23-dic (v0.99.114) · BETA 2 · COMBATE CON DADOS: iniciativa y fila de turnos, d20 contra CA, dados del arma, fichas completas. No toca nada más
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
        mio="!!DADOS.D&&!DADOS.ocup&&!DADOS.D.ini&&!DADOS.D.fin"
        g0=await ev("JSON.stringify(Object.keys(localStorage).filter(k=>k!=='nmd1944_dados').sort().map(k=>[k,localStorage[k]]))")
        bt=await ev("[...document.querySelectorAll('#menu .btns button')].map(b=>b.textContent.trim())");chk('PROBAR ENEMIGOS' in bt and not any('BETA' in x for x in bt),'el menú tiene PROBAR ENEMIGOS (v0.99.167: ya no hay campo de pruebas viejo) '+str(bt))
        r=await ev("(()=>{const x=[];DD_Z.forEach(z=>{const h=DADOS.hoja(z);if(z.at.length!==6||z.at.some(isNaN)||!(z.ca>5)||!(z.pg>0)||!DD_CR[z.cr]||z.ras.some(k=>!DD_RAS[k])||!z.atq.length||/undefined|NaN/.test(h)||!['Clase de armadura','Puntos de golpe','Velocidad','FUE','DES','CON','INT','SAB','CAR','Percepción','Desafío','ACCIONES'].every(t=>h.includes(t)))x.push(z.n)});return [DD_Z.length,x]})()");chk(r[0]==70 and not r[1],'70 enemigos con su ficha completa '+str(r))
        r=await ev("Promise.all(DD_Z.map(z=>new Promise(s=>{const i=new Image();i.onload=()=>s(0);i.onerror=()=>s(z.img);i.src=z.img}))).then(L=>L.filter(Boolean))");chk(r==[],'todos tienen su imagen '+str(r))
        await ev("CAMP.probar()&&0");await w(400);await ev("DADOS.ojos=0;DADOS.cfg.L=['Caminante','Caminante','Bruto'];DADOS.cfg.mano=0;DADOS.pinta();DADOS.vel=3;0");await g.click('[data-dd=arma]');await g.click('[data-dd=va]');await hasta(mio)
        r=await ev("(()=>{const D=DADOS.D,x=D.ord.map(i=>D.u.concat(D.z).find(q=>q.id===i));return [x.map(q=>q.ini),x.every(q=>q.ini===q.id0+ddMod(q.at[1]))]})()");chk(r[0]==sorted(r[0],reverse=True) and r[1] and len(r[0])==9,'iniciativa 1d20 + DES y la fila va del más alto al más bajo '+str(r[0]))
        t=await ev("[document.querySelectorAll('.tn').length,document.querySelector('.tn.on span').innerText,DADOS.D.u.concat(DADOS.D.z).find(q=>q.id===DADOS.D.ord[DADOS.D.i]).n]");chk(t[0]>=9 and t[1]==t[2],'la fila se ve y señala de quién es el turno '+str(t))
        # un turno preparado: Miller con su Colt
        await ev("(()=>{const D=DADOS.D,m=D.u.find(u=>u.n==='Miller');D.i=D.ord.indexOf(m.id);m.acc=0;m.rap=0;D.z.forEach(z=>{z.dist=1;z.hp=z.max});DADOS.pinta()})()")
        async def tiro(n,cual='Caminante 1'):
            await ev(f"(()=>{{const D=DADOS.D,m=D.u.find(u=>u.n==='Miller');D.i=D.ord.indexOf(m.id);m.acc=0;m.rap=0;m.cg.colt=m.cg.colt||7;D.sel=null;DADOS.pinta();DADOS.forza([{n}])}})()");h0=await ev(f"DADOS.D.z.find(z=>z.nom==='{cual}').hp");await g.click('.bs .ddB >> nth=0');await w(120);i=await ev(f"DADOS.D.z.find(z=>z.nom==='{cual}').id");await ev(f"document.querySelector('.ddC[data-id={i}] .pi').click()");await hasta("!DADOS.ocup");return h0-await ev(f"DADOS.D.z.find(z=>z.nom==='{cual}').hp")
        d=await tiro(3,'Bruto');l=await ev("DADOS.D.log.filter(q=>/Miller · Colt/.test(q[0])).pop()[0]");chk(d==0 and '8 contra CA 11' in l,'si no llega a la CA no pega: '+l)
        d=await tiro(12,'Bruto');l=await ev("DADOS.D.log.filter(q=>/Miller · Colt/.test(q[0])).pop()[0]");chk(4<=d<=11 and '17 contra CA 11' in l,f'si llega pega y tira 1d8+3 ({d}): '+l)
        await ev("DADOS.forzaP([40])");d=await tiro(20,'Bruto');chk(14<=d<=28 and d%2==0,f'20 natural: porcentual 40, el daño (1d8+3, y +3 porque Miller ya lo había marcado) vale ×2 ({d})')
        await ev("DADOS.forzaP([20])");h=await ev("DADOS.D.u.map(u=>u.hp).join()");d=await tiro(1,'Bruto');m=await ev("(()=>{const m=DADOS.D.u.find(u=>u.n==='Miller'),r=[m.pifT,m.cg.colt,DADOS.D.log.some(l=>/Miller · Colt 1911: pifia \\(20\\)\\. Pierde su siguiente turno/.test(l[0]))];m.pifT=0;return r})()");chk(d==0 and m[0]==1 and m[1]>0 and m[2],'1 natural: pifia; con 20 en el porcentual pierde su siguiente turno y ya no se encasquilla '+str(m))
        r=await ev("(()=>{const D=DADOS.D,k=D.u.find(u=>u.n==='Kaminski'),s=D.u.find(u=>u.n==='Sánchez'),z=D.z[0],a=u=>u.h.ac[0];z.dist=2;const x=[DADOS.ventajas(k,a(k),z).r];D.luz={q:2};x.push(DADOS.ventajas(k,a(k),z).r);D.luz=null;D.z[1].dist=0;x.push(DADOS.ventajas(s,a(s),D.z[1]).d[0]);return x})()");chk(r==[0,1,'A BOCAJARRO'],'ventaja con bengala; desventaja si le tiran de rifle al que está CERCA '+str(r))
        await ev("DADOS.D.z.forEach(z=>z.hp=0);DADOS.D.z[0].hp=1;DADOS.D.z[0].dist=1;DADOS.D.z[0].f=Object.assign({},DADOS.D.z[0].f,{ras:[]})");await tiro(19,'Caminante 1');await hasta("DADOS.D.fin");chk(await ev("DADOS.D.fin")=='gana' and await g.query_selector('.finS.gana') is not None,'al caer el último, ganas');await w(500)
        # la mesa: agarrar y aventar
        await ev("DADOS.cfg.mano=1;DADOS.cfg.L=['Bruto','Bruto','Bruto'];DADOS.D&&document.querySelector('[data-dd=fuera]').click();DADOS.pinta()");await g.click('[data-dd=arma]');await g.click('[data-dd=va]');await hasta(mio)
        async def prep(quien,acc,forza,dist=1):
            await hasta("!DADOS.ocup&&!DTIRO.ME");await ev(f"(()=>{{const D=DADOS.D,m=D.u.find(u=>u.n==='{quien}');D.i=D.ord.indexOf(m.id);m.acc=0;m.rap=1;D.sel=null;D.z.forEach(z=>{{z.dist={dist};z.hp=z.max}});DADOS.pinta();DADOS.forza({forza});{f"document.querySelectorAll('.ddB')[{acc}].click()" if isinstance(acc,int) else f"D.mano=[DADOS._.copia('{acc}')];DADOS.pinta();document.querySelector('.mn .ddA').click()"};document.querySelector('.ddC.ap').click()}})()");await hasta("!!DTIRO.ME",3000);await w(300)
        async def avienta(x,y,dx,dy,paso=40):
            await g.mouse.move(x,y);await g.mouse.down()
            for i in range(1,6):await g.mouse.move(x+dx*i/5,y+dy*i/5);await w(paso)
            await g.mouse.up()
        # v0.99.216: ya no hay mesa. El d20 y el daño se avientan juntos sobre la trinchera (lo demás de la tirada está en t485)
        pos="DTIRO.ME&&DTIRO.ME.D.map(d=>[d.X,d.Y,d.est,d.v,d.d])"
        await prep('El Viejo',1,[12]);q=await ev(pos);chk([k[4] for k in q]==[20,6,6],'salen juntos el d20 y los 2d6 de la Colt de El Viejo '+str([k[4] for k in q]))
        await avienta(640,615,70,-190,12);await w(60);a=await ev(pos);chk(all(k[2]==1 for k in a),'los avientas con el mouse y ruedan todos');chk(await hasta("!DTIRO.ME",9000),'al sumar el daño se quitan solos')
        await hasta("!DADOS.ocup",6000);r=await ev("[DADOS.D.log.filter(q=>/El Viejo · Colt/.test(q[0])).pop()[0]]");d=sum(k[3] for k in q[1:]);chk(f'{d} de daño' in r[0],f'el daño es lo que marcan los dados ({d}): '+r[0])
        await prep('El Viejo','demol',[],1);n0=len(await ev(pos));await g.mouse.click(640,615);await w(420);a=await ev(pos);chk(n0==6 and all(k[2]==1 for k in a),'la carga de demolición: sus 6 dados salen de un toque');await g.screenshot(path='/tmp/mesa-6.png');chk(await hasta("!DTIRO.ME",8000),'todos se paran')
        await prep('Kaminski',0,[17],2);await g.mouse.click(640,615);await hasta("!DADOS.ocup",9000)
        r=await ev("(async()=>{const c={};for(let i=0;i<20000;i++){const v=1+Math.floor(Math.random()*20);c[v]=(c[v]||0)+1}return Object.keys(c).length})()")
        await ev("document.querySelector('.ddMo [data-q=\"1\"]').click()");chk(await ev("DADOS.cfg.mano")==0 and await ev("DADOS.cfg.rap")==1,'el botón RÁPIDO de arriba los deja caer solos');await ev("DADOS.cfg.rap=0;DADOS.vel=1;DADOS.pinta()")
        # una pelea entera a mano, tocando la pantalla, en celular
        await g.set_viewport_size(dict(width=844,height=390));await g.click('[data-dd=fuera]');await w(200);await ev("DADOS.cfg.L=DADOS.azar(1);DADOS.pinta()");await ev("DADOS.modo(0);window._ti=0;window._iv=setInterval(()=>{const c=DTIRO.ME;if(!c||c.f!=='mano'||c.T-c.t0<240)return;_ti++;const o={bubbles:true,cancelable:true,clientX:422,clientY:333,pointerId:3,isPrimary:true,button:0,buttons:1};DTIRO.cv.dispatchEvent(new PointerEvent('pointerdown',o));DTIRO.cv.dispatchEvent(new PointerEvent('pointerup',o))},60)");await g.click('[data-dd=arma]');await g.click('[data-dd=va]');n=0
        while n<400 and not await ev("!!DADOS.D.fin"):
            n+=1
            if not await hasta(mio+"||!!DADOS.D.fin",30000):break
            if await ev("!!DADOS.D.fin"):break
            await ev("""(()=>{const q=s=>document.querySelector(s),b=[...document.querySelectorAll('.mn .ddA.li,.ddB:not(.no)')],a=b[Math.floor(Math.random()*Math.min(b.length,3))];if(!a)return q('[data-dd=pasa]').click();a.click();const u=q('[data-dd=usa]');if(u)return u.click();const L=[...document.querySelectorAll('.ddC.ap')];if(!L.length)return q('[data-dd=pasa]').click();L[Math.floor(Math.random()*L.length)].click()})()""");await w(60)
        r=await ev("[DADOS.D.fin,DADOS.D.ronda,DADOS.D.bajas,_ti,DADOS.cfg.mano]");await ev("clearInterval(_iv);DADOS.cfg.mano=0");chk(r[0] in('gana','pierde') and r[3]>3 and r[4]==1,f'una pelea completa en MANUAL en el cel, tocando la pantalla ({n} toques y {r[3]} tiradas) '+str(r))
        r=await ev("(async()=>{const o=[];for(let i=0;i<60;i++){const l=[];for(let j=0;j<6;j++)l.push(DD_Z[Math.floor(Math.random()*DD_Z.length)].n);const x=await DADOS.simula(l);o.push(x&&x.fin)}return o.filter(x=>x!=='gana'&&x!=='pierde').length})()");chk(r==0,'60 peleas al azar con cualquier enemigo: todas terminan')
        await ev("DADOS.cierra()");g1=await ev("JSON.stringify(Object.keys(localStorage).filter(k=>k!=='nmd1944_dados').sort().map(k=>[k,localStorage[k]]))")
        k0={k:v for k,v in json.loads(g0)};k1={k:v for k,v in json.loads(g1)};chk(all(k1.get(k)==k0[k] for k in k0 if 'campana' in k) and not any('campana' in k for k in k1 if k not in k0),'tu campaña guardada no se toca')
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
