# v0.99.153 · PUNTO 1 (Raúl, 25-dic 20:35 «Dale»): LAS CARTAS MIRAN AL SOLDADO.
# Cada carta dice qué pasiva o nata la mejora. Si el soldado que la juega la tiene: filo dorado y, si tira dados, un dado más del mismo tamaño; si no, al jugarla robas 1 carta.
import asyncio,json,os
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
FAMC={'Kaminski':'tir','Dupree':'esc','El Viejo':'zap','Miller':'senal','Luján':'san','Novak':'gra','Haskell':'lan','Whitaker':'ame'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.cfg.L=['Oficial infectado','Caminante','Bruto','Rezagado'];DADOS.pinta();0")
        # ============ 1. la tabla ============
        r=await ev("""(()=>{const C=Object.values(DD_CARTAS),K=[...new Set(Object.values(DD_MEJ).flat())],PR=CAMP.PR,CA=CAMP.CARACTER;return {n:Object.keys(DD_MEJ).length,sin:C.filter(c=>!DD_MEJ[c.id]||!DD_MEJ[c.id].length).map(c=>c.id),de:Object.keys(DD_MEJ).filter(k=>!DD_CARTAS[k]),
 nom:K.filter(k=>!DD_MEJN[k]||!(PR[k]||CA[k])||(PR[k]||CA[k]).n[0]!==DD_MEJN[k][0]||DD_MEJN[k][1]!==(PR[k]?'p':'n')),off:K.filter(k=>PR[k]&&PR[k].off),
 fam:C.filter(c=>c.de).flatMap(c=>DD_MEJ[c.id].filter(k=>PR[k]).map(k=>[c.id,c.de,k,PR[k].f])),libres:Object.keys(PR).filter(k=>!PR[k].off&&!K.includes(k)),rep:Object.entries(DD_MEJ).filter(([k,L])=>new Set(L).size!==L.length||L.length>3).map(x=>x[0]),
 dados:C.filter(c=>DD_TIRA_D(c)).length,tipos:[...new Set(C.filter(c=>DD_TIRA_D(c)).map(c=>c.k))].sort(),ej:[DD_MEJ.cabeza,DD_MEJ_TX('cabeza'),DD_MEJ_TX('ejec'),DD_MEJ_TX('cafe'),DD_TIRA_D(DD_CARTAS.cabeza),DD_TIRA_D(DD_CARTAS.cafe),DD_TIRA_D(DD_CARTAS.vaciar),DD_TIRA_D(DD_CARTAS.ocul)]}})()""")
        chk('las 181 cartas dicen con qué mejoran, menos las 6 generales de jefe (Garra de Mammon y las 5 de la v0.99.159), que no mejoran con nadie; ninguna apunta a una carta que no existe',r['n']==175 and sorted(r['sin'])==sorted(['garra','ojoab','relojaz','espejo','puertae','payaso']) and r['de']==[],[r['n'],r['sin'],r['de']])
        chk('cada pasiva y cada carácter de la tabla existe en la campaña, con el mismo nombre, y no está apagada',r['nom']==[] and r['off']==[],[r['nom'],r['off']])
        mal=[x for x in r['fam'] if x[3] not in (FAMC[x[1]],'g','x')];chk('las cartas de una familia solo mejoran con pasivas que ese soldado puede tener (las de su familia o las generales)',mal==[] and len(r['fam'])>60,mal)
        chk('ninguna pasiva de rango se queda sin carta que mejorar',r['libres']==[],r['libres'])
        chk('ninguna carta repite pasiva ni trae más de tres',r['rep']==[],r['rep'])
        chk('el ejemplo del documento: Tiro a la cabeza mejora con «A la cabeza» y con Fresco; «Un tiro, una baja» ya no sale partido en dos',r['ej'][:4]==[['cabeza','fresco'],'A la cabeza · Fresco','Un tiro, una baja · Sangre caliente','Madrugador'],r['ej'])
        chk('tira dados la que los trae escritos en su tira: Tiro a la cabeza sí; Café, Vaciar el cargador y Ocultarse no',r['ej'][4:]==[True,False,False,False] and r['dados']>=45 and set(r['tipos'])<=set(['alambre','atq','barrera','cuchara','cura','guardia','mina','minado','morfina','multi','obus','sal','sopla','vigila','bcal','brasas','muro','nido','pega','regalo','reserva','tquemada','tres','correc','curat','hospital','puerta','transf']),[r['ej'][4:],r['dados'],r['tipos']])
        print('   cartas que tiran dados',r['dados'],'· de',r['tipos'])
        # ============ 2. la pelea de laboratorio ============
        await ev("DADOS.cfg.bar=Object.assign({},DD_RECOM);DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300)
        t=await ev("MANOD.detalle('cabeza')+'|||'+MANOD.detalle('cafe')")
        chk('al armar la baraja cada carta lo dice',('Mejora con A la cabeza · Fresco.' in t) and ('tiene alguna, tira un dado más' in t) and ('Mejora con Madrugador.' in t) and ('la tiene, al jugarla robas 1 carta' in t) and ('undefined' not in t),t[-600:])
        await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        await ev("""window.lab0=()=>{const A=DADOS._,D=DADOS.D;D.ten=null;D.u.forEach(q=>{q.hp=q.max;q.tmp=0;q.est={};q.muerto=0;q.acc=q.rap=q.base=0;q.roba1=0;q.voz=D.ronda;q.mun=null;q.vacio=0;q._mm=0;q.pifT=0;q.cuch=0;Object.keys(q.cg).forEach(k=>q.cg[k]=q.h.ac.find(a=>a.id===k).cg)});D.z.forEach((z,i)=>{z.f=Object.assign({},DD_Z.find(q=>q.n===z.n),{ras:[],rea:null,jefe:0,du:[],re:[],tipo:'No-muerto'});z.hp=z.max=400;z.est={};z.dist=[2,1,0,2][i];z.vol=0;z.rea=0;z.oc=0;z.ca=12;z.trae=null;z.mk3=0;z.mca=0});D.minas=[];D.minaX=null;D.alam=0;D.alamD=0;D.gua=0;D.guaD=0;D.vig=0;D.vigD=0;D.marca=null;D.luz=null;D.rezo=0;D.caen=[];D.sel=null;D.naves=0;D.navesU=0;D.htl=null;D.mz=[];D.desc=[];D.mano=[]};
window.U=n=>DADOS.D.u.find(q=>q.n===n);
// le pone al soldado lo que trae de la campaña: 'cabeza' la tiene · 'fresco?' carácter todavía sin descubrir
window.trae=(n,L)=>{const u=U(n);u.h=Object.assign({},u.h,{tk:(L||[]).map(x=>{const k=x.replace('?','');return {k,n:DD_MEJN[k][0],t:DD_MEJN[k][1],v:x.endsWith('?')?0:1}})});u.carV=0;u.mjV=null;return u};
window.nadie=()=>DADOS.D.u.forEach(u=>{u.h=Object.assign({},u.h,{tk:null});u.carV=0;u.mjV=null});
window.juega=async(u,c,z,O)=>{const A=DADOS._,D=DADOS.D,a=A.acDe(u,c),no=DADOS.noPuede(u,a);if(no)return no;const v=O&&O.v?U(O.v):u;await A.usa(u,{c},()=>A.enTiro(a)?A.tiro(u,a,z):a.k==='sal'?A.zona(u,a,z.dist):['obus','luz','panico','mina'].includes(a.k)?A.apoyo(u,a,z.dist):A.apoyo(u,a,v));return ''};
// juega una carta sin dibujar: quién, cuál, a qué zombi, d20s, y lo que hay en el montón
window.lab=async(n,k,zi,F,mz,O)=>{const A=DADOS._,D=DADOS.D,u=U(n);A.sim(true);try{D.i=D.ord.indexOf(u.id);lab0();const c=A.copia(k);D.mano=[c];D.mz=(mz||[]).map(x=>A.copia(x));D.mej=0;DADOS.forza(F||[]);const z=D.z[zi],h=D.z.map(z=>z.hp),no=await juega(u,c,z,O);if(no)return {no};return {no:'',da:h[zi]-z.hp,dz:D.z.map((z,i)=>h[i]-z.hp),mano:D.mano.map(c=>c.id),mz:D.mz.length,desc:D.desc.map(c=>c.id),mej:D.mej||0,vigD:D.vigD,guaD:D.guaD,minaX:D.minaX,alamD:D.alamD,cuchD:u.cuchD,caen:D.caen.map(q=>q.a.d),hu:D.u.map(q=>q.max-q.hp)}}finally{A.sim(false);DADOS.forza([])}};
window.prom=async(f,n)=>{let t=0;for(let i=0;i<n;i++)t+=await f();return t/n};
window.dd=(n,k)=>{const A=DADOS._,u=U(n),c=A.copia(k),a=A.acDe(u,c);return [a.d||'',A.mejL(u,c).map(t=>t.k).join(),a.mj||0,a===A.acDe0(u,c)?1:0]};0""")
        # --- quién la mejora
        r=await ev("(()=>{nadie();const o=[dd('Kaminski','cabeza')];trae('Kaminski',['cabeza']);o.push(dd('Kaminski','cabeza'));trae('Kaminski',['cabeza','fresco']);o.push(dd('Kaminski','cabeza'));trae('Kaminski',['pies','halcon']);o.push(dd('Kaminski','cabeza'),dd('Kaminski','vigila'),dd('Kaminski','movil'));return o})()")
        chk('sin nada que la mejore, Tiro a la cabeza tira sus 4d10+4',r[0]==['4d10+4','',0,1],r[0])
        chk('con «A la cabeza» tira 5d10+4, y 6d10+4 si además es Fresco',r[1]==['5d10+4','cabeza',1,0] and r[2]==['6d10+4','cabeza,fresco',2,0],r[1:3])
        chk('una pasiva que no es la suya no le hace nada; Vigilancia mejora con Nervios de acero y Blanco en movimiento con Ojo de halcón (que no tenía efecto propio en dados)',r[3]==['4d10+4','',0,1] and r[4]==['5d10+4','pies',1,0] and r[5][1:3]==['halcon',1] and r[5][0].startswith('3d10'),r[3:])
        r=await ev("(()=>{nadie();trae('Kaminski',['fresco?']);const o=[dd('Kaminski','cabeza')];U('Kaminski').carV=1;o.push(dd('Kaminski','cabeza'));trae('Kaminski',['fresco']);o.push(dd('Kaminski','cabeza'));return o})()")
        chk('el carácter no cuenta mientras sale como «???»: cuenta desde que se descubre, en esa pelea o antes',r[0]==['4d10+4','',0,1] and r[1]==['5d10+4','fresco',1,0] and r[2]==['5d10+4','fresco',1,0],r)
        r=await ev("(()=>{nadie();trae('Kaminski',['buenpulso','linea','madrugador']);trae('Dupree',[]);return [dd('Kaminski','mk2'),dd('Dupree','mk2'),dd('Kaminski','radio'),dd('Kaminski','cafe'),dd('Dupree','cafe'),dd('Sánchez','mk2')]})()")
        chk('una general mejora según quién la juegue: la Granada Mk 2 tira 5d6 con el que tiene Buen pulso y 4d6 con los demás',r[0]==['5d6','buenpulso',1,0] and r[1]==['4d6','',0,1] and r[5]==['4d6','',0,1],r)
        chk('la carta de otro soldado no mejora con lo tuyo (Radio es del Señalero), y la que no tira dados se queda con su tira',r[2][1:]==['',0,1] and r[3]==['','madrugador',0,1] and r[4]==['','',0,1],r[2:5])
        r=await ev("(()=>{nadie();trae('Luján',['vendaje','triage','agradecido','buenojo']);trae('Dupree',['limpia','culatazo','tapon']);trae('El Viejo',['pala','desactivador','alambre2']);trae('Miller',['clave']);return [dd('Luján','cura'),dd('Luján','morf'),dd('Luján','reani'),dd('Dupree','postas'),dd('Dupree','abanico'),dd('Dupree','guardia'),dd('El Viejo','palazo'),dd('El Viejo','mina'),dd('El Viejo','alam'),dd('Miller','fuego')]})()")
        chk('todas las clases de carta con dados ganan el suyo: curar 3d8+6 → 5d8+6 con dos pasivas, morfina, postas, abanico, guardia, palazo, mina, alambre y Pedir fuego',[x[0] for x in r]==['5d8+6','3d10+5','','4d8','3d8+4','5d8+4','4d10+6','6d6','3d6','9d6'] and r[1][2]==2 and r[2][1]=='triage',r)
        # --- el dado de más se tira de verdad
        r=await ev("(async()=>{const f=L=>prom(async()=>{nadie();trae('Kaminski',L);return (await lab('Kaminski','cabeza',1,[15])).da},260);return [await f([]),await f(['cabeza']),await f(['cabeza','fresco'])]})()")
        chk('y se tira de verdad: Tiro a la cabeza hace unos 5.5 más con un dado y unos 11 más con dos',4.2<r[1]-r[0]<6.8 and 9.4<r[2]-r[0]<12.6,[round(x,1) for x in r])
        print('   Tiro a la cabeza, promedio de 260:',[round(x,1) for x in r])
        r=await ev("(async()=>{const f=L=>prom(async()=>{nadie();trae('Dupree',L);return (await lab('Dupree','mk2',1,[1,1,1,1])).da},300);return [await f([]),await f(['buenpulso'])]})()")
        chk('la granada también: unos 3.5 más por zombi con el dado de más',2.4<r[1]-r[0]<4.7,[round(x,1) for x in r])
        # --- la que no tira dados: al jugarla robas 1
        r=await ev("(async()=>{nadie();const a=await lab('Kaminski','cafe',1,[],['mk2','humo','botiq','casco','traz']);trae('Kaminski',['madrugador']);const b=await lab('Kaminski','cafe',1,[],['mk2','humo','botiq','casco','traz']);const c=await lab('Dupree','cafe',1,[],['mk2','humo','botiq','casco','traz']);const d=await lab('Kaminski','cafe',1,[],[]);return [a,b,c,d].map(x=>[x.mano.length,x.mz,x.mej,x.no])})()")
        chk('Café roba 2; con Madrugador roba 3 (las 2 de siempre y 1 por la pasiva); si la juega otro, 2',r[0]==[2,3,0,''] and r[1]==[3,2,1,''] and r[2]==[2,3,0,''],r)
        chk('si no queda nada que robar no truena (lo único que vuelve es el propio Café, del descarte)',r[3][0]<=1 and r[3][1]==0 and r[3][3]=='',r[3])
        r=await ev("(async()=>{nadie();trae('Kaminski',['manosrapidas']);const u=U('Kaminski'),A=DADOS._,c=A.copia('vaciar'),a=A.acDe(u,c),B=u.h.ac.find(q=>q.cg&&q.k==='atq');const x=await lab('Kaminski','vaciar',1,[15,15,15],['mk2','humo']);return [a.d===B.d,a.mj||0,x.mano.length,x.mz,x.mej,x.no]})()")
        chk('Vaciar el cargador no trae dados en su tira: sus 3 tiros quedan igual y, con Manos rápidas, robas 1',r==[True,0,1,1,1,''],r)
        # --- las que tiran sus dados después
        r=await ev("(async()=>{nadie();trae('Kaminski',['contratiro']);trae('Dupree',['tapon']);trae('El Viejo',['desactivador','alambre2']);trae('Miller',['clave']);const o={};o.v=(await lab('Kaminski','vigila',1)).vigD;o.g=(await lab('Dupree','guardia',1)).guaD;o.m=(await lab('El Viejo','mina',1)).minaX;o.a=(await lab('El Viejo','alam',1)).alamD;o.f=(await lab('Miller','fuego',1)).caen;nadie();o.v0=(await lab('Kaminski','vigila',1)).vigD;o.g0=(await lab('Dupree','guardia',1)).guaD;o.m0=(await lab('El Viejo','mina',1)).minaX;o.a0=(await lab('El Viejo','alam',1)).alamD;o.f0=(await lab('Miller','fuego',1)).caen;return o})()")
        chk('Vigilancia, Guardia, Mina, Alambre y Pedir fuego guardan su dado de más para cuando les toque tirar',r['v']=='5d10+4' and r['g']=='5d8+4' and r['m']=={'1':['6d6']} and r['a']=='3d6' and r['f']==['9d6'],r)
        chk('y sin la pasiva guardan los de siempre',r['v0']=='4d10+4' and r['g0']=='4d8+4' and not r['m0'] and not r['a0'] and r['f0']==['8d6'],r)
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,o={};A.sim(true);const pisa=async(pre,n)=>prom(async()=>{lab0();const z=D.z[2];z.dist=0;pre(D,z);const h=z.hp;await A.pisa(z);return h-z.hp},n);
 o.g1=await pisa(D=>{D.gua=U('Dupree').id;D.guaD='5d8+4'},260);o.g0=await pisa(D=>{D.gua=U('Dupree').id},260);
 o.m1=await pisa((D,z)=>{D.minas=[0];D.minaX={0:['6d6']}},260);o.m0=await pisa(D=>{D.minas=[0]},260);
 o.a1=await pisa(D=>{D.alam=1;D.alamD='3d6'},260);o.a0=await pisa(D=>{D.alam=1},260);
 lab0();D.z[2].dist=0;D.minas=[0,0];D.minaX={0:['6d6']};await A.pisa(D.z[2]);o.mx=[D.minas.length,D.minaX[0].length];lab0();D.z[2].dist=0;D.alam=1;D.alamD='3d6';await A.pisa(D.z[2]);o.ax=[D.alam,D.alamD];A.sim(false);return o})()""")
        chk('cuando el zombi llega, la Guardia mejorada tira 5d8+4 (unos 4.5 más), la mina 6d6 (3.5 más) y el alambre 3d6 (3.5 más)',3.2<r['g1']-r['g0']<5.8 and 2.3<r['m1']-r['m0']<4.7 and 2.4<r['a1']-r['a0']<4.6,[round(r[k],1) for k in ('g0','g1','m0','m1','a0','a1')])
        chk('la mina mejorada se gasta una sola vez (la otra mina de esa zona sigue normal) y el alambre deja de contar cuando se acaba',r['mx']==[1,0] and r['ax']==[0,0],[r['mx'],r['ax']])
        s=open('/home/claude/mazo/dados.js',encoding='utf8').read()
        chk('Vigilancia, Cuchara suelta y Sóplale también tiran lo que guardaron',("tira(D.vigD||'4d10+4')" in s) and ("mas(u.cuchD||'2d6')" in s) and ("tira(a.d||'1d8')" in s) and ("u.cuchD=a.d" in s))
        # ============ 3. en pantalla ============
        await ev("""(()=>{const D=DADOS.D,A=DADOS._;A.sim(false);lab0();nadie();const u=trae('Kaminski',['cabeza','madrugador','linea','fresco?']);trae('Dupree',['madrugador']);D.i=D.ord.indexOf(u.id);D.z.forEach(z=>{z.hp=z.max=z.f.pg});D.mano=['cabeza','cafe','mk2','radio','vigila'].map(k=>A.copia(k));D.mz=['humo','mk2','botiq'].map(k=>A.copia(k));DADOS.pinta()})()""");await w(800)
        await g.screenshot(path='/tmp/t433-mano.png')
        DOM="[...document.querySelectorAll('.mn .ddA')].map(e=>[e.querySelector('b').innerText.replace(/\\n/g,' '),e.classList.contains('mej')?1:0,e.querySelector('span').innerText,(e.querySelector('.mjT')||{}).innerText||''])"
        r=await ev(DOM)
        chk('en el turno de Kaminski: Tiro a la cabeza sale con filo dorado, «+1 DADO» y su tira ya dice 5d10+4; Café, con «+1 CARTA»',r[0]==['Tiro a la cabeza',1,'5d10+4','+1 DADO'] and r[1][1:]==[1,'ROBA 2','+1 CARTA'],r)
        chk('las demás salen como siempre: la granada 4d6, Vigilancia 4d10+4 y Radio (del Señalero) sin filo aunque Kaminski tuviera Línea abierta',r[2][1:]==[0,'4d6',''] and r[3][1]==0 and r[3][3]=='' and r[4][1:]==[0,'4d10+4',''],r)
        col=await ev("(()=>{const e=document.querySelectorAll('.mn .ddA'),a=getComputedStyle(e[0]),b=getComputedStyle(e[2]);return [a.borderTopColor,b.borderTopColor,getComputedStyle(e[0].querySelector('span')).backgroundImage===getComputedStyle(e[2].querySelector('span')).backgroundImage]})()")
        chk('el filo es dorado de verdad: el borde y la tira cambian de color',col[0]=='rgb(240, 198, 78)' and col[1]!=col[0] and col[2] is False,col)
        await g.locator('.mn .ddA').nth(0).click();await w(400);await g.screenshot(path='/tmp/t433-sel.png')
        t=await ev("[(document.querySelector('.dx .mj')||{}).innerText||'',(document.querySelector('.dx .mj')||{}).className||'',(document.querySelector('.dx .da')||{}).innerText||'']")
        chk('al escogerla, la explicación dice con qué mejora y que Kaminski lo tiene; y el daño ya sale con el dado de más',('Mejora con A la cabeza · Fresco' in t[0]) and ('Kaminski tiene A la cabeza: tira un dado más' in t[0]) and ('si' in t[1].split()) and t[2].startswith('5d10+4'),t)
        await g.locator('.mn .ddA').nth(0).click();await w(200);await g.locator('.mn .ddA').nth(2).click();await w(350)
        t=await ev("[(document.querySelector('.dx .mj')||{}).innerText||'',(document.querySelector('.dx .mj')||{}).className||'']")
        chk('y la que hoy no mejora dice qué le falta al que la juega',('Mejora con Buen pulso' in t[0]) and ('si el que la juega la tiene, tira un dado más' in t[0]) and ('si' not in t[1].split()),t)
        await g.locator('.mn .ddA').nth(2).click();await w(200)
        # el turno pasa a Dupree: la general cambia de dueño
        await ev("(()=>{const D=DADOS.D,u=U('Dupree');D.i=D.ord.indexOf(u.id);D.sel=null;DADOS.pinta()})()");await w(500);r=await ev(DOM)
        chk('en el turno de Dupree, que solo tiene Madrugador: Café sigue dorada y Tiro a la cabeza ya no (no es suya), con su tira otra vez en 4d10+4',r[0][1:]==[0,'4d10+4',''] and r[1][1:]==[1,'ROBA 2','+1 CARTA'] and r[2][1]==0,r)
        await ev("(()=>{const D=DADOS.D,u=U('Miller');D.i=D.ord.indexOf(u.id);D.sel=null;DADOS.pinta()})()");await w(500);r=await ev(DOM)
        chk('y en el de uno que no trae nada, ninguna',all(x[1]==0 and x[3]=='' for x in r),r)
        # jugarla de verdad: el letrero, el registro (una sola vez) y la carta de más
        await ev("(()=>{const D=DADOS.D,u=U('Kaminski');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;D.sel=null;D.mano=['cabeza','cabeza','cafe'].map(k=>DADOS._.copia(k));D.log.length=0;D.mej=0;DADOS.pinta();window._fl=[];const O=new MutationObserver(L=>L.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType===1&&n.textContent&&/DADO|CARTA/.test(n.textContent)&&n.textContent.length<40)window._fl.push(n.textContent)})));O.observe(document.querySelector('#dd'),{childList:true,subtree:true});0})()");await w(400)
        for i in range(2):
            await ev("(async()=>{const D=DADOS.D,u=U('Kaminski');u.acc=0;DADOS.forza([15]);window._fin=0;await juega(u,D.mano.find(c=>c.id==='cabeza'),D.z[1]);window._fin=1})()")
            for _ in range(200):
                await w(60)
                if await ev("!!window._fin&&!DADOS.ocup"):break
        await ev("(async()=>{const D=DADOS.D,u=U('Kaminski');u.rap=0;u.acc=0;window._fin=0;await juega(u,D.mano.find(c=>c.id==='cafe'),D.z[1]);window._fin=1})()")
        for _ in range(200):
            await w(60)
            if await ev("!!window._fin&&!DADOS.ocup"):break
        await w(300);await g.screenshot(path='/tmp/t433-jugada.png')
        r=await ev("({log:DADOS.D.log.map(l=>l[0]),mej:DADOS.D.mej,fl:window._fl,mano:DADOS.D.mano.map(c=>c.id)})")
        n1=[l for l in r['log'] if 'A la cabeza: «Tiro a la cabeza» tira un dado más' in l];n2=[l for l in r['log'] if 'Madrugador: «Café» te deja robar 1 carta' in l]
        chk('al jugarla el registro lo dice una sola vez por carta: «Kaminski · A la cabeza: «Tiro a la cabeza» tira un dado más»',len(n1)==1 and n1[0].startswith('Kaminski · ') and len(n2)==1 and r['mej']==3,[r['log'][-8:],r['mej']])
        chk('y en la mesa sale el letrero: «+1 DADO» cada vez, y «MADRUGADOR: +1 CARTA» con las 3 cartas en la mano',sum(1 for x in r['fl'] if x=='+1 DADO')>=2 and any(x=='MADRUGADOR: +1 CARTA' for x in r['fl']) and len(r['mano'])==3,[r['fl'],r['mano']])
        # el carácter que se descubre a media pelea
        await ev("(()=>{const D=DADOS.D,u=U('Kaminski');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.carV=0;D.sel=null;D.mano=['cabeza'].map(k=>DADOS._.copia(k));DADOS.pinta()})()");await w(400);a=await ev(DOM)
        await ev("(()=>{U('Kaminski').carV=1;DADOS.pinta()})()");await w(400);b2=await ev(DOM)
        chk('Fresco sin descubrir no cuenta (5d10+4, «+1 DADO»); en cuanto se descubre, la misma carta pasa a 6d10+4 y «+2 DADOS»',a[0][1:]==[1,'5d10+4','+1 DADO'] and b2[0][1:]==[1,'6d10+4','+2 DADOS'],[a,b2])
        # las reglas
        await ev("(()=>{DADOS.D.sel=null;DADOS.pinta()})()");await g.click('[data-dd="reg"]');await w(500)
        t=await ev("(document.querySelector('#dd .ddS')||document.querySelector('#dd')).innerText");chk('las reglas de la pelea lo explican: «Cartas con filo dorado»',('Cartas con filo dorado.' in t) and ('tira uno más del mismo tamaño' in t) and ('al jugarla robas 1 carta' in t),t[-400:])
        await ev("document.querySelector('[data-dd=cierra]')?.click()");await w(200)
        # ============ 4. peleas enteras con el bot ============
        r=await ev("(async()=>{const b=Object.assign({},DD_RECOM);let n=0,g=0,er='';for(let i=0;i<24;i++){try{const x=await DADOS.simula(i%2?['Caminante','Rezagado','Perro infectado','Soldado infectado','Bruto']:['Oficial infectado','Saqueador infectado','Caminante','Portador'],b);n++;if(x&&x.fin==='gana')g++}catch(e){er=String(e.stack||e).slice(0,300);break}}return [n,g,er]})()")
        chk('24 peleas simuladas terminan sin error',r[0]==24 and not r[2],r);print('   ganadas',r[1],'de 24')
        await ev("DADOS.cierra&&DADOS.cierra()");await w(200)
        # ============ 5. la campaña ============
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0;CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await w(300)
        chk('versión 0.99.153 o posterior',await ev("CAMP.VERSION")>='0.99.153')
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(x=>x.nom==='Kaminski'),o={};s.pr=['cabeza','untiro','pies'];s.car='fresco';s.carV=0;const T=g=>{s.rg=g;return CAMP.ddTk(s).map(t=>t.k+':'+t.t+(t.v?'':'?')).join(' ')};
 o.E=T('E');o.D=T('D');o.C=T('C');o.B=T('B');o.A=T('A');o.S=T('S');s.carV=1;o.A1=T('A');o.n=CAMP.ddTk(s).map(t=>t.n);const h=CAMP.ddSold(s);o.h=h.tk.map(t=>t.k);o.hero=!!CAMP.ddHeroe;o.pr=h.pr.map(p=>p.k);return o})()""")
        chk('lo que el soldado lleva a la pelea: su carácter siempre; sus pasivas de rango conforme se abren (1 en rango C, 2 en B, 3 en A y S)',r['E']=='fresco:n?' and r['D']=='fresco:n?' and r['C']=='cabeza:p fresco:n?' and r['B']=='cabeza:p untiro:p fresco:n?' and r['A']=='cabeza:p untiro:p pies:p fresco:n?' and r['S']==r['A'],r)
        chk('el carácter viaja marcado como descubierto o no, y con su nombre',r['A1']=='cabeza:p untiro:p pies:p fresco:n' and r['n']==['A la cabeza','Un tiro, una baja','Nervios de acero','Fresco'] and r['h']==['cabeza','untiro','pies','fresco'],r)
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(x=>x.nom==='Kaminski');s.rg='A';s.carV=1;const o={};o.de=['d_cabeza','d_ejec','d_vigila','d_cafe','d_radio','d_palazo','granada'].map(k=>{const r=CAMP.ddMejDe(k);return r?[r.s.nom,r.t.k]:null});o.tx=CAMP.ddMejTx('d_cabeza','span');o.tx0=CAMP.ddMejTx('d_cafe','span')+CAMP.ddMejTx('granada');o.z=CAMP.ddMejZoom('d_cabeza');o.z2=CAMP.ddMejZoom('d_cafe');o.z3=CAMP.ddMejZoom('granada');
 s.carV=0;s.rg='D';o.de2=CAMP.ddMejDe('d_cabeza');s.rg='A';s.carV=1;s.caido=1;o.de3=CAMP.ddMejDe('d_cabeza');s.caido=0;return o})()""")
        chk('la campaña sabe quién de tu pelotón mejora cada carta: Kaminski con Tiro a la cabeza, Ejecutar y Vigilancia; nadie con Café ni con las cartas de otro',r['de'][:3]==[['Kaminski','cabeza'],['Kaminski','untiro'],['Kaminski','pies']] and r['de'][3:5]==[None,None] and r['de'][6] is None and (r['de'][5] is None or r['de'][5][0]=='El Viejo'),r['de'])   # El Viejo llega con rango C: si su primera pasiva es Pala afilada, él sí mejora el Palazo
        chk('el letrero dorado del premio y de la tienda: «✦ Kaminski la mejora: A la cabeza»; sin soldado que la mejore no sale',('cvT full' in r['tx']) and ('✦ Kaminski la mejora: A la cabeza' in r['tx']) and r['tx0']=='',[r['tx'],r['tx0']])
        chk('la carta en grande dice con qué mejora, qué gana y quién lo tiene',('Mejora con A la cabeza · Fresco.' in r['z']) and ('tiene alguna, tira un dado más' in r['z']) and ('✦ Kaminski tiene A la cabeza.' in r['z']) and ('Mejora con Madrugador.' in r['z2']) and ('al jugarla robas 1 carta' in r['z2']) and ('✦' not in r['z2']) and r['z3']=='',r)
        chk('si todavía no abre la pasiva, si su carácter sigue en «???» o si el soldado cayó, el letrero no sale',r['de2'] is None and r['de3'] is None,[r['de2'],r['de3']])
        # la tienda
        await ev("(()=>{const P=CAMP.P;P.fuera=false;P.rac=30;P.tienda=null;CAMP.pintar()})()");await w(500);await g.click('[data-a=\"tienda\"]');await w(900)
        await ev("(()=>{const Tn=CAMP.P.tienda;Tn.k='d_cabeza';Tn.k2='d_cafe';Tn.ya={};CAMP.pintar()})()");await w(600);await g.screenshot(path='/tmp/t433-tienda.png')
        t=await ev("[...document.querySelectorAll('.intd .opB[data-a=tCompra]')].slice(0,2).map(e=>e.innerText.replace(/\\s+/g,' '))")
        chk('con el Intendente, la carta que un soldado tuyo mejora lo dice; la otra no',len(t)==2 and ('Tiro a la cabeza' in t[0]) and ('✦ Kaminski la mejora: A la cabeza' in t[0]) and ('✦' not in t[1]),t)
        await ev("document.querySelector('.intX')?.click()");await w(300)
        # una pelea de campaña con todos en rango A: las cartas mejoradas sí se juegan
        r=await ev("""(async()=>{const P=CAMP.P;P.plantel.forEach(s=>{s.rg='A';s.carV=1});P.stats.ddMej=0;P.fuera=true;let n=0,er='';for(const nd of P.mapa.N.filter(x=>x.t==='combate').slice(0,3)){try{CAMP.turbo=true;await CAMP.prepararPelea(nd,'combate',false);await CAMP.empezar();n++}catch(e){er=String(e.stack||e).slice(0,300);break}if(!CAMP.P||CAMP.P.fin)break}
 return {n,er,mej:CAMP.P&&CAMP.P.stats.ddMej,tk:CAMP.P?CAMP.P.plantel.map(s=>CAMP.ddTk(s).length):[]}})()""")
        for _ in range(100):
            await w(100)
            if await ev("!CAMP.C||CAMP.fase!=='pelea'"):break
        chk('peleas de campaña con el pelotón en rango A: se juegan completas y las cartas mejoradas cuentan',r['n']>=1 and not r['er'] and (r['mej'] or 0)>0,r);print('   cartas mejoradas jugadas en',r['n'],'peleas:',r['mej'],'· lo que trae cada uno',r['tk'])
        chk('sin errores de JavaScript',not E,E)
        await b.close()
    print('t433: %d OK %d MAL'%(OK,MAL))
asyncio.run(main())
