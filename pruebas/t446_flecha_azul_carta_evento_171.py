# t446 · v0.99.171 · (1) la carta que promete un evento sale como carta en la victoria · (2) mover a un soldado con la flecha azul en el tablero de dados (retirada en la v0.99.213).
# Corre contra /tmp/sitio en :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
P=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%P
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:500])
INI="document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;"
GANA="(async()=>{const P=CAMP.P,C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));C.cola=[];await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0)})()"
EST="(()=>{const D=DADOS.D;if(!D)return null;const t=D.u.find(q=>q.id===(D.xtA||D.ord[D.i]));return {ini:D.ini,ocup:!!DADOS.ocup,fin:!!D.fin,turno:t?t.id:null,u:D.u.map(q=>({id:q.id,nom:q.cor,fila:q.fila,hp:q.hp,rap:q.rap||0}))}})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        # ============ A. LA CARTA DEL EVENTO ============
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500)
        r=await ev("(async()=>{"+INI+"CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);CAMP.C.evCartas=1;await "+GANA+";CAMP.turbo=false;const R=P.premio,c0=(R.cartas||[]).slice();CAMP.pintar();return {fase:CAMP.fase,c0,botin:!!document.querySelector('#camp .v3.vb')}})()")
        chk('la victoria de un evento trae sus 3 cartas y primero el botín',r['fase']=='premio' and len(r['c0'])==3 and r['botin'],r);c0=r['c0']
        j=await ev("CAMP.P.premio.botin.findIndex(o=>o.t!=='cartas')");await g.click('#camp .vbFila [data-i="%d"]'%j);await w(300);await g.click('#camp .vbBt');await w(700)
        r=await ev("({v3:!!document.querySelector('#camp .v3:not(.vb)'),n:document.querySelectorAll('#camp .v3Fila .v3C').length,arte:[...document.querySelectorAll('#camp .v3Fila .v3C .ct')].filter(e=>[...e.querySelectorAll('*')].some(x=>/\/c-[^\/]*\.jpg/.test(getComputedStyle(x).backgroundImage))).length,sub:(document.querySelector('#camp .v3Sub')||{}).textContent,toma:document.querySelectorAll('#camp [data-a=toma]').length,tx:document.querySelector('#camp').innerText})")
        chk('después salen como cartas, con su arte, en la pantalla de elegir carta',r['v3'] and r['n']==3 and r['arte']==3 and 'evento' in r['sub'],{k:v for k,v in r.items() if k!='tx'})
        chk('ya no como botones con puro nombre',r['toma']==0,r['toma'])
        chk('la placa de la carta ya no dice «QUEMAR → MUNICIÓN» (era del combate de antes)','QUEMAR' not in r['tx'] and 'CARTA DE COMBATE' in r['tx'],r['tx'][:300])
        m0=await ev("CAMP.P.mazo.length");await g.click('#camp .v3Fila .v3C[data-i="1"]');await w(300);await g.click('#camp .v3Si');await w(600)
        r=await ev("({mazo:CAMP.P.mazo.length,ult:CAMP.P.mazo[CAMP.P.mazo.length-1],e3:CAMP.P.premio&&CAMP.P.premio.elige3,sigue:!!document.querySelector('#camp [data-a=sigue]')})")
        chk('la que eliges entra a tu baraja y la victoria sigue',r['mazo']==m0+1 and r['ult']==c0[1] and not r['e3'] and r['sigue'],r)
        # una sola carta fuerte (evFuerte) y «seguir sin carta»
        r=await ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);CAMP.C.evFuerte=1;await "+GANA+";CAMP.turbo=false;P.premio.botin=null;const n0=P.mazo.length;CAMP.pintar();return {n:document.querySelectorAll('#camp .v3Fila .v3C').length,n0}})()")
        await g.click('#camp .v3No');await w(500);r2=await ev("({mazo:CAMP.P.mazo.length,sigue:!!document.querySelector('#camp [data-a=sigue]')})")
        chk('con una sola carta también, y puedes seguir sin ella',r['n']==1 and r2['mazo']==r['n0'] and r2['sigue'],[r,r2])
        chk('sin errores (carta del evento)',not E,E);await g.close()
        # ============ B. LA FLECHA AZUL ============ RETIRADA en la v0.99.213 (30-dic-2026): se quitaron el frente y el atrás, y con ellos la flecha azul. Ver t482 («jalar a un soldado ya no saca la flecha azul ni lo mueve»).
        if True:
            await b.close();print('(parte B, la flecha azul: retirada en la v0.99.213; ver t482)');print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500)
        await ev("(async()=>{"+INI+"CAMP.nueva();const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);CAMP.pintar()})()");await w(500)
        await g.click('#camp [data-a=pelear]');await g.wait_for_selector('#dd',timeout=20000)
        async def libre(n=240):
            e=None
            for _ in range(n):
                e=await ev(EST);ya=await g.query_selector('#dd .ddTu.on .ya')
                if ya:
                    try:await ya.click(timeout=800)
                    except Exception:pass
                if e and not e['ini'] and not e['ocup'] and e['turno'] and not e['fin'] and await ev("!document.querySelector('#dd .ddS,#dd .ddQ,#dd .ddDir')"):return e
                await w(300)
            return e
        async def caja(uid):
            return await ev("(id=>{const r=document.querySelector(`#dd .ddP .ddC[data-id=\"${id}\"]`).getBoundingClientRect(),p=document.querySelector('#dd .ddP').getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,pl:p.left,pw:p.width}})(%s)"%json.dumps(uid))
        e=await libre();chk('llega el turno de uno de los tuyos',bool(e and e['turno']),e)
        tu=next(u for u in e['u'] if u['id']==e['turno']);k=await caja(tu['id']);dest=k['pl']+k['pw']*(.5 if tu['fila'] else .2)
        await g.mouse.move(k['x'],k['y']);await g.mouse.down();await g.mouse.move(k['x']+12,k['y']-6,steps=3);await g.mouse.move((k['x']+dest)/2,k['y']-60,steps=6);await g.mouse.move(dest,k['y']-30,steps=6);await w(350)
        r=await ev("({fl:document.getElementById('ddFl')&&document.getElementById('ddFl').className.baseVal,et:(document.querySelector('#dd .ddMvL')||{}).textContent,ok:!!document.querySelector('#dd .ddMvL.ok'),color:getComputedStyle(document.querySelector('#ddFl polygon')).fill})")
        chk('al jalar al soldado en turno sale la flecha azul y dice a dónde va','azul' in (r['fl'] or '') and 'on' in r['fl'] and r['ok'] and r['et']==('AL FRENTE' if tu['fila'] else 'ATRÁS') and r['color']=='rgb(127, 208, 255)',r)
        await g.screenshot(path='/tmp/t446-flecha.png');await g.mouse.up();await w(1500);e2=await ev(EST);t2=next(u for u in e2['u'] if u['id']==tu['id'])
        chk('al soltarla del otro lado cambia de fila y gasta su RÁPIDA, igual que el botón',t2['fila']!=tu['fila'] and t2['rap']==1,[tu,t2])
        r=await ev("[document.getElementById('ddFl').className.baseVal,!!document.querySelector('#dd .ddMvL')]");chk('la flecha y su letrero se quitan',r==['',False],r)
        e3=await libre(80);k=await caja(tu['id']);dest=k['pl']+k['pw']*(.5 if t2['fila'] else .2)
        await g.mouse.move(k['x'],k['y']);await g.mouse.down();await g.mouse.move(k['x']+14,k['y']-8,steps=3);await g.mouse.move(dest,k['y']-30,steps=6);await w(250);et=await ev("(document.querySelector('#dd .ddMvL')||{}).textContent");await g.mouse.up();await w(600);e4=await ev(EST);t4=next(u for u in e4['u'] if u['id']==tu['id'])
        chk('otra vez en el mismo turno ya no: dice que ya usó su RÁPIDA',et=='Ya usó su RÁPIDA en este turno.' and t4['fila']==t2['fila'],[et,t4])
        ot=next(u for u in e4['u'] if u['id']!=e4['turno'] and u['hp']>0 and u['id']!=e4['u'][0]['id']);k=await caja(ot['id']);dest=k['pl']+k['pw']*(.5 if ot['fila'] else .2);await w(2100)
        await g.mouse.move(k['x'],k['y']);await g.mouse.down();await g.mouse.move(k['x']+14,k['y']-8,steps=3);await g.mouse.move(dest,k['y']-30,steps=6);await w(250);et=await ev("(document.querySelector('#dd .ddMvL')||{}).textContent");await g.mouse.up();await w(500);e5=await ev(EST);o5=next(u for u in e5['u'] if u['id']==ot['id'])
        chk('uno que no está en turno no se mueve y dice por qué',et=='Solo se mueve en su turno.' and o5['fila']==ot['fila'] and await ev("(document.querySelector('#dd .ddAv')||{}).textContent")=='Solo se mueve en su turno.',[et,ot,o5])
        await w(2200);await g.mouse.click(k['x'],k['y']);await w(600);chk('un toque sin jalar sigue abriendo su hoja',await ev("!!document.querySelector('#dd .ddS,#dd .ddQ')"))
        await g.keyboard.press('Escape');await w(300);await ev("(()=>{const c=document.querySelector('#dd .ddS [data-dd=cierra],#dd .ddS .x,#dd [data-dd=\"x\"]');if(c)c.click()})()");await w(400)
        # con «Cambio de frente» la flecha mueve a cualquiera, aunque no sea su turno
        e6=await libre(80);r=await ev("(()=>{const D=DADOS.D,t=D.u.find(q=>q.id===(D.xtA||D.ord[D.i]));D.cfr=t.id;const fr=D.u.filter(q=>q.hp>0&&!q.fila).length;return {fr}})()")
        ot=next(u for u in e6['u'] if u['id']!=e6['turno'] and u['hp']>0 and (u['fila']==0 if r['fr']>=3 else u['fila']==1));k=await caja(ot['id']);dest=k['pl']+k['pw']*(.5 if ot['fila'] else .2)
        await g.mouse.move(k['x'],k['y']);await g.mouse.down();await g.mouse.move(k['x']+14,k['y']-8,steps=3);await g.mouse.move(dest,k['y']-30,steps=6);await w(250);et=await ev("(document.querySelector('#dd .ddMvL')||{}).textContent");await g.mouse.up();await w(900);e7=await ev(EST);o7=next(u for u in e7['u'] if u['id']==ot['id'])
        chk('con «Cambio de frente» la flecha mueve a otro soldado sin gastar su RÁPIDA',et==('AL FRENTE' if ot['fila'] else 'ATRÁS') and o7['fila']!=ot['fila'] and o7['rap']==ot['rap'],[et,ot,o7])
        await ev("DADOS.D.cfr=0")
        chk('sin errores (flecha azul)',not E,E)
        # en el teléfono (dedo): mismo gesto
        cm=await b.new_context(viewport=dict(width=844,height=390),has_touch=True,is_mobile=True,device_scale_factor=2);await cm.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        g=await cm.new_page();E2=[];g.on('pageerror',lambda e:E2.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(U+'index.html',wait_until='load');await w(1500)
        await ev("(async()=>{"+INI+"CAMP.nueva();const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);CAMP.pintar()})()");await w(500)
        await ev("document.querySelector('#camp [data-a=pelear]').click()");await g.wait_for_selector('#dd',timeout=20000)
        e=None
        for _ in range(240):
            e=await ev(EST);await ev("(()=>{const y=document.querySelector('#dd .ddTu.on .ya');if(y)y.click()})()")
            if e and not e['ini'] and not e['ocup'] and e['turno'] and not e['fin'] and await ev("!document.querySelector('#dd .ddS,#dd .ddQ,#dd .ddDir')"):break
            await w(300)
        tu=next(u for u in e['u'] if u['id']==e['turno']);k=await ev("(id=>{const r=document.querySelector(`#dd .ddP .ddC[data-id=\"${id}\"]`).getBoundingClientRect(),p=document.querySelector('#dd .ddP').getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,pl:p.left,pw:p.width}})(%s)"%json.dumps(tu['id']))
        dest=k['pl']+k['pw']*(.5 if tu['fila'] else .2);cdp=await cm.new_cdp_session(g)
        async def toca(t,x,y):await cdp.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[] if t=='touchEnd' else [dict(x=x,y=y,id=1)]))
        await toca('touchStart',k['x'],k['y'])
        for i in range(1,9):await toca('touchMove',k['x']+(dest-k['x'])*i/8,k['y']-30*i/8);await w(30)
        await w(250);r=await ev("({fl:document.getElementById('ddFl')&&document.getElementById('ddFl').className.baseVal,et:(document.querySelector('#dd .ddMvL')||{}).textContent})")
        await g.screenshot(path='/tmp/t446-flecha-cel.png');await toca('touchEnd',0,0);await w(1500);e2=await ev(EST);t2=next(u for u in e2['u'] if u['id']==tu['id'])
        chk('en el teléfono, con el dedo, sale igual y lo cambia de fila','azul' in (r['fl'] or '') and t2['fila']!=tu['fila'] and t2['rap']==1,[r,tu,t2])
        chk('sin errores (teléfono)',not E2,E2);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
