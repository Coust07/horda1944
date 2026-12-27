# 23-dic (v0.99.109) · Cómic de El Sacristán: hoja 1 al entrar a su guarida, hoja 2 al ganarle y antes del botín
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F4=[];g.on('response',lambda r:r.status>=400 and 'comic-' in r.url and F4.append(r.url));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        async def comic(foto):
            for _ in range(110):
                f=[x for x in g.frames if 'comic-' in x.url and 'index.html' in x.url and x!=g.main_frame]
                if f:
                    try:
                        if await f[0].evaluate("!!document.getElementById('saltar')&&document.getElementById('toca').style.display==='none'"):
                            await w(2600);await g.screenshot(path=foto);u=f[0].url;await f[0].evaluate("document.getElementById('saltar').click()");await hasta("!document.getElementById('comicF')");return u
                    except Exception:pass
                await w(150)
            return ''
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.P.cm.h1=1;CAMP.P.dia=3;CAMP.abrir();CAMP.salir();0");await w(900)
        await ev("""(()=>{const P=CAMP.P,a=CAMP.alcanzables().find(a=>a.n.t!=='jefe').n;window.G=a.id;a.t='guarida';delete a.dm;a.jo='sacristan';P.mapa.vis=P.mapa.vis||{};P.mapa.vis[a.id]=1;P.rac=9;CAMP.pintar();CAMP.irA(a.id)})()&&0""");await w(700)
        chk(await ev("!!document.querySelector('[data-a=guaEntra]')") and await ev("!document.getElementById('comicF')"),'primero sale el aviso de la guarida');await g.click('[data-a=guaEntra]')
        u=await comic('/tmp/s1.png');chk('comic-sacristan' in u and 'hoja=1' in u and 'miller=1&viejo=1' in u,'ENTRAR abre la hoja 1 '+u.split('/')[-1]);await hasta("CAMP.fase==='informe'");chk(await ev("CAMP.C.tipo")=='oculto' and await ev("CAMP.C.jo")=='sacristan' and await ev("CAMP.P.cm.s1") and not await ev("CAMP.P.cm.k1") and await ev("!!CAMP.C.lado"),'y luego empieza su pelea')
        await ev("CAMP.P.plantel.find(s=>s.nom==='El Viejo').caido=1;(async()=>{await (async()=>{const P=CAMP.P,C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));C.cola=[];await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0)})();CAMP.pintar()})()&&0");u=await comic('/tmp/s2.png');chk('comic-sacristan' in u and 'hoja=2' in u and 'viejo=0' in u,'ganarle abre la hoja 2 (sin El Viejo, que ya cayó)')
        await hasta("CAMP.fase==='premio'");await w(500);chk(await ev("CAMP.P.cm.s2") and await ev("!!(CAMP.P.premio&&CAMP.P.premio.botin)"),'después sale el botín');chk(not await ev("CAMP.cmComa(1,'s')||CAMP.cmComa(2,'s')"),'cada hoja, una vez por campaña')
        await ev("CAMP.P.cm={h1:1};CAMP.P.heroe='medico';0");chk(not await ev("CAMP.cmComa(1,'s')"),'solo en la campaña de Sánchez')
        # las dos carpetas: cada hoja de principio a fin, sin que falte nada
        for dir,hs in (('comic-sacristan',(1,2)),):
            for h in hs:
                for mv in ('miller=1&viejo=1','miller=0&viejo=0','miller=1&viejo=0','miller=0&viejo=1','miller=1&viejo=1&l=en'):
                    q=await c.new_page();er=[];q.on('pageerror',lambda e:er.append(str(e)[:160]));q.on('response',lambda r:r.status>=400 and 'localhost' in r.url and er.append(r.url));await q.goto(f'http://localhost:8766/{dir}/index.html?hoja={h}&{mv}');await w(1800);await q.evaluate("(document.getElementById('toca')||{click(){}}).click()");await w(1500);n=0
                    for _ in range(130):
                        if await q.evaluate("getComputedStyle(document.getElementById('sig')).display==='none'") and n>3:break
                        await q.evaluate("document.getElementById('sig').click()");n+=1;await w(330)
                    chk(not er and n>3 and n<129,f'{dir} hoja {h} ({mv}) llega al final sin errores {er[:2]} n={n}');await q.close()
        chk(not F4,'no falta ningún archivo '+str(F4[:3]));chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
