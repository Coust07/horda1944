# t444 · v0.99.169 · Poda, etapa B: ya no existe el combate de cartas de antes ni sus llaves (?clasico, ?prueba, ?vieja, ?admin).
# Corre contra /tmp/sitio en :8766 (o el puerto que se le pase).
import asyncio,sys,re,urllib.request
from playwright.async_api import async_playwright
P=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%P
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:500])
INI="document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;"
async def main():
    js=urllib.request.urlopen(U+'campana.js').read().decode('utf8');ix=urllib.request.urlopen(U+'index.html').read().decode('utf8')
    # ============ A. EL CÓDIGO ============
    chk('la campaña pesa menos de 1.2 millones de letras (eran 1.54)',len(js)<1200000,len(js))
    for f in ['function jugarCarta','async function botRonda','function turnoEnemigo','function manoPon','function tbMonta','function sueltaFl','async function atacar','function finTurno','async function finRonda','function miraMonta','function orbPinta']:
        chk('ya no está «'+f+'»',f not in js)
    chk('ya no pregunta por ?prueba ni ?clasico',"includes('prueba')" not in js and 'clasico|prueba' not in js and '[?&]vieja' not in js and '[?&]admin' not in js)
    chk('las tres llaves son fijas',"const NV=1;" in js and "T.dados=1;" in js and 'SIN_ADMIN' not in js)
    chk('el botón escondido CAMPAÑA ya no existe','mBeta' not in ix and 'mBeta' not in js)
    chk('la versión es la 0.99.169 o posterior',bool(re.search(r"const VERSION='0\.99\.(169|1[7-9]\d|[2-9]\d\d)'",js)))
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        # ============ B. LAS LLAVES VIEJAS YA NO HACEN NADA ============
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html?prueba&clasico&vieja&admin',wait_until='load');await w(1500)
        r=await ev("(async()=>{"+INI+"CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);const dd=!!CAMP.C.dd,Z=CAMP.C.dd.Z.length;await CAMP.empezar();CAMP.turbo=false;return {d:CAMP.T.dados,dd,Z,fase:CAMP.fase,mazo:P.mazo.every(k=>k.startsWith('d_')),n:P.mazo.length,pel:P.stats.ddPeleas||0,menu:[...document.querySelectorAll('#menu .btnG,.btnG')].map(x=>x.id).filter(Boolean)}})()")
        chk('con ?prueba&clasico&vieja&admin el juego es el mismo: pelea con dados',r['d']==1 and r['dd'] and r['Z']>=1 and r['pel']==1 and r['fase']!='pelea',r)
        chk('y la baraja es la de dados',r['mazo'] and r['n']>=20,r)
        chk('el menú: JUGAR, PROBAR ENEMIGOS y OPCIONES, sin CAMPAÑA','mJugar' in r['menu'] and 'mProbar' in r['menu'] and 'mBeta' not in r['menu'],r['menu'])
        r=await ev("['jugarCarta','atacar','finRonda','nuevaRonda','botRonda','frDice','frGlobo','cartaHTML','quimForm','convZoom','terDice','abrirEn','arena'].filter(k=>k in CAMP)")
        chk('CAMP ya no ofrece nada del combate de antes',r==[],r)
        chk('sin errores con las llaves viejas',not E,E);await g.close()
        # ============ C. EL INFORME ============
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500)
        r=await ev("(async()=>{"+INI+"CAMP.nueva();const P=CAMP.P;P.binos=4;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);CAMP.C.grupos.flat().forEach(z=>{P.visto[z.n]=1});CAMP.C.inf=CAMP.C.grupos.flat().map(z=>z.id);CAMP.pintar();return {fase:CAMP.fase,zi:document.querySelectorAll('#camp .cFila .ft.z[data-a=zi]').length,form:Object.assign({},CAMP.C.form)}})()")
        chk('el informe enseña a los enemigos vistos',r['fase']=='informe' and r['zi']>=1,r);form0=r['form']
        await g.click('#camp .cFila .ft.z[data-a=zi]');await w(400)
        t=await ev("(document.querySelector('#camp .cModal .caja')||{innerText:''}).innerText")
        chk('tocar a un enemigo abre su hoja de dados',bool(re.search(r'CA \d+',t)) and 'de vida' in t,t[:200])
        await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(300)
        await g.click('#camp .cFila .ft.z[data-a=zi]',button='right');await w(400)
        t2=await ev("(document.querySelector('#camp .cModal .caja')||{innerText:''}).innerText")
        chk('el clic derecho abre la misma hoja (antes abría la carta del combate viejo)',t2==t and bool(t),[t2[:120]])
        await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(300)
        # un puesto vacío en la formación: tocas a un soldado y luego el puesto
        r=await ev("(()=>{const C=CAMP.C,id=CAMP.C.orden[0],p0=C.form[id];const libre=[0,1,2,3,4].find(p=>!Object.values(C.form).includes(p));return {id,p0,libre,n:Object.keys(C.form).length}})()")
        if r['libre'] is None:
            r=await ev("(()=>{const C=CAMP.C,P=CAMP.P,id=C.orden[C.orden.length-1];C.orden.pop();delete C.form[id];P.van=P.van.filter(x=>x!==id);CAMP.pintar();const i2=C.orden[0];return {id:i2,p0:C.form[i2],libre:[0,1,2,3,4].find(p=>!Object.values(C.form).includes(p)),n:Object.keys(C.form).length}})()")
        await g.click('#camp .cForm .ft.u[data-a=frm][data-i="%s"]'%r['id']);await w(250);await g.click('#camp .cForm .hue[data-a=pto][data-p="%s"]'%r['libre']);await w(300)
        r2=await ev("CAMP.C.form[%s]"%r['id']);chk('el puesto vacío sigue sirviendo para acomodar la formación',r2==r['libre'] and r2!=r['p0'],[r,r2])
        # a combatir: se abre el tablero de dados y debajo no queda nada de la mesa de cartas
        await g.click('#camp [data-a=pelear]');await g.wait_for_selector('#dd',timeout=20000);await w(1200)
        r=await ev("({fase:CAMP.fase,esp:!!document.querySelector('#camp .ddEsp'),viejo:document.querySelectorAll('#camp .cMano,#camp .cTab,#camp .cS,#camp .cBajo').length,tb:document.getElementById('camp').classList.contains('tbOn'),dd:!!document.getElementById('dd')})")
        chk('A COMBATIR abre el tablero de dados; de la mesa de cartas no queda nada',r['fase']=='pelea' and r['esp'] and r['viejo']==0 and not r['tb'] and r['dd'],r)
        await g.mouse.move(400,600);await g.mouse.move(700,300);await g.mouse.down();await g.mouse.move(720,320);await g.mouse.up();await w(300)
        chk('sin errores en el informe ni al abrir la pelea',not E,E);await g.close()
        # ============ D. EL BOT, DE PRINCIPIO A FIN ============
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate
        await g.goto(U+'index.html',wait_until='load');await g.wait_for_timeout(1500)
        r=await ev("(async()=>{"+INI+"CAMP.T.ddBotRet=1;const o=[];for(let i=0;i<4;i++){CAMP.turbo=true;CAMP.nueva();let e=null;try{await CAMP.auto(700)}catch(x){e=String(x&&x.stack||x).slice(0,300)}o.push([CAMP.P.fin,CAMP.P.mapa.n,CAMP.P.stats.ddPeleas||0,e])}CAMP.turbo=false;return o})()")
        chk('4 campañas del bot completas, sin errores',all(x[3] is None and x[0] and x[2]>=2 for x in r) and not E,[r,E])
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
