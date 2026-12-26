# v0.99.145 · EL PUESTO PREFERIDO SE VUELVE FILA PREFERIDA, HAY QUÍMICA DE GRUPO EN DADOS Y LA CARTA DEL SOLDADO EN EL BÚNKER DICE CON QUÉ PELEA (Raúl, 25-dic 07:26: «Dale»).
import asyncio,re
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:700])
PRE="const A=DADOS._;A.sim(true);await DADOS.empieza(['Caminante','Soldado infectado','Centinela ciego']);const D=DADOS.D,S=n=>D.u.find(u=>u.n===n),Z=n=>D.z.find(z=>z.n===n);D.z.forEach(z=>{z.hp=z.max=900;z.dist=0;z.est={};z.f=Object.assign({},z.f,{ras:[],rea:null})});D.u.forEach(u=>{u.hp=u.max=400;u.tmp=0;u.est={}});D.ronda=2;const fi=(u,gp,gm,gt,gx)=>{u.h=Object.assign({},u.h,{gp,gm:gm==null?null:gm,gt:gt||'d',gx:gx||1});u.fBienV=u.fMalV=0;return u},T0=()=>({t:10,m:0,L:[]}),ve=(u,a,z,ar)=>{const T=T0();A.persD(u,a,z,T,0,ar);return T.t-10},K=S('Kaminski'),M=S('Miller'),V=S('El Viejo'),Du=S('Dupree'),Lu=S('Luján'),cam=Z('Caminante'),bs=K.h.ac[0];D.i=D.ord.indexOf(K.id);"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');DADOS.abre();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def caso(js):return await ev("(async()=>{"+PRE+"try{"+js+"}finally{A.sim(false)}})()")
        # ============ la fila preferida en la pelea ============
        r=await caso("const o={};fi(K,1,0);K.fila=1;o.a=[ve(K,bs,cam),A.enSuya(K),A.enMala(K)];K.fila=0;o.b=[ve(K,bs,cam),A.enSuya(K),A.enMala(K)];fi(K,1,null);o.c=ve(K,bs,cam);fi(K,1,0,'d',2);K.fila=1;o.d=ve(K,bs,cam);o.e=ve(K,bs,null,'expl');fi(K,null);o.f=ve(K,bs,cam);return o")
        chk('el que ataca: +2 de daño en su fila preferida y −2 en su fila mala; sin fila mala no pierde nada',r['a']==[2,True,False] and r['b']==[-2,False,True] and r['c']==0,r)
        chk('con «En su sitio» el bono vale el doble (+4) · a toda una zona vale la mitad · el que no tiene fila preferida, nada',r['d']==4 and r['e']==2 and r['f']==0,r)
        r=await caso("const o={};const b0=(fi(V,null),DADOS.caDe(V,cam));fi(V,0,1,'c');V.fila=0;o.a=[DADOS.caDe(V,cam)-b0,ve(V,V.h.ac[0],cam)];V.fila=1;o.b=DADOS.caDe(V,cam)-b0;fi(V,0,1,'c',2);V.fila=0;o.c=DADOS.caDe(V,cam)-b0;return o")
        chk('el que aguanta o apoya (zapador, camillero, señalero): +1 de CA en su fila preferida, −1 en la mala, y no le cambia el daño',r['a']==[1,0] and r['b']==-1 and r['c']==2,r)
        # ============ química de grupo ============
        r=await caso("const o={};D.u.forEach(u=>fi(u,null));o.sin=A.quimOn();[K,M,V,Du,Lu].forEach(u=>{fi(u,u.fila,null,u===V||u===M||u===Lu?'c':'d')});o.todos=[A.quimOn(),ve(K,bs,cam),ve(V,V.h.ac[0],cam),ve(S('Sánchez'),S('Sánchez').h.ac[0],cam)];K.fila=1-K.fila;o.uno=[A.quimOn(),ve(Du,Du.h.ac[0],cam)];K.hp=0;o.caido=A.quimOn();K.hp=400;K.fila=K.h.gp;[Du,Lu,V].forEach(u=>fi(u,null));o.dos=A.quimOn();return o")
        chk('química: con todos los que siguen en pie en su fila preferida, cada uno hace 2 más (el que ataca, 2 de su fila y 2 de la química); al sargento no le toca',r['sin'] is False and r['todos']==[True,4,2,0],r)
        chk('si uno se sale de su fila se acaba (y si ese cae, vuelve); con menos de 3 con fila preferida no hay química',r['uno']==[False,2] and r['caido'] is True and r['dos'] is False,r)
        # ============ lo que se lee en la pelea ============
        r=await caso("fi(K,0,1);K.fila=1;const a=[A.filaPista(K),A.persTx(K)];K.fila=0;a.push(A.filaPista(K));fi(K,0,null);K.fila=0;a.push(A.filaPista(K));fi(K,null);a.push(A.filaPista(K),A.persTx(K));return a")
        chk('el botón de cambiar de fila avisa si ahí está su fila o su fila mala',r[0]==' · su fila' and r[2]==' · fila mala' and r[3]=='' and r[4]=='',r[:5])
        chk('su ficha de la pelea dice su fila preferida, su fila mala y la química',all(q in r[1] for q in ['Fila preferida: al frente','hace 2 más de daño','Fila mala: atrás','hace 2 menos de daño','Química de grupo']) and 'Fila preferida' not in r[5],[r[1][:300],r[5][:100]])
        r=await caso("A.sim(false);fi(K,K.fila,null);const n0=D.log.length;const T={t:10,m:0,L:[]};A.persD(K,bs,cam,T);A.persD(K,bs,cam,{t:10,m:0,L:[]});return D.log.slice(n0).map(q=>q[0])")
        chk('la primera vez que le cuenta lo dice, una sola vez',len(r)==1 and 'está en su fila preferida' in r[0],r)
        # ============ la campaña ============
        r=await ev("(()=>{CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,o={},k=P.plantel.find(s=>s.cl==='tirador'),v=P.plantel.find(s=>s.cl==='zapador'),l=P.plantel.find(s=>s.cl==='camillero'),tx=s=>{const d=document.createElement('div');d.innerHTML=CAMP.gustoTxt?CAMP.gustoTxt(s):CAMP.ddGustoTxt(s);return d.innerText};o.m=[];for(const [gp,gm] of [[0,1],[1,3],[2,4],[3,4],[4,0],[3,null]]){k.gp=gp;k.gm=gm;o.m.push([CAMP.ddGp(k),CAMP.ddGm(k)])}k.gp=4;k.gm=1;const h=CAMP.ddSold(k);o.k=[h.gp,h.gm,h.gt,h.gx];k.rg='C';k.pr=['sulugar','cabeza','pato'];const h2=CAMP.ddSold(k);o.k2=[h2.gx,h2.pr.map(p=>p.k)];v.pr=[];v.gp=1;v.gm=2;const hv=CAMP.ddSold(v);o.v=[hv.gp,hv.gm,hv.gt];o.l=[CAMP.ddGp(l),CAMP.ddGustoTxt(l)];o.tx=[(d=>{d.innerHTML=CAMP.ddGustoTxt(k);return d.innerText})(document.createElement('div')),(d=>{d.innerHTML=CAMP.ddGustoTxt(v);return d.innerText})(document.createElement('div')),CAMP.PR.sulugar.x[0]];const d=document.createElement('div');d.innerHTML=CAMP.insFicha(k);o.ficha=[d.innerText.includes('Fila preferida: atrás'),d.innerText.includes('Puesto preferido'),d.innerText.includes('Todavía no cuenta')];d.innerHTML=CAMP.cartaS(k);o.carta=d.innerText.replace(/\\s+/g,' ');const gr=CAMP.sold('Granadero de prueba','granadero','D');d.innerHTML=CAMP.ddIns(gr);o.gr=d.innerText;d.innerHTML=CAMP.cartaS(gr);o.gr2=d.innerText.replace(/\\s+/g,' ');return o})()")
        chk('el puesto preferido se lee como fila: 0, 1 y 2 son el frente; 3 y 4, atrás; la fila mala solo cuenta si cae en la otra',r['m']==[[0,None],[0,1],[0,1],[1,None],[1,0],[1,None]],r['m'])
        chk('la campaña manda la fila preferida, la mala y si le da daño o CA; con «En su sitio» abierta vale doble; el camillero de oficio no tiene',r['k']==[1,0,'d',1] and r['k2'][0]==2 and 'sulugar' in r['k2'][1] and r['v']==[0,None,'c'] and r['l']==[None,''],r)
        chk('el búnker ya dice «fila preferida» con los números de dados, y la ficha ya no trae la nota de lo que no contaba','Fila preferida: atrás. Ahí hace 4 más de daño.' in r['tx'][0] and 'Fila mala: al frente. Ahí hace 2 menos de daño.' in r['tx'][0] and 'Ahí tiene 1 más de CA' in r['tx'][1] and 'fila preferida' in r['tx'][2] and r['ficha']==[True,False,False],[r['tx'],r['ficha']])
        chk('la carta del soldado en el búnker dice con qué pelea en dados (y ya no «7 de bala a uno»)','Springfield 1903:' in r['carta'] and 'para pegar' in r['carta'] and 'Cazalíderes' in r['carta'] and 'de bala a uno' not in r['carta'] and 'Entra' not in r['carta'],r['carta'])
        r2=await ev("(()=>{const k=CAMP.P.plantel.find(s=>s.cl==='tirador');k.gp=4;k.gm=1;const d=document.createElement('div');d.innerHTML=CAMP.gpTag(k);const a=[...d.querySelectorAll('u')].map(u=>(u.classList.contains('y')?'y':u.classList.contains('m')?'m':'-')+(u.classList.contains('r')?'r':''));k.gm=3;d.innerHTML=CAMP.gpTag(k);return [a,[...d.querySelectorAll('u')].map(u=>u.classList.contains('y')?'y':u.classList.contains('m')?'m':'-')]})()")
        chk('la figurita de los 5 puestos pinta toda su fila preferida (y toda la mala, si la tiene)',r2[0]==['yr','m','m','m','yr'] and r2[1]==['y','-','-','-','y'],r2)
        chk('la granada del Granadero ya no dice «de vida» (ni en su ficha ni en su carta)','Granada de mano' in r['gr'] and 'a toda una zona' in r['gr'] and '2d6 de vida' not in r['gr'] and 'a toda una zona' in r['gr2'] and 'de vida' not in r['gr2'],[r['gr'][:260],r['gr2'][:200]])
        r=await ev("(async()=>{const t=await (await fetch('dados.js')).text();return /a\\.k==='sal'\\?`\\$\\{a\\.d\\} de \\$\\{DD_TP\\[a\\.t\\]\\|\\|a\\.t\\}\\. `/.test(t)})()")
        chk('en la ficha de la pelea la granada también sale como explosión',r is True,r)
        # ============ en una pelea de verdad ============
        await ev("(async()=>{try{DADOS.cierra()}catch(e){}CAMP.abrir();DADOS.modo(1);CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;const k=P.plantel.find(s=>s.cl==='tirador');k.gp=1;k.gm=4;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(400);await g.click('[data-a="pelear"]')
        await g.wait_for_function("DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'",timeout=90000);await w(300)
        r=await ev("(()=>{const D=DADOS.D,u=D.u.find(x=>x.n==='Kaminski');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.fila=1;DADOS.pinta();const b=document.querySelector('#dd [data-dd=fila]');return [u.h.gp,u.h.gm,b&&b.innerText.replace(/\\s+/g,' ')]})()")
        chk('en la pelea, el botón IR AL FRENTE le avisa a Kaminski que ahí está su fila',r[0]==0 and r[1]==1 and 'IR AL FRENTE' in r[2] and 'su fila' in r[2],r)
        await g.click('#dd [data-dd="fila"]');await w(700)
        r=await ev("(()=>{const D=DADOS.D,u=D.u.find(x=>x.n==='Kaminski'),b=document.querySelector('#dd [data-dd=fila]');return [u.fila,DADOS._.enSuya(u),b&&b.innerText.replace(/\\s+/g,' ')]})()")
        chk('se pasa al frente, ya está en su fila, y el botón de regreso avisa que atrás es su fila mala',r[0]==0 and r[1] is True and 'fila mala' in r[2],r)
        chk('sin errores',not E,E)
        g2=await c.new_page();E2=[];g2.on('pageerror',lambda e:E2.append(str(e)[:300]));await g2.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g2.wait_for_timeout(1800)
        r=await g2.evaluate("(()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const k=CAMP.P.plantel.find(s=>s.cl==='escopetero'),d=document.createElement('div');d.innerHTML=CAMP.insFicha(k);const t=d.innerText;d.innerHTML=CAMP.cartaS(k);return [t.includes('Puesto preferido'),t.includes('Fila preferida'),d.innerText.includes('de bala a uno'),CAMP.T.dados]})()")
        chk('con ?clasico todo como antes: puesto preferido y la carta de siempre',r==[True,False,True,0] and not E2,[r,E2])
        await b.close();print('t425:',OK,'OK',MAL,'MAL')
asyncio.run(main())
