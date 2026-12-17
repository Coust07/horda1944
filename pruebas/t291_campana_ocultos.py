# 15-dic · beta 0.18 · CAMINOS OCULTOS al azar (ramales que no están en el mapa hasta que el Explorador los encuentra)
# y JEFES OCULTOS con fases: Sacristán (manda desde un lado), Payaso (se retira y manda más), Trapero (roba cartas),
# Gemelos (uno levanta al otro) y Zancudo (uno muy duro, pisotón). También la música del mapa (de día / de noche).
import asyncio,sys,io,os,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
MAS="""window.gua=()=>CAMP.P.mapa.S.find(x=>x.n.t==='guarida');
window.mapas=n=>{const r=[];CAMP.turbo=true;for(let i=0;i<n;i++){CAMP.nueva();const M=CAMP.P.mapa,col=id=>M.N.find(x=>x.id===id).c;
  r.push({k:M.S.length,g:M.S.filter(s=>s.n.t==='guarida').length,jo:(gua()||{n:{}}).n.jo,or:M.S.map(s=>s.a).sort().join(','),
   cols:M.S.every(s=>col(s.a)>=1&&col(s.a)<=5&&col(s.b)===col(s.a)+1&&s.n.c===col(s.a)+.5),gc:gua()?col(gua().a):9,
   fuera:M.S.every(s=>!M.N.includes(s.n)&&!M.E.some(e=>e[0]===s.n.id||e[1]===s.n.id)),dist:new Set(M.S.map(s=>s.a)).size===M.S.length,
   pos:new Set(M.S.map(s=>s.n.c+'/'+s.n.r)).size===M.S.length,tipos:M.S.map(s=>s.n.t).sort().join(',')})}return r};
// planta al pelotón en la casilla de donde sale un ramal del tipo t (sin descubrirlo)
window.junto=t=>{const P=CAMP.P,s=P.mapa.S.find(x=>x.n.t===t);if(!s)return null;CAMP.salir();P.pos=s.a;if(!P.limpios.includes(s.a))P.limpios.push(s.a);return s};
// pelea contra el jefe k: mapa nuevo, ramal descubierto a la fuerza, informe y primera ronda
window.guarida=async(k,o)=>{o=o||{};CAMP.T.ocultos=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,s=gua();s.n.jo=k;junto('guarida');CAMP.buscaOcultos(CAMP.nodo(s.a),1);
  await CAMP.irA(s.n.id);const f1=CAMP.fase;CAMP.turbo=false;CAMP.pintar();window.INF=document.querySelector('#camp').innerText;CAMP.turbo=true;await CAMP.empezar();
  if(o.solo)for(const z of CAMP.vivos().filter(z=>!z.capo))await mata(z);quietos();return f1};
window.mata=async z=>{if(!(z.hp>0))return;z.hp=1;await CAMP.golpe(z,5,'filo')};window.capo=()=>CAMP.C&&CAMP.C.capo;
window.POZ0=JSON.stringify([CAMP.POZO,CAMP.T.bestia]);
window.llano=()=>{CAMP.T.bestia=0;CAMP.POZO.forEach(a=>{a.length=0;a.push('Caminante')})};
window.real=()=>{const [a,c]=JSON.parse(POZ0);a.forEach((x,i)=>{CAMP.POZO[i].length=0;CAMP.POZO[i].push(...x)});CAMP.T.bestia=c};
window.quietos=()=>CAMP.vivos().forEach(z=>{if(!z.capo)z.atq=0});0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(MAS)

        sec='[Apagado]'
        r=await ev("[CAMP.T.ocultos,(CAMP.nueva(),CAMP.P.mapa.S.length)]")
        chk(r==[0,0],'con ?prueba viene apagado: el mapa no trae ramales (las pruebas viejas no cambian) '+str(r))

        sec='[Mapa]'
        await ev("CAMP.T.ocultos=1")
        R=await ev("mapas(300)")
        chk(all(x['k'] in (2,3) for x in R) and {x['k'] for x in R}=={2,3},'cada mapa trae 2 o 3 ramales, y salen de las dos cantidades')
        chk(all(x['g']==1 for x in R),'siempre hay exactamente una guarida por mapa')
        chk(all(x['cols'] for x in R),'salen de las columnas 1 a 5, quedan a medio camino y desembocan en la columna siguiente')
        chk(all(x['gc']>=2 for x in R),'la guarida nunca sale de la primera columna')
        chk(all(x['fuera'] for x in R),'sin descubrir NO están en el mapa: ni casilla ni camino (la niebla, el Explorador y el bot no los ven)')
        chk(all(x['dist'] and x['pos'] for x in R),'no salen dos ramales de la misma casilla ni caen en el mismo lugar')
        chk(len({x['or'] for x in R})>=40,'cambian de lugar de un mapa a otro: %d repartos distintos en 300 mapas'%len({x['or'] for x in R}))
        chk({x['jo'] for x in R}=={'sacristan','trapero','gemelos','zancudo','payaso'},'en 300 mapas salen los cinco jefes '+str(sorted({x['jo'] for x in R})))
        chk(len({x['tipos'] for x in R})>=3,'el contenido también cambia '+str(sorted({x['tipos'] for x in R})))
        r=await ev("(()=>{CAMP.turbo=false;localStorage.removeItem('nmd1944_jo');const a=[];for(let i=0;i<5;i++){CAMP.nueva();a.push(gua().n.jo)}CAMP.turbo=true;return a})()")
        chk(len(set(r))==5 and r[0]=='sacristan','jugando de verdad rotan: cinco campañas seguidas, cinco jefes distintos, y empieza el del mapa 1 '+str(r))
        r=await ev("(()=>{const v=CAMP.T.joRota;CAMP.T.joRota=0;const a=[1,2,3,4,5].map(n=>CAMP.joCual(n));CAMP.T.joRota=v;return a})()")
        chk(r==['sacristan','trapero','gemelos','zancudo','payaso'],'sin rotación cada mapa tiene el suyo y el Payaso es el del mapa 5 '+str(r))

        sec='[Hallazgo]'
        r=await ev("""(()=>{CAMP.nueva();const P=CAMP.P,s=junto('alijo')||junto('reliquia')||junto('refugio'),n0=P.mapa.N.length,e0=P.mapa.E.length;P.expl.rg='S';CAMP.llegar(CAMP.nodo(s.a));
          const al=CAMP.alcanzables().find(a=>a.n===s.n);return [s.v,P.mapa.N.length-n0,P.mapa.E.length-e0,!!al,al&&al.atajo,CAMP.conoce(s.n),P.stats.ocultos,P.mapa.E.filter(e=>e[2]===2).length]})()""")
        chk(r==[1,1,2,True,False,True,1,2],'un Explorador S lo encuentra al llegar: aparece la casilla con sus dos caminos, se puede ir y no cuenta como atajo '+str(r))
        r=await ev("""(()=>{CAMP.nueva();const P=CAMP.P,s=junto('guarida'),az=Math.random;P.expl.rg='E';Math.random=()=>.99;CAMP.llegar(CAMP.nodo(s.a));Math.random=az;
          const a=[s.v,s.pista,CAMP.ocPista(),P.mapa.N.includes(s.n)];CAMP.turbo=false;CAMP.fase='mapa';CAMP.pintar();const bt=document.querySelector('#camp [data-a=busca]'),o0=P.otear;if(bt)bt.click();
          a.push(!!bt,o0-P.otear,s.v,P.mapa.N.includes(s.n),document.querySelectorAll('#camp .nd.sec').length,document.querySelectorAll('#camp path.secreto').length,!!document.querySelector('#camp [data-a=busca]'));CAMP.turbo=true;return a})()""")
        chk(r[:4]==[0,1,True,False],'si falla la tirada no aparece, pero queda la pista '+str(r[:4]))
        chk(r[4:]==[True,1,1,True,1,2,False],'BUSCAR EL PASO gasta 1 de OTEAR, lo encuentra seguro, lo dibuja en dorado y el botón se va '+str(r[4:]))
        r=await ev("""(()=>{const t=[];for(const rg of ['E','C','S']){let n=0;for(let i=0;i<400;i++){CAMP.nueva();const P=CAMP.P,s=junto('guarida');P.expl.rg=rg;if(CAMP.buscaOcultos(CAMP.nodo(s.a)).length)n++}t.push(n/400)}return t})()""")
        chk(.22<r[0]<.38 and .5<r[1]<.7 and r[2]==1,'mejor rango, más fácil: E %.2f · C %.2f · S %.2f'%tuple(r))

        sec='[Contenido]'
        r=await ev("""(async()=>{let s;do{CAMP.nueva();s=junto('alijo')}while(!s);const P=CAMP.P,m0=P.mazo.length,r0=P.rac;CAMP.buscaOcultos(CAMP.nodo(s.a),1);await CAMP.irA(s.n.id);const m=CAMP.modal,a=[CAMP.fase,m&&m.cartas&&m.cartas.length,new Set(m.cartas).size,r0-P.rac,P.pos===s.n.id];
          CAMP.turbo=false;CAMP.pintar();document.querySelector('#camp [data-a=toma]').click();CAMP.turbo=true;a.push(P.mazo.length-m0,!CAMP.modal,CAMP.alcanzables().length,CAMP.alcanzables()[0].n.id===s.b);return a})()""")
        chk(r==['mapa',3,3,1,True,1,True,1,True],'ALIJO: cuesta una parada, ofrece 3 cartas distintas, te llevas una y el ramal desemboca en el mapa '+str(r))
        r=await ev("""(async()=>{let s;do{CAMP.nueva();s=junto('reliquia')}while(!s);const P=CAMP.P;CAMP.buscaOcultos(CAMP.nodo(s.a),1);await CAMP.irA(s.n.id);return [(P.legado||[]).length,!!CAMP.modal,(P.legado||[{}])[0].k in CAMP.AMU]})()""")
        chk(r==[1,True,True],'RELIQUIA: te deja un amuleto '+str(r))
        r=await ev("""(async()=>{let s;do{CAMP.nueva();s=junto('refugio')}while(!s);const P=CAMP.P,n0=P.plantel.length;P.van=P.van.slice(0,4);CAMP.buscaOcultos(CAMP.nodo(s.a),1);await CAMP.irA(s.n.id);const q=P.plantel[P.plantel.length-1];return [P.plantel.length-n0,q.rg!=='E',P.van.includes(q.id),!!CAMP.modal]})()""")
        chk(r==[1,True,True,True],'REFUGIO: se suma un soldado que nunca es rango E, y si hay lugar sale contigo '+str(r))

        sec='[Sacristán]'
        await ev("llano()")
        f=await ev("guarida('sacristan')")
        r=await ev("[CAMP.C.tipo,CAMP.C.jo,!!CAMP.C.lado,CAMP.vivos().some(z=>z.capo),CAMP.vivos().length,INF.includes('El Sacristán'),INF.includes('Manda desde un lado'),CAMP.joLado().includes('jlado')]")
        chk(f=='informe' and r==['oculto','sacristan',True,False,3,True,True,True],'empieza a un lado: no está en la mesa, hay 3 de su horda, el informe lo explica y su carta sale aparte '+str(r))
        r=await ev("(async()=>{await CAMP.finRonda();quietos();const a=CAMP.vivos().length;await CAMP.finRonda();quietos();const b=CAMP.vivos().length;await CAMP.finRonda();quietos();return [a,b,CAMP.vivos().length,!!CAMP.C.lado]})()")
        chk(r==[4,5,5,True],'toca la campana: llega otro cada ronda, hasta 5 en la mesa '+str(r))
        r=await ev("(async()=>{for(const z of CAMP.vivos())await mata(z);const a=[CAMP.fase,CAMP.vivos().length,!!CAMP.C.lado];await CAMP.finRonda();const z=capo();return a.concat([CAMP.fase,!!CAMP.C.lado,CAMP.vivos().length,CAMP.vivos()[0]===z,z.hp===z.max])})()")
        chk(r==['pelea',0,True,'pelea',False,1,True,True],'acabar con la horda NO gana la pelea: a la ronda siguiente baja él a pelear '+str(r))
        r=await ev("(async()=>{const z=capo();z.atq=0;z.hp=Math.floor(z.max/2);await CAMP.finRonda();quietos();const a=[!!CAMP.C.lado,CAMP.vivos().some(x=>x.capo),CAMP.vivos().length>=5,z.hp===Math.floor(z.max/2)];for(const x of CAMP.vivos())await mata(x);await CAMP.finRonda();a.push(!!CAMP.C.lado,CAMP.vivos()[0]===z);z.hp=5;await CAMP.finRonda();a.push(!!CAMP.C.lado,CAMP.vivos()[0]===z);return a})()")
        chk(r==[True,False,True,True,False,True,False,True],'a media vida se retira una vez (sin perder vida) y llama a 5; baja de nuevo y la segunda vez ya no se va '+str(r))
        r=await ev("(async()=>{const P=CAMP.P,l0=(P.legado||[]).length;await mata(capo());const a=[CAMP.vivos().length];await CAMP.finRonda();const R=P.premio||{};return a.concat([CAMP.fase,R.jo,R.tipo,!!(R.botin&&R.botin.length===3),(P.legado||[]).length-l0,P.jo.sacristan,R.joAmu,P.pos===gua().n.id])})()")
        chk(r==[0,'premio','sacristan','oculto',True,1,1,True,True],'al caer, huye lo demás y ganas: botín de élite, un amuleto y queda anotado '+str(r))

        sec='[Payaso]'
        await ev("guarida('payaso')")
        r=await ev("(()=>{const z=capo(),py=CAMP.vivos().filter(x=>x.n==='Payasito');return [py.length,!!CAMP.C.lado,CAMP.danoNuevo(z,10,'bala',0,0,1),CAMP.danoNuevo(z,7,'expl',0,1,1),CAMP.danoNuevo(py[0],4,'bala',0,0,1),CAMP.joTag(z).includes('MITAD')]})()")
        chk(r==[2,False,5,4,4,True],'con Payasitos en la mesa todo golpe le hace la mitad (a ellos no) y la ficha lo avisa '+str(r))
        r=await ev("(async()=>{const z=capo();for(const x of CAMP.vivos().filter(x=>x.n==='Payasito'))await mata(x);const a=[CAMP.danoNuevo(z,10,'bala',0,0,1),CAMP.fase];z.atq=0;z.hp=Math.floor(z.max/2);await CAMP.finRonda();quietos();a.push(!!CAMP.C.lado,CAMP.vivos().filter(x=>x.n==='Payasito').length,CAMP.vivos().some(x=>x.capo),CAMP.joLado().includes('TELÓN'));return a})()")
        chk(r==[10,'pelea',True,3,False,True],'sin Payasitos le pegas completo; a media vida se esconde tras el telón y manda 3 '+str(r))
        r=await ev("(async()=>{const m0=CAMP.C.mano.length;await CAMP.finRonda();quietos();const m1=CAMP.C.mano.length;await CAMP.finRonda();quietos();const m2=CAMP.C.mano.length;for(const x of CAMP.vivos())await mata(x);const z=capo(),a0=z.atq;await CAMP.finRonda();return [m0,m1,m2,!!CAMP.C.lado,CAMP.vivos()[0]===z,z.atq-a0]})()")
        chk(r==[5,5,4,False,True,1],'mientras se ríe robas una carta menos (desde la ronda siguiente); al caer los Payasitos vuelve y pega 1 más '+str(r))

        sec='[Trapero]'
        await ev("guarida('trapero',{solo:1})")
        r=await ev("(async()=>{const z=capo(),a0=z.atq,a=[CAMP.C.mano.length,(CAMP.C.costal||[]).length];for(let i=0;i<4;i++){await CAMP.finRonda();a.push(CAMP.C.mano.length,CAMP.C.costal.length,z.atq-a0)}return a.concat([CAMP.joTag(z).includes('COSTAL 4'),a0])})()")
        chk(r[:2]==[5,0] and r[2:5]==[4,1,0] and r[5:8]==[4,2,1] and r[8:11]==[4,3,1] and r[11:14]==[4,4,2] and r[14],'cada ronda te quita una carta de la mano; cada 2 en el costal pega 1 más (tope +3) '+str(r))
        r=await ev("(async()=>{const P=CAMP.P,n=P.mazo.length;await mata(capo());await CAMP.finRonda();return [CAMP.fase,P.mazo.length===n,(P.premio||{}).jo]})()")
        chk(r==['premio',True,'trapero'],'al caer ganas y tu baraja sigue completa: lo del costal solo era para esa pelea '+str(r))

        sec='[Gemelos]'
        await ev("guarida('gemelos')")
        r=await ev("(async()=>{const g=CAMP.vivos().filter(z=>z.capo),[a,b]=g;g.forEach(z=>z.atq=0);const r0=CAMP.C.ronda,o=[g.length,a.max===b.max&&a.max>=18,a.nom!==b.nom];await mata(a);o.push(CAMP.fase,CAMP.vivos().length,(CAMP.C.gemM||[]).length,CAMP.joTag(b).includes('EN 2'));await CAMP.finRonda();o.push(CAMP.vivos().length,CAMP.joTag(b).includes('EN 1'));await CAMP.finRonda();o.push(CAMP.vivos().length,a.hp===Math.ceil(a.max/2),CAMP.C.ronda-r0,CAMP.C.gemM.length);return o})()")
        chk(r==[2,True,True,'pelea',1,1,True,1,True,2,True,2,0],'son dos; si queda uno vivo levanta al otro con media vida al terminar la ronda siguiente, y la ficha cuenta lo que falta '+str(r))
        r=await ev("(async()=>{const g=CAMP.vivos().filter(z=>z.capo);await mata(g[0]);await mata(g[1]);await CAMP.finRonda();return [CAMP.fase,(CAMP.P.premio||{}).jo]})()")
        chk(r==['premio','gemelos'],'tumbar a los dos antes de que se levanten gana la pelea '+str(r))

        sec='[Zancudo]'
        await ev("guarida('zancudo',{solo:1})")
        r=await ev("""(async()=>{const z=capo();z.atq=0;const fr=()=>CAMP.C.mesa.filter(u=>u.s.hp>0&&u.pos<3),tr=()=>CAMP.C.mesa.filter(u=>u.s.hp>0&&u.pos>=3),o=[CAMP.ZC['El Zancudo'].perf,CAMP.joTag(z).includes('PISA')];
          fr().forEach(u=>{u.s.hp=u.s.hpMax});const f0=fr().map(u=>u.s.hp);await CAMP.finRonda();quietos();z.atq=0;const f1=fr();o.push(CAMP.C.ronda,f1.length>0,f1.every(u=>u.s.hpMax-u.s.hp===2),tr().every(u=>u.s.hp===u.s.hpMax));
          await CAMP.finRonda();quietos();const m3=CAMP.C.mesa.slice(),h3=m3.map(u=>u.s.hp).join();z.quema=3;await CAMP.finRonda();o.push(CAMP.C.ronda,m3.map(u=>u.s.hp).join()===h3,z.quema);delete z.quema;z.quema=0;m3.forEach(u=>u.s.hp=u.s.hpMax);await CAMP.finRonda();await CAMP.finRonda();o.push(CAMP.C.ronda,m3.filter(u=>u.pos<3&&u.s.hp>0).every(u=>u.s.hpMax-u.s.hp===2));return o})()""")
        chk(r[:6]==[1,True,2,True,True,True],'su golpe ignora blindaje; en la ronda 2 el pisotón le quita 2 a cada uno del frente y nada a los de atrás, y lo avisa antes '+str(r[:6]))
        chk(r[6:8]==[4,True],'si está ardiendo cuando le toca pisar (ronda 4), no pisa '+str(r[6:]))
        chk(r[9:]==[6,True],'ya apagado, en la ronda 6 vuelve a pisar '+str(r[9:]))

        sec='[Bot]'
        await ev("real()")
        r=await ev("""(async()=>{const o={n:0,gana:0,jo:0,oc:0,err:0};CAMP.T.botOc=1;const v=CAMP.T.ocVe;CAMP.T.ocVe=[1,1,1,1,1,1];for(let i=0;i<12;i++){CAMP.nueva();try{const x=await CAMP.auto(500);o.n++;if(x.fin==='mapa1')o.gana++;o.jo+=CAMP.P.stats.jefesOc||0;o.oc+=CAMP.P.stats.ocultos||0}catch(e){o.err++;o.e=String(e)}}CAMP.T.botOc=0;CAMP.T.ocVe=v;return o})()""")
        chk(r['n']==12 and r['err']==0 and r['oc']>0,'12 campañas del bot tomando ramales y guaridas: ninguna se atora ni truena '+json.dumps(r))

        sec='[Música]'
        r=await ev("fetch('index.html').then(x=>x.text()).then(t=>[t.includes(\"mapa:'mus/m-mapa.mp3','mapa-noche':'mus/m-mapa-noche.mp3'\"),/MUS_VOL=\{mapa:\.5,/.test(t)&&t.includes(\"'mapa-noche':.47\")])")
        chk(r==[True,True],'las dos pistas del mapa están registradas con su volumen '+str(r))
        r=await ev("Promise.all(['mus/m-mapa.mp3','mus/m-mapa-noche.mp3'].map(u=>fetch(u,{method:'HEAD'}).then(x=>x.ok)))")
        chk(r==[True,True],'los dos archivos están en la carpeta mus/ '+str(r))
        r=await ev("(()=>{CAMP.turbo=false;CAMP.nueva();const P=CAMP.P;CAMP.salir();CAMP.MAPA.mus=null;CAMP.musMapa();const a=CAMP.MAPA.mus;P.hoy=99;CAMP.MAPA.mus=null;CAMP.musMapa();const b=CAMP.MAPA.mus;CAMP.turbo=true;return [a,b]})()")
        chk(r==['mapa','mapa-noche'],'en el mapa suena la de día y, al caer la noche, la de noche '+str(r))

        await b.close()
        print('ERRORES JS:',errs[:4])
        chk(not errs,'sin errores de JavaScript')
        print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
