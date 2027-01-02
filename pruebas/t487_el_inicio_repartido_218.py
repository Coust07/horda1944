# t487 · v0.99.218 · EL INICIO REPARTIDO (Raúl, 31-dic: «saltan todos los cómics, se corta el intro que ya estaba y la radio está sonando» · «para el día 2 ya saltaron casi todos los cómics»).
# Un solo cómic después del prólogo; los demás salen cuando el jugador se sienta en la fogata, duerme o abre la puerta. La radio no suena con un cómic abierto.
# Además: Luján ya no está (la enfermería la atiende Russo) y la victoria con ascenso dice el rango de verdad.
# Los cómics y el prólogo se cambian por páginas de mentira que avisan igual. Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:600],flush=True)
STUB_COMIC="""<!doctype html><meta charset=utf-8><body style="background:#123;color:#fff;font:40px sans-serif">COMIC<script>
const Q=new URLSearchParams(location.search),h=+Q.get('hoja'),p=location.pathname;const m=/abaddon/.test(p)?2:1;
parent.postMessage({nmd:'stub',src:p.split('/').slice(-2)[0]+' '+h},'*');setTimeout(()=>parent.postMessage({nmd:'comic-fin',mapa:m,hoja:h},'*'),1400);</script>"""
STUB_PROL="""<!doctype html><meta charset=utf-8><body style="background:#321;color:#fff;font:40px sans-serif">PROLOGO<script>
parent.postMessage({nmd:'stub',src:'prologo?'+location.search.slice(1)},'*');
addEventListener('message',e=>{if(e.data&&e.data.nmd==='prologo-sigue'){parent.postMessage({nmd:'stub',src:'prologo-sigue'},'*');setTimeout(()=>parent.postMessage({nmd:'prologo-fin'},'*'),900)}});setTimeout(()=>parent.postMessage({nmd:'prologo-pelea'},'*'),300)</script>"""
INIT="""try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{"todo":1}')}catch(e){};window.STUBS=[];window.SUENA=[];addEventListener('message',e=>{if(e.data&&e.data.nmd==='stub')STUBS.push(e.data.src)});
if(window===top){const P=AudioBufferSourceNode.prototype,st=P.start;P.start=function(...a){try{if(this.buffer&&this.buffer.duration>20&&Math.abs(this.buffer.duration-89.94)>.04/* los ruidos de dados y del mapa vienen todos en una sola pista */&&document.querySelector('#comicF,#prolF')&&!window.EN_TUTO)SUENA.push([STUBS[STUBS.length-1],Math.round(this.buffer.duration)])}catch(e){}return st.apply(this,a)}}"""
EST="""(()=>{const on=id=>{const e=document.getElementById(id);return !!(e&&e.classList.contains('on'))},P=CAMP.P;return {pant:['menu','cuartel','fogata','salaEnf'].filter(on).join('+'),camp:on('camp'),com:!!document.querySelector('#comicF,#prolF'),p:P&&P.c1&&P.c1.p,dia:P&&P.dia,fase:CAMP.estado()&&CAMP.estado().fase,cal:on('calG'),parte:!!document.querySelector('#camp.on .cParte'),mod:(document.querySelector('#camp.on .cModal h2')||{}).textContent||''}})()"""
GANA="""(async()=>{const P=CAMP.P;const ids=P.mapa.E.filter(e=>e[0]===P.pos).map(e=>e[1]),n=P.mapa.N.find(x=>ids.includes(x.id)&&x.t==='combate')||P.mapa.N.find(x=>x.t==='combate');P.fuera=true;await CAMP.prepararPelea(n,'combate',false);
 const C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id));ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));
 await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0);CAMP.abrir();return ord.map(s=>s.nom)})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);E=[]
        async def nueva(l='es',vp=(1280,720)):
            c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]));await c.add_init_script(INIT%l);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]))
            async def rc(route):await route.fulfill(status=200,content_type='text/html',body=STUB_COMIC)
            async def rp(route):await route.fulfill(status=200,content_type='text/html',body=STUB_PROL)
            for k in ['comic-inicio','comic-mapa1','comic-abaddon','comic-comadrona','comic-sacristan','comic-infeccion']:await g.route('**/%s/index.html*'%k,rc)
            await g.route('**/prologo/index.html*',rp);return c,g
        c,g=await nueva();ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=20000):
            for _ in range(ms//150):
                try:
                    if await ev(js):return True
                except Exception:pass
                await w(150)
            return False
        st=lambda:ev(EST);S=lambda:ev("STUBS.slice()")
        async def premio():
            await w(700);qs=await g.query_selector_all('#camp [data-a="bts"]')
            if len(qs)>1:await qs[1].click();await w(350)
            await ev("(document.querySelector('#camp [data-a=\"botin\"]')||{click(){}}).click()");await w(800)
            for _ in range(8):
                if not await ev("!!document.querySelector('#camp [data-a=\"sigue\"]')"):break
                await ev("document.querySelector('#camp [data-a=\"sigue\"]').click()");await w(450)
        await g.goto(U+'index.html',wait_until='load');await w(1500);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
        # --- 1. el prólogo completo, y después un solo cómic ---
        await ev("(()=>{const a=CAMP.c1Tutorial;CAMP.c1Tutorial=async()=>{window.EN_TUTO=1;try{await a()}finally{window.EN_TUTO=0}}})()")
        await g.click('#mJugar');chk('JUGAR: el prólogo y luego la pelea de la emboscada',await hasta("typeof DADOS!=='undefined'&&!!(DADOS.D&&DADOS.D.u&&DADOS.D.u.length)"));await w(900)
        s0=(await S())[0];chk('el intro va completo: ya no se le quita el montaje con su canción y su título','h=fusilero' in s0 and 'juego=1' in s0 and 'mont=' not in s0,s0)
        await ev("DADOS.D.u.forEach(u=>u.hp=1);DADOS.finCamp('gana')");chk('después sale «La llegada» y quedas libre en el búnker',await hasta("CAMP.P&&CAMP.P.c1.p===1&&!document.querySelector('#comicF,#prolF')&&document.getElementById('cuartel').classList.contains('on')",20000),await st())
        chk('en todo ese rato el telón no dejó ver el menú: la pantalla que queda es la mesa',(await st())['pant']=='cuartel',await st());await w(3000)
        s=await S();chk('un solo cómic después del prólogo (antes eran cuatro seguidos)',s[1:]==['prologo-sigue','comic-inicio 1'],s)
        e=await st();chk('es la noche del sábado 17: ni calendario ni parte del día encima',e['p']==1 and not e['cal'] and not e['parte'] and e['dia']==1,e)
        t=await ev("[document.querySelector('#irBatalla').textContent,document.querySelector('#irDesc').textContent,document.querySelector('#irFog').textContent]");chk('la mesa lo dice: la puerta se abre al amanecer, dormir hasta el amanecer y Miller te hace un lugar','Se abre al amanecer' in t[0] and 'hasta el amanecer' in t[1] and 'Miller te hace un lugar' in t[2],t)
        # --- 2. la puerta no se abre de noche, y no se duerme sin pasar por la fogata ---
        await ev("document.querySelector('#irBatalla').click()");await w(900);e=await st();t=await ev("document.getElementById('camp').textContent");chk('tocar LA PUERTA de noche: no sale ningún cómic, dice que es de noche y te manda a la fogata',e['mod']=='TODAVÍA ES DE NOCHE' and 'IR A LA FOGATA' in t and len(await S())==3 and e['fase']=='bunker',[e,t[:200]])
        await ev("document.querySelector('#camp [data-a=\"okm\"]').click()");await w(700);await ev("document.querySelector('#irDesc').click()");await w(900);e=await st();chk('DORMIR sin haberte sentado: primero la fogata, y no corre el día',e['mod']=='ANTES DE DORMIR' and e['dia']==1,e)
        await ev("document.querySelector('#camp [data-a=\"c1Fog\"]').click()");chk('IR A LA FOGATA te lleva',await hasta("document.getElementById('fogata').classList.contains('on')&&!document.getElementById('camp').classList.contains('on')",6000));await w(1600)
        r=await ev("({q:CAMP.fogQuien()&&[CAMP.fogQuien().f,CAMP.fogQuien().hist],s:document.querySelector('#fogata .sentarse').getClientRects().length,d:document.querySelector('#fogata .dormir').getClientRects().length,b:document.querySelector('#fogata .campBar').textContent})");chk('junto al fuego: SENTARTE, y todavía no DORMIR',r['q']==['miller',1] and r['s']>0 and r['d']==0 and '17 JUN' in r['b'],r)
        await ev("document.querySelector('#fogata .sentarse').click()");chk('al sentarte sale «La primera fogata»',await hasta("STUBS.includes('comic-inicio 2')",6000) and await hasta("CAMP.P.c1.p===2&&!document.querySelector('#comicF')",9000),await st());await w(900)
        r=await ev("(()=>{const d=document.querySelector('#fogata .dormir'),q=d.getBoundingClientRect();return {t:d.textContent,v:d.getClientRects().length,c:Math.abs((q.left+q.right)/2-innerWidth/2)<4,s:document.querySelector('#fogata .sentarse').getClientRects().length,h:(()=>{const e=document.elementFromPoint((q.left+q.right)/2,(q.top+q.bottom)/2);return !!(e&&e.closest('.dormir'))})()}})()");chk('ahora el botón es DORMIR HASTA EL AMANECER, en medio y se puede tocar',r['v']>0 and r['c'] and r['s']==0 and r['h'] and 'AMANECER' in r['t'].upper(),r)
        # --- 3. dormir: el sueño y amanece el día 1 ---
        await ev("document.querySelector('#fogata .dormir').click()");chk('al dormir sale el sueño',await hasta("STUBS.includes('comic-mapa1 1')",6000));chk('amanece: la hoja del 17 se cae y queda el 18',await hasta("document.getElementById('calG')&&document.getElementById('calG').classList.contains('on')",12000) and await ev("(()=>{const t=document.getElementById('calG').textContent;return t.includes('17')&&t.includes('18')&&/DOMINGO/i.test(t)})()"),await ev("(document.getElementById('calG')||{}).textContent"))
        e=await st();chk('el parte no se abre encima del calendario',not e['parte'],e);chk('y luego el parte del día 1: la puerta ya se puede abrir',await hasta("!!document.querySelector('#camp.on .cParte')",9000) and 'La puerta ya se puede abrir' in await ev("document.getElementById('camp').textContent") and (await st())['dia']==1,await st())
        e=await ev("({p:CAMP.P.c1.p,h1:!!CAMP.P.cm.h1,pancho:CAMP.cmPancho(),obl:CAMP.cmObliga(),mazo:CAMP.P.mazo.length})");chk('día 1 con el sueño ya visto: «Pancho», no obliga a descansar y la baraja de tres trae 16 cartas',e=={'p':3,'h1':True,'pancho':True,'obl':False,'mazo':16},e)
        await ev("document.querySelector('#camp [data-a=\"parteOk\"]').click()");await w(900);t=await ev("document.querySelector('#irBatalla').textContent");chk('de día la puerta vuelve a decir a dónde lleva','amanecer' not in t,t)
        # --- 4. la primera salida ---
        await ev("document.querySelector('#irBatalla').click()");chk('al abrir la puerta sale «La bengala» y sigue directo al mapa',await hasta("STUBS.includes('comic-inicio 3')",7000) and await hasta("!document.querySelector('#comicF')&&CAMP.estado().fase==='mapa'&&document.getElementById('camp').classList.contains('on')",12000),await st());await w(900)
        chk('hasta aquí van cuatro, uno por cada cosa que hizo',(await S())[2:]==['comic-inicio 1','comic-inicio 2','comic-mapa1 1','comic-inicio 3'],await S())
        r=await ev(GANA);chk('la primera pelea es de tres',sorted(r)==['El Viejo','Thomas Miller'] and (await st())['p']==6,[r,await st()]);await premio()
        chk('al ganar sale «El rescate» y nada más',await hasta("CAMP.P.c1.p===7&&!document.querySelector('#comicF')",15000) and (await S())[6:]==['comic-inicio 4'],[await S(),await st()])
        chk('de vuelta en el búnker: día 2, calendario y parte en su orden',await hasta("document.getElementById('calG')&&document.getElementById('calG').classList.contains('on')",9000) and not (await st())['parte'] and await hasta("!!document.querySelector('#camp.on .cParte')",9000),await st())
        t=await ev("document.getElementById('camp').textContent");chk('el parte presenta a Russo y dice dónde está','Eddie Russo' in t and 'junto a la fogata' in t and await ev("CAMP.P.plantel.map(s=>s.nom).includes('Eddie Russo')&&CAMP.P.mazo.length===22"),t[:300])
        await ev("document.querySelector('#camp [data-a=\"parteOk\"]').click()");await w(900);chk('la fogata lo anuncia en la mesa','Russo te hace un lugar' in await ev("document.querySelector('#irFog').textContent"))
        # --- 5. Russo en la fogata, y «Necesitamos salir» hasta otro día ---
        g2=await ev("JSON.stringify(CAMP.P)")
        await ev("HORDA.irA('fogata')&&0");await hasta("document.getElementById('fogata').classList.contains('on')",6000);await w(1500);await ev("document.querySelector('#fogata .sentarse').click()");chk('te sientas con él: «Ya somos cuatro»',await hasta("STUBS.includes('comic-inicio 5')",6000) and await hasta("CAMP.P.c1.p===8&&!document.querySelector('#comicF')",9000),await st());await w(600)
        await ev("HORDA.irA('cuartel')&&0");await w(1500);await ev("document.querySelector('#irBatalla').click()");await w(2200);e=await st();chk('ese mismo día la puerta se abre sin cómic',e['fase']=='mapa' and e['p']==8 and len(await S())==8,[e,await S()])
        await ev("CAMP.noSalir()");await w(900);await ev("(()=>{CAMP.P.dia=3;CAMP.P.parteD=3;CAMP.guardar()})()");await ev("HORDA.mesa()&&0");await w(4500);await ev("document.querySelector('#irBatalla').click()")
        chk('otro día, al abrirla: «Necesitamos salir», y el mapa',await hasta("STUBS.includes('comic-inicio 6')",7000) and await hasta("CAMP.P.c1.p===10&&!document.querySelector('#comicF')&&CAMP.estado().fase==='mapa'",12000),await st())
        chk('ninguno salió dos veces',(await S())[2:]==['comic-inicio 1','comic-inicio 2','comic-mapa1 1','comic-inicio 3','comic-inicio 4','comic-inicio 5','comic-inicio 6'],await S())
        chk('ninguna canción del búnker arrancó con un cómic abierto',await ev("SUENA")==[],await ev("SUENA"))
        # --- 6. CONTINUAR en cada paso ---
        async def conti(pone,l='es'):
            c2,q=await nueva(l);await q.goto(U+'index.html',wait_until='load');await q.wait_for_timeout(900);await q.evaluate("([g,f])=>{const P=JSON.parse(g);(0,eval)('('+f+')')(P);localStorage.setItem('nmd1944_campana_nv',JSON.stringify(P));localStorage.setItem('nmd1944_campana_modo','nv')}",[g2,pone])
            await q.reload(wait_until='load');await q.wait_for_timeout(1500);await q.evaluate("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');document.getElementById('mSeguir').click()");await q.wait_for_timeout(5200);return c2,q
        for k,pone,cs,pe in [('sin «La llegada» (se cerró el juego en el prólogo): sale al continuar',"P=>{P.c1.p=0;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={}}",['comic-inicio 1'],1),
                          ('la primera noche: sigue de noche, sin cómic',"P=>{P.c1.p=1;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={}}",[],1),
                          ('ya sentado con ellos: falta dormir',"P=>{P.c1.p=2;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={}}",[],2),
                          ('día 1, falta abrir la puerta',"P=>{P.c1.p=3;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={h1:1}}",[],3),
                          ('día 2 con Russo esperando en la fogata',"P=>{P.parteD=2}",[],7),
                          ('una partida vieja que iba en el montaje (ya no existe) sigue en la primera salida',"P=>{P.c1={p:4};P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={h1:1}}",[],5)]:
            c2,q=await conti(pone);e=await q.evaluate(EST);s=await q.evaluate("STUBS.slice()");chk('CONTINUAR · '+k,s==cs and e['p']==pe and e['pant']=='cuartel' and not e['com'] and e['fase']=='bunker',[e,s])
            if pe==2:
                await q.evaluate("document.querySelector('#irBatalla').click()");await q.wait_for_timeout(700);t=await q.evaluate("document.getElementById('camp').textContent");chk('  · la puerta ofrece DORMIR, y desde ahí sale el sueño','Duerme: mañana salen' in t and await q.evaluate("(()=>{const b=document.querySelector('#camp [data-a=\"c1Due\"]');if(!b)return false;b.click();return true})()"),t[:200]);await q.wait_for_timeout(6500);e=await q.evaluate(EST);chk('  · y amanece el día 1',await q.evaluate("STUBS.join()")=='comic-mapa1 1' and e['p']==3 and e['dia']==1,e)
            if pe==7:
                await q.evaluate("document.querySelector('#camp [data-a=\"parteOk\"]')&&document.querySelector('#camp [data-a=\"parteOk\"]').click()");await q.wait_for_timeout(500);await q.evaluate("document.querySelector('#irBatalla').click()");await q.wait_for_timeout(5200);e=await q.evaluate(EST);chk('  · si nunca te sientas con él, «Ya somos cuatro» sale al abrir la puerta',await q.evaluate("STUBS.join()")=='comic-inicio 5' and e['p']==8 and e['fase']=='mapa',[e,await q.evaluate("STUBS.slice()")])
            await c2.close()
        # --- 7. Luján ya no está ---
        LJ="P=>{P.parteD=2;const r=P.plantel.find(s=>s.nom==='Eddie Russo');P.plantel.push(Object.assign(JSON.parse(JSON.stringify(r)),{id:99,nom:'Luján',cl:'camillero',ini:1}))}"
        c2,q=await conti(LJ);r=await q.evaluate("({n:CAMP.P.plantel.map(s=>s.nom),st:CAMP.camStaff()&&CAMP.camStaff().nom,ci:CAMP.cirDe()&&CAMP.cirDe().nom})");chk('una partida guardada con Luján: se va, y la enfermería queda a cargo de Russo',r=={'n':['Thomas Miller','El Viejo','Eddie Russo'],'st':'Eddie Russo','ci':'Eddie Russo'},r)
        await q.evaluate("(document.querySelector('#camp [data-a=\"parteOk\"]')||{click(){}}).click();HORDA.irA('salaEnf')&&0");await q.wait_for_timeout(1700);t=await q.evaluate("document.getElementById('camp').textContent");chk('la sala: habla Russo, dice qué hace y «El Viejo» con su nombre completo','Luján' not in t and 'Russo' in t and 'Practicante' in t and 'al volver, atiende aquí a los heridos' in t and 'El Viejo' in t and '(?' not in t,t[:500])
        r=await q.evaluate("(async()=>{const P=CAMP.P,R=P.plantel.find(s=>s.nom==='Eddie Russo'),V=P.plantel.find(s=>s.nom==='El Viejo'),o={};const X=()=>document.getElementById('camp').textContent,w=t=>new Promise(r=>setTimeout(r,t));R.graves=V.graves=1;CAMP.pintar();await w(300);document.querySelector(`#camp [data-a=\"cuOp\"][data-i=\"${R.id}\"]`).click();await w(300);o.solo=X();P.cir=null;CAMP.pintar();await w(300);document.querySelector(`#camp [data-a=\"cuOp\"][data-i=\"${V.id}\"]`).click();await w(300);o.viejo=X();return o})()")
        chk('puede operar a otro o atenderse solo, y dice lo que toca','se está atendiendo solo' in r['solo'] and ('Yo me atiendo' in r['solo'] or 'Sé lo que tengo que hacer' in r['solo']) and 'está operando a El Viejo' in r['viejo'],[r['solo'][:200],r['viejo'][:200]]);await c2.close()
        c2,q=await conti("P=>{P.c1.p=5;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={h1:1}}");await q.evaluate("HORDA.irA('salaEnf')&&0");await q.wait_for_timeout(1700);t=await q.evaluate("document.getElementById('camp').textContent");chk('antes de Russo: todavía no hay quien cure, y no promete a nadie','Todavía no hay quien cure' in t and 'camillero' not in t.lower() and 'socorro' not in t,t[:300])
        t=await q.evaluate("(async()=>{HORDA.irA('cuartel');await new Promise(r=>setTimeout(r,900));const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='socorro');P.fuera=true;P.pos=P.mapa.E.find(e=>e[1]===n.id)[0];P.hoy=0;CAMP.abrir();await CAMP.irA(n.id);await new Promise(r=>setTimeout(r,600));return [document.getElementById('camp').textContent,P.plantel.map(s=>s.nom)]})()");chk('en el puesto de socorro ya no está: cura y nada más','Luján' not in t[0] and t[1]==['Thomas Miller','El Viejo'],[t[0][:300],t[1]]);await c2.close()
        # --- 8. el rango de verdad ---
        c2,q=await conti("P=>{P.parteD=2;P.c1.p=10}");r=await q.evaluate("(async()=>{const P=CAMP.P,o={};for(const s of P.plantel){P.fuera=true;P.asc=[s.id];P.premio={rac:7};s.pas=null;s.pel=4;CAMP.fase='premio';CAMP.abrir();await new Promise(r=>setTimeout(r,250));o[s.nom]=[(document.querySelector('.ascRg em')||{}).textContent,s.rg]}return o})()")
        chk('la victoria con ascenso dice el rango de cada quien, no «Veterano»',all(v[0]=='RANGO '+v[1] for v in r.values()) and len(r)==3,r);await c2.close()
        # --- 9. en inglés y en el celular ---
        c2,q=await conti("P=>{P.c1.p=1;P.dia=1;P.parteD=1;P.nota=[];P.plantel=P.plantel.filter(s=>s.nom!=='Eddie Russo');P.cm={}}",'en');t=[await q.evaluate("document.querySelector('#irBatalla').textContent+'|'+document.querySelector('#irDesc').textContent+'|'+document.querySelector('#irFog').textContent")]
        for s,x in (('#irBatalla','okm'),('#irDesc','c1Fog')):await q.evaluate("s=>document.querySelector(s).click()",s);await q.wait_for_timeout(700);t.append(await q.evaluate("document.querySelector('#camp .cModal').innerText"));await q.evaluate("x=>document.querySelector(`#camp [data-a=\"${x}\"]`).click()",x);await q.wait_for_timeout(900)
        await q.wait_for_timeout(1500);t.append(await q.evaluate("document.getElementById('fogata').innerText"));u=' '.join(t);chk('en inglés: la noche, la puerta, dormir y la fogata','Opens at dawn' in u and 'STILL NIGHT' in u.upper() and 'BEFORE YOU SLEEP' in u.upper() and 'NIGHT' in t[-1].upper() and 'JUN 17' in t[-1] and not any(x in u for x in ('noche','fogata','amanecer','Dormir','DORMIR')),u[:600]);await c2.close()
        # --- 10. el prólogo de verdad (sin las páginas de mentira) ---
        c2=await b.new_context(viewport=dict(width=1280,height=720));q=await c2.new_page();q.on('pageerror',lambda e:E.append('prologo '+str(e)[:300]));F=asyncio.Event()
        async def tarda(route):
            await F.wait();await route.continue_()
        await q.route('**/prologo/audio/*',tarda);await q.add_init_script("window.VI=[];window.EN=[];window.AV=[];addEventListener('message',e=>{if(e.data&&e.data.nmd)AV.push(e.data.nmd)})")
        await q.goto(U+'prologo/index.html?juego=1&h=fusilero&c=soldado&cn=Miller&l=es',wait_until='domcontentloaded');await q.wait_for_timeout(700)
        await q.evaluate("(()=>{const a=window.armar,n=window.entrarVineta;window.armar=v=>{VI.push([v,performance.now()]);return a(v)};window.entrarVineta=(...x)=>{EN.push(x[0]);return n(...x)}})()")
        for _ in range(3):await q.mouse.click(640,360);await q.wait_for_timeout(120)
        await q.wait_for_timeout(500);r=await q.evaluate("[EN.length,pide,cargado,dentro]");chk('tocar antes de que baje: no arranca a medias, sin voces; se apunta',r==[0,True,False,False],r)
        F.set();
        for _ in range(60):
            await q.wait_for_timeout(200)
            if await q.evaluate("EN.length>0"):break
        await q.mouse.click(640,360);await q.wait_for_timeout(700);r=await q.evaluate("[EN.slice(),cargado,dentro]");chk('en cuanto baja arranca solo, y una sola vez aunque hayan tocado varias',r==[[0],True,True],r)
        # el montaje sin su canción: antes se quedaba para siempre en la primera imagen
        await q.evaluate("(()=>{clearTimeout(autoT);ocupado=true;musPara(.05);delete BUF['audio/m-prologo.mp3'];VI.length=0;montaje(()=>{window.FIN=performance.now()})})()");ok=False
        for _ in range(140):
            await q.wait_for_timeout(500)
            if await q.evaluate("!!window.FIN"):ok=True;break
        r=await q.evaluate("({v:VI.map(x=>x[0]).filter(v=>v[0]==='m'),s:VI.length?Math.round((window.FIN-VI[0][1])/100)/10:0})");chk('sin canción el montaje camina solo: las 13 imágenes, en orden, y el título',ok and r['v']==['m%02d'%i for i in range(1,14)] and 50<r['s']<66,r)
        r=await q.evaluate("(()=>{const p=planMontaje(alGolpe(T_PUENTE-25)),d=p.map((x,i)=>+(((p[i+1]||{t:T_TITULO}).t)-x.t).toFixed(1));return [p.length,Math.min(...d),d]})()");chk('con su canción entra en su parte: ninguna imagen dura menos de un segundo y medio',r[0]==13 and r[1]>=1.5,r);await c2.close()
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
