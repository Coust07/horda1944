# v0.99.146 · LA RESERVA Y LA BENGALA VERDE (RELEVO) CON EL COMBATE DE DADOS, Y LA FORMACIÓN QUE SE QUEDA COMO LA DEJASTE (Raúl, 25-dic 08:27: «Dale»).
# La reserva y el relevo son de ANTES de la pelea (informe y mapa), igual que en el combate de antes: aquí se comprueba que con dados pelea el que quedó en el informe.
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:700])
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
NUEVA="CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;const a=CAMP.sold('Reserva Uno','granadero','D'),b=CAMP.sold('Banca Dos','ametrallador','D'),c=CAMP.sold('Banca Tres','lanzallamas','D');P.plantel.push(a,b,c);P.res=a.id;"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def pelea(pre='',nueva=True):
            r=await ev("(async()=>{"+(NUEVA if nueva else "const P=CAMP.P;")+pre+"const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false);return CAMP.fase})()");await w(500);return r
        async def combatir():
            await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        async def acaba(js):
            await ev("(()=>{const D=DADOS.D;"+js+";DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1200)
        EST="(()=>{const P=CAMP.P,C=CAMP.C,nm=id=>P.plantel.find(s=>s.id===id).nom;return {van:P.van.map(nm),res:P.res==null?null:nm(P.res),orden:C?C.orden.map(nm):null,form:C?Object.fromEntries(Object.entries(C.form).map(([k,v])=>[nm(+k),v])):null,rel:P.relUso||0,inf:(document.querySelector('.ddInf')||{}).innerText||''}})()"
        # ============ 1. el informe de dados trae el renglón de reserva y relevo ============
        await pelea();r=await ev(EST);h=await ev("document.querySelector('#camp').innerText")
        chk('el informe de dados trae RESERVA Y RELEVO: la reserva con su botón y la bengala verde con las que le quedan al Señalero','RESERVA Y RELEVO' in h and await ev("!!document.querySelector('[data-a=resv]')&&!document.querySelector('[data-a=relv]').disabled") and r['res']=='Reserva Uno' and 'Reserva Uno' not in r['orden'],[r,h[-300:]])
        # ============ 2. cambiar la reserva por uno de la formación ============
        await g.click('[data-a="resv"]');await w(250);await g.click('[data-a="frm"][data-i="3"]');await w(500);r2=await ev(EST)
        chk('tocas la reserva y luego a Dupree: entra la reserva en su puesto y Dupree queda de reserva','Reserva Uno' in r2['orden'] and 'Dupree' not in r2['orden'] and r2['res']=='Dupree' and r2['form'].get('Reserva Uno')==r['form']['Dupree'] and 'Dupree' not in r2['form'],[r,r2])
        # ============ 3. la bengala verde en el informe ============
        await g.click('[data-a="relv"]');await w(400);m=await ev("(document.querySelector('.cModal')||{}).innerText||''")
        chk('la bengala verde abre su ventana: «¿A quién mandas de regreso?»','BENGALA VERDE' in m and 'mandas de regreso' in m,m[:200])
        await g.click('.cModal [data-a="relQ"][data-i="2"]');await w(400);m=await ev("(document.querySelector('.cModal')||{}).innerText||''")
        chk('eliges a Kaminski y te enseña a los que están en el búnker (sin la reserva)','Kaminski' in m and 'relevarlo' in m and await ev("[...document.querySelectorAll('.cModal [data-a=relP]')].map(e=>e.dataset.i).join()")=='8,9',m[:200])
        await g.click('.cModal [data-a="relP"][data-i="8"]');await w(500);r3=await ev(EST);m=await ev("(document.querySelector('.cModal')||{}).innerText||''")
        chk('llega el relevo: toma el puesto del que se va y se gasta una bengala','Banca Dos' in r3['orden'] and 'Kaminski' not in r3['orden'] and r3['rel']==1 and r3['form'].get('Banca Dos')==r2['form']['Kaminski'] and 'volvió al búnker' in m,[r3,m[:160]])
        await ev("document.querySelectorAll('.cModal [data-a]').forEach(e=>e.click())");await w(300)
        chk('al Señalero de rango D ya no le quedan: el botón se apaga',await ev("document.querySelector('[data-a=relv]').disabled")==True)
        # ============ 4. en la pelea de dados entra el que quedó en el informe ============
        await combatir();r=await ev("(()=>{const D=DADOS.D;return {u:D.u.map(u=>[u.nom,u.fila,u.n]),mz:D.mz.length+D.mano.length}})()");nom=[u[0] for u in r['u']]
        chk('a los dados entran la reserva y el relevo, y no los que se quedaron fuera','Reserva Uno' in nom and 'Banca Dos' in nom and 'Dupree' not in nom and 'Kaminski' not in nom and len(nom)==6,r)
        f=dict((u[0],u[1]) for u in r['u']);chk('cada uno en la fila del puesto que heredó (0 a 2 al frente, 3 y 4 atrás)',f['Reserva Uno']==(1 if r3['form']['Reserva Uno']>2 else 0) and f['Banca Dos']==(1 if r3['form']['Banca Dos']>2 else 0),[f,r3['form']])
        r=await ev("(()=>{const D=DADOS.D;return [...new Set(D.mz.concat(D.mano).map(c=>c.fam||'todos'))].sort()})()")
        chk('la baraja de la pelea es la de las familias que entraron (granadero y ametrallador sí; tirador y escopetero no)','Novak' in r and 'Whitaker' in r and 'Kaminski' not in r and 'Dupree' not in r,r)
        # ============ 5. muere uno en la pelea: en la siguiente la reserva entra sola ============
        await acaba("const x=D.u.find(u=>u.nom==='El Viejo');x.hp=0;x.muerto=1;D.z.forEach(z=>z.hp=0)");r=await ev("({fase:CAMP.fase,caido:CAMP.P.plantel.find(s=>s.nom==='El Viejo').caido,res:CAMP.P.res})")
        chk('El Viejo muere en los dados y queda muerto en la campaña; la reserva (Dupree) sigue de reserva',r['fase']=='premio' and r['caido'] and r['res']==3,r)
        await ev("(()=>{const P=CAMP.P;P.premio=null;CAMP.irFase&&CAMP.irFase('mapa')})()")
        await pelea(nueva=False);r=await ev(EST);h=await ev("document.querySelector('#camp').innerText")
        chk('en la siguiente pelea llegas con 4: la reserva entra sola a cubrir la baja y el informe lo dice','Dupree' in r['orden'] and len(r['orden'])==5 and r['res'] is None and 'entró a cubrir la baja' in h,[r,h[-260:]])
        # ============ 6. la formación se queda como la dejaste ============
        r0=r;chk('los que ya pelearon conservan su puesto, y el que entra toma el que quedó libre',all(r['form'][n]==r3['form'][n] for n in ['Thomas Miller','Reserva Uno','Banca Dos','Brennan']) and r['form']['Dupree']==r3['form']['El Viejo'],[r3['form'],r['form']])
        r=await ev("(()=>{"+NUEVA+"const n=P.mapa.N.find(x=>x.t==='combate');return (async()=>{await CAMP.prepararPelea(n,'combate',false);const nm=id=>P.plantel.find(s=>s.id===id).nom;const f1=Object.fromEntries(Object.entries(CAMP.C.form).map(([k,v])=>[nm(+k),v]));const C=CAMP.C,k=P.plantel.find(s=>s.nom==='Kaminski'),d=P.plantel.find(s=>s.nom==='Dupree');const pk=C.form[k.id],pd=C.form[d.id];C.form[k.id]=pd;C.form[d.id]=pk;P.plantel.forEach(s=>{if(C.form[s.id]!=null)s.pto=C.form[s.id]});await CAMP.prepararPelea(n,'combate',false);const f2=Object.fromEntries(Object.entries(CAMP.C.form).map(([k,v])=>[nm(+k),v]));return [f1,f2,CAMP.ddSold(k).fila,CAMP.ddSold(d).fila]})()})()")
        chk('partida nueva: la primera pelea acomoda por familia (3 al frente, 2 atrás)',sorted(n for n,v in r[0].items() if v>2)==['Brennan','Kaminski'] and len(r[0])==5,r[0])
        chk('si cambias a Kaminski al frente y a Dupree atrás, en la siguiente pelea siguen así',r[1]['Kaminski']==r[0]['Dupree'] and r[1]['Dupree']==r[0]['Kaminski'] and r[2]==0 and r[3]==1,r)
        # ============ 7. la figurita de la fila preferida en el informe ============
        r=await ev("(()=>{const P=CAMP.P,k=P.plantel.find(s=>s.nom==='Kaminski');k.gp=1;k.gm=4;const d=document.createElement('div'),cl=p=>{d.innerHTML=CAMP.gpTag(k,p);const i=d.querySelector('i.gp');return i.classList.contains('on')?'on':i.classList.contains('mal')?'mal':'-'};return [0,1,2,3,4].map(cl).concat([(d.innerHTML=CAMP.gpTag(k),d.querySelector('i.gp').className.trim())])})()")
        chk('en el informe la figurita brilla en CUALQUIER puesto de su fila preferida (y en rojo en los de su fila mala)',r==['on','on','on','mal','mal','gp'],r)
        # ============ 8. la bengala verde desde el mapa ============
        r=await ev("(()=>{"+NUEVA+"CAMP.turbo=false;const o={};o.q=CAMP.relQuedan();o.banca=CAMP.relBanca().map(s=>s.nom);const x=CAMP.relHacer(2,9);o.ok=!!x;o.van=P.van.slice();o.rel=P.relUso;o.q2=CAMP.relQuedan();return o})()")
        chk('en el mapa también: sale Kaminski, entra uno del búnker y se gasta la bengala',r['q']==1 and r['banca']==['Banca Dos','Banca Tres'] and r['ok'] and 9 in r['van'] and 2 not in r['van'] and r['rel']==1 and r['q2']==0,r)
        # ============ 9. las reglas ============
        r=await ev("(()=>{const d=document.createElement('div');d.innerHTML=CAMP.ddAyuda();const t=d.innerText;return [/Reserva: además de los 5 que salen/.test(t),/Bengala verde: con un Señalero en la salida pides relevo/.test(t),/la acomodas gratis en el informe/.test(t),/Puesto preferido:/.test(t),/Conviene llevar:/.test(t)]})()")
        chk('las reglas de dados ya explican la reserva, la bengala verde y que la formación se acomoda en el informe',r==[True,True,True,False,False],r)
        chk('sin errores',not E,E)
        g2=await c.new_page();E2=[];g2.on('pageerror',lambda e:E2.append(str(e)[:300]));await g2.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g2.wait_for_timeout(1800)
        r=await g2.evaluate("(()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const k=CAMP.P.plantel.find(s=>s.cl==='tirador');k.gp=4;k.gm=0;const d=document.createElement('div'),cl=p=>{d.innerHTML=CAMP.gpTag(k,p);const i=d.querySelector('i.gp');return i.classList.contains('on')?'on':i.classList.contains('mal')?'mal':'-'};return [[0,1,2,3,4].map(cl),CAMP.T.dados,[0,1,2,3,4].map(p=>CAMP.gpVale(k,p)?'on':CAMP.gpMal(k,p)?'mal':'-')]})()")
        chk('con ?clasico la figurita sigue yendo por puesto, como antes',r[0]==r[2] and r[0].count('mal')==1 and r[1]==0 and not E2,[r,E2])
        await b.close();print('t426:',OK,'OK',MAL,'MAL')
asyncio.run(main())
