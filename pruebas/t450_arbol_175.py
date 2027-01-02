# t450 · v0.99.175 · ETAPA 4 del documento «Los 6 soldados»: COMPETENCIAS Y ÁRBOL DE HABILIDADES.
# Cada uno trae su familia y dos afines; en cada subida de nivel salen 3 opciones y se escoge 1; Competente juega las básicas de la afín (entran a la baraja),
# Diestro (rango B) las de tienda y mapa y gana la pasiva de la familia, Maestro (rango A) la legendaria; el talento sale más seguido; la pantalla del árbol;
# En la enfermería se cambia una pasiva por otra de sus ramas; las partidas guardadas con la 173/174 reciben su árbol; el nudo «Al suelo» tumba al empujado.
# Usa el laboratorio de t435 (lab0, U, A, play, pelea). Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;M=os.path.dirname(os.path.abspath(__file__))+'/'
AYU=re.search(r'AYU=r"""(.*?)"""',open(M+'t435_pendiente155.py',encoding='utf8').read(),re.S).group(1)
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700])
NUEVA="""(()=>{DADOS.cierra&&DADOS.cierra();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;window.S=n=>CAMP.P.plantel.find(s=>s.nom===n);
 window.sube=(s,n)=>{const nu=[];for(let i=0;i<n;i++){s.xp=(s.xp||0)+CAMP.xpNec(s);CAMP.ascenso(s,nu)}return nu};return CAMP.P.plantel.map(s=>s.nom)})()"""
