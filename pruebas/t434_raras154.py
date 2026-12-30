# v0.99.154 · PUNTO 3: LAS 8 RARAS DE FAMILIA (Raúl, 25-dic 20:34 «no pueden no tener cartas propias de familia»; 20:58, los 8 dibujos).
# Documento «NMD 1944 · Raras de familia»: Primer disparo, Bala con su nombre, Me la debes, Dos por uno, Campo minado, El foso, Barrera de fuego y Canal abierto.
import asyncio,json,os
from playwright.async_api import async_playwright
from PIL import Image
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
M='/home/claude/mazo/';N8=['primer','nombre','debes','dosporuno','minado','foso','barrera','canal']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.cfg.L=['Oficial infectado','Caminante','Bruto','Rezagado'];DADOS.pinta();0")
        # ============ 1. las cartas ============
        r=await ev("(N=>({n:Object.keys(DD_CARTAS).length,fam:DD_FAM.map(f=>DD_DE(f).length),falta:N.filter(k=>!DD_CARTAS[k]),c:N.map(k=>{const c=DD_CARTAS[k];return [c.n,c.de,c.r?'R':'A',c.d||'',c.k,DD_ORI[k],DD_RAREZA(k)[1],DD_TOPE(c),DD_MEJ_TX(k)]}),mal:N.filter(k=>/undefined|NaN/.test(MANOD.naipe(DD_CARTAS[k]))||!MANOD.naipe(DD_CARTAS[k]).match(/<span[^>]*>(?:<s [^>]*>)?([^<]+)</)),tira:N.map(k=>MANOD.naipe(DD_CARTAS[k]).match(/<span[^>]*>(?:<s [^>]*>)?([^<]+)</)[1]),nom:new Set(Object.values(DD_CARTAS).map(c=>c.n)).size,cb:[DD_COMBO.filter(c=>!DD_CARTAS[c[0]]||!DD_CARTAS[c[1]]).length,DD_COMBO.length,new Set(DD_COMBO.map(c=>c.slice(0,2).sort().join())).size,N.filter(k=>!DD_LAZOS(k).length)]}))(%s)"%json.dumps(N8))
        chk('las 8 raras de familia siguen ahí (2 de Tirador, 2 de Escopetero, 2 de Zapador y 2 de Señalero); con la v0.99.159 ya son 181 cartas',r['n']==181 and r['fam']==[17,17,17,16,22,44] and r['falta']==[] and r['nom']==181,[r['n'],r['fam'],r['falta']])
        E8=[['Primer disparo','Kaminski','A','3d10+4','atq','M','Rara',1,'A la cabeza · Fresco'],['Bala con su nombre','Kaminski','R','','nombre','M','Rara',1,'Un tiro, una baja'],['Me la debes','Dupree','A','4d8+4','atq','M','Rara',1,'Me la debes'],['Dos por uno','Dupree','A','3d8+4','atq','M','Rara',1,'Limpia trincheras'],
            ['Campo minado','El Viejo','A','4d6','minado','M','Rara',1,'Desactivador'],['El foso','El Viejo','A','','foso','M','Rara',1,'Segundo alambre'],['Barrera de fuego','Miller','A','5d6','barrera','M','Rara',1,'Clave · Línea abierta'],['Canal abierto','Miller','R','','canal','M','Rara',1,'Línea abierta']]
        chk('como en el documento: de quién son, acción o rápida, sus dados, raras (salen de élites y eventos), una sola copia por baraja y con qué mejoran',r['c']==E8,[x for x,y in zip(r['c'],E8) if x!=y])
        chk('todas con su tira y sin textos rotos',r['mal']==[] and r['tira']==['3d10+4','NO FALLA','4d8+4','3d8+4','4d6','DES 14 O CAE','5d6','ESCOGES CARTA'],[r['mal'],r['tira']])
        chk('sus combos: ninguno apunta a una carta que no existe, ninguno repetido, y las 8 tienen al menos uno',r['cb'][0]==0 and r['cb'][1]==r['cb'][2] and r['cb'][3]==[],r['cb'])
        r=await ev("Promise.all(%s.map(k=>new Promise(s=>{const i=new Image();i.onload=()=>s(i.naturalWidth===1320&&i.naturalHeight===600?0:k+' '+i.naturalWidth);i.onerror=()=>s(k);i.src='c-'+DD_CARTAS[k].img+'.jpg'}))).then(L=>L.filter(Boolean))"%json.dumps(N8))
        chk('las 8 con el dibujo de Raúl, recortado a 1320×600, y el original guardado',r==[] and all(os.path.exists(M+'_originales/raras25/cd-%s.jpg'%k) and Image.open(M+'c-d-%s.jpg'%k).size==(1320,600) for k in N8),r)
        # ============ 2. la pelea de laboratorio ============
        await ev("DADOS.cfg.bar=Object.assign({},DD_RECOM);DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        await ev("""window.lab0=()=>{const A=DADOS._,D=DADOS.D;D.ten=null;D.u.forEach(q=>{q.hp=q.max;q.tmp=0;q.est={};q.muerto=0;q.acc=q.rap=q.base=0;q.roba1=0;q.voz=D.ronda;q.mun=null;q.vacio=0;q._mm=0;q.pifT=0;q.cuch=0;q.nomb=0;q.debe=null;q.oculto=0;Object.keys(q.cg).forEach(k=>q.cg[k]=q.h.ac.find(a=>a.id===k).cg)});D.z.forEach((z,i)=>{z.f=Object.assign({},DD_Z.find(q=>q.n===z.n),{ras:[],rea:null,jefe:0,du:[],re:[],tipo:'No-muerto'});z.hp=z.max=400;z.est={};z.dist=[2,1,0,2][i];z.vol=0;z.rea=0;z.oc=0;z.ca=12;z.trae=null;z.mk3=0;z.mca=0;z.av=0});D.minas=[];D.minaX=null;D.alam=0;D.alamD=0;D.gua=0;D.vig=0;D.marca=null;D.luz=null;D.rezo=0;D.caen=[];D.sel=null;D.naves=0;D.navesU=0;D.htl=null;D.foso=0;D.ultP=0;D.cort=0;D.mz=[];D.desc=[];D.mano=[]};
window.U=n=>DADOS.D.u.find(q=>q.n===n);
window.trae=(n,L)=>{const u=U(n);u.h=Object.assign({},u.h,{tk:(L||[]).map(k=>({k,n:DD_MEJN[k][0],t:DD_MEJN[k][1],v:1}))});u.carV=0;u.mjV=null;return u};
window.nadie=()=>DADOS.D.u.forEach(u=>{u.h=Object.assign({},u.h,{tk:null,pr:null});u.carV=0;u.mjV=null});
window.juega=async(u,c,z,O)=>{const A=DADOS._,D=DADOS.D,a=A.acDe(u,c),no=DADOS.noPuede(u,a);if(no)return no;await A.usa(u,{c},()=>A.enTiro(a)?A.tiro(u,a,z):a.k==='nombre'?A.apoyo(u,a,z):a.k==='canal'?A.apoyo(u,a,O.L):A.apoyo(u,a,u));return ''};
// juega una carta sin dibujar: quién, cuál, a qué zombi, d20s, y un arreglo antes
window.lab=async(n,k,zi,F,o,O)=>{const A=DADOS._,D=DADOS.D,u=U(n);A.sim(true);try{D.i=D.ord.indexOf(u.id);lab0();const c=A.copia(k);D.mano=[c];if(o)o(D,u,c);if(O&&O.L)O=Object.assign({},O,{L:O.L(D)});DADOS.forza(F||[]);const z=D.z[zi],h=D.z.map(z=>z.hp),L0=D.log.length,no=await juega(u,c,z,O);if(no)return {no};return {no:'',da:h[zi]-z.hp,dz:D.z.map((z,i)=>h[i]-z.hp),mano:D.mano.map(c=>c.id),mz:D.mz.map(c=>c.id),nomb:u.nomb,minas:D.minas.slice().sort(),minaX:D.minaX,foso:D.foso,caen:D.caen.map(q=>[q.q,q.a.d,q.de===u.id?1:0]),rap:u.rap,acc:u.acc,log:D.log.slice(L0).map(l=>l[0])}}finally{A.sim(false);DADOS.forza([])}};
window.prom=async(f,n)=>{let t=0;for(let i=0;i<n;i++)t+=await f();return t/n};0""")
        L=lambda *a:ev("a=>lab(a[0],a[1],a[2],a[3],a[4]?eval(a[4]):null,a[5]?eval('('+a[5]+')'):null)",list(a)+[None]*(6-len(a)))
        await ev("nadie()")
        # --- Primer disparo
        r=await ev("(async()=>{const f=o=>prom(async()=>(await lab('Kaminski','primer',1,[15],o)).da,260);return [await f(null),await f(D=>{D.z[1].hp=399})]})()")
        chk('Primer disparo: contra uno con la vida completa hace +2d10 (unos 11 más); contra uno ya herido, sus 3d10+4',9.3<r[0]-r[1]<12.7 and 18.5<r[1]<23.5,[round(x,1) for x in r])
        print('   Primer disparo, promedio de 260: vida completa',round(r[0],1),'· herido',round(r[1],1))
        # --- Bala con su nombre
        r=await L('Kaminski','nombre',1)
        chk('Bala con su nombre es rápida y a un enemigo: queda apuntada a ese',r['no']=='' and r['rap']==1 and r['acc']==0 and r['nomb'] and any('no falla' in l for l in r['log']),r)
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,u=U('Kaminski'),o={};A.sim(true);lab0();D.i=D.ord.indexOf(u.id);const z=D.z[1],y=D.z[3],B=u.h.ac[0],K=u.h.ac.find(a=>a.t!=='bala');u.nomb=z.id;o.p=[DADOS.probab(u,B,z),DADOS.probab(u,B,y)<100,K?DADOS.probab(u,K,z)<100:null];
 DADOS.forza([2]);let h=y.hp;await A.ataca(u,B,y);o.otro=[h-y.hp,u.nomb===z.id];u.acc=0;DADOS.forza([2]);h=z.hp;await A.ataca(u,B,z);o.suyo=[h-z.hp>0,u.nomb];u.acc=0;DADOS.forza([2]);h=z.hp;await A.ataca(u,B,z);o.luego=h-z.hp;
 lab0();u.nomb=z.id;DADOS.forza([1]);h=z.hp;await A.ataca(u,B,z);o.pif=[h-z.hp>0,u.hp===u.max,U('Dupree').hp===U('Dupree').max];
 lab0();u.nomb=z.id;u.acc=0;const c=A.copia('ejec');D.mano=[c];z.hp=150;DADOS.forza([2]);h=z.hp;await juega(u,c,z);o.ejec=[h-z.hp>=6,D.log.slice(-3).map(l=>l[0]).join(' | ')];
 lab0();u.nomb=z.id;o.no=DADOS.noPuede(u,A.acDe(u,A.copia('nombre')));z.hp=0;o.no2=DADOS.noPuede(u,A.acDe(u,A.copia('nombre')));A.sim(false);DADOS.forza([]);return o})()""")
        chk('con la bala apuntada, el tiro contra ese sale al 100 %; contra otro no',r['p'][0]==100 and r['p'][1],r['p'])
        chk('un tiro a otro enemigo falla como siempre y no la gasta',r['otro']==[0,True],r['otro'])
        chk('el tiro contra el suyo pega aunque el d20 saliera 2, y la bala se gasta: el siguiente ya puede fallar',r['suyo'][0] and not r['suyo'][1] and r['luego']==0,[r['suyo'],r['luego']])
        chk('ni con un 1 natural hay pifia en ese tiro',r['pif']==[True,True,True],r['pif'])
        chk('el combo con Ejecutar: los 6d10 no fallan, y el registro dice por qué',r['ejec'][0] and ('la bala tenía su nombre, no falla' in r['ejec'][1]),r['ejec'])
        chk('no deja apuntar otra mientras la primera no se use; si ese enemigo muere, sí',r['no']=='Ya trae una bala con nombre.' and not r['no2'],[r['no'],r['no2']])
        # --- Me la debes
        r=await ev("(async()=>{const f=o=>prom(async()=>(await lab('Dupree','debes',1,[15,15],o)).da,260);return [await f(D=>{D.ultP=D.z[1].id}),await f(D=>{D.ultP=D.z[2].id}),await f(null)]})()")
        chk('Me la debes: contra el último que le pegó a uno de los tuyos hace +2d8 (unos 9 más); contra otro, sus 4d8+4',7.4<r[0]-r[1]<10.6 and abs(r[1]-r[2])<1.6,[round(x,1) for x in r])
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,o={};A.sim(true);lab0();const z=D.z[2],v=U('Miller');DADOS.forza([19]);await A.pega(z,z.f.atq[0],{u:v});o.pega=[D.ultP===z.id,v.hp<v.max];lab0();D.ultP=0;await A.hiereU(U('Luján'),3,'golpe',D.z[1]);o.esp=D.ultP===D.z[1].id;lab0();await A.hiereU(U('Luján'),3,'sangre');o.solo=D.ultP;A.sim(false);DADOS.forza([]);return o})()""")
        chk('el juego apunta quién fue el último enemigo que le hizo daño a uno de los tuyos (con golpe o con especial); el daño sin dueño no cuenta',r['pega']==[True,True] and r['esp'] and not r['solo'],r)
        r=await ev("(()=>{const A=DADOS._,D=DADOS.D,u=U('Dupree');lab0();return ['debes','dosporuno'].map(k=>{const a=A.acDe(u,A.copia(k));return [A.llega(a,D.z[2]),A.llega(a,D.z[1]),A.llega(a,D.z[0])]})})()")
        chk('Me la debes y Dos por uno llegan CERCA y EN MEDIO; de lejos no',r==[[True,True,False],[True,True,False]],r)
        # --- Dos por uno
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,o={};const una=async(pre)=>{const x=await lab('Dupree','dosporuno',1,[15,15],pre);return x};
 let x=await una(D=>{D.z[1].hp=5;D.z[3].dist=1;D.z[3].hp=300;D.z[0].dist=1;D.z[0].hp=120});const m=x.log.join(' | ').match(/los (\\d+) que sobran le pegan a ([^.]+)\\./);o.sobra=[x.dz[1],x.dz[0],x.dz[3],m?+m[1]:-1,m?m[2]:''];
 x=await una(D=>{D.z[1].hp=5});o.solo=[x.dz[1],x.dz[0],x.dz[2],x.dz[3],x.log.some(l=>/sobran/.test(l))];
 x=await una(D=>{D.z[3].dist=1});o.vive=[x.dz[1]>0,x.dz[3]];
 x=await una((D,u)=>{D.z[1].hp=5;D.z[0].dist=1;D.z[0].hp=120;u.h=Object.assign({},u.h,{pr:[{k:'limpia',n:'Limpia trincheras',x:'',nv:1}]})});const m2=x.log.join(' | ').match(/los (\\d+) que sobran/);o.pas=[x.dz[0],m2?+m2[1]:-1];nadie();return o})()""")
        chk('Dos por uno: si lo mata, lo que sobra le pega completo a otro de su zona, al más débil',r['sobra'][0]==5 and r['sobra'][3]>0 and r['sobra'][1]==r['sobra'][3] and r['sobra'][2]==0 and r['sobra'][4]=='Oficial infectado' or (r['sobra'][0]==5 and r['sobra'][3]>0 and r['sobra'][1]==r['sobra'][3] and r['sobra'][2]==0),r['sobra'])
        chk('si no hay otro en su zona no pasa nada, y si no lo mata tampoco',r['solo'][0]==5 and r['solo'][1:4]==[0,0,0] and not r['solo'][4] and r['vive']==[True,0],[r['solo'],r['vive']])
        chk('con la pasiva Limpia trincheras lo que sobra se cobra una sola vez',r['pas'][1]>0 and r['pas'][0]==r['pas'][1],r['pas'])
        # --- Campo minado
        r=await L('El Viejo','minado',1)
        chk('Campo minado entierra 3 minas de una vez, una en cada zona, de 4d6',r['no']=='' and r['minas']==[0,1,2] and r['minaX']=={'0':['4d6'],'1':['4d6'],'2':['4d6']} and r['acc']==1,r)
        r=await ev("(async()=>{nadie();trae('El Viejo',['desactivador']);const x=await lab('El Viejo','minado',1);nadie();return x.minaX})()")
        chk('con Desactivador las tres son de 5d6',r=={'0':['5d6'],'1':['5d6'],'2':['5d6']},r)
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D;A.sim(true);const f=(q,d)=>prom(async()=>{lab0();const z=D.z[2];z.dist=q;D.minas=[q];if(d)D.minaX={[q]:[d]};const h=z.hp;await A.pisa(z);return h-z.hp},240);const o=[await f(0,'4d6'),await f(1,'4d6'),await f(2,'4d6'),await f(1,null)];A.sim(false);return o})()""")
        chk('y cada una pega sus 4d6 (unos 14) en la zona donde está, también LEJOS; la mina suelta de siempre sigue en 5d6',all(12.6<x<15.4 for x in r[:3]) and 16<r[3]<19,[round(x,1) for x in r])
        # --- El foso
        r=await L('El Viejo','foso',1)
        chk('El foso queda abierto 3 rondas, y mientras siga abierto no se puede abrir otro',r['no']=='' and r['foso']==3 and r['acc']==1,r)
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,o={};A.sim(true);
 lab0();D.foso=3;let z=D.z[0];z.dist=1;DADOS.forza([1]);await A.pisa(z);o.cae=[!!z.est.tum,!!z.est.foso,!!z.est.ator];
 lab0();D.foso=3;z=D.z[0];z.dist=1;DADOS.forza([20]);await A.pisa(z);o.libra=[!!z.est.tum,!!z.est.foso];
 lab0();D.foso=0;z=D.z[0];z.dist=1;DADOS.forza([1]);await A.pisa(z);o.sin=!!z.est.tum;
 lab0();D.foso=3;z=D.z[0];z.dist=0;DADOS.forza([1]);await A.pisa(z);o.cerca=!!z.est.tum;lab0();D.foso=3;z=D.z[0];z.dist=2;DADOS.forza([1]);await A.pisa(z);o.lejos=!!z.est.tum;
 lab0();D.foso=3;z=D.z[0];z.dist=1;z.f.ras=['etereo'];DADOS.forza([1]);await A.pisa(z);o.eter=!!z.est.tum;
 // en su propio turno: venía de LEJOS, avanza a EN MEDIO, cae y ya no hace nada más
 lab0();D.foso=3;z=D.z[1];z.dist=2;D.z[2].dist=2;D.i=D.ord.indexOf(z.id);const hp=D.u.map(u=>u.hp);DADOS.forza([1,19,19,19]);await A.turnoZ(z);o.turno=[z.dist,!!z.est.tum,!!z.est.perd,D.u.every((u,i)=>u.hp===hp[i])];
 // empujado al foso en el turno de un soldado: pierde su siguiente turno
 lab0();D.foso=3;z=D.z[2];z.dist=1;z.est.tum=1;z.est.foso=1;D.i=D.ord.indexOf(z.id);const hp2=D.u.map(u=>u.hp);DADOS.forza([19,19,19]);await A.turnoZ(z);o.sig=[!!z.est.foso,!!z.est.perd,D.u.every((u,i)=>u.hp===hp2[i]),D.log.slice(-2).map(l=>l[0]).join(' | ')];
 lab0();D.foso=3;o.no=DADOS.noPuede(U('El Viejo'),A.acDe(U('El Viejo'),A.copia('foso')));A.sim(false);DADOS.forza([]);return o})()""")
        chk('el que entra EN MEDIO tira DES contra 14: si falla cae tumbado; si la saca, lo libra',r['cae'][0] and r['libra']==[False,False],[r['cae'],r['libra']])
        chk('solo EN MEDIO y solo con el foso abierto: ni CERCA ni LEJOS, ni cuando ya se cerró; a un etéreo no lo detiene',not r['sin'] and not r['cerca'] and not r['lejos'] and not r['eter'],r)
        chk('si cae avanzando en su turno, se queda EN MEDIO, tumbado, y pierde ese turno: no le pega a nadie',r['turno']==[1,True,True,True],r['turno'])
        chk('si lo empujaste al foso en tu turno, pierde su siguiente turno («sale del foso»)',r['cae'][1] and not r['cae'][2] and r['sig'][:3]==[False,True,True] and ('sale del foso' in r['sig'][3]),[r['cae'],r['sig']])
        chk('mientras siga abierto no se puede abrir otro',r['no']=='El foso sigue abierto.',r['no'])
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D;A.sim(true);lab0();D.z.forEach(z=>{z.dist=2;z.f.vel=0;z.f.atq=z.f.atq.map(a=>Object.assign({},a,{al:0}));z.f.hab=[];z.cg=[]});D.foso=3;const o=[[D.ronda,D.foso]];for(let i=0;i<80&&D.foso>0;i++){const r0=D.ronda;await A.pasa();if(!DADOS.D)break;if(D.ronda!==r0)o.push([D.ronda,D.foso])}A.sim(false);return o.map(x=>x[1])})()""")
        chk('y se cierra solo: cada ronda nueva le quita una, 3 → 2 → 1 → cerrado',r==[3,2,1,0],r)
        # --- Barrera de fuego
        r=await L('Miller','barrera',1)
        chk('Barrera de fuego deja pedido un obús de 5d6 en cada zona, a nombre de Miller',r['no']=='' and sorted(r['caen'])==[[0,'5d6',1],[1,'5d6',1],[2,'5d6',1]] and r['acc']==1 and r['dz']==[0,0,0,0],r)
        r=await ev("(async()=>{nadie();trae('Miller',['clave','linea']);const x=await lab('Miller','barrera',1);nadie();return x.caen.map(q=>q[1])})()")
        chk('con Clave y Línea abierta son de 7d6',r==['7d6','7d6','7d6'],r)
        r=await ev("""(async()=>{const A=DADOS._,D=DADOS.D,u=U('Miller');A.sim(true);lab0();D.z.forEach((z,i)=>{z.dist=[2,1,0,2][i];z.f.vel=0;z.f.atq=z.f.atq.map(a=>Object.assign({},a,{al:0}));z.f.hab=[];z.cg=[]});D.i=D.ord.indexOf(u.id);const c=A.copia('barrera');D.mano=[c];const h=D.z.map(z=>z.hp);DADOS.forza([]);await juega(u,c,D.z[1]);const antes=D.z.map((z,i)=>h[i]-z.hp).join();let n=0;do{await A.pasa();n++}while(DADOS.D&&D.ord[D.i]!==u.id&&n<40);A.sim(false);return {antes,dz:D.z.map((z,i)=>h[i]-z.hp),caen:D.caen.length,turno:D.ord[D.i]===u.id,log:D.log.slice(-8).map(l=>l[0]).filter(l=>/Obús|Artillería/.test(l)).length}})()""")
        chk('al empezar el siguiente turno de Miller caen los tres: les pega a los de LEJOS, EN MEDIO y CERCA, y ya no queda ninguno pedido',r['antes']=='0,0,0,0' and all(x>0 for x in r['dz']) and r['caen']==0 and r['turno'],r)
        print('   barrera: daño a los 4 enemigos',r['dz'])
        # --- Canal abierto
        r=await L('Miller','canal',1,[],"D=>{D.mz=['cabeza','mk2','botiq'].map(k=>DADOS._.copia(k))}","{L:D=>[D.mz.find(c=>c.id==='cabeza')]}")
        chk('Canal abierto: la carta que escoges sale de tu montón y llega a tu mano; es rápida',r['no']=='' and r['mano']==['cabeza'] and sorted(r['mz'])==['botiq','mk2'] and r['rap']==1 and r['acc']==0,r)
        r=await L('Miller','canal',1,[],None,"{L:D=>[]}")
        chk('con el montón vacío no se puede jugar',r['no']=='Tu montón está vacío.',r)
        r=await ev("(async()=>{nadie();trae('Miller',['linea']);const x=await lab('Miller','canal',1,[],D=>{D.mz=['cabeza','mk2','botiq'].map(k=>DADOS._.copia(k))},{L:D=>[D.mz.find(c=>c.id==='mk2')]});nadie();return [x.mano.length,x.mano.includes('mk2'),x.mz.length]})()")
        chk('con Línea abierta, además robas 1 (no tira dados)',r==[2,True,1],r)
        # --- el bot las sabe jugar
        r=await ev("""(()=>{const A=DADOS._,D=DADOS.D,o={};A.sim(true);const op=(n,ks,pre)=>{lab0();const u=U(n);D.i=D.ord.indexOf(u.id);D.mano=ks.map(k=>A.copia(k));if(pre)pre(D,u);return A.opciones(u).filter(q=>q.c&&q.c.id===ks[0]).map(q=>Math.round(q.v*10)/10)};
 o.minado=op('El Viejo',['minado']);o.foso=op('El Viejo',['foso']);o.foso0=op('El Viejo',['foso'],D=>D.z.forEach(z=>z.dist=0));o.barrera=op('Miller',['barrera']);o.canal=op('Miller',['canal'],D=>{D.mz=['cabeza','mk2'].map(k=>A.copia(k))});o.nombre=op('Kaminski',['nombre','cabeza'],D=>D.z.forEach(z=>z.ca=19));o.primer=op('Kaminski',['primer']).length;o.debes=op('Dupree',['debes']).length;o.dos=op('Dupree',['dosporuno']).length;A.sim(false);return o})()""")
        chk('el bot considera las 8: minas, barrera y canal cuando conviene; el foso solo si vienen de lejos; la bala con nombre cuando el tiro es difícil',max(r['minado'] or [0])>0 and max(r['foso'] or [0])>0 and max(r['foso0'] or [0])==0 and max(r['barrera'] or [0])>0 and max(r['canal'] or [0])>0 and max(r['nombre'] or [0])>0 and r['primer']>0 and r['debes']>0 and r['dos']>0,r)
        # ============ 3. en pantalla ============
        await ev("""(()=>{const D=DADOS.D,A=DADOS._;A.sim(false);lab0();nadie();const u=U('Miller');D.i=D.ord.indexOf(u.id);D.z.forEach(z=>{z.hp=z.max=z.f.pg});D.mano=['canal','barrera','primer','debes','minado','foso','nombre','dosporuno'].map(k=>A.copia(k));D.mz=['cabeza','mk2','botiq','cafe','radio','cura','palazo'].map(k=>A.copia(k));DADOS.pinta()})()""");await w(900)
        await g.screenshot(path='/tmp/t434-mano.png')
        i=await ev("DADOS.D.mano.findIndex(c=>c.id==='canal')");await g.locator('.mn .ddA').nth(i).click();await w(400);await g.click('.ba [data-dd="usa"]');await w(500);await g.screenshot(path='/tmp/t434-canal.png')
        t=await ev("(()=>{const e=document.querySelector('.ddS.pk');return e?[e.querySelector('h3').innerText,e.querySelectorAll('[data-pk]').length,e.querySelector('.pkb .fi').innerText,e.querySelector('.pkb .fi').disabled]:null})()")
        chk('Canal abierto abre la ventana con las 7 cartas de tu montón',t and t[0].upper()=='CANAL ABIERTO' and t[1]==7+2 and t[3] is True,t)
        j=await ev("[...document.querySelectorAll('.pk .lm [data-pk]')].findIndex(e=>e.innerText.replace(/\\s+/g,' ').includes('Tiro a la cabeza'))");await g.locator('.pk .lm [data-pk]').nth(j).click();await w(250)
        t=await ev("[document.querySelector('.pk .pkb .fi').innerText,document.querySelector('.pk .pkb .fi').disabled]");chk('al tocar una, el botón dice «TRAERLA A LA MANO»',t==['TRAERLA A LA MANO',False],t)
        await g.click('.pk [data-pk=ok]')
        for _ in range(80):
            await w(60)
            if await ev("!DADOS.ocup&&DADOS.D.mano.some(c=>c.id==='cabeza')"):break
        await w(500);r=await ev("({mano:DADOS.D.mano.map(c=>c.id),mz:DADOS.D.mz.length,dom:document.querySelectorAll('.mn .ddA').length,rap:U('Miller').rap,log:DADOS.D.log.slice(-2).map(l=>l[0])})")
        chk('y la carta llega a la mano: quedan 8 en la mano y 6 en el montón',('cabeza' in r['mano']) and ('canal' not in r['mano']) and len(r['mano'])==8 and r['mz']==6 and r['dom']==8 and r['rap']==1 and any('abre el canal: «Tiro a la cabeza» llega a tu mano' in l for l in r['log']),r)
        # el foso en la mesa
        await ev("(()=>{const D=DADOS.D,u=U('El Viejo');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;D.sel=null;DADOS.pinta()})()");await w(400)
        i=await ev("DADOS.D.mano.findIndex(c=>c.id==='foso')");await g.locator('.mn .ddA').nth(i).click();await w(400);await g.screenshot(path='/tmp/t434-foso-sel.png');await g.click('.ba [data-dd="usa"]')
        for _ in range(80):
            await w(60)
            if await ev("!DADOS.ocup&&DADOS.D.foso===3"):break
        await w(500);await g.screenshot(path='/tmp/t434-foso.png')
        t=await ev("[...document.querySelectorAll('.zo .zn')].map(e=>(e.querySelector('.foso')||{}).innerText||'')");chk('el foso se ve en la mesa, en la zona EN MEDIO, con las rondas que le quedan',t[1] in ('FOSO · 3','FOSO · 2') and t[0]=='' and t[2]=='',t)
        # la bala con su nombre: el 100 % sobre el enemigo
        await ev("(()=>{const D=DADOS.D,u=U('Kaminski');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;D.sel=null;DADOS.pinta()})()");await w(400)
        i=await ev("DADOS.D.mano.findIndex(c=>c.id==='nombre')");await g.locator('.mn .ddA').nth(i).click();await w(400);zid=await ev("DADOS.D.z[1].id");await g.click(f'.ddC.z[data-id="{zid}"]')
        for _ in range(80):
            await w(60)
            if await ev("!DADOS.ocup&&!!U('Kaminski').nomb"):break
        await w(400);i=await ev("DADOS.D.mano.findIndex(c=>c.id==='primer')");await g.locator('.mn .ddA').nth(i).click();await w(500);await g.screenshot(path='/tmp/t434-nombre.png')
        t=await ev("[...document.querySelectorAll('.ddC.z')].map(e=>[e.dataset.id,(e.innerText.match(/(\\d+)%/)||[])[1]])");chk('con la bala apuntada, al escoger un tiro ese enemigo marca 100 %',dict((a,b2) for a,b2 in t).get(zid)=='100',t)
        await ev("(()=>{DADOS.D.sel=null;DADOS.pinta()})()")
        # ============ 4. peleas enteras con el bot, con las 8 en la baraja ============
        r=await ev("(async()=>{const b=Object.assign({},DD_RECOM,{primer:1,nombre:1,debes:1,dosporuno:1,minado:1,foso:1,barrera:1,canal:1});let n=0,g=0,er='';for(let i=0;i<30;i++){try{const x=await DADOS.simula(i%2?['Caminante','Rezagado','Perro infectado','Soldado infectado','Bruto']:['Oficial infectado','El Trapichero','Caminante','Portador'],b);n++;if(x&&x.fin==='gana')g++}catch(e){er=String(e.stack||e).slice(0,300);break}}return [n,g,er]})()")
        chk('30 peleas simuladas con las 8 en la baraja terminan sin error',r[0]==30 and not r[2],r);print('   ganadas',r[1],'de 30')
        await ev("DADOS.cierra&&DADOS.cierra()");await w(200)
        # ============ 5. la campaña ============
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0;CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await w(300)
        chk('versión 0.99.154 o posterior',await ev("CAMP.VERSION")>='0.99.154')
        r=await ev("(N=>N.map(k=>{const c=CAMP.CARTAS['d_'+k];return c?[c.t,c.rar,c.fam,c.img]:null}))(%s)"%json.dumps(N8))
        chk('las 8 existen en la campaña como cartas raras de su familia, con su dibujo',all(x and x[0]=='dado' and x[1]=='rar' for x in r) and [x[2] for x in r]==['Kaminski','Kaminski','Dupree','Dupree','El Viejo','El Viejo','Miller','Miller'] and r[0][3]=='c-d-primer.jpg',r)
        r=await ev("""(N=>{const P=CAMP.P,o={},junta=n=>{const S={};for(let i=0;i<n;i++)CAMP.ddAlijo().forEach(k=>S[k]=1);return N.filter(k=>S['d_'+k])};o.empieza=N.filter(k=>P.mazo.includes('d_'+k));o.todas=junta(400);
 P.mazo.push('d_primer');o.tope=junta(400).includes('primer');P.mazo.splice(P.mazo.indexOf('d_primer'),1);
 const m=P.plantel.find(s=>s.cl==='senalero'),van=P.van.slice();P.van=P.van.filter(i=>i!==m.id);const c0=m.caido;m.caido=1;o.sinMiller=junta(400);m.caido=c0;P.van=van;return o})(%s)"""%json.dumps(N8))
        chk('no vienen en la baraja de inicio: se encuentran (aquí, en 400 alijos de prueba salen las 8)',r['empieza']==[] and sorted(r['todas'])==sorted(N8),r)
        chk('una sola copia: la que ya tienes no vuelve a salir',r['tope'] is False,r['tope'])
        chk('y solo salen las de las familias que llevas: sin Señalero no salen ni Barrera de fuego ni Canal abierto',('barrera' not in r['sinMiller']) and ('canal' not in r['sinMiller']) and ('primer' in r['sinMiller']),r['sinMiller'])
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(x=>x.nom==='Kaminski');s.rg='C';s.pr=['cabeza','untiro','pies'];s.carV=1;return [CAMP.ddMejTx('d_primer','span'),CAMP.ddMejZoom('d_canal')]})()""")
        chk('y dicen con qué mejoran, como las demás',('✦ Kaminski la mejora: A la cabeza' in r[0]) and ('Mejora con Línea abierta.' in r[1]) and ('al jugarla robas 1 carta' in r[1]),r)
        # una pelea de campaña con las 8 en la baraja
        r=await ev("""(async()=>{const P=CAMP.P;%s.forEach(k=>P.mazo.push('d_'+k));P.fuera=true;let n=0,er='';for(const nd of P.mapa.N.filter(x=>x.t==='combate').slice(0,3)){try{CAMP.turbo=true;await CAMP.prepararPelea(nd,'combate',false);await CAMP.empezar();n++}catch(e){er=String(e.stack||e).slice(0,300);break}if(!CAMP.P||CAMP.P.fin)break}return {n,er}})()"""%json.dumps(N8))
        for _ in range(100):
            await w(100)
            if await ev("!CAMP.C||CAMP.fase!=='pelea'"):break
        chk('peleas de campaña con las 8 en la baraja se juegan completas',r['n']>=1 and not r['er'],r)
        chk('sin errores de JavaScript',not E,E)
        await b.close()
    print('t434: %d OK %d MAL'%(OK,MAL))
asyncio.run(main())
