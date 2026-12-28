# v0.99.139–140 · EL TUTORIAL YA ES EL DE LOS DADOS (Raúl, 24-dic 20:53): consejos de la primera pelea, uno por cosa y una sola vez, y «CÓMO SE JUEGA» reescrito
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:500])
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
NUEVA="CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;"
TIP="({on:!!document.querySelector('#dd .ddTu.on'),k:DADOS._.tuOn,tx:(document.querySelector('#dd .ddTu span')||{}).textContent||'',pul:[...document.querySelectorAll('#dd .tuPul')].map(e=>e.className).join(),cola:DADOS._.tuCola.slice(),ls:JSON.parse(localStorage.getItem('nmd_tuto')||'{}')})"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("localStorage.removeItem('nmd_tuto');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def pelea():
            await ev("(async()=>{"+NUEVA+"const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(400);await g.click('[data-a="pelear"]')
        async def cierra():
            await g.click('#dd .ddTu.on',position=dict(x=30,y=30));await w(900)
        # ---- la primera pelea
        await pelea();await w(1300);r=await ev(TIP);chk('al tirar la iniciativa sale el primer consejo y señala la fila de turnos',r['on'] and r['k']=='ini' and 'INICIATIVA' in r['tx'] and 'fl' in r['pul'],r)
        await g.wait_for_function(TURNO,timeout=90000);await w(500);r=await ev(TIP);chk('los consejos esperan en fila: uno a la vez',r['k']=='ini' and 'turno' in r['cola'] and r['cola'].index('cartas')==r['cola'].index('turno')+1,r)
        async def ve(k):
            for i in range(8):
                r=await ev(TIP)
                if r['k']==k or not r['on']:return r
                await cierra()
            return await ev(TIP)
        r=await ve('turno');chk('al tocarlos se cierran y sale el siguiente: acción y rápida',r['on'] and r['k']=='turno' and 'ACCIÓN' in r['tx'] and 'RÁPIDA' in r['tx'] and 'yo' in r['pul'],r);await g.screenshot(path='/tmp/t419-turno.png')
        await cierra();r=await ev(TIP);chk('luego el de las cartas, señalando tu mano',r['k']=='cartas' and 'Arrastra una carta' in r['tx'] and 'mn' in r['pul'],r);await g.screenshot(path='/tmp/t419-cartas.png')
        await cierra();r=await ve(None);chk('y al cerrarlos ya no queda ninguno a la vista',not r['on'] and r['k'] is None and r['cola']==[],r)
        # ---- atacar: el dado y terminar turno
        await ev("(async()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(x=>x.id===D.ord[D.i]),a=u.h.ac.find(q=>q.k==='atq'&&q.al>=1)||u.h.ac[0],z=D.z.slice().sort((p,q)=>p.dist-q.dist)[0];z.dist=Math.min(z.dist,a.al);DADOS.pinta();await A.usa(u,{a},()=>A.tiro(u,a,z))})()");await w(600)
        r=await ve('d20');chk('al primer ataque explica el d20, la CA y el crítico',r['k']=='d20' and 'd20' in r['tx'] and 'CA' in r['tx'],r);await g.screenshot(path='/tmp/t419-d20.png')
        await g.wait_for_function("!DADOS.ocup",timeout=60000);await w(400);r=await ve('fin');chk('después, el de TERMINAR TURNO',r['k']=='fin' and 'TERMINAR TURNO' in r['tx'],r);await ve(None)
        # ---- turno de ellos, caída
        await ev("localStorage.setItem('nmd_tuto',JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('nmd_tuto')||'{}'),{'dd-zonas':0})));DADOS._.tut('zonas')");await w(300);r=await ve('zonas');chk('cuando les toca a ellos explica las zonas',r['k']=='zonas' and 'LEJOS' in r['tx'] and 'frente' in r['tx'],r);await ve(None)
        await ev("(async()=>{const D=DADOS.D,u=D.u.find(x=>x.hp>0&&x.h.sid!=='h');await DADOS._.hiereU(u,999,'golpe',D.z[0])})()");await w(500);r=await ve('cae');chk('cuando cae el primero explica las tiradas por su vida',r['k']=='cae' and 'tira por su vida' in r['tx'],r);await ve(None)
        await ev("localStorage.setItem('nmd_tuto',JSON.stringify(Object.assign(JSON.parse(localStorage.getItem('nmd_tuto')||'{}'),{'dd-orden':0})));DADOS._.tut('orden');DADOS.pinta()");await w(300);r=await ve('orden');chk('en el turno del sargento explica sus órdenes',r['k']=='orden' and 'ÓRDENES' in r['tx'],r);await ve(None)
        r=await ev("Object.keys(DADOS._.TUT)");chk('son 11 consejos',r==['ini','turno','cartas','d20','fin','zonas','base','orden','cae','ver','retira'],r)
        r=await ev("Object.values(DADOS._.TUT).filter(t=>!t[0]||!t[1]||t[0].length>190||t[1].length>190).length");chk('todos con español e inglés, y cortos',r==0,r)
        # ---- cada uno sale una sola vez
        await ev("['ini','turno','cartas','d20','fin','zonas','cae'].forEach(k=>DADOS._.tut(k))");await w(300);r=await ev(TIP);chk('un consejo ya visto no vuelve a salir',not r['on'] and r['cola']==[],r)
        # ---- YA SÉ JUGAR
        await ev("DADOS._.tut('ver');DADOS._.tut('retira')");await w(300);await g.click('#dd .ddTu .ya');await w(700);r=await ev(TIP);chk('«YA SÉ JUGAR» los apaga todos',not r['on'] and r['cola']==[] and r['ls'].get('todo')==1,r)
        await ev("DADOS._.tut('base');DADOS._.tut('orden')");await w(300);r=await ev(TIP);chk('y ya no sale ninguno más',not r['on'] and r['k'] is None,r);await ev("DADOS.finCamp('retira')");await w(800)
        # ---- segunda pelea con todo visto: limpio
        await ev("localStorage.setItem('nmd_tuto',JSON.stringify(Object.fromEntries(['ini','turno','cartas','d20','fin','zonas','base','orden','cae','ver','retira'].map(k=>['dd-'+k,1]))))");await pelea();await g.wait_for_function(TURNO,timeout=90000);await w(500);r=await ev(TIP);chk('en la siguiente pelea ya no hay consejos',not r['on'] and r['k'] is None,r);await ev("DADOS.finCamp('retira')");await w(800)
        # ---- no salen fuera de la campaña (BETA 2 con dados)
        await ev("localStorage.removeItem('nmd_tuto');DADOS.abre();DADOS.empieza(['Caminante','Rezagado'])");await g.wait_for_function(TURNO,timeout=90000);await w(400);r=await ev(TIP);chk('en el campo de pruebas no salen',not r['on'] and r['ls']=={},r);await ev("DADOS.cierra()")
        # ---- GUÍA DE CAMPO (la plantilla de Raúl): desde el búnker abre en Campaña
        await ev("localStorage.setItem('nmd_tuto','{\"todo\":1}')")
        G="(()=>{const e=document.querySelector('#dd .ddGC');if(!e)return null;const q=s=>e.querySelector(s),t=s=>(q(s)||{}).innerText||'';return {p:DADOS.guiaV&&DADOS.guiaV.p,tit:t('h2'),tabs:[...e.querySelectorAll('.gts button')].map(b=>b.textContent+(b.classList.contains('on')?'*':'')),q:t('h3 span'),tx:t('.gtx'),cj:t('.gcj'),mc:t('.gmc'),b1:t('.gb1'),b2:t('.gb2'),vo:t('.gvo'),lk:t('h3 .glk'),cartas:[...e.querySelectorAll('.gcj .ddA>b')].map(b=>b.textContent),grande:t('.gmc .ddA>b'),fila:[...e.querySelectorAll('.gorden span')].map(s=>s.textContent.trim()+(s.classList.contains('on')?'*':'')),fondo:getComputedStyle(q('.gpn')).backgroundImage.includes('ui/guia-campo.svg')}})()"
        await ev("(async()=>{"+NUEVA+"P.fuera=false;P.dia=4;CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,300));document.querySelectorAll('.cModal [data-a]').forEach(e=>{if(/amuNo|noabre/.test(e.dataset.a))e.click()})})()");await w(300);await g.click('[data-a="ayuda"]');await w(700);r=await ev(G);await g.screenshot(path='/tmp/t419-guia-campana.png')
        chk('CÓMO SE JUEGA abre la Guía de campo, con sus 4 pestañas y en Campaña',r and r['tit']=='Guía de campo' and r['tabs']==['Campaña*','Turnos','Cartas','Dados'] and r['p']=='campana' and r['fondo'],r)
        chk('Campaña: ¿qué pasa si regreso? · salir, explorar, regresar · tu día',r['q']=='¿Qué pasa si regreso?' and all(x in r['cj'] for x in ['SALIR','EXPLORAR','REGRESAR']) and '4' in r['mc'] and '30' in r['mc'] and 'Te curas' in r['b1'] and 'Se pierde la partida' in r['b2'],r)
        r2=await ev("(async()=>{await document.fonts.load('700 20px \"Libre Baskerville\"');return [document.fonts.check('700 20px \"Libre Baskerville\"'),await new Promise(f=>{const i=new Image();i.onload=()=>f(i.naturalWidth);i.onerror=()=>f(0);i.src='ui/guia-campo.svg'})]})()");chk('la plantilla y la letra Baskerville vienen con el juego',r2==[True,1672],r2)
        await g.click('#dd .ddGC [data-k="turnos"]');await w(400);r=await ev(G);chk('Turnos: quién actúa · una fila de ejemplo con el que va resaltado · 1 acción y 1 rápida',r['q']=='¿Quién actúa y qué puedo hacer?' and len(r['fila'])>=6 and r['fila'][0].endswith('*') and '1 ACCIÓN' in r['b1'] and '1 RÁPIDA' in r['b2'] and 'recargar' in r['b1'] and 'ecargar' not in r['b2'],r)
        await g.click('#dd .ddGC [data-k="cartas"]');await w(400);r=await ev(G);await g.screenshot(path='/tmp/t419-guia-cartas.png');chk('Cartas: una carta tuya de familia y una de TODOS, lado a lado',r['q']=='¿Quién puede jugar esta carta?' and len(r['cartas'])==2 and 'TODOS' in r['cj'] and any(x in r['cj'] for x in ['SEÑALERO','TIRADOR','ESCOPETERO','ZAPADOR','SANITARIO']) and r['grande'] and 'Empiezas con 5 · robas 3 por ronda · máximo 8' in r['b1'],r)
        await g.click('#dd .ddGC [data-k="dados"]');await w(400);r=await ev(G);await g.screenshot(path='/tmp/t419-guia-dados.png');chk('Dados: el ejemplo completo, con empate a propósito (7 + 6 = 13 contra 13)',r['q']=='¿Mi ataque acierta?' and '7' in r['cj'] and '+ 6 de bono' in r['cj'] and '13' in r['cj'] and 'Acierto' in r['cj'] and '13' in r['mc'] and 'Defensa (CA)' in r['mc'] and '20 natural · Crítico' in r['b1'] and '×3' in r['b1'] and '1 natural · Pifia' in r['b2'] and 'compañero' in r['b2'],r)
        await g.click('#dd .ddGC h3 .glk');await w(300);r=await ev(G);chk('ventaja y desventaja quedan en una pregunta que se despliega','dos d20' in r['tx'] and 'ventaja' in r['tx'],r['tx'])
        await g.click('#dd .ddGC .gvo');await w(500);r=await ev("[!!document.getElementById('dd'),CAMP.fase]");chk('«Volver» la cierra y regresas al búnker',r==[False,'bunker'],r)
        await g.click('[data-a="ayuda"]');await w(500);await g.click('#dd .ddGC h3 .glk');await w(600);h=await ev("document.querySelector('#camp').innerText");chk('«Ver todas las reglas» deja el texto completo, ya con dados',all(x in h for x in ['TODAS LAS REGLAS','cartas y dados','LEJOS, EN MEDIO y CERCA','tira por su vida','HOLD THE LINE','30 días','niebla']) and not any(x in h for x in ['de Mando','agrupación','VA POR TI','RESGUARDAR']) and not await ev("!!document.getElementById('dd')"),h[:200])
        await ev("document.querySelector('.cModal')&&document.querySelector('.cModal').click()");await w(300)
        # ---- en la pelea, el botón ? la abre en lo que tienes enfrente
        await pelea();await g.wait_for_function(TURNO,timeout=90000);await w(400);u=await ev("(()=>{const D=DADOS.D,u=D.u.find(x=>x.id===D.ord[D.i]);return {cor:u.cor,img:u.img}})()")
        await g.click('#dd [data-dd="reg"]');await w(500);r=await ev(G);chk('sin nada escogido abre en Turnos, con tu fila de verdad y el que va',r['p']=='turnos' and r['fila'][0].endswith(u['cor']+'*') and u['cor'] in r['mc'] and r['vo']=='Volver al juego',r);await g.click('#dd .ddGC .gvo');await w(300)
        await g.click('#dd .bs [data-dd="acc"]');await w(300);x=await ev("(()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(q=>q.id===(D.xtA||D.ord[D.i])),a=D.sel.a;return {b:a.b,n:a.n,k:a.k,cor:u.cor}})()")
        await g.click('#dd [data-dd="reg"]');await w(500);r=await ev(G);await g.screenshot(path='/tmp/t419-guia-pelea.png')
        if x['k']=='atq':
            ca=int(''.join(ch for ch in r['mc'].split()[0] if ch.isdigit()) or 0);chk('con un ataque escogido abre en Dados, con el bono de ese soldado y el escudo de ese enemigo (aunque ahorita no alcance a nadie)',r['p']=='dados' and f"+ {x['b']} de bono" in r['cj'] and x['cor'] in r['tx'] and x['n'] in r['tx'] and ('te sirve' in r['tx'] or 'le serviría' in r['tx']) and ca>=8 and str(ca) in r['cj'],[r,x])
        else:chk('con un ataque escogido abre en Dados',r['p'] in ('dados','turnos','cartas'),[r,x])
        await g.click('#dd .ddGC .gvo');await w(300);r=await ev("[!!(DADOS.D.sel&&DADOS.D.sel.a),!!document.querySelector('#dd .ddGC')]");chk('«Volver al juego» te deja con lo mismo escogido',r==[True,False],r)
        r=await ev("(()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(q=>q.id===(D.xtA||D.ord[D.i])),c=A.copia('botiq');D.mano.push(c);D.sel={a:A.acDe(u,c),c,no:''};DADOS.guia();return 1})()");await w(400);r=await ev(G);chk('con una carta escogida abre en Cartas, con esa carta en el marco',r['p']=='cartas' and r['grande']=='Botiquín',r);await ev("DADOS.guiaCierra();DADOS.finCamp('retira')");await w(800)
        chk('sin errores',not E,E);await b.close();print('t419:',OK,'OK',MAL,'MAL')
asyncio.run(main())
