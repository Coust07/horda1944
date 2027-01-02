# t448 · v0.99.173 · CAPÍTULO 1: el inicio nuevo y el mapa 1 con la historia (paquete de Raúl del 27-dic).
# Sin pantalla de héroes; la emboscada es el tutorial; cómics del principio en orden; primera salida con tres; Russo; nadie del grupo muere
# en el mapa 1; sin reclutas; sin infección de la tropa; fogata y frases de Russo; la enfermería; la sala de radio ya no está; Abaddon al abrir el mapa 2.
# v0.99.218: cada cómic espera a lo que hace el jugador (eso lo prueba a fondo t487) y Luján ya no está: atiende Russo.
# Los cómics y el prólogo se cambian por páginas de mentira que avisan igual (comic-fin, prologo-pelea, prologo-fin): aquí se prueba el juego, no los cómics.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:500])
STUB_COMIC="""<!doctype html><meta charset=utf-8><body style="background:#123;color:#fff;font:40px sans-serif">COMIC<script>
const Q=new URLSearchParams(location.search),h=+Q.get('hoja'),p=location.pathname;const m=/abaddon/.test(p)?2:1;
parent.postMessage({nmd:'stub',src:p.split('/').slice(-2)[0]+'?'+location.search.slice(1)},'*');
setTimeout(()=>parent.postMessage({nmd:'comic-fin',mapa:m,hoja:h},'*'),120);</script>"""
STUB_PROL="""<!doctype html><meta charset=utf-8><body style="background:#321;color:#fff;font:40px sans-serif">PROLOGO<script>
const Q=new URLSearchParams(location.search),mont=Q.get('mont');parent.postMessage({nmd:'stub',src:'prologo?'+location.search.slice(1)},'*');
if(mont==='solo')setTimeout(()=>parent.postMessage({nmd:'prologo-fin'},'*'),150);
else{addEventListener('message',e=>{if(e.data&&e.data.nmd==='prologo-sigue'){parent.postMessage({nmd:'stub',src:'prologo-sigue'},'*');setTimeout(()=>parent.postMessage({nmd:'prologo-fin'},'*'),150)}});setTimeout(()=>parent.postMessage({nmd:'prologo-pelea'},'*'),150)}</script>"""
GANA="""(async()=>{const P=CAMP.P;const ids=P.mapa.E.filter(e=>e[0]===P.pos).map(e=>e[1]),n=P.mapa.N.find(x=>ids.includes(x.id)&&(x.t==='combate'||x.t==='elite'))||P.mapa.N.find(x=>x.t==='combate');P.fuera=true;await CAMP.prepararPelea(n,'combate',false);
 const C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id));ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));const M=%s;
 await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:M.includes(s.nom)?0:s.hp,max:s.hpMax,muerto:M.includes(s.nom)?1:0,rev:0,bj:[0,0,0]}))),z:[]},hp0);CAMP.abrir();return ord.map(s=>s.nom)})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){};window.STUBS=[];addEventListener('message',e=>{if(e.data&&e.data.nmd==='stub')STUBS.push(e.data.src)})")
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        async def rc(route):await route.fulfill(status=200,content_type='text/html',body=STUB_COMIC)
        async def rp(route):await route.fulfill(status=200,content_type='text/html',body=STUB_PROL)
        for k in ['comic-inicio','comic-mapa1','comic-abaddon','comic-comadrona','comic-sacristan']:await g.route('**/%s/index.html*'%k,rc)
        await g.route('**/prologo/index.html*',rp)
        async def hasta(js,ms=20000):
            for _ in range(ms//200):
                if await ev(js):return True
                await w(200)
            return False
        async def premio():
            await w(700);qs=await g.query_selector_all('#camp [data-a="bts"]')
            if len(qs)>1:await qs[1].click();await w(350)
            await ev("(document.querySelector('#camp [data-a=\"botin\"]')||{click(){}}).click()");await w(800)
            for _ in range(8):
                if not await ev("!!document.querySelector('#camp [data-a=\"sigue\"]')"):break
                await ev("document.querySelector('#camp [data-a=\"sigue\"]').click()");await w(450)
        await g.goto(U+'index.html',wait_until='load');await w(1500);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
        # --- 1. JUGAR: sin héroes; el prólogo sin montaje; la emboscada es el tutorial ---
        await g.click('#mJugar');chk('JUGAR abre la pelea de la emboscada (el tutorial)',await hasta("typeof DADOS!=='undefined'&&!!(DADOS.D&&DADOS.D.u&&DADOS.D.u.length)"));await w(900)
        chk('no pasa por la pantalla de héroes ni por «Elige la campaña»',await ev("!document.getElementById('heroes')&&!document.getElementById('elige').classList.contains('on')"))
        s0=await ev("STUBS[0]||''");chk('el prólogo se abre con Sánchez y completo, con su montaje','h=fusilero' in s0 and 'mont=' not in s0 and 'juego=1' in s0,s0)
        t=await ev("({U:DADOS.D.u.map(u=>u.nom),Z:DADOS.D.z.map(z=>z.f.n),ret:!!document.querySelector('[data-dd=\"retira\"]'),tu:(document.querySelector('.ddTu b')||{}).textContent||'',inm:DADOS.D.u.map(u=>u.h.inm||0),p:CAMP.P.c1.p,plan:CAMP.P.plantel.map(s=>s.nom)})")
        chk('tutorial: Sánchez y Miller contra dos rezagados',len(t['U'])==2 and 'Miller' in t['U'][1] and t['Z']==['Rezagado','Rezagado'],t)
        chk('tutorial: sin bandera de retirada y el consejo lo dice Miller',not t['ret'] and t['tu']=='MILLER TE DICE',t)
        chk('la partida nace con tres: Sánchez, Miller y El Viejo',t['plan']==['Thomas Miller','El Viejo'] and t['p']==0,t)
        hp=await ev("[CAMP.P.salud,CAMP.P.plantel[0].hp]");await ev("DADOS.D.u.forEach(u=>u.hp=1);DADOS.finCamp('gana')")
        chk('después del prólogo sale La llegada y la partida queda en la primera noche',await hasta("CAMP.P&&CAMP.P.c1&&CAMP.P.c1.p===1&&!document.querySelector('#comicF')"),await ev("CAMP.P.c1"));await w(1500)
        await ev("HORDA.irA('fogata')&&0");await hasta("document.getElementById('fogata').classList.contains('on')");await w(1300);await ev("document.querySelector('#fogata .sentarse').click()");await hasta("CAMP.P.c1.p===2&&!document.querySelector('#comicF')");await w(900)
        await ev("document.querySelector('#fogata .dormir').click()");chk('te sientas, duermes y amanece',await hasta("CAMP.P.c1.p===3&&!!document.querySelector('#camp.on .cParte')",25000),await ev("CAMP.P.c1"))
        e=await ev("({p:CAMP.P.c1.p,dia:CAMP.P.dia,h1:!!CAMP.P.cm.h1,pancho:CAMP.cmPancho(),obl:CAMP.cmObliga(),fase:CAMP.fase,mazo:CAMP.P.mazo.length,nota:(CAMP.P.nota||[]).join(' ')+document.getElementById('camp').textContent,cama:CAMP.hayCama(),col1:CAMP.P.mapa.E.filter(e=>e[0]==='ini').map(e=>CAMP.P.mapa.N.find(n=>n.id===e[1]).t),tipos:[...new Set(CAMP.P.mapa.N.map(n=>n.t))]})")
        await ev("document.querySelector('#camp [data-a=\"parteOk\"]').click()");await w(900);await ev("document.querySelector('#irBatalla').click()");chk('abres la puerta: la primera salida',await hasta("CAMP.P.c1.p===5&&!document.querySelector('#comicF')&&CAMP.fase==='mapa'"),await ev("[CAMP.P.c1,CAMP.fase]"));await w(700)
        st=await ev("STUBS.slice()");esp=['prologo-sigue','comic-inicio?juego=1&hoja=1&l=es','comic-inicio?juego=1&hoja=2&l=es','comic-mapa1?juego=1&hoja=1&l=es&miller=1&viejo=1','comic-inicio?juego=1&hoja=3&l=es']
        chk('orden: sigue el prólogo, La llegada, La primera fogata, el sueño y La bengala',st[1:6]==esp,st)
        chk('y después de La bengala ya no va otro montaje: sales al mapa',len(st)==6,st[6:])
        chk('el tutorial no toca la partida (la vida queda igual)',await ev("[CAMP.P.salud,CAMP.P.plantel[0].hp]")==hp)
        chk('día 1 en el búnker, ya con el sueño visto: la carta dice «Pancho» y no obliga a descansar',e['p']==3 and e['dia']==1 and e['h1'] and e['pancho'] and not e['obl'] and e['fase']=='bunker',e)
        chk('la baraja de tres trae 16 cartas y el parte dice que ya se puede abrir la puerta',e['mazo']==16 and 'La puerta ya se puede abrir' in e['nota'],e)
        chk('la primera casilla de los cuatro caminos es pelea',e['col1']==['combate']*4,e['col1'])
        chk('en esta campaña no llegan reclutas; el mapa no trae rescates ni refugios',not e['cama'] and 'rescate' not in e['tipos'] and 'refugio' not in e['tipos'] and 'socorro' in e['tipos'],e['tipos'])
        await ev("CAMP.noSalir()");await w(1200);chk('la sala de radio ya no está en el búnker',await ev("HORDA.irA('salaRadio').then(()=>!document.getElementById('salaRadio').classList.contains('on'))"))
        # --- 2. la primera salida, con tres ---
        r=await ev(GANA%'[]');chk('salen tres a la primera pelea',len(r)==2 and await ev("CAMP.P.c1.p")==6,r);await premio()
        chk('al ganarla: El rescate, y vuelven al búnker',await hasta("CAMP.P.c1.p===7&&!document.querySelector('#comicF')"),await ev("CAMP.P.c1"));await w(1500)
        st=await ev("STUBS.slice(6)");chk('solo esa hoja: las otras dos esperan',st==['comic-inicio?juego=1&hoja=4&l=es'],st)
        e=await ev("(()=>{const P=CAMP.P,s=P.plantel.find(x=>x.nom==='Eddie Russo');return {s:s&&{cl:s.cl,fot:s.fot,ini:s.ini,va:P.van.includes(s.id),foto:CAMP.fotoS?CAMP.fotoS(s):'',dd:CAMP.ddSold(s).inm,img:CAMP.ddSold(s).img,fam:CAMP.ddSold(s).n},dia:P.dia,fase:CAMP.fase,mazo:P.mazo.length,nota:P.nota.join(' '),n:P.plantel.length}})()")
        chk('Russo se une: practicante (Sanitario), con su retrato, y sale con el pelotón',bool(e['s']) and e['s']['cl']=='practicante' and e['s']['fot']=='h-medico.jpg' and e['s']['va'] and e['s']['img']=='h-medico.jpg' and e['s']['fam']=='Luján',e)
        chk('vuelven al búnker con él: día 2, ya son cuatro, 22 cartas',e['dia']==2 and e['fase']=='bunker' and e['n']==3 and e['mazo']==22 and 'Russo' in e['nota'],e)
        # --- 3. nadie del grupo muere en el mapa 1 ---
        chk('en el mapa 1 su ficha va marcada para no morir',e['s']['dd']==1 and await ev("CAMP.P.plantel.every(s=>CAMP.ddSold(s).inm===1)"))
        await ev("CAMP.P.c1.p=10;CAMP.T.cmFr=0;CAMP.P.plantel.forEach(s=>s.car=null);0");await ev(GANA%"['Thomas Miller','Eddie Russo']");await w(500)
        chk('aunque la pelea los dé por muertos, Miller y Russo siguen vivos con 1 de vida',await ev("CAMP.P.plantel.filter(s=>!s.caido).length")==3 and await ev("CAMP.P.plantel.find(s=>s.nom==='Thomas Miller').hp")==1,await ev("CAMP.P.plantel.map(s=>[s.nom,s.caido,s.hp])"))
        chk('la infección de la tropa ya no existe: nadie la trae después de pelear',await ev("CAMP.P.plantel.every(s=>!s.inf)"),await ev("CAMP.P.plantel.map(s=>s.inf)"))
        await premio();inf0=await ev("CAMP.P.inf");await ev("CAMP.regresar(false)");await w(700)
        chk('la de Sánchez sigue: le sube 1 por el día que salió',await ev("CAMP.P.inf")==inf0+1,[inf0,await ev("CAMP.P.inf")])
        await ev("(document.querySelector('#camp [data-a=\"parteOk\"]')||{click(){}}).click();HORDA.irA('salaPel')&&0");await w(1500)
        chk('en el pelotón: «Pancho», los tres soldados, sin medidor de infección y sin EXPEDIENTES',await ev("document.querySelector('.cHeroe .ret b').textContent")=='Pancho' and await ev("!document.querySelector('#camp .fat.inf')&&!document.querySelector('#camp [data-a=\"xpo\"]')") and 'Russo' in await ev("document.getElementById('camp').textContent"),await ev("document.getElementById('camp').textContent.slice(0,300)"))
        chk('descansar dice lo de Sánchez','tu infección' in await ev("(document.querySelector('#camp [data-a=\"descansa\"]')||{}).textContent||''"))
        # --- 4. la fogata y las frases ---
        chk('las acotaciones [..] del inglés se quitaron',await ev("Object.values(CAM1.x).every(x=>!/\\[/.test(x[0]))&&CAM1.fogata.russo.pasos.every(p=>p.op.every(o=>!/\\[/.test(o.t[0])))"))
        f=await ev("(()=>{const P=CAMP.P,a=CAMP.fogQuien();P.cf={miller:{r:[0],am:1,d:1},viejo:{r:[0],am:1,d:1}};const b=CAMP.fogQuien();P.cf.russo={r:[0],am:1,d:1};const c=CAMP.fogQuien();P.cf={};return {a:a&&a.f,b:b&&b.f,bi:b&&b.fimg,c:c&&c.f,g:CAMP.fogGente().map(x=>x.f)}})()")
        chk('fogata: primero Miller, luego El Viejo y Russo con su imagen',f['a']=='miller' and f['b']=='russo' and f['bi']=='h-medico-fog.jpg' and f['c'] is None and f['g']==['miller','viejo','russo'],f)
        await ev("CAMP.T.voces=0;0");await hasta("HORDA.vozLibre()",9000)
        fr=await ev("(async()=>{const P=CAMP.P;P.cs={};P.csD=0;const R=[];for(let i=0;i<40;i++){P.csD=0;CAMP.cmSuelta('vuelve',()=>true,1);await new Promise(r=>setTimeout(r,30))}return Object.keys(P.cs)})()")
        chk('las frases sueltas también las dice Russo',sorted(fr)==['w-vuelve','x-vuelve','y-vuelve'],fr)
        fe=await ev("(async()=>{const P=CAMP.P;P.cs={};const R=[];for(let i=0;i<4;i++){P.csD=0;CAMP.T.cmFr=1;CAMP.cmEntre();await new Promise(r=>setTimeout(r,40));R.push(Object.keys(P.cs).length)}CAMP.T.cmFr=0;return {n:R,k:Object.keys(P.cs).filter(k=>/^e[34]/.test(k)).length,q:[CAMP.cmQuien('e3-rus-b'),CAMP.cmQuien('e4-mil'),CAMP.cmQuien('e3-vie'),CAMP.cmQuien('e1a')]}})()")
        chk('las pláticas entre dos: cada línea con su dueño (Russo, Miller, El Viejo)',fe['q'][:3]==['russo','miller','viejo'] and fe['q'][3] in ('miller','viejo') and fe['k']==8,fe)
        # --- 5. la enfermería (v0.99.218: Luján ya no está; atiende Russo) ---
        await ev("HORDA.irA('cuartel')&&0");await w(900)
        lj=await ev("(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='socorro');P.fuera=true;P.pos=P.mapa.E.find(e=>e[1]===n.id)[0];P.hoy=0;CAMP.abrir();await CAMP.irA(n.id);await new Promise(r=>setTimeout(r,600));return {n:P.plantel.map(s=>s.nom),tx:(CAMP.modal&&CAMP.modal.x)||'',st:CAMP.camStaff()&&CAMP.camStaff().nom,cir:CAMP.cirDe()&&CAMP.cirDe().nom}})()")
        chk('en el puesto de socorro solo se cura: nadie se une ahí',lj['n']==['Thomas Miller','El Viejo','Eddie Russo'] and 'Luján' not in lj['tx'] and lj['st']=='Eddie Russo' and lj['cir']=='Eddie Russo',lj)
        await ev("(document.querySelector('#camp [data-a=\"okm\"]')||{click(){}}).click();CAMP.regresar(false)");await w(700);await ev("(document.querySelector('#camp [data-a=\"parteOk\"]')||{click(){}}).click();HORDA.irA('salaEnf')&&0");await w(1500)
        tx=await ev("document.getElementById('camp').textContent");chk('en la enfermería Russo cura y cambia pasivas',('Russo' in tx) and ('CAMBIAR PASIVA' in tx) and 'Luján' not in tx,tx[:500])
        await ev("document.querySelector('#camp [data-a=\"cuPas\"]').click()");await w(400);await ev("document.querySelector('#camp [data-a=\"cuPasS\"]').click()");await w(400)
        pz=await ev("({az:!!document.querySelector('#camp [data-a=\"cuPasA\"]'),el:document.querySelectorAll('#camp [data-a=\"cuPasE\"]').length,tx:document.getElementById('camp').textContent})")
        chk('la pasiva solo se cambia al azar, y cuesta más con cada cambio al mismo soldado',pz['az'] and pz['el']==0 and 'al azar' in pz['tx'] and await ev("(()=>{const s=CAMP.P.plantel[0];const a=CAMP.pasCosto(s,0);s.pasCamb=(s.pasCamb||0)+1;const b=CAMP.pasCosto(s,0);s.pasCamb--;return b>a})()"),pz['tx'][:300])
        # --- 6. el mapa 2 empieza con el sueño de Abaddon ---
        n0=await ev("STUBS.length");await ev("(()=>{const P=CAMP.P;CAMP.salaCerrar&&CAMP.salaCerrar();P.cm.h2=1;P.cm.h3=1;P.fuera=false;P.loop={n:1,dia:P.dia,dem:''};CAMP.T.demo=0;CAMP.abrir();CAMP.sigMapa()})()")   # sin el tope de la demo (v0.99.215)
        chk('al abrirse el mapa 2 sale comic-abaddon, una vez',await hasta("CAMP.P.mapa.n===2",8000) and (await ev("STUBS.slice(%d)"%n0))==['comic-abaddon?juego=1&hoja=1&l=es&miller=1&viejo=1'],await ev("STUBS.slice(%d)"%n0))
        chk('en el mapa 2 ya pueden morir',await ev("CAMP.P.plantel.every(s=>!CAMP.ddSold(s)||CAMP.ddSold(s).inm===0)"))
        # --- 7. si se cierra a medias, sigue donde iba ---
        await ev("(()=>{const P=CAMP.P;P.c1.p=7;P.fuera=false;P.loop=null;CAMP.guardar&&CAMP.guardar();localStorage.setItem('nmd1944_campana_nv',JSON.stringify(P))})()")
        await g.reload(wait_until='load');await w(1500);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');document.getElementById('mSeguir').click()");await w(4500)
        chk('CONTINUAR te deja en el búnker, sin cómics encima, con la fogata esperando',await ev("CAMP.P.c1.p===7&&STUBS.length===0&&!!CAMP.fogQuien()&&CAMP.fogQuien().f==='russo'"),await ev("[CAMP.P.c1,STUBS.slice()]"))
        await g.screenshot(path='/tmp/t448-fin.png');chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
