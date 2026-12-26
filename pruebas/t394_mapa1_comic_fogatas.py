# 22-dic (v0.99.105) · MAPA 1 DE SÁNCHEZ: cómic en 3 hojas (comic-mapa1/), pláticas de fogata y frases sueltas (cam1-fogata.js)
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F4=[];g.on('response',lambda r:r.status>=400 and ('cam1' in r.url or 'comic-mapa1' in r.url) and F4.append(r.url));V=[];g.on('request',lambda r:'voz/cam1' in r.url and V.append(r.url));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        async def comic():
            for _ in range(80):
                f=[x for x in g.frames if 'comic-mapa1' in x.url]
                if f:
                    try:
                        if await f[0].evaluate("!!document.getElementById('saltar')&&document.getElementById('toca').style.display==='none'"):
                            await w(900);u=f[0].url;await f[0].evaluate("document.getElementById('saltar').click()");await hasta("!document.getElementById('comicF')");return u
                    except Exception:pass
                await w(150)
            return ''
        async def parte():
            if await hasta("CAMP.PARTE===1",7000):await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]')
            await w(350)
        async def nueva(sel=None):
            await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300)
            if sel:await ev("(L=>{CAMP.iniciaCon(L);CAMP.abrir();HORDA.irA('cuartel')})(%s)"%json.dumps(sel))
            else:await g.click('[data-a=iniRec]')
            await parte();await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;0")
        await nueva()
        # --- hoja 1: descanso obligado ---
        chk(not await ev("!!CAMP.fogQuien()"),'el día 1 nadie platica todavía (no ha habido noche)')
        await g.click('#irBatalla');await w(900);chk('PRIMERO DESCANSA' in await ev("document.getElementById('camp').textContent") and await ev("CAMP.fase")=='bunker','LA PUERTA no abre el día 1: primero hay que descansar')
        chk(not await ev("CAMP.cmPancho()"),'antes de la hoja 1 su carta dice su nombre')
        await g.click('[data-a=descSi]');u=await comic();chk('hoja=1' in u and 'l=es' in u and 'miller=1&viejo=1' in u and 'juego=1' in u,'DESCANSAR abre la hoja 1 con idioma y quién sigue vivo '+u.split('?')[-1])
        await w(900);chk(await ev("CAMP.P.dia")==2 and await ev("!!CAMP.P.cm.h1") and await ev("CAMP.cmPancho()"),'al terminar: se quita el cómic, pasó 1 día y ahora es «Pancho»');chk(await ev("HORDA.enMesa()"),'y regresas a la mesa')
        await parte();await ev("HORDA.irA('salaPel')");await w(1200);chk(await ev("document.querySelector('.cHeroe .ret b').textContent")=='Pancho','la carta del héroe dice «Pancho»');await ev("HORDA.irA('cuartel')");await w(1200)
        # --- fogata ---
        chk(await ev("CAMP.fogQuien().f")=='miller' and await ev("getComputedStyle(document.getElementById('irFog')).display")=='flex','la mesa avisa que Miller está junto al fuego')
        await g.click('#irFog');await w(1200);chk(await ev("document.querySelectorAll('#fogata .sent').length")==4,'se sientan los del pelotón')
        async def platica(eleg):
            await g.click('#fogata .sentarse');await w(1100);tx=[];ops=0
            for _ in range(900):
                if not await ev("document.querySelector('#fogata').classList.contains('platica')"):break
                o=await g.query_selector_all('.fogOps.on .fogOp')
                if o:
                    ops+=1;tx.append(len(o));await o[eleg].click()
                else:await ev("document.querySelector('.fogDlg').click()")
                await w(60)
            await w(400);return tx
        r=await platica(1);chk(r==[3,3,3],'Miller: 3 momentos con 3 respuestas '+str(r));q=await ev("CAMP.P.cf.miller");chk(q['r']==[1,1,1] and 0<q['am']<=6,'guarda respuestas y amistad '+str(q));chk(any('cam1-miller' in x for x in V) and any('cam1-sanchez' in x for x in V),'suenan las voces nuevas de Miller y Sánchez')
        chk(await ev("CAMP.fogQuien()")is None and await ev("document.getElementById('fogata').classList.contains('noche')"),'una plática por día; el fuego sigue encendido')
        await ev("HORDA.irA('cuartel')");await w(1000);await ev("CAMP.descansar()");chk(await ev("CAMP.P.dia")==3,'el siguiente descanso ya no abre cómic');chk(await ev("CAMP.fogQuien().f")=='viejo','al otro día le toca a El Viejo');await w(1200);await parte()
        await ev("HORDA.irA('fogata')");await w(1200);r=await platica(2);chk(r==[3,3,3] and any('cam1-viejo' in x for x in V),'El Viejo: 3 momentos, con su voz')
        o=await ev("(()=>{const P=CAMP.P,o=[];for(let i=0;i<6;i++){P.cfD=0;const q=CAMP.fogQuien();if(!q)break;o.push(q.f);CAMP.fogFin(q.f,[2],1)}return o})()");chk(o==['lujan','kaminski','dupree'],'después los otros que traes, un momento cada uno; los que no trae no salen '+str(o))
        # --- frases sueltas ---
        await ev("CAMP.P.dia=9;CAMP.P.csD=0;CAMP.T.cmFr=9;CAMP.T.exHabla=0;HORDA.irA('cuartel');0");await w(1100);await ev("CAMP.abrir();CAMP.salir();0")
        chk(await hasta("document.getElementById('cmGlo')&&document.getElementById('cmGlo').classList.contains('on')"),'al salir uno de los dos dice algo: '+str(await ev("(document.getElementById('cmGlo')||{}).textContent")));r=await ev("Object.keys(CAMP.P.cs)");chk(len(r)==1 and r[0].endswith('-sale'),'queda apuntada '+str(r))
        chk(not await ev("CAMP.cmSuelta('anda',()=>true,9)"),'máximo una por día');r=await ev("(()=>{let n=0;for(let d=0;d<6;d++){CAMP.P.csD=0;CAMP.P.cs['x-sale']=1;CAMP.P.cs['y-sale']=1;if(CAMP.cmSuelta('sale',()=>true,9))n++}return n})()");chk(r==0,'y cada una solo una vez por campaña')
        r=await ev("(()=>{CAMP.P.csD=0;return CAMP.cmEntre()})()");chk(r,'los dos platican entre ellos');await hasta("CAMP.P.cs&&CAMP.P.cs.e1a",9000);t=await ev("document.getElementById('cmGlo').textContent");chk('hijos' in t,'«¿Tiene hijos?» '+t);await w(9000);await ev("CAMP.T.cmFr=0;0")
        # --- hoja 2: Mammon ---
        await ev("CAMP.P.cf.lujan={r:[2],am:1,d:3};(()=>{const P=CAMP.P,j=P.mapa.N.find(n=>n.t==='jefe');P.pos=P.mapa.E.find(e=>e[1]===j.id)[0];P.limpios.push(P.pos);P.mapa.ab=0;P.rac=9})()")
        r=await ev("(()=>{CAMP.P.luego=0;return CAMP.cmLujan(false)})()");chk(r and 'Grimaldo' in await ev("document.getElementById('cmGlo').textContent"),'Luján dice bajito «Grimaldo Sánchez» antes de Mammon');chk(not await ev("CAMP.cmLujan(false)"),'una sola vez')
        await ev("CAMP.P.plantel.find(s=>s.nom==='El Viejo').caido=1;CAMP.irA('jefe')&&0");u=await comic();chk('hoja=2' in u and 'miller=1&viejo=0' in u,'entrar con Mammon abre la hoja 2; El Viejo ya cayó: viejo=0');await w(900);chk(await ev("CAMP.fase")=='informe' and await ev("CAMP.C.tipo")=='jefe','luego empieza la pelea')
        await ev("(async()=>{CAMP.turbo=true;await CAMP.empezar();CAMP.turbo=false;CAMP.pintar()})()");print(await hasta("document.querySelector('.ft.h b')",6000),await ev("[CAMP.fase,CAMP.modal&&CAMP.modal.t,document.getElementById('camp').className,document.getElementById('camp').innerText.slice(0,300)]"));await g.screenshot(path='/tmp/t394.png');chk('Pancho' in await ev("(document.querySelector('.ft.h b')||{}).textContent||''"),'en la pelea su carta también dice «Pancho»')
        # --- hoja 3 ---
        await ev("CAMP.ganar()&&0");u=await comic();chk('hoja=3' in u,'vencerlo abre la hoja 3');await w(700);chk(await ev("CAMP.fase")=='entre' and not await ev("CAMP.cmPancho()"),'después su carta vuelve a decir Grimaldo Sánchez')
        await g.click('[data-a=otroMapa]');await w(1500);chk(await ev("CAMP.P.mapa.n")==2 and await ev("document.getElementById('comicF')")is None,'el mapa 2 abre sin repetir cómic')
        # --- la lámpara de Miller y lo que regresa después ---
        chk(not await ev("CAMP.lampara()"),'con Miller vivo la lámpara no está fija');await ev("CAMP.P.plantel.find(s=>s.nom==='Thomas Miller').caido=2;CAMP.P.cfD=0;CAMP.cmDia();0");await ev("CAMP.P.cf.kaminski=CAMP.P.cf.dupree=CAMP.P.cf.lujan={r:[1],am:1,d:2};HORDA.irA('juego')");await w(1200)
        chk(await ev("CAMP.lampara()") and await ev("document.getElementById('juego').classList.contains('noche')") and not await ev("CAMP.fogHoy()"),'si Miller muere, la lámpara se queda prendida para siempre')
        await ev("CAMP.P.nota=[];CAMP.P.mapa.n=4;CAMP.cmDia();0");chk('Era de risa' in await ev("CAMP.P.nota.join()"),'Kaminski encuentra la cartelera en el mapa 4')
        await ev("HORDA.irA('cuartel')");await w(1100)
        await nueva([['Thomas Miller','senalero','D'],['Novak','granadero','D'],['Haskell','lanzallamas','D'],['Whitaker','ametrallador','D'],['Kaminski','tirador','D']])
        await ev("CAMP.P.cm.h1=1;CAMP.P.dia=6;CAMP.P.cf={miller:{r:[0,0,0],am:6,d:2},novak:{r:[2],am:1,d:3},haskell:{r:[2],am:1,d:4},whitaker:{r:[0],am:2,d:5}};CAMP.P.nota=[];window.R0=CAMP.P.rac;CAMP.cmDia();0")
        chk(await ev("CAMP.P.rac-R0")==1 and 'pan' in await ev("CAMP.P.nota.join()"),'Haskell: una mañana hay pan y +1 ración');await ev("CAMP.P.nota=[];CAMP.P.mapa.n=3;CAMP.cmDia();0");chk('Helen' in await ev("CAMP.P.nota.join()"),'Novak: en el mapa 3 se le va el nombre y se lo dices')
        chk(await ev("CAMP.placaDe(CAMP.P.plantel.find(s=>s.nom==='Whitaker')).nom")=='CHARLIE','Whitaker: si le preguntaste, su placa dice Charlie');await ev("CAMP.P.cf.whitaker.r=[1];0");chk(await ev("CAMP.placaDe(CAMP.P.plantel.find(s=>s.nom==='Whitaker')).nom")=='WHITAKER','si no, queda el de su hermano')
        # --- otros héroes y partidas de antes ---
        await ev("CAMP.P.heroe='medico';CAMP.P.mapa.n=1;CAMP.P.cm={nueva:1};0");chk(not await ev("CAMP.cmObliga()||!!CAMP.fogQuien()||CAMP.cmToca(2)||CAMP.cmPancho()"),'las campañas de los otros héroes no cambian')
        await ev("CAMP.P.heroe='fusilero';delete CAMP.P.cm;CAMP.P.cf={};0");chk(not await ev("CAMP.cmObliga()") and await ev("CAMP.cmToca(1)") and await ev("CAMP.fogQuien().f")=='miller','una partida empezada antes no se traba')
        chk(not F4,'no falta ningún archivo '+str(F4[:3]));chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
