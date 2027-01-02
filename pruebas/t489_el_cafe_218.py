# t489 · v0.99.218 · «EL CAFÉ» (comic-infeccion, paquete caras-mapa-1 de Raúl, 2-ene): el cómic que explica la infección.
# Sale una vez por campaña, al volver al búnker de la primera salida con los cuatro, con el día ya cerrado (P.inf ya trae el +1), solo y antes del calendario y del parte.
# También cuida lo que el cómic le dice al jugador: las reglas de la infección, y que solo Sánchez la tenga. Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json,os
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700],flush=True)
STUB="""<!doctype html><meta charset=utf-8><body style="background:#123">COMIC<script>const Q=new URLSearchParams(location.search),h=+Q.get('hoja'),p=location.pathname;
parent.postMessage({nmd:'stub',src:p.split('/').slice(-2)[0]+' '+h+(Q.get('inf')?' inf='+Q.get('inf'):'')+(Q.get('l')==='en'?' en':'')},'*');setTimeout(()=>parent.postMessage({nmd:'comic-fin',mapa:/abaddon/.test(p)?2:1,hoja:h},'*'),3000)</script>"""
INIT="""try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{"todo":1}')}catch(e){};window.STUBS=[];addEventListener('message',e=>{if(e.data&&e.data.nmd==='stub')STUBS.push(e.data.src)})"""
EST="""(()=>{const on=id=>{const e=document.getElementById(id);return !!(e&&e.classList.contains('on'))},P=CAMP.P;return {com:!!document.querySelector('#comicF'),cal:on('calG'),parte:!!document.querySelector('#camp.on .cParte'),mesa:on('cuartel'),fase:CAMP.estado().fase,dia:P.dia,inf:P.inf,cs:P.c1.cs||0,p:P.c1.p}})()"""
# una partida como la deja el juego en el día 2: Russo ya está, en el búnker, sin nada pendiente
NUEVA="""(p)=>{const P=(CAMP.c1Nueva(),CAMP.P);CAMP.c1Russo();P.c1.p=p;P.c1.d=2;P.dia=2;P.parteD=2;P.nota=[];P.cm=P.cm||{};P.cm.h1=1;P.cfD=2;P.inf=4;CAMP.guardar();localStorage.setItem('nmd1944_campana_modo','nv')}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);E=[]
        async def nueva(paso=10,l='es',stub=True,pone=None,vp=(1280,720)):
            c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]));await c.add_init_script(INIT%l);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]))
            async def rc(r):await r.fulfill(status=200,content_type='text/html',body=STUB)
            for k in ['comic-inicio','comic-mapa1','comic-comadrona','comic-sacristan','comic-abaddon']+(['comic-infeccion'] if stub else []):await g.route('**/%s/index.html*'%k,rc)
            await g.goto(U+'index.html',wait_until='load');await g.wait_for_timeout(900);await g.evaluate(NUEVA,paso)
            if pone:await g.evaluate(pone)
            await g.reload(wait_until='load');await g.wait_for_timeout(1400);await g.evaluate("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');document.getElementById('mSeguir').click()");await g.wait_for_timeout(4200);return c,g
        async def hasta(g,js,ms=15000):
            for _ in range(ms//100):
                try:
                    if await g.evaluate(js):return True
                except Exception:pass
                await g.wait_for_timeout(100)
            return False
        S=lambda g:g.evaluate("STUBS.slice()")
        async def sale(g):
            for _ in range(3):   # si el parte del día sigue abierto, primero se cierra
                await g.evaluate("document.querySelector('#irBatalla').click()");await g.wait_for_timeout(900)
                if not await g.evaluate("(()=>{const b=document.querySelector('#camp.on [data-a=\"parteOk\"]');if(b)b.click();return !!b})()"):break
                await g.wait_for_timeout(600)
            ok=await hasta(g,"CAMP.estado().fase==='mapa'&&!document.querySelector('#comicF')&&document.getElementById('camp').classList.contains('on')",9000);await g.wait_for_timeout(500);return ok
        # --- 1. la primera salida con los cuatro ---
        c,g=await nueva();chk('en el búnker, antes de salir, no sale nada',await S(g)==[] and (await g.evaluate(EST))['cs']==0,[await S(g),await g.evaluate(EST)])
        chk('salen los cuatro',await sale(g) and await g.evaluate("CAMP.P.van.length===3&&CAMP.P.c1.cs===1"),await g.evaluate("[CAMP.P.van,CAMP.P.c1]"));chk('en el mapa tampoco',await S(g)==[])
        await g.evaluate("CAMP.regresar(false)");chk('al volver sale «El café», con la infección que ya trae el día cerrado (4 + 1)',await hasta(g,"STUBS.length>0",5000) and await S(g)==['comic-infeccion 1 inf=5'],await S(g))
        await g.wait_for_timeout(400);e=await g.evaluate(EST);chk('mientras se ve: el día ya es el 3, y ni calendario ni parte encima',e['com'] and e['dia']==3 and e['inf']==5 and not e['cal'] and not e['parte'] and e['cs']==2,e)
        chk('al cerrarse: la mesa, el calendario y luego el parte',await hasta(g,"document.getElementById('calG')&&document.getElementById('calG').classList.contains('on')",9000) and not (await g.evaluate(EST))['parte'] and await hasta(g,"!!document.querySelector('#camp.on .cParte')",9000),await g.evaluate(EST))
        e=await g.evaluate(EST);chk('queda visto y guardado',e['cs']==3 and e['mesa'] and await g.evaluate("JSON.parse(localStorage.getItem('nmd1944_campana_nv')).c1.cs===3"),e)
        await g.evaluate("document.querySelector('#camp [data-a=\"parteOk\"]').click()");await g.wait_for_timeout(700);await sale(g);await g.evaluate("CAMP.regresar(false)");await hasta(g,"!!document.querySelector('#camp.on .cParte')",12000);chk('la segunda vez que vuelven ya no sale',len([x for x in await S(g) if 'infeccion' in x])==1,await S(g));await c.close()
        # --- 2. los casos raros ---
        c,g=await nueva(pone="(()=>{const P=CAMP.P;P.c1.cs=2;P.dia=3;P.parteD=3;P.inf=7;CAMP.guardar()})()",l='en');chk('si cerraste el juego a media hoja, sale al CONTINUAR (y en inglés, en inglés)',await S(g)==['comic-infeccion 1 inf=7 en'] and await hasta(g,"CAMP.P.c1.cs===3&&document.getElementById('cuartel').classList.contains('on')",7000),[await S(g),await g.evaluate(EST)]);await c.close()
        c,g=await nueva();await sale(g);await g.evaluate("CAMP.noSalir()");await g.wait_for_timeout(1500);await g.evaluate("CAMP.descansar()");await g.wait_for_timeout(4500);e=await g.evaluate(EST);chk('te arrepientes de salir y descansas: no cuenta como salida, y la infección baja 2',not any('infeccion' in x for x in await S(g)) and e['inf']==2 and e['dia']==3,[await S(g),e])
        await g.evaluate("(document.querySelector('#camp [data-a=\"parteOk\"]')||{click(){}}).click()");await g.wait_for_timeout(600);await sale(g);await g.evaluate("CAMP.regresar(true)");chk('y sale cuando de veras vuelven, también si se retiraron',await hasta(g,"STUBS.some(x=>x.startsWith('comic-infeccion'))",5000) and (await S(g))[-1]=='comic-infeccion 1 inf=3',await S(g));await c.close()
        c,g=await nueva(8);ok=await sale(g);chk('un día antes de «Necesitamos salir»: la puerta se abre sin cómic',ok and await S(g)==[],await S(g));await g.evaluate("CAMP.regresar(false)");await hasta(g,"!!document.querySelector('#camp.on .cParte')",14000);await g.evaluate("document.querySelector('#camp [data-a=\"parteOk\"]').click()");await g.wait_for_timeout(600);await g.evaluate("document.querySelector('#irBatalla').click()");chk('esa noche «El café»; y «Necesitamos salir» hasta que vuelves a abrir la puerta',await hasta(g,"STUBS.length===2",7000) and await S(g)==['comic-infeccion 1 inf=5','comic-inicio 6'],await S(g));await c.close()
        c,g=await nueva(5,pone="(()=>{const P=CAMP.P;P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.van=P.van.filter(i=>P.plantel.some(s=>s.id===i));P.dia=1;P.parteD=1;CAMP.guardar()})()");await sale(g);chk('la primera salida, con tres, no cuenta',(await g.evaluate(EST))['cs']==0,await g.evaluate(EST));await c.close()
        c,g=await nueva();await sale(g);r=await g.evaluate("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);const C=CAMP.C,ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)),hp0={};ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));
          await CAMP.ddFin({fin:'pierde',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:0,max:P.saludMax,muerto:1,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:0,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0);CAMP.abrir();return [P.desp,P.c1.cs,P.dia]})()""");await g.wait_for_timeout(2500);chk('si caen y despiertan en el catre, esa noche no: queda para la siguiente vez que vuelvan',not any('infeccion' in x for x in await S(g)) and r[1]==1,[r,await S(g)]);await c.close()
        # --- 3. el cómic de verdad: abre, marca los cuadros, habla y avisa ---
        for vp,l in (((1280,720),'es'),((844,390),'en')):
            c,g=await nueva(stub=False,l=l,vp=vp);await g.evaluate("(()=>{window.FIN=0;HORDA.comic('comic-infeccion/index.html?juego=1&hoja=1&l=%s&inf=5&rev=1',1,1).then(r=>window.FIN=r?1:2)})()"%l);await hasta(g,"!!document.querySelector('#comicF')",5000);f=[x for x in g.frames if 'comic-infeccion' in x.url][0]
            for _ in range(200):
                if await f.evaluate("!!document.querySelector('#globo.on')"):break
                await g.wait_for_timeout(100)
            r=await f.evaluate("(()=>{const q=document.getElementById('globo');return {inf:REV.ver_('INF'),t:document.getElementById('gtxt').textContent,rotas:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)}})()");chk(f'«El café» de verdad abre ({l}, {vp[0]}×{vp[1]}), con la infección puesta y sin imágenes rotas',r['inf']==5 and not r['rotas'],r)
            await f.evaluate("document.getElementById('saltar').click()");chk('  · SALTAR lo cierra y el juego sigue',await hasta(g,"window.FIN===1&&!document.querySelector('#comicF')",6000),await g.evaluate("window.FIN"));await c.close()
        # --- 4. lo que el cómic le dice al jugador es lo que hace el juego ---
        c,g=await nueva();r=await g.evaluate("""(async()=>{const T=CAMP.T,P=CAMP.P,o={max:T.infMax,he:T.infHe,tropa:T.infTropa,pactos:T.pactos};P.plantel.forEach(s=>s.inf=9);CAMP.guardar();
          const C=CAMP.ddSold(P.plantel[0]);o.dano=C.inf||0;P.fuera=true;const i0=P.inf;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);return o})()""");chk('diez cuadros, −2 por día de descanso, los tratos cobran, y la tropa no tiene infección (ni bajándole el daño)',r=={'max':10,'he':2,'tropa':0,'pactos':1,'dano':0},r);await c.close()
        c,g=await nueva(pone="(()=>{CAMP.P.plantel.forEach(s=>s.inf=9);CAMP.P.c1.cs=3;CAMP.guardar()})()");await g.evaluate("document.querySelector('#irBatalla').click()");await g.wait_for_timeout(1800);t=await g.evaluate("document.getElementById('camp').textContent");chk('ni aviso al salir, aunque una partida vieja la traiga apuntada',(await g.evaluate(EST))['fase']=='mapa' and 'SE TRANSFORMA' not in t,t[:200])
        await g.evaluate("CAMP.noSalir()");await g.wait_for_timeout(1200);await g.evaluate("HORDA.irA('salaPel')&&0");await g.wait_for_timeout(1500);r=await g.evaluate("[document.querySelectorAll('#camp .fat.inf').length,[...document.querySelectorAll('#camp .ft')].length,[...document.querySelectorAll('#camp .ft')].some(e=>/nfecci/.test(e.textContent))]");chk('ni barra en sus cartas',r[0]==0 and r[1]>=3 and not r[2],r);await c.close()
        # --- 5. los archivos del paquete ---
        import re
        M=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';mal=[]
        for d in ('comic-inicio','comic-mapa1','comic-comadrona','comic-sacristan','comic-abaddon','comic-infeccion'):
            t=open(M+d+'/index.html',encoding='utf8').read()
            if 'BOCAS' not in t or 'cara:{' not in t:mal.append(d+' sin caras')
            for f in set(re.findall(r"'([a-z0-9][a-z0-9-]*\.(?:webp|jpg|png))'",t)):
                if not os.path.exists(M+d+'/'+f):mal.append(d+'/'+f)
        chk('los seis cómics traen el motor de caras y todos los dibujos que nombran',not mal,mal)
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
