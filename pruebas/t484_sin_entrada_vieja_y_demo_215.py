# t484 · v0.99.215 · FUERA LA ENTRADA VIEJA Y LA DEMO DEL MAPA 1 (Raúl, 31-dic 10:07 a 10:15): «esta parte ya se tiene que quitar» (ELIGE A TU SOLDADO, ELIGE LA CAMPAÑA y ¿CON QUIÉN SALES?),
#   «ya se había hecho que íbamos a empezar con 3», «ya tenemos que tener preparada la demo del mapa 1 para enviarlo», «no hay caídos porque nomás son 4», «sí, escóndela» (PROBAR ENEMIGOS).
# Le salían porque campana.js es lo último que baja: JUGAR tocado antes de tiempo caía en la entrada de antes. Corre contra :8766 (o el puerto que se le pase).
import asyncio,json,os,sys
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700])
PANT="[...document.querySelectorAll('.pant.on')].map(e=>e.id)"
VE="({p:%s,elige:document.getElementById('elige').classList.contains('on')&&document.getElementById('elige').innerText,ini:!!document.querySelector('#camp .cIni2'),t:document.body.innerText.match(/ELIGE A TU SOLDADO|ELIGE LA CAMPAÑA|CON QUIÉN SALES|EXPEDIENTES DE PERSONAL/g)})"%PANT
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def pag(l='es',W=1280,H=720,ruta=None,ini='',**k):
            c=await b.new_context(viewport=dict(width=W,height=H),**k);g=await c.new_page();g.E=[];g.on('pageerror',lambda e:g.E.append(str(e)[:300]))
            if ruta:await g.route('**/campana.js*',ruta)
            await c.add_init_script("try{if(!localStorage.getItem('horda1944_idioma'))localStorage.setItem('horda1944_idioma','%s');%s}catch(e){}"%(l,ini))
            await g.goto(URL+'index.html',wait_until='commit' if ruta else 'load');await g.wait_for_selector('#mOpc',state='attached');await g.wait_for_timeout(2300 if ruta else 1500)
            await g.evaluate("document.getElementById('intro').style.display='none';0");return c,g
        STUB="window.__c=[];HORDA.comic=async(s,m,h)=>{__c.push(s.split('/')[0]+' '+h)};HORDA.montaje=async()=>{};0"
        async def hasta(g,js,ms=9000):
            for _ in range(ms//120):
                if await g.evaluate(js):return True
                await g.wait_for_timeout(120)
            return False

        # ============ 1. JUGAR ANTES DE QUE BAJE LA CAMPAÑA ============
        async def lento(r):
            await asyncio.sleep(6);await r.continue_()
        c,g=await pag(ruta=lento);chk('la campaña todavía no llega (así le pasó a Raúl)',await g.evaluate("typeof window.CAMP==='undefined'"))
        await g.click('#mJugar');await g.wait_for_timeout(500);r=await g.evaluate(VE);t=await g.evaluate("document.getElementById('mJugar').textContent")
        chk('JUGAR dice CARGANDO… y te quedas en el menú: no sale ninguna pantalla vieja',t=='CARGANDO…' and r['p']==['menu'] and not r['elige'] and not r['t'],[t,r])
        await g.evaluate("document.getElementById('mJugar').click();document.getElementById('mJugar').click()")
        chk('en cuanto baja, entra solo a la campaña de Sánchez: con Miller y El Viejo, tres',await hasta(g,"!!(window.CAMP&&CAMP.P&&CAMP.P.c1)",12000) and await g.evaluate("CAMP.P.plantel.map(s=>s.nom)")==['Thomas Miller','El Viejo'],await g.evaluate("window.CAMP&&CAMP.P&&CAMP.P.plantel.map(s=>s.nom)"))
        chk('y el botón vuelve a decir JUGAR',await g.evaluate("document.getElementById('mJugar').textContent")=='JUGAR');chk('sin errores (carga lenta)',not g.E,g.E);await c.close()
        c,g=await pag('en',ruta=lento,ini="localStorage.setItem('nmd1944_taller','1')");await g.click('#mProbar');await g.wait_for_timeout(400)
        chk('PROBAR ENEMIGOS también espera, en inglés dice LOADING…',await g.evaluate("document.getElementById('mProbar').textContent")=='LOADING…')
        chk('y abre el banco cuando llega',await hasta(g,"!!document.querySelector('#dd')",12000));chk('sin errores (banco)',not g.E,g.E);await c.close()
        async def caido(r):await r.abort()
        c,g=await pag(ruta=caido);await g.click('#mJugar');await hasta(g,"document.getElementById('elige').classList.contains('on')",5000);r=await g.evaluate(VE)
        chk('si no baja, lo dice y deja volver a intentar',bool(r['elige']) and 'NO TERMINÓ DE CARGAR' in r['elige'] and 'VOLVER A INTENTAR' in r['elige'] and r['p']==['menu'],r);await c.close()

        # ============ 2. YA NO EXISTEN ============
        ix=open(M+'index.html',encoding='utf8').read();js=open(M+'campana.js',encoding='utf8').read()
        for k in ('ELIGE A TU SOLDADO','ELIGE LA CAMPA','EXPEDIENTES DE PERSONAL','id="heroes"','id="exped"','heroes.jpg','elegirModo'):chk('index.html ya no trae «%s»'%k,k not in ix)
        for k in ('CON QUIÉN SALES','PELOTÓN RECOMENDADO','ELEGIR A MIS 5','pInicio','P.inicio','.cIni2'):chk('campana.js ya no trae «%s»'%k,k not in js)
        chk('PROBAR ENEMIGOS se conecta una sola vez',ix.count("CAMP.probar()")==1,ix.count("CAMP.probar()"))

        # ============ 3. LAS PARTIDAS DE ANTES (cinco soldados) ============
        c,g=await pag();ev=g.evaluate;await ev(STUB)
        viejo=await ev("(()=>{CAMP.unionNueva();const n=CAMP.P.plantel.map(s=>s.nom);return [n,!!CAMP.P.c1,!!localStorage.getItem('nmd1944_campana_nv')]})()")
        chk('una partida de las de antes trae a los de siempre y no es de este capítulo',len(viejo[0])>=5 and not viejo[1] and viejo[2],viejo)
        chk('ya no se ofrece en CONTINUAR',await ev("CAMP.hayCamp(1)")is None);await ev("CAMP.cerrar&&CAMP.cerrar();HORDA.menu()&&0");await g.wait_for_timeout(900)
        chk('en el menú: JUGAR y OPCIONES, sin CONTINUAR',await ev("[...document.querySelectorAll('#menu .btns button')].filter(b=>b.offsetParent).map(b=>b.id)")==['mJugar','mOpc'],await ev("[...document.querySelectorAll('#menu .btns button')].filter(b=>b.offsetParent).map(b=>b.id)"))
        r=await ev("(()=>{CAMP.unionNueva();const P=CAMP.P;P.fuera=true;CAMP.acabar('caiste');CAMP.abrir();document.querySelector('#camp [data-a=reinicia2]').click();return [CAMP.P.plantel.map(s=>s.nom),!!CAMP.P.c1]})()")
        chk('EMPEZAR DE NUEVO desde una de esas ya empieza con tres',r==[['Thomas Miller','El Viejo'],True],r);await g.wait_for_timeout(600);chk('sin errores (partidas de antes)',not g.E,g.E);await c.close()

        # ============ 4. EL FINAL DE LA DEMO ============
        LLEGA="(async()=>{CAMP.c1Nueva();const P=CAMP.P;P.c1.p=10;CAMP.c1Russo();CAMP.c1Lujan();P.dia=14;P.stats.peleas=11;P.cm.h1=P.cm.h2=P.cm.h3=1;CAMP.guardar();await HORDA.irA('cuartel');P.loop={n:1,dia:14,dem:'Mammon'};P.fuera=false;CAMP.guardar();CAMP.abrir()})()&&0"
        for l,W,H,k in (('es',1280,720,{}),('en',844,390,dict(device_scale_factor=2,is_mobile=True,has_touch=True)),('es',1024,768,{})):
            c,g=await pag(l,W,H,**k);ev=g.evaluate;await ev(STUB);await ev(LLEGA);await hasta(g,"!!document.querySelector('#camp [data-a=otroMapa]')")
            tx=await ev("document.querySelector('#camp .caja').innerText");chk(f'{l} {W}: MAMMON CAYÓ ya no anuncia el mapa 2',('MAMMON CAYÓ' if l=='es' else 'MAMMON HAS FALLEN') in tx and '2/5' not in tx,tx[:200])
            await ev("document.querySelector('#camp [data-a=otroMapa]').click()");await hasta(g,"!!document.querySelector('#camp .dmF')");await g.wait_for_timeout(1500)
            r=await ev("({c:__c,fin:CAMP.P.fin,mapa:CAMP.P.mapa.n,t:document.querySelector('#camp .dmF').innerText,g:[...document.querySelectorAll('.dmG b')].map(e=>e.textContent),f:[...document.querySelectorAll('.dmG i')].map(e=>getComputedStyle(e).backgroundImage.split('/').pop())})")
            chk(f'{l} {W}: después del sueño sale el FIN DE LA DEMO y no se abre el mapa 2',r['c'][-1:]==['comic-abaddon 1'] and r['fin']=='demo' and r['mapa']==1 and ('FIN DE LA DEMO' if l=='es' else 'END OF THE DEMO') in r['t'],r)
            chk(f'{l} {W}: salen los cuatro, y Luján (que no pelea) no',r['g']==(['Sánchez','Miller','El Viejo','Russo'] if l=='es' else ['Sánchez','Miller','The Old Man','Russo']) and all('.' in f for f in r['f']),[r['g'],r['f']])
            chk(f'{l} {W}: días y peleas, sin caídos',('14' in r['t'] and '11' in r['t'] and ('días de 30' if l=='es' else 'days of 30') in r['t']) and not any(q in r['t'].lower() for q in ('caídos','fallen:','soldiers fallen')),r['t'])
            f=await ev("""(()=>{const W=innerWidth,H=innerHeight,o=[];document.querySelectorAll('.dmF h2,.dmF p,.dmF figure,.dmF .dmN span,.dmF button').forEach(e=>{const q=e.getBoundingClientRect();if(q.left<0||q.top<0||q.right>W+.5||q.bottom>H+.5)o.push([e.textContent.slice(0,20),q.left,q.top,q.right,q.bottom].join())});document.querySelectorAll('.dmG b,.dmG small').forEach(e=>{if(e.scrollWidth>e.clientWidth+2)o.push('se sale '+e.textContent)});return o})()""")
            chk(f'{l} {W}: todo cabe en la pantalla',f==[],f)
            await ev("document.querySelector('[data-a=finMenu]').click()");await g.wait_for_timeout(1000);m=await ev("[%s,[...document.querySelectorAll('#menu .btns button')].filter(b=>b.offsetParent).map(b=>b.id),document.getElementById('camp').classList.contains('on')]"%PANT)
            chk(f'{l} {W}: MENÚ lleva al menú, sin CONTINUAR una demo terminada',m==[['menu'],['mJugar','mOpc'],False],m)
            if l=='es' and W==1280:
                await g.reload(wait_until='load');await g.wait_for_timeout(1500);chk('al volver a abrir el juego, tampoco la ofrece',await ev("getComputedStyle(document.getElementById('mSeguir')).display")=='none')
            chk(f'{l} {W}: sin errores',not g.E,g.E);await c.close()
        c,g=await pag();ev=g.evaluate;await g.route('**/prologo/index.html*',lambda r:r.fulfill(content_type='text/html',body="<script>setTimeout(()=>parent.postMessage({nmd:'prologo-fin'},'*'),200)</script>"));await ev(STUB);await ev(LLEGA);await hasta(g,"!!document.querySelector('#camp [data-a=otroMapa]')")
        await ev("document.querySelector('#camp [data-a=otroMapa]').click()");await hasta(g,"!!document.querySelector('#camp .dmF')");await ev("document.querySelector('[data-a=demoOtra]').click()")
        chk('JUGAR OTRA VEZ empieza desde el principio: día 1, los tres y sin preguntar',await hasta(g,"!CAMP.P.fin&&!!CAMP.P.c1&&CAMP.P.dia===1&&CAMP.P.plantel.length===2&&!document.getElementById('elige').classList.contains('on')",6000),await ev("[CAMP.P.fin,CAMP.P.dia,CAMP.P.plantel.length]"));chk('sin errores (otra vez)',not g.E,g.E);await c.close()
        c,g=await pag();ev=g.evaluate;await ev(STUB);await ev("CAMP.T.demo=0");await ev(LLEGA);await hasta(g,"!!document.querySelector('#camp [data-a=otroMapa]')")
        chk('con T.demo=0 (para cuando siga el mapa 2) sí lo anuncia','2/5' in await ev("document.querySelector('#camp .caja').innerText"));await ev("document.querySelector('#camp [data-a=otroMapa]').click()")
        chk('y pasa al mapa 2',await hasta(g,"CAMP.P.mapa.n===2&&!CAMP.P.fin",6000),await ev("[CAMP.P.mapa.n,CAMP.P.fin]"));await c.close()
        c,g=await pag();ev=g.evaluate;r=await ev("(()=>{CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();const P=CAMP.P;P.loop={n:1,dia:9,dem:'Mammon'};CAMP.sigMapa();const o=[!!P.c1,P.mapa.n,P.fin];CAMP.turbo=false;return o})()")
        chk('el bot de medir no se detiene en la demo',r==[True,2,None],r);await c.close()

        # ============ 5. CUANDO PIERDES ============
        c,g=await pag();ev=g.evaluate;await ev(STUB);await ev("(async()=>{CAMP.c1Nueva();const P=CAMP.P;P.c1.p=10;CAMP.c1Russo();await HORDA.irA('cuartel');P.fuera=true;CAMP.abrir();CAMP.acabar('caiste');CAMP.abrir()})()&&0");await hasta(g,"!!document.querySelector('#camp [data-a=finMenu]')")
        t=await ev("document.querySelector('#camp .caja').innerText");chk('en el mapa 1 la derrota no habla de caídos','CAÍSTE' in t and 'Peleas ganadas' in t and 'caídos' not in t,t);await ev("document.querySelector('#camp [data-a=finMenu]').click()");await g.wait_for_timeout(1000)
        chk('y MENÚ lleva al menú (antes dejaba la mesa de una campaña terminada)',await ev(PANT)==['menu'],await ev(PANT));chk('sin errores (derrota)',not g.E,g.E);await c.close()

        # ============ 6. PROBAR ENEMIGOS, ESCONDIDO ============
        c,g=await pag();ev=g.evaluate;ve="document.getElementById('mProbar').offsetParent!==null"
        chk('de entrada no se ve',not await ev(ve));await g.click('#mOpc');await g.wait_for_timeout(300);v=await ev("document.getElementById('opcVer').textContent");ver=js.split("const VERSION='")[1].split("'")[0]
        chk('OPCIONES dice qué versión es','v'+ver==v,v);e=g.locator('#opcVer')
        for _ in range(4):await e.click()
        await g.wait_for_timeout(2700);await e.click();chk('con menos de 5 toques seguidos no pasa nada',not await ev("document.body.classList.contains('taller')"));await g.wait_for_timeout(2700)
        for _ in range(5):await e.click()
        chk('con 5 toques se prende y lo dice',await ev("document.getElementById('opcVer').textContent")=='PROBAR ENEMIGOS: SÍ');await g.click('#opcVolver');chk('ya sale en el menú',await ev(ve))
        await g.reload(wait_until='load');await g.wait_for_timeout(1200);await ev("document.getElementById('intro').style.display='none'");chk('se queda prendido en ese aparato',await ev(ve))
        await g.click('#mProbar');chk('y abre el banco',await hasta(g,"!!document.querySelector('#dd')",4000));await ev("(document.querySelector('#dd [data-dd=sal]')||{click(){}}).click()");await g.wait_for_timeout(500);await g.click('#mOpc');await g.wait_for_timeout(300)
        for _ in range(5):await g.locator('#opcVer').click()
        await g.click('#opcVolver');chk('otros 5 toques lo apagan',not await ev(ve));chk('sin errores (escondido)',not g.E,g.E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL)
    return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
