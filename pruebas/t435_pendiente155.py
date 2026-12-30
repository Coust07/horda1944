# v0.99.155 · LO QUE QUEDABA PENDIENTE (Raúl, 25-dic 22:52 «Dale con eso que queda pendiente, ya tienes varias cosas para medir y crear esas cartas»).
# Documento base «NMD 1944 · Cartas y enemigos»: las 27 cartas de Granadero, Lanzallamas y Ametrallador (6 de tienda y 3 de mapa cada uno), las 9 de jefe
# (una por familia y Garra de Mammon), el Intendente con 4 cartas y lo que sueltan Mammon y los jefes ocultos.
import asyncio,json,os
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
M='/home/claude/mazo/'
G=['bazuca','mortero','pegajosa','regalo','metra','rebusca','cadena','cohete','fosforo','lagrande'];H=['boquilla','tquemada','reserva','nolev','atrasf','brasas','brinca','muro','bcal','ardatodo'];W=['gatillo','barrer','rojo','clavar','cobert','acabar','cruzado','nido','hasta','sierra'];J5=['ultimo','viuda','cerro','nuestros','levtodos'];N36=G+H+W+J5+['garra']
AYU=r"""window.A=DADOS._;window.U=n=>DADOS.D.u.find(q=>q.n===n);
window.lab0=()=>{const D=DADOS.D;D.ten=null;D.fin=0;D.u.forEach(q=>{q.hp=q.max;q.tmp=0;q.est={};q.muerto=0;q.acc=q.rap=q.base=0;q.roba1=0;q.voz=D.ronda;q.mun=null;q.vacio=0;q._mm=0;q.pifT=0;q.cuch=0;q.nomb=0;q.oculto=0;q.pierde=0;q.rojo=0;q.tanq=0;q.regalo=null;q.sos=0;q.sosR=0;q.rev=0;q.ex=q.fa=q.quieto=0;q.xa=0;q.empl=0;q.cinta=0;q.fila=q.h.fila;Object.keys(q.cg).forEach(k=>q.cg[k]=q.h.ac.find(a=>a.id===k).cg);q.h=Object.assign({},q.h,{tk:null,pr:null})});
 D.z.forEach((z,i)=>{z.f=Object.assign({},DD_Z.find(q=>q.n===z.n),{ras:[],rea:null,jefe:0,du:[],re:[],tipo:'No-muerto',leg:null,fase:0});z.hp=z.max=400;z.est={};z.dist=[2,1,0,2][i];z.vol=0;z.volvio=0;z.lev=0;z.rea=0;z.oc=0;z.ca=12;z.trae=null;z.mk3=0;z.mca=0;z.av=0;z.peg=null;z.baj=0;z.arrH=null;z.brinca=0;z.sre=0;z.cg=z.f.hab.map(()=>1)});
 Object.assign(D,{minas:[],minaX:null,alam:0,alamD:0,gua:0,vig:0,marca:null,luz:null,rezo:0,caen:[],sel:null,naves:0,navesU:0,htl:null,foso:0,ultP:0,cort:0,arde:null,muro:null,bcal:null,nido:null,ref:null,cob:0,unaU:[],mz:[],desc:[],mano:[],muertos:[],barr:0,sacos:0,prov:0,aqui:0,verde:0,cub:null,cbr:null,pecho:null,agach:0,humo:0,nie:0,fase:0,corta:0});DADOS.forza([])};
// juega una carta: quién, cuál, a qué (zombi, zona o soldado), los d20 que van a salir y un arreglo antes
window.play=async(n,k,ob,F,pre)=>{const D=DADOS.D,u=U(n);D.i=D.ord.indexOf(u.id);const c=A.copia(k);D.mano.push(c);if(pre)pre(D,u,c);DADOS.forza(F||[]);const a=A.acDe(u,c),no=DADOS.noPuede(u,a);if(no){DADOS.forza([]);return {no}}const h0=D.z.map(z=>z.hp),L0=D.log.length,o=typeof ob==='function'?ob(D):ob;
 await A.usa(u,{c},()=>A.enTiro(a)?A.tiro(u,a,o):a.k==='sal'?A.zona(u,a,o):A.apoyo(u,a,o==null?u:o));DADOS.forza([]);
 return {no:'',da:D.z.map((z,i)=>h0[i]-z.hp),log:D.log.slice(L0).map(l=>l[0]).join(' | '),acc:u.acc,rap:u.rap,mano:D.mano.map(c=>c.id),desc:D.desc.map(c=>c.id),una:(D.unaU||[]).slice(),dist:D.z.map(z=>z.dist)}};
window.prom=async(f,n)=>{let t=0;for(let i=0;i<n;i++)t+=await f();return t/n};
window.pelea=async(L)=>{A.sim(true);await DADOS.empieza(['Oficial infectado','Caminante','Bruto','Rezagado'],{frag:1},{U:L.map((n,j)=>Object.assign({},DD_HT[n],{sid:j?j:'h'})),cuartel:[{nom:'Brennan',d:'1d8+3',b:5,son:'arma-garand'}]});lab0();return DADOS.D.u.map(u=>u.n)};0"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0")
        s=open(M+'campana.js',encoding='utf8').read();import re as _re;chk('la versión es la 0.99.155 o posterior',int(_re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=155)
        # ============ 1. las cartas ============
        r=await ev("""(N=>({n:Object.keys(DD_CARTAS).length,fam:DD_FAM.concat(DD_FAM2).map(f=>DD_DE(f).length),falta:N.filter(k=>!DD_CARTAS[k]),c:N.map(k=>{const c=DD_CARTAS[k];return [c.n,c.fam,c.r?'R':'A',c.d||'',DD_ORI[k],DD_RAREZA(k)[1],DD_TOPE(c),DD_MEJ_TX(k)]}),
 mal:N.filter(k=>/undefined|NaN/.test(MANOD.naipe(DD_CARTAS[k]))),sinTira:N.filter(k=>!DD_CARTAS[k].d&&!/class="g-.">(?:<s [^>]*>)?[^<]+</.test(MANOD.naipe(DD_CARTAS[k]))),una:N.filter(k=>DD_CARTAS[k].una),unaTx:N.filter(k=>DD_CARTAS[k].una&&!/UNA VEZ POR PELEA/.test(MANOD.naipe(DD_CARTAS[k]))),
 cb:[DD_COMBO.filter(c=>!DD_CARTAS[c[0]]||!DD_CARTAS[c[1]]).length,new Set(DD_COMBO.map(c=>c[0]+'+'+c[1])).size,DD_COMBO.length,N.filter(k=>k!=='garra'&&!DD_LAZOS(k).length)],sinMej:Object.keys(DD_CARTAS).filter(k=>!DD_MEJ[k]),ori:Object.values(DD_ORI).reduce((o,v)=>(o[v]=(o[v]||0)+1,o),{})}))(%s)"""%json.dumps(N36))
        chk('las 36 de la v0.99.155 siguen ahí: Granadero, Lanzallamas y Ametrallador con 16 cada uno, y las otras familias con al menos las que tenían (desde la v0.99.159 hay 181 cartas)',r['n']>=146 and r['fam'][6:]==[16,16,16] and all(a>=b for a,b in zip(r['fam'],[15,16,14,14,15,24,16,16,16])) and r['falta']==[],[r['n'],r['fam'],r['falta']])
        D=json.load(open('/tmp/doc-160.json'));DOC={x['n']:x for x in D};FAMD={'Granadero':'Novak','Lanzallamas':'Haskell','Ametrallador':'Whitaker','Tirador':'Kaminski','Escopetero':'Dupree','Zapador':'El Viejo','Señalero':'Miller','Sanitario':'Luján','Generales':'Sánchez'}
        mal=[]
        for n,fam,ra,d,o,rz,tp,mj in r['c']:
            x=DOC.get(n)
            if not x:mal.append([n,'no está en el documento']);continue
            fd=[k for k in FAMD if x['fam'].startswith(k[:4])]
            dd=x['x'].split('.')[0].strip() if x['x'][:1].isdigit() else ''
            if FAMD[fd[0]]!=fam or x['t']!=ra or dd!=d or x['o'][0]!=o or (mj!=x['m'] and not (n=='Garra de Mammon' and mj=='')):mal.append([n,fam,ra,d,o,mj,'DOC',x['fam'],x['t'],dd,x['o'],x['m']])
        chk('las 36 como en el documento: de qué familia son, acción o rápida, sus dados, de dónde salen y con qué mejoran (Garra de Mammon, con nadie)',mal==[],mal)
        chk('tienda = poco común, mapa = rara, jefe = legendaria; las de jefe y las de familia, una copia por baraja',all((o=='T' and rz=='Poco común') or (o=='M' and rz=='Rara') or (o=='J' and rz=='Legendaria') for n,fam,ra,d,o,rz,tp,mj in r['c']) and all(tp==1 for *_,tp,mj in r['c']) and r['ori'].get('J')>=9,[x for x in r['c'] if x[6]!=1])
        chk('las 9 de jefe dicen UNA VEZ POR PELEA menos la Garra (que se convierte), y ninguna carta sale con textos rotos ni sin su tira',sorted(r['una'])==sorted(['lagrande','ardatodo','sierra']+J5) and r['unaTx']==[] and r['mal']==[] and r['sinTira']==[],[r['una'],r['unaTx'],r['mal'],r['sinTira']])
        chk('combos: ninguno apunta a una carta que no existe, ninguno repetido, y cada carta nueva de familia tiene al menos uno',r['cb'][0]==0 and r['cb'][1]==r['cb'][2] and r['cb'][3]==[],r['cb'])
        chk('Garra de Mammon no mejora con nadie (y, desde la v0.99.159, tampoco las otras generales de jefe)','garra' in r['sinMej'] and all(DDJ in ['garra','ojoab','relojaz','espejo','puertae','payaso'] for DDJ in r['sinMej']),r['sinMej'])
        r=await ev("Promise.all(%s.map(k=>new Promise(s=>{const i=new Image();i.onload=()=>s(0);i.onerror=()=>s(k);i.src='c-'+DD_CARTAS[k].img+'.jpg'}))).then(L=>L.filter(Boolean))"%json.dumps(N36))
        chk('todas tienen dibujo (prestado de una carta que ya existe, mientras llegan los suyos)',r==[],r)
        await ev(AYU)
        # ============ 2. GRANADERO ============
        r=await ev("pelea(['Sánchez','Novak','Haskell','Whitaker','Miller','Luján'])");chk('pelea de prueba con Granadero, Lanzallamas y Ametrallador',r==['Sánchez','Novak','Haskell','Whitaker','Miller','Luján'],r)
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','bazuca',D=>D.z[0],[15]);o.p=U('Novak').pierde;o.t=await A.abreTurno(U('Novak'));o.tl=D.log.slice(-2).map(l=>l[0]).join('|');lab0();o.f=await play('Novak','bazuca',D=>D.z[0],[2]);o.pf=U('Novak').pierde;return o})()""")
        chk('Bazuca: 7d8 al blanco y 2d6 a los demás de su zona, a nadie más',7<=r['a']['da'][0]<=56 and 2<=r['a']['da'][3]<=12 and r['a']['da'][1]==0 and r['a']['da'][2]==0,r['a']['da'])
        chk('Bazuca: su siguiente turno lo pierde recargando la bazuca; si falla no hay onda, pero igual recarga',r['p']==2 and r['t'] is True and 'recargando la bazuca' in r['tl'] and r['f']['da']==[0,0,0,0] and r['pf']==2,[r['p'],r['t'],r['tl'],r['f']['da'],r['pf']])
        r=await ev("""(async()=>{const o={};lab0();o.frente=(await play('Novak','mortero',2,[10,10],(D,u)=>{u.fila=0})).no;lab0();o.cerca=(await play('Novak','mortero',2,[10,10],(D,u)=>{u.fila=1;D.z.forEach(z=>z.dist=0)})).no;lab0();o.ok=await play('Novak','mortero',2,[1,1],(D,u)=>{u.fila=1});return o})()""")
        chk('Mortero: solo desde atrás, y solo EN MEDIO o LEJOS',r['frente']=='Solo desde atrás.' and r['cerca']=='No hay nadie en medio ni lejos.',[r['frente'],r['cerca']])
        chk('Mortero: 5d6 (+1d6 de Mecha corta) a toda la zona',6<=r['ok']['da'][0]<=36 and r['ok']['da'][0]==r['ok']['da'][3] and r['ok']['da'][1]==0,r['ok']['da'])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','pegajosa',D=>D.z[0]);o.peg=!!D.z[0].peg;const h=D.z.map(z=>z.hp);DADOS.forza([1,1]);D.z[0].f.atq=D.z[0].f.atq.map(a=>Object.assign({},a,{al:2}));await A.turnoZ(D.z[0]);o.b=D.z.map((z,i)=>h[i]-z.hp);o.peg2=!!D.z[0].peg;
 lab0();await play('Novak','pegajosa',D=>D.z[0]);D.z[0].hp=0;const h2=D.z[3].hp;o.muerto=h2-D.z[3].hp;return o})()""")
        chk('Granada pegajosa: se le queda pegada sin hacer daño; al empezar su turno truena y le toca a toda su zona',r['a']['no']=='' and r['a']['da']==[0,0,0,0] and r['peg'] and r['b'][0]>0 and r['b'][3]>0 and r['b'][1]==0 and not r['peg2'],[r['a'],r['b']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();const v=U('Luján');o.a=await play('Novak','regalo',()=>U('Luján'));o.trae=!!v.regalo;o.otra=!A.leCae(A.acDe(U('Novak'),A.copia('regalo')),v)&&A.leCae(A.acDe(U('Novak'),A.copia('regalo')),U('Miller'));
 const h=D.z.map(z=>z.hp);DADOS.forza([1,2]);await A.pega(D.z[2],D.z[2].f.atq[0],{u:v});o.b=D.z.map((z,i)=>h[i]-z.hp);o.ya=!v.regalo;const h2=D.z[2].hp;DADOS.forza([2]);await A.pega(D.z[2],D.z[2].f.atq[0],{u:v});o.c=h2-D.z[2].hp;return o})()""")
        chk('Regalo envenenado: lo carga un soldado tuyo (no se le puede dejar otro) y al primero que lo ataca le truena en su zona; una sola vez',r['a']['no']=='' and r['trae'] and r['otra'] and r['b'][2]>0 and r['b'][0]==0 and r['ya'] and r['c']==0,r)
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','metra',2,[10,10]);o.san=D.z.map(z=>!!z.est.san);lab0();D.mz=[A.copia('cafe'),A.copia('frag')];o.r1=await play('Novak','rebusca');lab0();D.mz=[A.copia('frag'),A.copia('cafe')];o.r2=await play('Novak','rebusca');return o})()""")
        chk('Metralla: 3d6 a la zona y los deja sangrando',r['a']['da'][0]>0 and r['san']==[True,False,False,True],[r['a']['da'],r['san']])
        chk('Rebusca: es rápida y robas 1; si es de explosión, otra',r['r1']['rap']==1 and r['r1']['acc']==0 and sorted(r['r1']['mano'])==['cafe','frag'] and r['r2']['mano']==['cafe'],[r['r1']['mano'],r['r2']['mano']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','cadena',1,[],D=>{D.z[1].hp=1});lab0();o.b=await play('Novak','cadena',1);return o})()""")
        chk('Reacción en cadena: si mata a alguien truena otra vez en la zona de al lado con más enemigos; si no mata, no',r['a']['da'][1]==1 and r['a']['da'][0]>0 and r['a']['da'][3]>0 and r['a']['da'][2]==0 and r['b']['da'][0]==0 and r['b']['da'][1]>0,[r['a']['da'],r['b']['da']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.nadie=(await play('Novak','cohete',D=>D.z[0],[15])).no;lab0();D.z[0].f.ras=['salto'];const c=A.acDe(U('Novak'),A.copia('cohete'));o.llega=D.z.map(z=>DADOS._.llega(c,z));o.alto=[A.enAlto(D.z[0]),A.enAlto(D.z[1])];o.a=await play('Novak','cohete',D=>D.z[0],[15]);o.baj=[D.z[0].baj,A.enAlto(D.z[0]),!!D.z[0].est.tum];return o})()""")
        chk('Cohete al de arriba: solo a uno en alto (aquí, uno que salta); sin nadie en alto no se puede jugar',r['nadie']=='No hay nadie en alto ni máquinas.' and r['llega']==[True,False,False,False] and r['alto']==[True,False],[r['nadie'],r['llega'],r['alto']])
        chk('Cohete al de arriba: 6d8, lo baja (ya no cuenta como en alto) y lo tumba',6<=r['a']['da'][0]<=48 and r['baj']==[1,False,True],[r['a']['da'],r['baj']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','fosforo',2);o.q=D.z.map(z=>z.est.que?!!z.est.que.fos:null);D.z[0].hp=100;D.z[3].hp=300;await A.apoyaZ(D.z[3],{k:'G',n:'Vendaje',g:'cura',v:'3d8',rec:'4'});o.cura=D.z[0].hp;D.z[1].hp=100;await A.apoyaZ(D.z[1],{k:'G',n:'Vendaje',g:'cura',v:'3d8',rec:'4'});o.cura2=D.z[1].hp;return o})()""")
        chk('Fósforo blanco: 3d6 a la zona, arden, y mientras ardan no se curan (uno que no arde sí se cura)',r['a']['da'][0]>0 and r['q']==[True,None,None,True] and r['cura']==100 and r['cura2']>100,[r['a']['da'],r['q'],r['cura'],r['cura2']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Novak','lagrande',null,[10,10,10,10]);lab0();D.naves=1;o.b=await play('Novak','lagrande',null,[1,1,1,1]);o.nv=D.naves;o.rep=(await play('Sánchez','frag',2,[1,1])).no;return o})()""")
        chk('La grande: 10d8 a las tres zonas, y sale de la baraja (una vez por pelea)',all(x>0 for x in r['a']['da']) and 'lagrande' not in r['a']['desc'] and r['a']['una']==['lagrande'] and 'lagrande' not in r['a']['mano'],[r['a']['da'],r['a']['desc'],r['a']['una']])
        chk('con Quemar las naves gasta un solo ataque al doble para las tres zonas',r['nv']==0 and min(r['b']['da'])>=22,[r['nv'],r['b']['da']])
        # ============ 3. LANZALLAMAS ============
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();const c=A.acDe(U('Haskell'),A.copia('boquilla'));o.llega=D.z.map(z=>DADOS._.llega(c,z));o.a=await play('Haskell','boquilla',D=>D.z[1],[15]);o.que=!!D.z[1].est.que;
 lab0();o.t=await play('Haskell','tquemada',1);o.arde=D.arde&&[D.arde.q,D.arde.n,D.arde.d];let h=D.z[1].hp;DADOS.forza([20,1,1,1]);await A.turnoZ(D.z[1]);o.turno=h-D.z[1].hp;lab0();D.arde={q:1,n:3,d:'1d8'};h=D.z[0].hp;await A.mueveZ(D.z[0],-1,1,{ya:1});o.entra=[h-D.z[0].hp,D.z[0].dist];o.otra=(await play('Haskell','tquemada',0)).no;return o})()""")
        chk('Boquilla larga: llega hasta EN MEDIO (no a LEJOS) y lo deja ardiendo',r['llega']==[False,True,True,False] and 3<=r['a']['da'][1]<=24 and r['que'],[r['llega'],r['a']['da'],r['que']])
        chk('Tierra quemada: esa zona arde 3 rondas con 1d8; le pega al que empieza ahí su turno y al que entra; una zona a la vez',r['t']['no']=='' and r['arde']==[1,3,'1d8'] and 1<=r['turno'] and 1<=r['entra'][0]<=8 and r['entra'][1]==1 and r['otra']=='Ya hay una zona ardiendo.',[r['t'],r['arde'],r['turno'],r['entra'],r['otra']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Haskell','reserva');o.tq=U('Haskell').tanq;o.ya=(await play('Haskell','reserva',null,[],(D,u)=>{u.rap=0})).no;const f=con=>prom(async()=>{lab0();if(con)U('Haskell').tanq='2d8';return (await play('Haskell','chorro',D=>D.z[2],[15])).da[2]},200);o.con=await f(1);o.sin=await f(0);o.gasta=U('Haskell').tanq;lab0();U('Haskell').tanq='2d8';await play('Haskell','chorro',D=>D.z[2],[15]);o.gasta=U('Haskell').tanq;return o})()""")
        chk('Tanque de reserva: rápida; su siguiente ataque de fuego suma 2d8 (unos 9) y se gasta',r['a']['rap']==1 and r['tq']=='2d8' and r['ya']=='Ya trae el tanque de reserva.' and 7<r['con']-r['sin']<11 and r['gasta']==0,[r['tq'],r['ya'],round(r['con'],1),round(r['sin'],1),r['gasta']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Haskell','nolev',D=>D.z[1],[15],D=>{D.z[1].hp=2});o.lev=D.z[1].lev;lab0();await play('Haskell','nolev',D=>D.z[1],[15]);o.vivo=D.z[1].lev;
 lab0();o.f=await play('Haskell','atrasf',0,[1]);lab0();o.g=await play('Haskell','atrasf',0,[20]);return o})()""")
        chk('Que no se levante: si lo mata ya nadie lo levanta; si sobrevive, no le pasa nada más',r['lev']==1 and not r['vivo'],[r['lev'],r['vivo']])
        chk('Atrás con el fuego: 2d8 a los de CERCA; el que falla SAB contra 14 retrocede una zona, el que la pasa se queda',r['f']['da'][2]>0 and r['f']['da'][0]==0 and r['f']['dist'][2]==1 and r['g']['dist'][2]==0,[r['f']['da'],r['f']['dist'],r['g']['dist']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.nadie=(await play('Haskell','brasas')).no;lab0();D.z[0].est.que={n:3};D.z[1].est.que={n:3};o.a=await play('Haskell','brasas');
 lab0();o.b=await play('Haskell','brinca',D=>D.z[1],[15],D=>{D.z[1].hp=1});o.que=D.z.map(z=>!!z.est.que);lab0();o.m=await play('Haskell','muro');o.mu=D.muro&&[D.muro.n,D.muro.d];o.ya=(await play('Haskell','muro',null,[],(D,u)=>{u.acc=0})).no;const h=D.z[1].hp;await A.mueveZ(D.z[1],-1,1,{ya:1});o.cruza=[h-D.z[1].hp,!!D.z[1].est.que,D.z[1].dist];return o})()""")
        chk('Lluvia de brasas: 4d6 a todos los que arden, estén donde estén; si nadie arde no se puede',r['nadie']=='Nadie está ardiendo.' and r['a']['da'][0]>0 and r['a']['da'][0]==r['a']['da'][1] and r['a']['da'][2]==0 and r['a']['da'][3]==0,[r['nadie'],r['a']['da']])
        chk('El fuego brinca: si muere ardiendo, el fuego pasa a otros dos',r['b']['da'][1]==1 and sum(r['que'])==2 and 'El fuego brinca' in r['b']['log'],[r['b']['da'],r['que']])
        chk('Muro de fuego: 3 rondas; el que cruza hacia CERCA recibe 3d8 y queda ardiendo',r['mu']==[3,'3d8'] and r['ya']=='El muro sigue ardiendo.' and 3<=r['cruza'][0]<=24 and r['cruza'][1] and r['cruza'][2]==0,[r['mu'],r['ya'],r['cruza']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.a=await play('Haskell','bcal');o.bc=D.bcal&&[D.bcal.n,D.bcal.d];const f=con=>prom(async()=>{lab0();if(con)D.bcal={n:2,d:'1d6'};return (await play('Miller','frag',null,[],(D,u,c)=>{D.mano=[]})).no?0:0},1);
 const g=con=>prom(async()=>{lab0();if(con)D.bcal={n:2,d:'1d6'};const u=U('Sánchez');u.fila=1;D.i=D.ord.indexOf(u.id);DADOS.forza([15]);const h=D.z[0].hp;await A.ataca(u,u.h.ac[0],D.z[0]);return h-D.z[0].hp},900);o.con=await g(1);o.sin=await g(0);
 lab0();o.t=await play('Haskell','ardatodo',null,[10,10,10,10]);o.que=D.z.map(z=>!!z.est.que);return o})()""")
        chk('Balas calientes: rápida, 2 rondas; las balas de cualquiera de los tuyos suman 1d6 (unos 3.5)',r['a']['rap']==1 and r['bc']==[2,'1d6'] and 2.3<r['con']-r['sin']<4.7,[r['bc'],round(r['con'],1),round(r['sin'],1)])
        chk('Que arda todo: 8d8 a las tres zonas, todos quedan ardiendo, una vez por pelea',all(x>0 for x in r['t']['da']) and r['que']==[True]*4 and r['t']['una']==['ardatodo'] and r['t']['desc']==[],[r['t']['da'],r['que'],r['t']['una']])
        # ============ 4. AMETRALLADOR ============
        r=await ev("""(async()=>{const o={},D=DADOS.D,f=s=>prom(async()=>{lab0();const u=U('Whitaker');u.sos=s;u.sosR=D.ronda;return (await play('Whitaker','gatillo',D=>D.z[0],[15])).da[0]},220);o.s0=await f(0);o.s2=await f(2);o.s3=await f(3);
 lab0();o.b=await play('Whitaker','barrer',2,[10,10]);lab0();o.r=await play('Whitaker','rojo',D=>D.z[0],[15]);o.que=!!D.z[0].est.que;const u=U('Whitaker');o.rojo=u.rojo;await A.abreTurno(u);o.acc=[u.acc,u.rap,u.rojo];return o})()""")
        chk('No sueltes el gatillo: 3d6+4, y cada turno seguido disparando suma 1d6, hasta 3d6 (más lo de Fuego sostenido)',12<r['s0']<17 and 9.5<r['s2']-r['s0']<12.5 and 14.5<r['s3']-r['s0']<18.5,[round(r[k],1) for k in ('s0','s2','s3')])
        chk('Barrer la trinchera: 2d8 a la zona y la mitad a la de al lado; a la otra no',r['b']['da'][0]>0 and r['b']['da'][1]>0 and r['b']['da'][2]==0 and r['b']['da'][1]<=8 and 'la mitad' in r['b']['log'],[r['b']['da'],r['b']['log'][:200]])
        chk('Cañón al rojo: 4d8, lo deja ardiendo, y en su siguiente turno solo tiene la rápida',4<=r['r']['da'][0] and r['que'] and r['rojo']==1 and r['acc']==[1,0,0],[r['r']['da'],r['que'],r['rojo'],r['acc']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.c=await play('Whitaker','clavar',2);o.pie=D.z.map(z=>!!z.est.pie);DADOS.forza([2,2,2]);await A.turnoZ(D.z[0]);o.dist=D.z[0].dist;
 lab0();o.k=await play('Whitaker','cobert');o.cob=D.cob===U('Whitaker').id;D.z.forEach(z=>z.rea=0);await A.abreTurno(U('Whitaker'));o.mio=[D.z.map(z=>z.rea),D.cob!==0];D.cob=U('Whitaker').id;await A.abreTurno(U('Miller'));o.otro=[D.z.map(z=>z.rea),D.cob];
 lab0();o.a=await play('Whitaker','acabar',D=>D.z[0],[15]);o.cg=Object.values(U('Whitaker').cg);o.sin=(await play('Whitaker','acabar',D=>D.z[0],[15],(D,u)=>{u.acc=0})).no;return o})()""")
        chk('Clavarlos en su lugar: 2d8 a la zona y los que reciben daño no avanzan en su turno',r['c']['da'][0]>0 and r['pie']==[True,False,False,True] and r['dist']==2,[r['c']['da'],r['pie'],r['dist']])
        chk('Fuego de cobertura: rápida; al siguiente compañero que actúa nadie le reacciona (en su propio turno no se gasta)',r['k']['rap']==1 and r['cob'] and r['mio']==[[0,0,0,0],True] and r['otro']==[[1,1,1,1],0],[r['k']['rap'],r['mio'],r['otro']])
        chk('Acabarse la cinta: 6d6+4 a uno y se queda sin balas; sin balas no se puede jugar',10<=r['a']['da'][0]<=40+12 and r['cg']==[0] and r['sin']=='Sin balas: hay que recargar.',[r['a']['da'],r['cg'],r['sin']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();o.x=await play('Whitaker','cruzado',D=>D.z[0],[15,15]);const f=F=>prom(async()=>{lab0();return (await play('Whitaker','cruzado',D=>D.z[0],F)).da[0]},200);o.dos=await f([15,15]);o.uno=await f([15,2]);
 lab0();o.n=await play('Whitaker','nido');o.ni=D.nido&&[D.nido.n,D.nido.d];const h=D.z.map(z=>z.hp);await A.rondaX();o.tira=D.z.map((z,i)=>h[i]-z.hp);o.n2=D.nido&&D.nido.n;o.ya=(await play('Whitaker','nido',null,[],(D,u)=>{u.acc=0})).no;D.nido.n=1;await A.rondaX();o.fin=D.nido;
 lab0();o.h4=await play('Whitaker','hasta',D=>D.z[0],[15,15,15,15,15]);lab0();o.h1=await play('Whitaker','hasta',D=>D.z[0],[15,2,15,15]);lab0();o.h0=await play('Whitaker','hasta',D=>D.z[0],[2,15,15]);
 lab0();o.s=await play('Whitaker','sierra',D=>D.z[0],[15,15,15,15]);return o})()""")
        chk('Fuego cruzado: 3d8+4, y si sigue vivo un compañero le tira gratis con su ataque base',('Fuego cruzado' in r['x']['log']) and 4.5<r['dos']-r['uno']<13,[round(r['dos'],1),round(r['uno'],1),r['x']['log'][:160]])
        chk('Nido de ametralladora: 3 rondas; al empezar cada ronda le tira 2d8 solo a la zona con más enemigos, y se acaba',r['ni']==[3,'2d8'] and r['tira'][0]>0 and r['tira'][0]==r['tira'][3] and r['tira'][1]==0 and r['tira'][2]==0 and r['n2']==2 and r['ya']=='El nido sigue montado.' and r['fin'] is None,[r['ni'],r['tira'],r['n2'],r['ya'],r['fin']])
        chk('Hasta que falle: sigue tirando mientras acierte, hasta 4 veces; al primer fallo se detiene',r['h4']['log'].count(' de daño a ')==4 and '4 veces seguidas' in r['h4']['log'] and r['h1']['log'].count(' de daño a ')==1 and r['h1']['log'].count('Falla.')==1 and r['h0']['da'][0]==0,[r['h4']['log'].count(' de daño a '),r['h1']['log'][:200]])
        chk('La Sierra: 4d8+4 a todos los enemigos, un d20 para cada uno, una vez por pelea',all(x>=8 for x in r['s']['da']) and r['s']['una']==['sierra'],[r['s']['da'],r['s']['una']])
        # ============ 5. las de jefe de las otras 5 familias y la Garra ============
        r=await ev("pelea(['Sánchez','Kaminski','Dupree','El Viejo','Miller','Luján'])")
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();D.mz=[1,2,3,4].map(()=>A.copia('cafe'));o.u=await play('Kaminski','ultimo',D=>D.z[0],[15],D=>{D.z[0].hp=5});lab0();D.mz=[1,2,3,4].map(()=>A.copia('cafe'));o.u2=await play('Kaminski','ultimo',D=>D.z[0],[15]);
 lab0();const c=A.acDe(U('Dupree'),A.copia('viuda'));o.llega=D.z.map(z=>DADOS._.llega(c,z));o.v=await play('Dupree','viuda',D=>D.z[2],[15]);
 lab0();o.c=await play('El Viejo','cerro',2);o.ent=D.z.map(z=>!!z.est.ent);const h=U('Sánchez').hp;await A.turnoZ(D.z[0]);o.turno=[!!D.z[0].est.ent,D.z[0].dist,D.log.slice(-1)[0][0]];return o})()""")
        chk('El último cartucho: 10d10; si lo mata robas 3 cartas; una vez por pelea',r['u']['da'][0]==5 and r['u']['mano'].count('cafe')==3 and r['u']['una']==['ultimo'] and 10<=r['u2']['da'][0]<=100 and r['u2']['mano']==[],[r['u']['da'],r['u']['mano'],r['u2']['da'],r['u2']['mano']])
        chk('La Viuda: solo CERCA, 8d8+8, y el que queda vivo sale volando hasta el fondo',r['llega']==[False,False,True,False] and 16<=r['v']['da'][2]<=72+8 and r['v']['dist'][2]==2 and r['v']['una']==['viuda'],[r['llega'],r['v']['da'],r['v']['dist']])
        chk('Echar el cerro abajo: 12d6 a toda una zona; los que sobreviven quedan enterrados y pierden su siguiente turno',12<=r['c']['da'][0]<=72 and r['c']['da'][0]==r['c']['da'][3] and r['ent']==[True,False,False,True] and r['turno'][0] is False and r['turno'][1]==2 and 'sale de entre la tierra' in r['turno'][2],[r['c']['da'],r['ent'],r['turno']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();D.z[1].hp=30;o.n=await play('Miller','nuestros',null,[15]);o.ref=D.ref&&[D.ref.nom,D.ref.n,D.ref.d];DADOS.forza([15]);const h=D.z[1].hp;await A.rondaX();o.r2=[h-D.z[1].hp>0||D.z[1].hp<=0,D.ref&&D.ref.n];DADOS.forza([15]);await A.rondaX();o.r3=D.ref;
 lab0();const a=U('Dupree'),b=U('Kaminski');a.hp=0;b.hp=0;a.rev=1;o.nadie=0;o.l=await play('Luján','levtodos');o.hp=[a.hp,b.hp,a.rev,b.rev];lab0();o.no=(await play('Luján','levtodos')).no;return o})()""")
        chk('Vienen los nuestros: entra uno de los que se quedaron en el búnker, tira al entrar y al empezar las 2 rondas siguientes, y se va',r['n']['no']=='' and r['ref']==['Brennan',2,'1d8+3'] and 'el refuerzo' in r['n']['log'] and r['n']['da'][1]>0 and r['r2']==[True,1] and r['r3'] is None and r['n']['una']==['nuestros'],[r['n'],r['ref'],r['r2'],r['r3']])
        chk('Levántense todos: levanta a todos los caídos con 10 de vida sin gastar una de sus 3; sin caídos no se puede',r['hp']==[10,10,1,0] and r['no']=='Nadie está en el suelo.' and r['l']['una']==['levtodos'],[r['hp'],r['no']])
        r=await ev("""(async()=>{const o={},D=DADOS.D;lab0();const z=D.z[2],n0=z.f.hab.length;o.g=await play('Sánchez','garra',D=>D.z[2],[15]);o.arr=(z.arrH||[]).map(h=>h.n);const c=D.mano.find(q=>q.arrU);o.c=c&&{id:c.id,n:c.n,k:c.k,d:c.d,una:c.una,x:c.x,r:c.r||0};o.desc=D.desc.map(q=>q.id);o.hab=n0;
 o.usa=z.f.hab.map((h,i)=>A.arrZ(z,h));const u=U('Sánchez');u.acc=0;D.i=D.ord.indexOf(u.id);if(c&&c.k==='sal'){const h=D.z.map(q=>q.hp);DADOS.forza([1,1]);await A.usa(u,{c},()=>A.zona(u,A.acDe(u,c),2));o.z=D.z.map((q,i)=>h[i]-q.hp)}o.fin=[D.mano.map(q=>q.id),D.desc.map(q=>q.id),D.unaU];
 lab0();D.z[2].f.hab=[];D.mz=[A.copia('cafe')];o.sin=await play('Sánchez','garra',D=>D.z[2],[15]);lab0();o.falla=await play('Sánchez','garra',D=>D.z[2],[2]);o.fa=[D.z[2].arrH,D.desc.map(q=>q.id)];
 lab0();const m=D.z[2];m.f.hab=DD_Z.find(q=>q.n==='Mammon').hab;m.cg=m.f.hab.map(()=>1);m.arrH=[m.f.hab[0]];o.O=m.f.hab.map((h,i)=>i).filter(i=>m.cg[i]&&!A.arrZ(m,m.f.hab[i]));return o})()""")
        chk('Garra de Mammon: 6d8 a uno y le arranca una habilidad: él ya no la usa',6<=r['g']['da'][2]<=48 and len(r['arr'])==1 and r['usa'].count(True)==1 and r['O']==[1,2],[r['g']['da'],r['arr'],r['usa'],r['O']])
        chk('la carta no se va al descarte: se queda en tu mano convertida en esa habilidad, para una vez',r['c'] and r['c']['id']=='garra' and r['c']['n']==r['arr'][0] and r['c']['una']==1 and 'garra' not in r['desc'] and 'Se usa una vez' in r['c']['x'],[r['c'],r['desc']])
        chk('al usarla pega con los dados de la habilidad arrancada y sale de la baraja',r['c']['k']!='sal' or (r['z'][0]>0 and r['z'][0]==r['z'][3] and r['fin'][0]==[] and r['fin'][1]==[] and r['fin'][2]==['garra']),[r['c'],r.get('z'),r['fin']])
        chk('si el enemigo no tiene habilidades, robas 1 carta y la Garra se va al descarte; si falla, no arranca nada',r['sin']['mano']==['cafe'] and r['sin']['desc']==['garra'] and r['falla']['da'][2]==0 and not r['fa'][0] and r['fa'][1]==['garra'],[r['sin']['mano'],r['sin']['desc'],r['falla']['da'],r['fa']])
        # ============ 6. mejoran con el soldado ============
        r=await ev("""(async()=>{const o={};await pelea(['Sánchez','Novak','Haskell','Whitaker','Miller','Luján']);const D=DADOS.D;lab0();const tr=(n,L)=>{const u=U(n);u.h=Object.assign({},u.h,{tk:L.map(k=>({k,n:DD_MEJN[k][0],t:DD_MEJN[k][1],v:1}))});return u};
 let u=tr('Novak',['cuidado','cazador']);o.baz=A.acDe(u,A.copia('bazuca')).d;u=tr('Novak',['retaguardia']);o.mor=A.acDe(u,A.copia('mortero')).d;u=tr('Haskell',['tanque','temerario']);o.arda=A.acDe(u,A.copia('ardatodo')).d;u=tr('Whitaker',['artillero']);o.sie=A.acDe(u,A.copia('sierra')).d;
 lab0();u=tr('Novak',['recoge']);D.mz=[A.copia('cafe'),A.copia('cafe'),A.copia('cafe')];o.reb=(await play('Novak','rebusca')).mano.length;u=tr('Sánchez',['terco']);o.garra=[A.acDe(u,A.copia('garra')).d,A.mejL(u,A.copia('garra')).length];return o})()""")
        chk('con la pasiva o el carácter del que la juega tiran un dado más por cada uno (Bazuca 9d8 con dos, Mortero 6d6 con De retaguardia, Que arda todo 10d8, La Sierra 5d8+4)',r['baz']=='9d8' and r['mor']=='6d6' and r['arda']=='10d8' and r['sie']=='5d8+4',[r['baz'],r['mor'],r['arda'],r['sie']])
        chk('las que no tiran dados te dejan robar 1 (Rebusca con Recoge lo que hay: 2 cartas); a la Garra no la mejora nadie',r['reb']==2 and r['garra']==['6d8',0],[r['reb'],r['garra']])
        # ============ 7. el que juega solo ============
        r=await ev("""(async()=>{const bar={};%s.forEach(k=>bar[k]=1);['frag','chorro','rafaga','botella','tirot','cafe','botiq','reani','molo'].forEach(k=>bar[k]=1);const o={g:0,p:0,e:[]};for(let i=0;i<24;i++){try{const U2=['Sánchez','Novak','Haskell','Whitaker','Kaminski','Luján'].map((n,j)=>Object.assign({},DD_HT[n],{sid:j?j:'h'}));const x=await DADOS.campana({U:U2,Z:i%%2?['Mammon']:['Caminante','Caminante','Bruto','Oficial infectado','Emboscador'],bar:Object.assign({},bar),sim:true,mus:0,cuartel:[{nom:'Brennan',d:'1d8+3',b:5}]});x&&x.fin==='gana'?o.g++:o.p++}catch(e){o.e.push(String(e).slice(0,200))}}return o})()"""%json.dumps(N36))
        chk('24 peleas completas del jugador automático con las 36 cartas en la baraja (la mitad contra Mammon): ninguna se rompe',r['e']==[] and r['g']+r['p']==24,r)
        print('   jugador automático: gana',r['g'],'de 24')
        chk('sin errores de la página en la parte de la pelea',E==[],E[:3])
        # ============ 8. la campaña ============
        await ev("DADOS.cierra();CAMP.abrir();DADOS.modo(1);CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await w(400)
        r=await ev("""(()=>{const P=CAMP.P,o={};P.fuera=false;P.rac=30;P.tienda=null;const R=[];for(let i=0;i<30;i++){CAMP.ddSurtir();const T=P.tienda,L=[T.k,T.k2,T.k3,T.k4];R.push([L.filter(Boolean).length,new Set(L).size,L.every(k=>CARTAS_OK(k)),L.slice(2).filter(k=>CAMP.ddMejDe(k)).length,L.filter(k=>CAMP.ddMejDe(k)).length])}o.R=R;
 const pas=Object.values(DD_CARTAS).filter(c=>DD_ORI[c.id]==='T').filter(c=>CAMP.ddMejDe('d_'+c.id)).length;o.pas=pas;return o})()""".replace("CARTAS_OK(k)","!!(k&&DD_CARTAS[k.slice(2)]&&DD_ORI[k.slice(2)]==='T')"))
        chk('el Intendente surte 4 cartas de tienda, distintas (30 surtidos)',all(x[0]==4 and x[1]==4 and x[2] for x in r['R']),[x for x in r['R'] if x[:3]!=[4,4,True]][:3])
        chk('2 de las 4 son de las que alguien de tu pelotón ya mejora (cuando las hay): van en los dos últimos lugares',r['pas']==0 or all(x[3]==min(2,x[4]) and x[4]>=min(2,r['pas']) for x in r['R']),[r['pas'],r['R'][:6]])
        await ev("CAMP.P.tienda=null;CAMP.wpArm().length=0;CAMP.pintar();0");await w(400);await g.click('[data-a="tienda"]');await w(900)
        r=await ev("""(()=>{const P=CAMP.P,L=Object.values(DD_CARTAS).filter(c=>DD_ORI[c.id]==='T').sort((a,b)=>b.x.length-a.x.length).slice(0,4).map(c=>'d_'+c.id);Object.assign(P.tienda,{k:L[0],k2:L[1],k3:L[2],k4:L[3]});CAMP.pintar();const Q=document.querySelector('.intP');
 return {sc:[Q.scrollHeight,Q.clientHeight],n:[document.querySelectorAll('.intL:not(.wpT) .opB').length,document.querySelectorAll('.wpT .opB').length],H:[...document.querySelectorAll('.intH')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()),f:[...document.querySelectorAll('.intL .opB')].map(e=>{const b=e.getBoundingClientRect(),p=e.querySelector('.intPr').getBoundingClientRect(),t=e.querySelector('b').getBoundingClientRect();return [e.dataset.id2||'w',Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom),e.querySelector('.intPr').innerText.replace(/\\s+/g,' ').trim(),Math.round(t.width)]}),rac:P.rac,mz:P.mazo.length}})()""")
        f=r['f']
        chk('la tienda enseña 4 cartas en dos columnas, y debajo «Dejarle una carta» y las 2 armas',r['n']==[5,2] and [x[0] for x in f[:5]]==['carta','carta2','carta3','carta4','quitar'] and f[0][2]==f[1][2] and f[2][2]==f[3][2] and f[0][1]==f[2][1] and f[1][1]>f[0][3]-2 and f[2][2]>=f[0][4]-2,[x[:5] for x in f])
        chk('con las 4 cartas de texto más largo todo cabe a 1280×720 sin tener que recorrer',r['sc'][0]<=r['sc'][1]+1 and all(x[4]<=720 and x[3]<=1280 for x in f),[r['sc'],[x[4] for x in f]])
        chk('el precio se dice una vez arriba («cada carta: 4 raciones») y en cada carta va la lata con su número',r['H'][0]=='BARAJA cada carta: 4 raciones' and [x[5] for x in f[:5]]==['4','4','4','4','3 raciones'],[r['H'],[x[5] for x in f]])
        await g.screenshot(path='/tmp/v155/t435-tienda.jpg')
        k3=await ev("CAMP.P.tienda.k3");await g.click('.intL .opB[data-id2="carta3"]');await w(500)
        r2=await ev("({rac:CAMP.P.rac,mz:CAMP.P.mazo.length,tiene:CAMP.P.mazo.includes(CAMP.P.tienda.k3),ya:CAMP.P.tienda.ya,dis:document.querySelector('.intL .opB[data-id2=\"carta3\"]')?.disabled,tx:document.querySelector('.intL .opB[data-id2=\"carta3\"] .intPr')?.innerText})")
        chk('comprar la tercera carta cuesta 4 raciones, entra a la baraja y queda como vendida',r2['rac']==r['rac']-4 and r2['mz']==r['mz']+1 and r2['tiene'] and r2['ya'].get('carta3')==1 and r2['dis'] and 'Vendido' in (r2['tx'] or ''),r2)
        # --- lo que sueltan los jefes
        r=await ev("""(()=>{const P=CAMP.P,o={};const fam=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(Boolean).map(s=>CAMP.ddFam?CAMP.ddFam(s):null);o.J=CAMP.ddJefeF();o.fams=o.J.map(k=>DD_CARTAS[k.slice(2)].fam);o.van=P.van.length;
 P.mazo.push(o.J[0]);o.J2=CAMP.ddJefeF().includes(o.J[0]);P.mazo.pop();return o})()""")
        fj=[x for x in r['fams'] if x!='Sánchez']
        chk('el jefe oculto ofrece la carta de jefe de las familias que van en tu pelotón (una por familia) y, desde la v0.99.159, las 4 generales de jefe; no la que ya tienes',len(fj)>=1 and len(set(fj))==len(fj) and r['fams'].count('Sánchez')==4 and not r['J2'],r)
        r=await ev("""(()=>{const P=CAMP.P,o={};const C0=CAMP.C;o.src=String(CAMP.ddBotin).includes('ddJefeF()');return o})()""")
        chk('el botín del jefe oculto pone la épica primero y luego las de jefe de tus familias',r['src'] and "C.tipo==='oculto'?ddEpica().slice(0,1).concat(ddJefeF())" in s,r)
        chk('Mammon suelta su carta al vencerlo: Garra de Mammon entra a tu baraja y el parte lo dice',"(C.dd.Z||[]).includes('Mammon')" in s and "P.mazo.push('d_garra');R.jefeC='d_garra'" in s and s.count("R.jefeC&&CARTAS[R.jefeC]")>=2)
        chk('la pelea sabe quién se quedó en el búnker (para Vienen los nuestros)',"cuartel:P.plantel.filter(q=>!q.caido&&q.hp>0&&!ord.includes(q))" in s)
        chk('las reglas hablan de las legendarias: en la ayuda de la campaña y en la de la pelea','las <b>legendarias</b> las sueltan los jefes' in s and '<b>legendary</b> ones are dropped by bosses' in s and 'Cartas de jefe.' in open(M+'dados.js',encoding='utf8').read())
        # las legendarias se pintan en todos lados (salió en la corrida del 26-dic, t418: «Cannot read properties of undefined (reading 'n')» en la victoria contra un jefe oculto)
        r=await ev("""(()=>{const P=CAMP.P;CAMP.modal={t:'PRUEBA',x:'x',cartas:['d_ultimo','d_garra','d_bazuca','d_cadena']};CAMP.pintar();const a=[...document.querySelectorAll('#camp .cModal .rzE')].map(e=>e.textContent);CAMP.modal=null;
          P.tienda=null;CAMP.ddSurtir();Object.assign(P.tienda,{k:'d_ultimo',k2:'d_garra'});P.fuera=false;CAMP.pintar();return {a}})()""")
        chk('una legendaria se puede enseñar entre cartas para escoger (dice LEGENDARIA)',r['a']==['LEGENDARIA','LEGENDARIA','POCO COMÚN','RARA'],r)
        if not await ev("!!document.querySelector('#camp .cModal.intM')"):
            await g.click('[data-a="tienda"]');await w(700)
        r=await ev("[...document.querySelectorAll('.intL .opB .intRz')].map(e=>e.textContent)");chk('…y también en la pizarra del Intendente',r[:2]==['Legendaria','Legendaria'],r)
        r=await ev("""(()=>{const P=CAMP.P;P.premio={rac:2,elige3:['d_ultimo','d_garra','d_viuda']};P.fuera=true;CAMP.abrir();const o=[CAMP.fase,[...document.querySelectorAll('#camp .v3K .rzE')].map(e=>e.textContent),document.querySelectorAll('#camp .v3K').length];P.premio=null;P.fuera=false;CAMP.abrir();return o})()""")
        chk('…y en la pantalla de victoria (la del jefe oculto, que deja escoger una)',r==['premio',['LEGENDARIA']*3,3],r)
        # 26-dic 01:43 · los dibujos: 35 de las 36 traen el suyo (falta Barrer la trinchera)
        from PIL import Image
        r=await ev("Object.values(DD_CARTAS).filter(c=>"+json.dumps(G+H+W+J5+['garra'])+".includes(c.id)).map(c=>[c.id,c.img])")
        con=[i for i,im in r if im=='d-'+i];sin=[i for i,im in r if im!='d-'+i]
        chk('las 36 cartas nuevas traen su dibujo propio (Barrer la trinchera llegó el 26-dic, v0.99.161), todos a 1320×600',len(con)==36 and sin==[] and all(os.path.exists(M+f'c-d-{i}.jpg') and Image.open(M+f'c-d-{i}.jpg').size==(1320,600) for i in con),[sin,len(con)])
        chk('sus originales quedaron guardados tal como llegaron',all(os.path.exists(M+f'_originales/cartas155/cd-{i}.jpg') and Image.open(M+f'_originales/cartas155/cd-{i}.jpg').size==(2304,1728) for i in con))
        # 26-dic 01:53 · «tienes que ponerlas de otro color»: la carta toma el color de su rareza; y «aquí no salen sus posiciones favoritas»: la figurita en la ficha
        await ev("CAMP.modal=null;try{DADOS._.sim(false)}catch(e){};try{DADOS.cierra&&DADOS.cierra()}catch(e){};DADOS.ojos=0;DADOS.refl=0;DADOS.modo(1);0")
        await ev("""(()=>{const U=['Sánchez','Novak','Haskell','Whitaker','Kaminski'].map((n,j)=>Object.assign({},DD_HT[n],{sid:j?j:'h'}));window._p=DADOS.campana({U,Z:['Oficial infectado','Caminante','Bruto'],bar:{frag:2,chorro:2,rafaga:2,cafe:2,botiq:2},mus:0})})()""")
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.u.some(u=>u.id===DADOS.D.ord[DADOS.D.i])"):break
        await w(500)
        r=await ev("""(()=>{const A=DADOS._,D=DADOS.D;D.u.forEach((q,i)=>{if(q.h.sid!=='h')q.h=Object.assign({},q.h,{gp:i%2,gm:i===1?1-(i%2):null,gt:'d',gx:1})});D.u[1].fila=D.u[1].h.gp;D.u[2].fila=1-D.u[2].h.gp;D.u[3].fila=D.u[3].h.gp;
          D.mano=['frag','bazuca','cadena','lagrande','garra'].map(k=>A.copia(k));DADOS.pinta();
          const col=e=>getComputedStyle(e).borderTopColor,M={};document.querySelectorAll('.mn .ddA').forEach(e=>{M[e.querySelector('b').textContent]=col(e)});
          const F=D.u.map(q=>{const e=document.querySelector(`.ddC[data-id="${q.id}"] .gp`);return [q.n,!!e,e?e.className:'',e?[...e.querySelectorAll('u')].map(u=>u.classList.contains('y')?'y':u.classList.contains('m')?'m':'-').join(''):'']});return {M,F,gp:D.u.map(q=>[q.n,q.h.gp,q.h.gm,q.fila])}})()""")
        Mc=r['M'];chk('en la mano, cada carta trae el color de su rareza: verde la poco común, azul la rara y dorado la legendaria; la común sigue igual',Mc.get('Bazuca')=='rgb(63, 160, 47)' and Mc.get('Reacción en cadena')=='rgb(63, 127, 224)' and Mc.get('La grande')=='rgb(230, 180, 34)' and Mc.get('Garra de Mammon')=='rgb(230, 180, 34)' and Mc.get('Granada de fragmentación')=='rgb(11, 10, 8)',Mc)
        Fd={x[0]:x for x in r['F']}
        chk('en la pelea cada ficha trae la figurita de su fila preferida (amarillo) y de su fila mala (rojo); el sargento no trae',Fd['Sánchez'][1] is False and all(Fd[n][1] for n in ('Novak','Haskell','Whitaker','Kaminski')) and Fd['Novak'][3] in ('mmmyyy','yyymmm','---yyy','yyy---') and Fd['Haskell'][3] in ('yyy---','---yyy'),r['F'])
        chk('…brilla en dorado si ahorita está en su fila y en rojo si está en la mala',' on' in Fd['Novak'][2] and ' on' not in Fd['Haskell'][2] and ' on' in Fd['Whitaker'][2],[r['F'],r['gp']])
        chk('sin errores de la página',E==[],E[:3])
        await b.close()
    print('TOTAL',OK,'bien,',MAL,'mal')
asyncio.run(main())
