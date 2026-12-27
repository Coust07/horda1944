# t445 · v0.99.170 · El arranque ya no pide todo de golpe (lo que no se ve se baja después, de uno en uno) y la práctica del prólogo ya no sale.
# Corre contra /tmp/sitio en :8766 (o el puerto que se le pase).
import asyncio,sys,os,re,time
from playwright.async_api import async_playwright
P=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%P;M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:500])
PES=re.compile(r'^(mapa-|cas-|ev-[a-z0-9-]+\.png|n-niebla|fondo-(radio|enfermeria|homenaje)|movil/(mapa-|cas-|ev-))')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        R=[];viva=set();tope=[0]
        def nom(u):return u.split('localhost:%s/'%P)[-1].split('?')[0]
        def on(q):
            u=nom(q.url);f=M+u;R.append((u,os.path.getsize(f) if os.path.isfile(f) else 0))
            if PES.search(u):viva.add(q.url);tope[0]=max(tope[0],len(viva))
        g.on('request',on);g.on('requestfinished',lambda q:viva.discard(q.url));g.on('requestfailed',lambda q:viva.discard(q.url))
        mb=lambda L:round(sum(x[1] for x in L)/1e6,1)
        async def hasta(js,ms=9000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        # ============ A. AL ABRIR LA PÁGINA ============
        await g.goto(U+'index.html',wait_until='load');await w(4000);n0=len(R)
        chk('al abrir la página se piden menos de 30 MB (eran ~157)',mb(R[:n0])<30,mb(R[:n0]))
        chk('y nada del mapa, de los eventos ni de los fondos de sala',not [x[0] for x in R[:n0] if PES.search(x[0])],[x[0] for x in R[:n0] if PES.search(x[0])][:6])
        r=await ev("['salaRadio','salaEnf','salaHom'].map(k=>getComputedStyle(document.getElementById(k)).backgroundImage)")
        chk('las tres salas todavía no cargan su fondo',all(x=='none' for x in r),r)
        # ============ B. AL ENTRAR A LA CAMPAÑA: ¿CON QUIÉN SALES? ============
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(3500);n1=len(R)
        chk('entrar a la campaña pide menos de 8 MB y menos de 30 archivos (eran 64 MB y luego 77 más)',mb(R[n0:n1])<8 and n1-n0<30,[mb(R[n0:n1]),n1-n0])
        chk('ya no se bajan las cartas del combate de antes ni todos los zombis',len([x for x in R[n0:n1] if re.match(r'^(c-|z-)',x[0])])<=3,[x[0] for x in R[n0:n1] if re.match(r'^(c-|z-)',x[0])][:8])
        r=await ev("(()=>{const f=[...document.querySelectorAll('#camp .ft.u,#camp .cIniC,#camp [style*=background-image]')].filter(e=>e.offsetParent);return [CAMP.fase,f.length]})()")
        chk('estás en ¿CON QUIÉN SALES? con sus retratos',r[0]=='inicio' and r[1]>=8,r)
        chk('la cola lenta todavía no empieza (no has llegado al búnker)',await ev("CAMP.LENTA.ya.size")==0 and tope[0]==0,[await ev("CAMP.LENTA.ya.size"),tope[0]])
        # ============ C. EN EL BÚNKER: LO DEMÁS, DE UNO EN UNO ============
        await ev("CAMP.T.lentaMs=400");await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(400)
        chk('llegas al búnker',await ev("CAMP.fase")=='bunker' and not await ev("!!CAMP.P.inicio"))
        chk('a los pocos segundos empieza la cola lenta',await hasta("CAMP.LENTA.ya.size>=60",8000),await ev("[CAMP.LENTA.ya.size,CAMP.LENTA.n]"))
        chk('y termina',await hasta("CAMP.LENTA.q.length===0&&!CAMP.LENTA.va",40000),await ev("[CAMP.LENTA.q.length,CAMP.LENTA.n]"))
        r=await ev("[CAMP.LENTA.ya.size,CAMP.LENTA.n,[...CAMP.LENTA.ya].filter(u=>/^(movil\\/)?(mapa-|cas-)/.test(u)).length,[...CAMP.LENTA.ya].filter(u=>/ev-/.test(u)).length,[...CAMP.LENTA.ya].filter(u=>/^fondo-/.test(u)).length]")
        chk('trae el mapa (17 casillas y sus hojas), los 3 fondos de sala y los 27 eventos',r[0]==r[1] and r[2]>=24 and r[3]==27 and r[4]==3,r)
        chk('de uno en uno: nunca dos archivos pesados a la vez',tope[0]==1,tope[0])
        falt=[u for u in await ev("[...CAMP.LENTA.ya]") if not os.path.isfile(M+u.split('?')[0])]
        chk('todo lo que pide la cola existe',not falt,falt[:6])
        # ============ D. EL MAPA Y LAS SALAS SIGUEN SALIENDO ============
        await ev("CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.abrir();CAMP.salir();0");await w(1500)
        chk('SALIR abre el mapa con su arte',await hasta("CAMP.fase==='mapa'&&CAMP.mapaFalta()===0&&!document.querySelector('#camp .cMapa.esp')",12000),await ev("[CAMP.fase,CAMP.mapaFalta()]"))
        await ev("HORDA.irA('salaRadio')&&0");await w(1600)
        r=await ev("[document.getElementById('salaRadio').classList.contains('on'),getComputedStyle(document.getElementById('salaRadio')).backgroundImage,getComputedStyle(document.getElementById('salaEnf')).backgroundImage]")
        chk('la sala de radio pone su fondo al entrar; la enfermería, hasta que entres',r[0] and 'fondo-radio.png' in r[1] and r[2]=='none',r)
        await ev("HORDA.irA('cuartel')&&0");await w(1300)
        r=await ev("getComputedStyle(document.getElementById('salaRadio')).backgroundImage");chk('y lo conserva al salir (no parpadea al volver)','fondo-radio.png' in r,r)
        chk('sin errores',not E,E);await g.close()
        # ============ E. SI ABRES EL MAPA ANTES DE QUE LA COLA LO TRAIGA ============
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1500)
        await ev("CAMP.T.lentaMs=600000");await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(400)
        r0=await ev("CAMP.mapaFalta()");await ev("CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.abrir();CAMP.salir();0")
        chk('el mapa se pide en ese momento y se despliega',r0!=0 and await hasta("CAMP.fase==='mapa'&&CAMP.mapaFalta()===0&&!document.querySelector('#camp .cMapa.esp')",15000),[r0,await ev("[CAMP.fase,CAMP.mapaFalta()]")])
        chk('sin errores (mapa antes de la cola)',not E,E);await g.close()
        # ============ F. EL PRÓLOGO YA NO SE DETIENE EN LA PELEA DE PRÁCTICA ============
        c2=await b.new_context(viewport=dict(width=1280,height=720));await c2.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        g=await c2.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");await w(300)
        await g.click('#mJugar');await w(1500);f=await g.query_selector_all('.fol');await f[0].click();await w(900);await g.click('#eElegir');await w(900)
        await g.get_by_text('NORMAL · 30 DÍAS').click();await g.wait_for_selector('#prolF',timeout=15000);await w(2500)
        fr=next(x for x in g.frames if 'prologo/index.html' in x.url)
        await fr.evaluate("window.__sig=0;addEventListener('message',e=>{if(e.data&&e.data.nmd==='prologo-sigue')window.__sig=Date.now()});window.__t0=Date.now();parent.postMessage({nmd:'prologo-pelea'},'*')")
        await w(800);r=await ev("({pract:document.body.classList.contains('pract'),op:getComputedStyle(document.getElementById('prolF')).opacity,vis:document.getElementById('prolF').style.visibility,tuto:!!(document.getElementById('tutoP')&&document.getElementById('tutoP').classList.contains('on')),mano:document.querySelectorAll('.carta.enMano,.mano .carta').length})")
        chk('en la emboscada el cómic ya no se quita para la pelea de práctica',not r['pract'] and r['op']=='1' and r['vis']!='hidden' and not r['tuto'],r)
        await w(1800);t=await fr.evaluate("window.__sig?window.__sig-window.__t0:null")
        chk('y sigue solo al segundo y medio',t is not None and 1200<=t<=2600,t)
        chk('sin errores en el prólogo',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