GOLPE="""window.golpe=async(n,iz,F,pre,ac)=>{const D=DADOS.D,u=U(n),z=D.z[iz];D.i=D.ord.indexOf(u.id);u.acc=0;if(pre)pre(D,u,z);DADOS.forza(F);const L0=D.log.length,h=z.hp;await A.ataca(u,u.h.ac[ac||0],z);DADOS.forza([]);return {dist:z.dist,da:h-z.hp,tum:!!z.est.tum,log:D.log.slice(L0).map(l=>l[0]).join(' | ')}};0"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();0")
        s=open(M+'../campana.js',encoding='utf8').read();ds=limpio(open(M+'../dados.js',encoding='utf8').read())
        chk('la versión es la 0.99.175 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=175)
        # ============ 1. QUIÉN TIENE ÁRBOL Y CON QUÉ LLEGA ============
        r=await ev(NUEVA);chk('la campaña del capítulo 1 nace con Miller y El Viejo',r==['Thomas Miller','El Viejo'],r)
        r=await ev("CAMP.P.plantel.map(s=>({n:s.nom,rg:s.rg,pr:s.pr,ar:s.ar,prN:CAMP.prN(s),dd:CAMP.ddSold(s).pr.map(p=>p.k),cp:CAMP.ddSold(s).cp}))")
        mi,vi=r
        chk('Miller: Señalero con Ametrallador y Granadero de afines, las dos sin abrir',mi['ar']['af']==['ame','gra'] and mi['ar']['cp']=={'ame':0,'gra':0} and mi['ar']['pend']==0,mi)
        chk('El Viejo: Zapador con Escopetero y Sanitario de afines',vi['ar']['af']==['esc','san'] and vi['ar']['cp']=={'esc':0,'san':0},vi)
        chk('cada uno trae un talento: una de sus dos afines',mi['ar']['tal'] in mi['ar']['af'] and vi['ar']['tal'] in vi['ar']['af'])
        chk('Miller (rango D) llega con la fila D de su rama: Segunda bengala, ya abierta',mi['pr']==['bengala2'] and mi['prN']==1 and mi['dd']==['bengala2'],mi)
        chk('El Viejo (rango C) llega con las filas D y C: Buen terreno y Segundo alambre',vi['pr']==['terreno','alambre2'] and vi['prN']==2 and vi['dd']==['terreno','alambre2'],vi)
        chk('sin competencias todavía: su ficha de la pelea no trae familias afines',mi['cp']=={} and vi['cp']=={})
        r=await ev("(()=>{const o={};for(const n of ['Thomas Miller','El Viejo']){const s=S(n);o[n]={own:CAMP.arbProp(s),af:s.ar.af.map(f=>CAMP.arbAfP(s,f))}}return o})()")
        chk('la rama propia son sus pasivas de rango de siempre; la del Zapador suma el nudo «Al suelo»',r['Thomas Miller']['own']==['bengala2','linea','luz','clave','corre'] and r['El Viejo']['own']==['terreno','alambre2','pala','derriba','tunel','desactivador'],r)
        chk('cada afín ofrece dos pasivas de esa familia; Ametrallador trae «Tiro a bocajarro»',r['Thomas Miller']['af']==[['bocajarro','emplazado'],['mecha','onda']] and r['El Viejo']['af']==[['culatazo','limpia'],['vendaje','triage']],r)
        r=await ev("(()=>{const q=CAMP.c1Russo();return {russo:q&&{pr:q.pr,af:q.ar&&q.ar.af,rg:q.rg}}})()")
        chk('Russo (Sanitario, rango D): Señalero y Lanzallamas de afines, con Buen ojo abierta',r['russo'] and r['russo']['af']==['senal','lan'] and r['russo']['pr']==['buenojo'],r)
        # ============ 2. SUBIR DE NIVEL: TRES OPCIONES, SE ESCOGE UNA ============
        r=await ev("(()=>{const m=S('Thomas Miller'),nu=sube(m,1);return {nu,rg:m.rg,nv:m.nv,pend:m.ar.pend,pos:CAMP.arbPosibles(m).map(o=>o.t+':'+(o.k||o.f)+(o.n?':'+o.n:'')),of:CAMP.arbOfrece(m),of2:CAMP.arbOfrece(m)}})()")
        chk('una subida de nivel deja una elección pendiente y lo avisa en el parte de la pelea',r['pend']==1 and [1,'ar'] in [x[:2] for x in r['nu']] and r['rg']=='D' and r['nv']==2,r)
        chk('en rango D puede salir: su siguiente pasiva propia y abrir cualquiera de las dos afines',r['pos']==['p:linea','c:ame:1','c:gra:1'],r['pos'])
        chk('salen tres, y cerrar y volver a abrir no las cambia',sorted(r['of'])==['c:ame:1','c:gra:1','p:linea'] and r['of']==r['of2'],r)
        r=await ev("(()=>{const m=S('Thomas Miller'),n0=CAMP.P.mazo.length,a=CAMP.arbToma(m,'p:corre'),b=CAMP.arbToma(m,'c:ame:2'),c=CAMP.arbToma(m,'c:ame:1'),d=CAMP.arbToma(m,'c:gra:1');return {a,b,c,d,cp:m.ar.cp,pend:m.ar.pend,of:m.ar.of,mas:CAMP.P.mazo.length-n0,nuevas:CAMP.P.mazo.slice(n0).map(k=>k.slice(2)),fam:CAMP.P.ddFam.Whitaker,bas:Object.values(DD_CARTAS).filter(c=>c.de==='Whitaker'&&DD_ORI[c.id]==='B').map(c=>c.id)}})()")
        chk('solo se puede tomar una de las ofrecidas, y una sola',not r['a'] and not r['b'] and r['c'] and not r['d'] and r['pend']==0 and r['of'] is None,r)
        chk('Competente en Ametrallador: te llevas 1 de sus 6 básicas y las otras 5 quedan para el botín (v0.99.219)',r['cp']=={'ame':1,'gra':0} and r['mas']==1 and r['nuevas']==r['bas'][:1] and r['fam']==1 and sorted(k[2:] for k in await ev('CAMP.ddFaltan()'))==sorted(r['bas'][1:]),r)
        await ev('CAMP.ddFaltan().forEach(k=>CAMP.P.mazo.push(k))')   # las demás, como si ya las hubiera ganado peleando
        r=await ev("(()=>{const m=S('Thomas Miller'),v=S('El Viejo'),H=CAMP.ddHeroe(1),hm=CAMP.ddSold(m),hv=CAMP.ddSold(v),con=CAMP.ddBaraja([H,hm,hv]),sin=CAMP.ddBaraja([H,hv]),B=Object.values(DD_CARTAS).filter(c=>c.de==='Whitaker'&&DD_ORI[c.id]==='B').map(c=>c.id);return {cp:hm.cp,con:B.every(k=>con[k]===1),sin:B.every(k=>!sin[k])}})()")
        chk('su ficha de la pelea lo lleva (Whitaker: 1) y esas cartas van a la baraja solo si él sale',r['cp']=={'Whitaker':1} and r['con'] and r['sin'],r)
        r=await ev("(()=>{const m=S('Thomas Miller');const a=()=>CAMP.arbPosibles(m).map(o=>o.t+':'+(o.k||o.f)+(o.n?':'+o.n:''));const o={D:a()};sube(m,2);o.C=a();o.rgC=m.rg;sube(m,3);o.B=a();o.rgB=m.rg;m.ar.cp.ame=2;sube(m,3);o.A=a();o.rgA=m.rg;return o})()")
        chk('ya Competente, salen las dos pasivas de esa familia',set(['p:bocajarro','p:emplazado']).issubset(set(r['D'])) and 'c:ame:2' not in r['D'],r['D'])
        chk('Diestro no sale hasta el rango B',r['rgC']=='C' and 'c:ame:2' not in r['C'] and r['rgB']=='B' and 'c:ame:2' in r['B'],[r['C'],r['B']])
        chk('Maestro no sale hasta el rango A, y pide ser Diestro',r['rgA']=='A' and 'c:ame:3' in r['A'] and 'c:ame:3' not in r['B'] and 'c:gra:2' not in r['A'] and 'c:gra:1' in r['A'],r['A'])
        r=await ev("(()=>{const m=S('Thomas Miller'),hd=CAMP.ddSold(m);m.ar.cp.ame=1;const h1=CAMP.ddSold(m);m.ar.cp.ame=2;return {d:hd.pr.filter(p=>p.k==='cinta').map(p=>[p.n,p.x,p.t]),u:h1.pr.some(p=>p.k==='cinta'),cp:hd.cp}})()")
        chk('Diestro en Ametrallador gana la pasiva de esa familia («Cinta»); Competente todavía no',len(r['d'])==1 and r['d'][0][2]=='c' and bool(r['d'][0][0]) and not r['u'] and r['cp']=={'Whitaker':2},r)
        r=await ev("(()=>{const m=S('Thomas Miller'),T=c=>Object.values(DD_CARTAS).filter(q=>q.de==='Whitaker'&&DD_ORI[q.id]===c).map(q=>'d_'+q.id),o={};const mira=()=>{const t=CAMP.ddPozo('T'),j=CAMP.ddJefeF();return [T('T').some(k=>t.includes(k)),T('J').some(k=>j.includes(k))]};m.ar.cp.ame=1;o.c1=mira();m.ar.cp.ame=2;o.c2=mira();m.ar.cp.ame=3;o.c3=mira();m.ar.cp.ame=2;return o})()")
        chk('la tienda ofrece cartas de esa familia desde Diestro, y el jefe oculto su legendaria desde Maestro',r=={'c1':[False,False],'c2':[True,False],'c3':[True,True]},r)
        # siempre hay una de su rama propia, y el talento sale más seguido
        r=await ev("""(()=>{const m=S('Thomas Miller');m.pr=['bengala2'];m.ar.cp={ame:1,gra:1};m.ar.pend=1;let own=0,tal=0,otra=0,tres=0;const N=600;for(let i=0;i<N;i++){m.ar.of=null;const of=CAMP.arbOfrece(m);if(of.length===3)tres++;
          const O=CAMP.arbProp(m);if(of.some(id=>id[0]==='p'&&O.includes(id.slice(2))))own++;const de=f=>of.filter(id=>id==='c:'+f+':2'||id==='c:'+f+':3'||(id[0]==='p'&&CAMP.arbAfP(m,f).includes(id.slice(2)))).length;tal+=de(m.ar.tal);otra+=de(m.ar.af.find(f=>f!==m.ar.tal))}
          m.ar.of=null;return {own,tal,otra,tres,N,t:m.ar.tal}})()""")
        chk('en las tres siempre viene al menos una de su familia propia',r['own']==r['N'] and r['tres']==r['N'],r)
        chk('las opciones de la afín de su talento salen más seguido que las de la otra',r['tal']>r['otra']*1.25,r)
        r=await ev("(()=>{const m=S('Thomas Miller');m.pr=CAMP.arbProp(m).slice();m.ar.cp={ame:3,gra:3};CAMP.arbAfP(m,'ame').concat(CAMP.arbAfP(m,'gra')).forEach(k=>m.pr.push(k));m.ar.pend=2;m.ar.of=null;const of=CAMP.arbOfrece(m);return {of,pend:m.ar.pend,n:m.pr.length}})()")
        chk('con el árbol completo ya no pide escoger',r['of'] is None and r['pend']==0 and r['n']==9,r)
        # ============ 3. LA PANTALLA (desde la v0.99.177: pantalla completa en papel, como la maqueta de Raúl) ============
        await ev(NUEVA);await ev("(()=>{const m=S('Thomas Miller');sube(m,1);CAMP.abrir();return 0})()");await w(900)
        VE="""({caja:!!document.querySelector('#camp .cModal .arbCaja .arbP'),h2:(document.querySelector('#camp .arbTit h2')||{}).textContent,sub:(document.querySelector('#camp .arbTit p')||{}).textContent||'',tres:[...document.querySelectorAll('#camp .arbTo')].map(e=>e.dataset.id2),volver:!!document.querySelector('#camp .arbV'),ok:!!document.querySelector('#camp .arbCaja [data-a="okm"]'),ap:[...document.querySelectorAll('#camp .arbAp')].map(e=>e.dataset.id2),cols:[...document.querySelectorAll('#camp .arbH b')].map(e=>e.textContent),on:[...document.querySelectorAll('#camp .arbN.on b')].map(e=>e.textContent),of:[...document.querySelectorAll('#camp .arbN.of')].map(e=>e.dataset.id2),sel:[...document.querySelectorAll('#camp .arbN.sel')].map(e=>e.dataset.id2),blo:document.querySelectorAll('#camp .arbN.blo').length,n:document.querySelectorAll('#camp .arbN').length,filas:[...document.querySelectorAll('#camp .arbRg')].map(e=>e.textContent.trim()+(e.classList.contains('on')?'*':'')),det:(document.querySelector('#camp .arbDet h3')||{}).textContent,tag:(document.querySelector('#camp .arbTg')||{}).textContent||'',tx:(document.querySelector('#camp .arbTx')||{}).textContent||'',em:[...document.querySelectorAll('#camp .arbTo em')].map(e=>e.textContent.length),vb:[...document.querySelectorAll('#camp .arbVb')].map(e=>e.textContent),ga:document.querySelectorAll('#camp .arbGc').length,gx:(document.querySelector('#camp .arbGx')||{}).textContent||'',car:!!document.querySelector('#camp .arbFoto.car')})"""
        r=await ev(VE)
        chk('al volver al búnker se abre sola la elección de Miller, con sus tres opciones y sin botón para saltársela',r['caja'] and r['h2']=='MILLER SUBE DE NIVEL' and sorted(r['tres'])==['c:ame:1','c:gra:1','p:linea'] and not r['volver'] and not r['ok'],r)
        chk('el árbol va en papel: tres ramas, filas de rango D a A, 15 casillas; lo aprendido con ✓ y las tres de esta subida marcadas',r['cols']==['Señalero','Ametrallador','Granadero'] and r['filas']==['Rango D*','Rango C','Rango B','Rango A'] and r['n']==15 and r['on']==['Segunda bengala'] and sorted(r['of'])==['c:ame:1','c:gra:1','p:linea'],r)
        chk('la casilla que estás viendo lleva el borde azul y trae el botón ámbar APRENDER HABILIDAD',len(r['sel'])==1 and r['sel'][0] in r['tres'] and r['ap']==r['sel'],r)
        chk('las tres opciones traen su efecto completo a la vista, sin tener que tocarlas (v0.99.182)',len(r['em'])==3 and min(r['em'])>20,r['em'])
        chk('lo que todavía no puede salir lleva candado',r['blo']>=6,r['blo'])
        fit=await ev("(()=>{const a=document.querySelector('#camp .arbPap'),b=document.querySelector('#camp .arbDet');return a.scrollHeight<=a.clientHeight+2&&b.scrollHeight<=b.clientHeight+2})()");chk('la elección cabe en la pantalla sin tener que bajar',fit)
        await g.screenshot(path='/tmp/a4/t450-elige.jpg',type='jpeg',quality=85)
        await g.click('#camp .arbN[data-id2="p:corre"]');await w(400);r=await ev(VE)
        chk('se puede revisar cualquier casilla sin gastar la elección: una con candado dice qué pide y no trae el botón',r['sel']==['p:corre'] and r['det']=='Corre y avisa' and 'REQUIERE RANGO A' in r['tag'] and r['ap']==[] and await ev("S('Thomas Miller').ar.pend")==1,r)
        await g.click('#camp .arbTo[data-id2="c:gra:1"]');await w(400);await g.click('#camp .arbAp');await w(600)
        r=await ev(VE);q=await ev("({cp:S('Thomas Miller').ar.cp,pend:S('Thomas Miller').ar.pend,fam:CAMP.P.ddFam.Novak,guard:JSON.parse(localStorage.getItem(CAMP.CLAVE)).plantel[0].ar.cp})")
        chk('al tocar una opción y APRENDER HABILIDAD se toma y queda guardada',q['cp']=={'ame':0,'gra':1} and q['pend']==0 and q['fam']==1 and q['guard']=={'ame':0,'gra':1},q)
        chk('y el árbol se queda abierto con la ✓ nueva, ya con su botón para volver',r['h2']=='ÁRBOL DE MILLER' and r['volver'] and r['ok'] and r['sel']==['c:gra:1'] and 'APRENDIDO' in r['tag'] and r['tres']==[] and r['of']==[],r)
        await g.click('#camp .arbV');await w(400)
        chk('VOLVER lo cierra y ya no vuelve a salir',await ev("!document.querySelector('#camp .cModal')&&S('Thomas Miller').ar.pend===0"))
        await ev("(()=>{const m=S('Thomas Miller');sube(m,2);CAMP.pintar&&CAMP.pintar();return 0})()");await w(900)
        r=await ev(VE);chk('con dos subidas pendientes lo dice y pide una por una','le quedan 2 elecciones' in r['sub'] and len(r['tres'])==3 and not r['volver'],r)
        await g.click('#camp .arbN.of');await w(400);await g.click('#camp .arbAp');await w(700)
        r=await ev(VE);q=await ev("({pend:S('Thomas Miller').ar.pend,n:S('Thomas Miller').ar.n})")
        chk('también se escoge tocando la casilla marcada del árbol; luego sale la siguiente',r['h2']=='MILLER SUBE DE NIVEL' and q['pend']==1 and q['n']==2 and len(r['tres'])==3,[r['h2'],q])
        await g.click('#camp .arbAp');await w(700);await g.click('#camp .arbV');await w(400)
        chk('y al terminar las pendientes ya no vuelve a salir',await ev("!document.querySelector('#camp .cModal')&&S('Thomas Miller').ar.pend===0"))
        r=await ev("(()=>{const h=CAMP.insFicha(S('El Viejo'));return {btn:/data-a=\"arbVer\"/.test(h),tx:/Árbol de habilidades/.test(h)&&/Escopetero: sin abrir/.test(h)&&/Sanitario: sin abrir/.test(h),sin:!/arbVer/.test(CAMP.insFicha(CAMP.sold('Kaminski','tirador','C')))}})()")
        chk('la ficha del soldado dice cómo va su árbol y trae el botón para verlo; los que no tienen árbol, no',r['btn'] and r['tx'] and r['sin'],r)
        await ev("(()=>{const v=S('El Viejo');const b=document.createElement('button');b.dataset.a='arbVer';b.dataset.i=v.id;b.id='tmpArb';b.style.cssText='position:absolute;left:0;top:0;z-index:99999';document.querySelector('#camp').append(b);return 0})()");await g.click('#tmpArb');await w(600)
        r=await ev(VE)
        chk('«Ver árbol» abre el de El Viejo, con su botón para volver y sin nada que escoger',r['h2']=='ÁRBOL DE EL VIEJO' and r['volver'] and r['on']==['Buen terreno','Segundo alambre'] and r['n']==16 and r['tres']==[] and r['ap']==[],r)
        await g.click('#camp .arbN[data-id2="c:esc:3"]');await w(400);r=await ev(VE)
        chk('el nudo de Maestro nombra la legendaria de esa familia y dice qué pide','«La Viuda»' in r['tx'] and r['det']=='Maestro' and 'REQUIERE' in r['tag'],r)
        await g.screenshot(path='/tmp/a4/t450-arbol.jpg',type='jpeg',quality=85)
        await g.click('#camp .arbV');await w(300);await ev("document.getElementById('tmpArb')?.remove();0")
        # el parte de la victoria
        chk('el parte de la pelea avisa que hay una habilidad por escoger',"puede abrir una habilidad de su árbol" in s and "if(t==='ar'){" in s)
        # ============ 4. RUSSO CAMBIA UNA PASIVA POR OTRA DE SUS RAMAS (hasta la v0.99.217 lo hacía Luján) ============
        r=await ev("""(()=>{const v=S('El Viejo'),o={};v.ar.cp={esc:1,san:0};v.pr=['terreno','alambre2','culatazo'];const set=new Set(),set2=new Set();for(let i=0;i<60;i++){CAMP.pasOps(v,0,1).forEach(k=>set.add(k));CAMP.pasOps(v,2,1).forEach(k=>set2.add(k))}
          o.propia=[...set].sort();o.afin=[...set2].sort();v.pr=CAMP.arbProp(v).slice();o.llena=CAMP.pasOps(v,0,1);v.pr=['terreno','alambre2','culatazo'];
          if(!CAMP.camStaff())CAMP.c1Russo();CAMP.P.rac=50;const c0=CAMP.pasCosto(v,0);o.ok=CAMP.cirOpera(v.id,'pas',{slot:0,elige:0});o.cir=CAMP.P.cir&&{k:CAMP.P.cir.k,nueva:CAMP.P.cir.nueva};o.pago=50-CAMP.P.rac===c0;o.sube=CAMP.pasCosto(v,0)>c0;return o})()""") if await ev("typeof CAMP.pasOps==='function'&&typeof CAMP.cirOpera==='function'&&typeof CAMP.pasCosto==='function'") else None
        if r is None:chk('las funciones del cambio de pasiva están a la vista de las pruebas',False,'faltan pasOps/cirOpera/pasCosto en CAMP')
        else:
            chk('al cambiar una pasiva de su rama propia sale otra de esa rama que no tenga',r['propia']==['derriba','desactivador','pala','tunel'],r)
            chk('al cambiar una de una afín sale la otra de esa afín',r['afin']==['limpia'],r)
            chk('si ya no queda ninguna en esa rama, sale de otra que tenga abierta',r['llena']==['limpia'] or r['llena']==['culatazo'] or r['llena'] in (['culatazo'],['limpia']),r['llena'])
            chk('Russo cobra el cambio en raciones y el siguiente al mismo soldado cuesta más',r['ok'] and r['cir'] and r['cir']['k']=='pas' and r['cir']['nueva'] in ['pala','derriba','tunel','desactivador'] and r['pago'] and r['sube'],r)
        # ============ 5. PARTIDAS GUARDADAS CON LA 173 O LA 174 ============
        await ev(NUEVA)
        r=await ev("""(()=>{const P=CAMP.P,m=S('Thomas Miller'),v=S('El Viejo');sube(m,4);delete m.ar;delete v.ar;m.pr=['luz','clave','veterano'];v.pr=['pala','tunel','pato'];const rg=m.rg,nv=m.nv;localStorage.setItem(CAMP.CLAVE,JSON.stringify(P));CAMP.cargar();const a=S('Thomas Miller'),b=S('El Viejo');
          return {rg,nv,m:{pr:a.pr,pend:a.ar&&a.ar.pend,af:a.ar&&a.ar.af},v:{pr:b.pr,pend:b.ar&&b.ar.pend,af:b.ar&&b.ar.af}}})()""") if await ev("typeof CAMP.cargar==='function'") else None
        if r is None:chk('cargar está a la vista de las pruebas',False)
        else:
            chk('una partida vieja: Miller (subió 4 niveles) recibe su árbol y 4 elecciones pendientes',r['rg']=='C' and r['nv']==2 and r['m']['pr']==['bengala2'] and r['m']['pend']==4 and r['m']['af']==['ame','gra'],r)
            chk('y El Viejo, que no había subido, su rama propia sin pendientes',r['v']['pr']==['terreno','alambre2'] and r['v']['pend']==0,r)
        # ============ 6. LA PARTIDA DE ANTES (LAS PRUEBAS) NO CAMBIA ============
        r=await ev("(()=>{CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,o={c1:!!P.c1,ar:P.plantel.filter(s=>s.ar).length,pr:P.plantel.every(s=>!s.pr||s.pr.length===3||!s.pr.length),n:P.plantel.map(s=>CAMP.prN(s)+s.rg).join(' ')};CAMP.turbo=false;return o})()")
        chk('fuera del capítulo 1 nadie tiene árbol y las pasivas de rango siguen como estaban',not r['c1'] and r['ar']==0 and r['pr'],r)
        # ============ 7. EN LA PELEA DE DADOS ============
        await ev("DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0");await ev(AYU);await ev(GOLPE)
        r=await ev("pelea(['Sánchez','Miller','El Viejo','Luján'])");chk('el laboratorio arma la pelea',r==['Sánchez','Miller','El Viejo','Luján'],r)
        r=await ev("""(()=>{lab0();const m=U('Miller'),v=U('El Viejo'),W=q=>Object.values(DD_CARTAS).filter(c=>c.de==='Whitaker'&&DD_ORI[c.id]===q).map(c=>c.id),B=W('B'),T=W('T').concat(W('M')),J=W('J'),o={B:B.length,T:T.length,J:J.length};
          const pu=(u,k)=>A.esDe(u,A.copia(k));o.sin=B.concat(T,J).some(k=>pu(m,k));m.h=Object.assign({},m.h,{cp:{Whitaker:1}});o.c1=[B.every(k=>pu(m,k)),T.some(k=>pu(m,k)),J.some(k=>pu(m,k))];
          m.h.cp.Whitaker=2;o.c2=[B.every(k=>pu(m,k)),T.every(k=>pu(m,k)),J.some(k=>pu(m,k))];m.h.cp.Whitaker=3;o.c3=[T.every(k=>pu(m,k)),J.every(k=>pu(m,k))];o.otro=B.some(k=>pu(v,k));o.gen=pu(v,'botiq')&&pu(m,'botiq');o.suya=pu(m,Object.values(DD_CARTAS).find(c=>c.de==='Miller').id);m.h.cp.Whitaker=1;return o})()""")
        chk('sin competencia no juega cartas de otra familia',not r['sin'] and r['B']==6,r)
        chk('Competente: las 6 básicas, pero no las de tienda, mapa ni la legendaria',r['c1']==[True,False,False],r)
        chk('Diestro: también tienda y mapa · Maestro: también la legendaria',r['c2']==[True,True,False] and r['c3']==[True,True],r)
        chk('la competencia es de ese soldado: los demás siguen sin poder; generales y las suyas, como siempre',not r['otro'] and r['gen'] and r['suya'],r)
        atq=await ev("(Object.values(DD_CARTAS).find(c=>c.de==='Whitaker'&&DD_ORI[c.id]==='B'&&c.k==='atq')||{}).id")
        r=await ev("""(async()=>{lab0();const m=U('Miller'),k='%s';m.h=Object.assign({},m.h,{cp:{Whitaker:1}});const c=A.copia(k),a=A.acDe(m,c),o={bC:c.b,bA:a.b,bg:m.h.bg,bW:DD_HT.Whitaker.bg,al:c.al,t:c.t};
          const z=DADOS.D.z.findIndex(z=>z.dist<=(c.al==null?2:c.al));const r=await play('Miller',k,D=>D.z[z<0?2:z],[18]);o.no=r.no;o.da=r.da;o.log=r.log.slice(0,200);
          lab0();const v=await play('El Viejo',k,D=>D.z[2],[18]);o.noV=v.no;return o})()"""%atq)
        chk('Miller juega una carta de ataque del Ametrallador y pega con ella',r['no']=='' and sum(r['da'])>0,r)
        chk('el d20 lleva SU bono, no el del Ametrallador',r['bA']==r['bg'] and (r['bC']==r['bW']),r)
        chk('El Viejo, sin esa competencia, no puede: el juego le dice de quién es',bool(r['noV']),r['noV'])
        r=await ev("""(async()=>{lab0();const D=DADOS.D,m=U('Miller'),v=U('El Viejo'),B=Object.values(DD_CARTAS).filter(c=>c.de==='Whitaker'&&DD_ORI[c.id]==='B').map(c=>c.id);m.h=Object.assign({},m.h,{cp:{Whitaker:1}});v.h=Object.assign({},v.h,{cp:{Whitaker:1}});
          D.mano=[A.copia(B[0])];D.mz=[A.copia(B[1]),A.copia('botiq')];D.desc=[A.copia(B[2])];const o={};m.hp=0;m.muerto=1;await A.muere(m);o.unoVivo=[D.mano.length,D.mz.length,D.desc.length];v.hp=0;v.muerto=1;await A.muere(v);o.nadie=[D.mano.length,D.mz.map(c=>c.id),D.desc.length];return o})()""") if await ev("typeof A.muere==='function'") else 'sin'
        if r=='sin':
            chk('si cae el único que podía jugarlas, esas cartas se van de la baraja (regla en el código)',"seVa=c=>!!c.de&&!D.u.some(q=>q!==x&&!q.muerto&&esDe(q,c))" in ds)
        else:
            chk('si cae uno de los dos que podían jugarlas, las cartas se quedan',r['unoVivo']==[1,2,1],r)
            chk('si ya no queda nadie que las juegue, se van de la baraja (las generales no)',r['nadie']==[0,['botiq'],0],r)
        chk('la carta se apaga solo si no queda en pie quien la juegue, y lleva la cara del que la juega',"${c.de&&!D.u.some(x=>x.hp>0&&A().esDe(x,c))?'ko':''}" in limpio(open(M+'../dados-mano.js',encoding='utf8').read()) and "u.h.cp[n]" in limpio(open(M+'../dados-mano.js',encoding='utf8').read()))
        # «Al suelo»: el empujado también cae tumbado
        r=await ev("""(async()=>{lab0();const v=U('El Viejo');const a=await golpe('El Viejo',2,[15,1],(D,u)=>{u.empR=0});lab0();v.h=Object.assign({},v.h,{pr:[{k:'derriba',n:'Al suelo',x:'',nv:1}]});const b=await golpe('El Viejo',2,[15,1],(D,u)=>{u.empR=0});
          lab0();v.h=Object.assign({},v.h,{pr:[{k:'derriba',n:'Al suelo',x:'',nv:1}]});const c=await golpe('El Viejo',2,[15,20],(D,u)=>{u.empR=0});return {a,b,c}})()""")
        chk('sin el nudo, la pala empuja pero no tumba',r['a']['dist']==1 and not r['a']['tum'],r['a'])
        chk('con «Al suelo», el zombi empujado también cae tumbado',r['b']['dist']==1 and r['b']['tum'],r['b'])
        chk('si el zombi aguanta el golpe, ni retrocede ni cae',r['c']['dist']==0 and not r['c']['tum'],r['c'])
        chk('«Al suelo» existe como pasiva con su texto para los dados y mejora Palazo',await ev("!!CAMP.PR.derriba&&CAMP.PR.derriba.f==='zap'&&/tumbado/.test(CAMP.PR_DD.derriba[0])&&DD_MEJ.palazo.includes('derriba')&&!!DD_MEJN.derriba"))
        # la pasiva de familia del Lanzallamas sirve a quien la gana
        chk('«Tierra quemada» ya sirve a quien la gana por su árbol, no solo al Lanzallamas de nacimiento',"(u.n==='Haskell'||pas(u,'tierra'))&&z.est.que" in ds)
        chk('las reglas de la pelea dicen quién juega una carta de familia','quien tenga abierta esa familia en su árbol' in limpio(open(M+'../dados-mano.js',encoding='utf8').read()))
        # ============ 8. LOS ÍCONOS DE LOS NUDOS (imágenes de Raúl, 27-dic: «Tiro a bocajarro» y los 23 del ZIP) ============
        from PIL import Image
        K=['bocajarro','bengala2','linea','luz','clave','corre','emplazado','mecha','onda','terreno','alambre2','pala','derriba','tunel','desactivador','culatazo','limpia','vendaje','triage','buenojo','bolsallena','palabras','mechalenta','cortina']
        mal=[]
        for k in K:
            f=M+'../fx/ins/pas-%s.webp'%k
            if not os.path.exists(f):mal.append(k+': falta');continue
            im=Image.open(f);bb=im.getbbox()
            if not(im.size==(256,256) and im.mode=='RGBA' and im.getpixel((1,1))[3]==0 and im.getpixel((254,254))[3]==0 and max(bb[2]-bb[0],bb[3]-bb[1])>=244):mal.append('%s: %s %s %s'%(k,im.size,im.mode,bb))
        chk('los 24 íconos están en fx/ins, 256×256, con fondo transparente y llenando su cuadro',not mal,mal)
        chk('el juego sabe que existen (PAS_ICO)',await ev("(K=>K.every(k=>CAMP.PR[k]))(%s)"%K) and all(("%s:1"%k) in s for k in K))
        await ev(NUEVA);await ev("(()=>{const m=S('Thomas Miller');m.ar.cp.ame=1;m.ar.pend=1;m.ar.of=['p:bocajarro','c:gra:1','p:linea'];CAMP.abrir();return 0})()");await w(900)
        r=await ev("(async()=>{const bg=e=>e?e.style.backgroundImage:'';const o={nudo:bg(document.querySelector('#camp .arbN[data-id2=\"p:bocajarro\"] .arbI')),op:bg(document.querySelector('#camp .arbTo[data-id2=\"p:bocajarro\"] .arbI')),con:[...document.querySelectorAll('#camp .arbN .arbI')].filter(e=>/pas-/.test(e.style.backgroundImage)).length,svg:document.querySelectorAll('#camp .arbN .arbI.sv').length};o.st=(await fetch('fx/ins/pas-bocajarro.webp')).status;o.st2=(await fetch('fx/ins/pas-linea.webp')).status;return o})()")
        chk('cada casilla lleva su ícono: las pasivas de Miller el suyo, Diestro el de la pasiva de la familia, y Competente y Maestro los suyos (v0.99.180); ya no queda ningún dibujo provisional','pas-bocajarro.webp' in r['nudo'] and 'pas-bocajarro.webp' in r['op'] and r['con']==15 and r['svg']==0 and r['st']==200 and r['st2']==200,r)
        # los 9 emblemas de Raúl (27-dic 15:38): 7 de rama en la cabecera y Competente / Maestro en sus casillas
        mal=[]
        for f in ['rama-senal','rama-ame','rama-gra','rama-zap','rama-esc','rama-san','rama-lan','pas-competente','pas-maestro']:
            q=M+'../fx/ins/%s.webp'%f
            if not os.path.exists(q):mal.append(f+': falta');continue
            im=Image.open(q);bb=im.getbbox()
            if not(im.size==(256,256) and im.mode=='RGBA' and im.getpixel((1,1))[3]==0 and im.getpixel((254,254))[3]==0 and max(bb[2]-bb[0],bb[3]-bb[1])>=244):mal.append('%s: %s %s %s'%(f,im.size,im.mode,bb))
        chk('los 9 emblemas están en fx/ins, 256×256, con fondo transparente',not mal,mal)
        r=await ev("(async()=>{const bg=e=>e?e.style.backgroundImage:'';const o={cab:[...document.querySelectorAll('#camp .arbH>u')].map(e=>(e.classList.contains('emb')?'emb ':'')+(bg(e).match(/[a-z-]+\\.webp/)||[''])[0]),comp:bg(document.querySelector('#camp .arbN[data-id2=\"c:ame:1\"] .arbI')),mae:bg(document.querySelector('#camp .arbN[data-id2=\"c:gra:3\"] .arbI'))};o.st=[];for(const f of ['rama-senal','rama-ame','rama-gra','rama-zap','rama-esc','rama-san','rama-lan','pas-competente','pas-maestro'])o.st.push((await fetch('fx/ins/'+f+'.webp')).status);return o})()")
        chk('la cabecera de cada rama de Miller lleva su emblema, y Competente y Maestro su imagen',r['cab']==['emb rama-senal.webp','emb rama-ame.webp','emb rama-gra.webp'] and 'pas-competente.webp' in r['comp'] and 'pas-maestro.webp' in r['mae'] and r['st']==[200]*9,r)
        await g.click('#camp .arbTo[data-id2="c:gra:1"]');await w(300);await g.click('#camp .arbAp');await w(500);await g.click('#camp .arbV');await w(300)
        # ============ 9. A NIVEL PROFESIONAL, GRUPO 1 (v0.99.182): ver la baraja y el pelotón antes de escoger, y enseñar lo que ganas ============
        await ev(NUEVA);await ev("(()=>{const m=S('Thomas Miller');m.ar.cp.ame=1;m.ar.pend=1;m.ar.of=['p:bocajarro','c:gra:1','p:linea'];CAMP.P.mazo.push('d_cabeza');CAMP.abrir();return 0})()");await w(900)
        r=await ev(VE)
        chk('mientras hay elección salen arriba VER BARAJA y VER PELOTÓN, y sigue sin haber botón para cerrarla',r['vb']==['VER BARAJA','VER PELOTÓN'] and not r['volver'] and not r['ok'],r)
        await g.click('#camp .arbTo[data-id2="c:gra:1"]');await w(350);r=await ev(VE)
        chk('Competente enseña en miniatura las 6 cartas básicas que ganas',r['ga']==6 and 'Toca una carta' in r['gx'],r)
        await ev("document.querySelectorAll('#camp .arbGc')[0].click()");await w(350);r=await ev(VE)
        chk('al tocar una dice cuál es y qué hace, sin gastar la elección','Granadero' in r['gx'] and len(r['gx'])>40 and await ev("S('Thomas Miller').ar.pend")==1 and r['sel']==['c:gra:1'],r)
        await g.click('#camp [data-a="arbBar"]');await w(500)
        BAR="""({h2:(document.querySelector('#camp .arbTit h2')||{}).textContent,gr:[...document.querySelectorAll('#camp .arbBg h4')].map(e=>e.textContent),n:document.querySelectorAll('#camp .arbBc').length,no:[...document.querySelectorAll('#camp .arbBc.no b')].map(e=>e.textContent),un:new Set(CAMP.P.mazo).size,volver:(document.querySelector('#camp .arbV')||{}).textContent||'',caja:!!document.querySelector('#camp .arbCaja'),det:(document.querySelector('#camp .arbDet h3')||{}).textContent||''})"""
        r=await ev(BAR)
        chk('VER BARAJA abre tu baraja: todas tus cartas, agrupadas por quién las juega',r['h2']=='Tu baraja' and r['n']==r['un'] and not r['caja'] and any('Miller' in x for x in r['gr']) and any('El Viejo' in x for x in r['gr']) and any('cualquiera' in x for x in r['gr']),r)
        chk('la carta de una familia que nadie tiene sale apagada y lo dice',r['no']==['Tiro a la cabeza'] and any('Hoy nadie las puede jugar' in x for x in r['gr']),r)
        await ev("document.querySelector('#camp .arbBc.no').click()");await w(350);r=await ev(BAR)
        chk('al tocar una carta se ve en grande con su texto',r['det']=='Tiro a la cabeza' and await ev("!!document.querySelector('#camp .arbFoto.car')&&document.querySelector('#camp .arbTx').textContent.length>20"),r)
        chk('y su botón dice VOLVER A LA ELECCIÓN','VOLVER A LA ELECCIÓN' in r['volver'],r['volver'])
        await g.click('#camp .arbV');await w(800);r=await ev(VE)
        chk('al volver regresa sola a la elección, sin haberla gastado',r['h2']=='MILLER SUBE DE NIVEL' and len(r['tres'])==3 and await ev("S('Thomas Miller').ar.pend")==1,r)
        await g.click('#camp [data-a="arbPel"]');await w(600)
        r=await ev("({exp:!!document.querySelector('#camp .pxE'),btn:(document.querySelector('#camp .pxTop .pxArb')||{}).textContent||'',caja:!!document.querySelector('#camp .arbCaja')})")
        chk('VER PELOTÓN abre «Pelotón y armas», con el botón ámbar ESCOGER HABILIDAD',r['exp'] and 'ESCOGER HABILIDAD' in r['btn'] and not r['caja'],r)
        await g.click('#camp .pxE [data-a="okz"]');await w(800);r=await ev(VE)
        chk('y al salir del pelotón también regresa a la elección',r['h2']=='MILLER SUBE DE NIVEL' and len(r['tres'])==3,r)
        await g.click('#camp .arbTo[data-id2="p:linea"]');await w(300);await g.click('#camp .arbAp');await w(500);await g.click('#camp .arbV');await w(400)
        await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=3;CAMP.arbVe(v);return 0})()");await w(500);await g.click('#camp .arbN[data-id2="c:esc:3"]');await w(350);r=await ev(VE)
        chk('fuera de la elección también: Maestro enseña su carta legendaria',r['ga']==1 and not r['car'],r)
        await ev("document.querySelector('#camp .arbGc').click()");await w(350);r=await ev(VE)
        chk('y al tocarla se ve en grande en la foto del panel',r['car'] and 'La Viuda' in r['gx'],r)
        await g.click('#camp .arbN[data-id2="c:esc:2"]');await w(350);r=await ev(VE)
        chk('al cambiar de casilla la foto vuelve a ser la del nudo',not r['car'] and r['ga']==0,r)
        await g.click('#camp .arbV');await w(300)
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
