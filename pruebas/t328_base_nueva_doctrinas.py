# BASE NUEVA, doctrinas (etapa 72): etiquetas, 25 cartas nuevas y sus efectos, 8 «al quemarla», mazos por héroe,
# botín por familia, Intendente por héroe y el bot. Sin ?nueva no existen
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:400])
PREP="""(async(h)=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;if(h){P.heroe=h}P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=9;C.muni=100;
 CAMP.vivos().forEach(z=>{if(/Reflector/.test(z.n))z.hp=0});CAMP.vivos().forEach(z=>{z.blin=0;z.quema=0;z.supr=0;z.marca=0;z.ocu=0;z.tierra=0;z.af={};z.prov=0;});const big=CAMP.zom('Caminante',false);big.hp=big.max=999;C.grupos.push([big]);return 1})"""
# mete una carta a la mano y la juega
JUEGA="""(async(k,o)=>{const C=CAMP.C;C.mano.push(k);const i=C.mano.length-1;await CAMP.jugarCarta(i,o||undefined);return C.mano.includes(k)?'quedo':'jugada'})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url,h=None):
            await pg.goto(url);await pg.wait_for_timeout(1400)
            await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(200)
            await ev(PREP+"(%s)"%('null' if not h else "'%s'"%h))
        async def juega(k,o='null'):
            return await ev(JUEGA+"('%s',%s)"%(k,o))
        # grupo grande con zombis de 20
        GRUPO="""(()=>{const C=CAMP.C;let g=C.grupos.map(g=>g.filter(z=>z.hp>0)).sort((a,b)=>b.length-a.length)[0];g.forEach(z=>{z.hp=z.max=20});return g.map(z=>z.id)})()"""
        HP="""(ids=>CAMP.vivos().concat(CAMP.C.grupos.flat()).filter((z,i,a)=>ids.includes(z.id)&&a.indexOf(z)===i).map(z=>z.hp))"""
        Z0="CAMP.vivos().find(z=>z.id===%r)"
        await abre('http://localhost:8766/index.html?prueba')
        r=await ev("({T:CAMP.T.doctrinas,c:!!CAMP.CARTAS.combustible,pr:CAMP.PREMIOS.includes('impetu'),m:CAMP.P.mazo.join(',')})");chk('sin ?nueva no hay doctrinas',not r['T'] and not r['c'] and not r['pr'],r)
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(()=>{const n=CAMP.DOCS_NUEVAS.filter(k=>CAMP.CARTAS[k]&&CAMP.docDe(k)).length,pr=CAMP.DOCS_NUEVAS.every(k=>CAMP.PREMIOS.includes(k)===(k!=='relevoguardia')),cuenta={};Object.keys(CAMP.DOC).forEach(k=>{if(!CAMP.DOCS_NUEVAS.includes(k)){const d=CAMP.DOC[k];cuenta[d]=(cuenta[d]||0)+1}});const nv={};CAMP.DOCS_NUEVAS.forEach(k=>{const d=CAMP.docDe(k);nv[d]=(nv[d]||0)+1});return {n,pr,cuenta,nv,mej:!!CAMP.CARTAS['combustible+agil']||Object.keys(CAMP.CARTAS).some(q=>CAMP.CARTAS[q].base==='combustible')}})()""")
        chk('35 cartas con doctrina y salen de premio (menos Relevo de guardia, que ya va en Relevo)',r['n']==35 and r['pr'],r)
        chk('reparto de las cartas actuales 2/9/11/14/4',r['cuenta']=={'fuego':2,'emb':9,'fortin':11,'asalto':14,'arti':4},r['cuenta'])
        chk('las nuevas: fuego 8, artillería 6, emboscada 5, fortín 7, asalto 9',r['nv']=={'fuego':8,'arti':6,'emb':5,'fortin':7,'asalto':9},r['nv'])
        chk('las cartas nuevas tienen variantes de mejora',r['mej'],r)
        r=await ev("(()=>{const o=CAMP.objCarta('combustible'),m=CAMP.objCarta('molotov'),g=CAMP.objCarta('garand');return {d:o.doc&&o.doc.n,q:/Al quemarla/.test(o.x),md:m.doc&&m.doc.n,gq:/Al quemarla/.test(g.x),gd:g.doc}})()")
        chk('la carta enseña su doctrina y la línea «Al quemarla»',r['d']=='Fuego' and r['q'] and r['md']=='Fuego' and not r['gq'] and r['gd'] is None,r)
        r=await ev("({f:CAMP.mazoHe('fusilero').join(','),r:CAMP.mazoHe('medico'),m:CAMP.mazoHe('demoliciones'),b:CAMP.mazoHe('francotirador'),pq:CAMP.MAZO_PQ.concat(CAMP.TR_INI,CAMP.FUS_INI).join(',')})")
        chk('mazo de Sánchez: el de antes más sus 2 trampas y sus 3 accesorios',r['f']==r['pq'],r)
        chk('mazos de Russo, Muro y Becker con sus 3 flexibles',all(k in r['r'] for k in ['sulfamida','torniquete','firmes']) and all(k in r['m'] for k in ['granada','molotov','doblecarga']) and all(k in r['b'] for k in ['marcado','paciencia','humo']) and 'cuchillo' not in r['m'] and len(r['b'])==17,r)
        r=await ev("(()=>{const P=CAMP.P,m0=P.mazo.slice(),ps=P.stats.peleas;P.stats.peleas=0;P.heroe='fusilero';P.mazo=CAMP.mazoHe('fusilero');CAMP.docCambiaHe('fusilero','demoliciones');const m=P.mazo.slice();P.mazo=m0;P.stats.peleas=ps;return m})()")
        chk('cambiar de héroe antes de salir cambia las 3 flexibles',all(k in r for k in ['granada','molotov','doblecarga']) and 'cafe' not in r,r)
        r=await ev("(()=>{const P=CAMP.P,pl=P.plantel.slice(),van=P.van.slice();const s=pl.find(x=>x.cl==='lanzallamas')||pl[0];const c0=s.cl;s.cl='lanzallamas';P.van=[s.id];let ok=0;for(let i=0;i<30;i++){const L=CAMP.docL('garand');if(L.length===2&&L.every(k=>CAMP.docDe(k)==='fuego'))ok++}s.cl=c0;P.van=van;return ok})()")
        chk('el botín ofrece primero cartas de la doctrina de tu familia',r==30,r)
        r=await ev("(()=>{const P=CAMP.P;P.heroe='demoliciones';let ok=0;for(let i=0;i<20;i++){P.tienda=null;CAMP.surtir();const d=CAMP.docDe(P.tienda.k2);if(d==='fuego'||d==='arti')ok++}P.rac=20;const n=P.mazo.length,k2=P.tienda.k2;const c=CAMP.comprar('carta2');return {ok,c,n2:P.mazo.length-n,ult:P.mazo[P.mazo.length-1]===k2}})()")
        chk('el Intendente vende una de la doctrina de tu héroe y se compra',r['ok']==20 and r['c'] and r['n2']==1 and r['ult'],r)
        # ---- fuego ----
        ids=await ev(GRUPO);await ev(f"(ids=>{{const z=CAMP.vivos().find(z=>z.id===ids[0]);z.quema=2}})({ids!r})")
        await juega('combustible',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0])
        r=await ev(f"(ids=>CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>z.quema))({ids!r})");chk('Combustible: el que ardía +2 rondas, los demás 1',r[0]==4 and all(q==1 for q in r[1:]),r)
        h0=await ev(HP+f"({ids!r})");await juega('soplar');h1=await ev(HP+f"({ids!r})");q=await ev(f"(ids=>CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>z.quema))({ids!r})")
        chk('Soplar las brasas: todos los que arden reciben su fuego sin perder rondas',all(a>b for a,b in zip(h0,h1)) and q==r,(h0,h1,q))
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        await juega('gasolina',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0]);r=await ev(f"""(async ids=>{{const z=CAMP.vivos().find(z=>z.id===ids[0]);const e=z.empapa;CAMP.C.quien='heroe';await CAMP.golpe(z,2,'fuego');CAMP.C.quien=null;return {{e,hp:z.hp,e2:z.empapa,m:CAMP.P.mazo.includes('gasolina')}}}})({ids!r})""")
        chk('Lata de gasolina: el siguiente fuego hace el doble una vez',r['e']==1 and r['hp']==16 and not r['e2'],r)
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO);m0=await ev("CAMP.C.muni")
        await juega('fosforo',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0]);r=await ev(f"(ids=>CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>[z.hp,z.quema]))({ids!r})");m1=await ev("CAMP.C.muni")
        chk('Fósforo blanco: 3 de fuego a la agrupación, arden 3 y gasta 20',all(x[0]==17 and x[1]==3 for x in r) and m0-m1==20,(r,m0,m1))
        r=await ev("(()=>{const z=CAMP.vivos()[0];z.quema=2;z.atq=3;const a=CAMP.atqZ(z);CAMP.C.humoN=1;const b=CAMP.atqZ(z);CAMP.C.humoN=0;return [a,b]})()");await juega('humonegro');r2=await ev("(()=>{const z=CAMP.vivos()[0];return CAMP.atqZ(z)})()")
        chk('Humo negro: los que arden pegan 1 menos',r[0]-r[1]==1 and r2==r[1],(r,r2))
        await abre('http://localhost:8766/index.html?prueba&nueva');await juega('zanja')
        r=await ev("""(async()=>{const C=CAMP.C;C.ronda=2;const z=CAMP.zom('Caminante',false);C.grupos[0].push(z);await CAMP.docNuevos();return z.quema})()""");chk('Zanja de fuego: el que llega entra ardiendo',r==1,r)
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        await juega('reguero');r=await ev(f"""(async ids=>{{const L=CAMP.vivos().filter(z=>ids.includes(z.id));if(L.length<2)return 'skip';const [a,b2]=L;a.quema=2;a.hp=1;CAMP.C.quien='heroe';await CAMP.golpe(a,5,'bala');CAMP.C.quien=null;return b2.quema}})({ids!r})""")
        if r!='skip': chk('Reguero: al morir uno ardiendo, el fuego salta al siguiente',r>=1,r)
        # ---- artillería ----
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        await juega('doblecarga');await juega('granada',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0])
        r=await ev(f"(ids=>CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>[z.hp,z.supr]))({ids!r})");d=await ev("CAMP.C.doble")
        chk('Doble carga: la granada hace +2 a todos y suprime',all(x[0]==14 and x[1]>=1 for x in r) and d is None,(r,d))
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        await juega('crater');await juega('granada',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0])
        r=await ev(f"(ids=>CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>[z.hp,z.supr,z.noCuela===CAMP.C.ronda]))({ids!r})")
        chk('Cráter: tras la granada quedan suprimidos y sin colarse',all(x[0]==16 and x[1]>=1 and x[2] for x in r),r)
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        r=await juega('pedirfuego',"{z:CAMP.vivos().find(z=>z.id===%r)}"%ids[0]);sen=await ev("CAMP.enPie().some(u=>u.cl==='senalero')")
        r=await ev(f"""(async ids=>{{const C=CAMP.C;C.ronda++;await CAMP.docInicio();return CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>z.hp)}})({ids!r})""")
        chk('Pedir fuego: cae al empezar tu turno (6 con Señalero, 4 sin)',all(h==(14 if sen else 16) for h in r),(r,sen))
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev("CAMP.vivos().forEach(z=>{z.hp=z.max=20})")
        await juega('barrera');r=await ev("""(async()=>{const C=CAMP.C,L=CAMP.vivos();C.ronda++;await CAMP.docInicio();const a=L.map(z=>z.hp);C.ronda++;await CAMP.docInicio();const b=L.map(z=>z.hp);C.ronda++;await CAMP.docInicio();const c=L.map(z=>z.hp);return {a,b,c}})()""")
        chk('Barrera rodante: 2 a todos dos turnos seguidos y se acaba',all(x==18 for x in r['a']) and all(x==16 for x in r['b']) and r['c']==r['b'],r)
        r=await juega('correccion');chk('Corrección de tiro sin morteros no se juega',r=='quedo',r)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie()[0],z=CAMP.vivos()[0];z.hp=z.max=30;C.mort=[{u,z,g:[z]}];C.mano.push('correccion');await CAMP.jugarCarta(C.mano.length-1);return {hp:z.hp,m:C.mort.length}})()""");chk('Corrección de tiro: el mortero cae ya',r['hp']<30 and r['m']==0,r)
        r=await ev("""(async()=>{const u=CAMP.enPie().find(u=>u.cl!=='granadero');const C=CAMP.C;C.mano.push('cargahueca');await CAMP.jugarCarta(C.mano.length-1,{u});const no=!u.hueca;const c0=u.cl;u.cl='granadero';await CAMP.jugarCarta(C.mano.length-1,{u});const si=u.hueca===1;C.quien=u;const r=CAMP.docPre({hp:9,supr:0},4,'expl',0);C.quien=null;u.cl=c0;return {no,si,perf:r[1]}})()""")
        chk('Carga hueca: solo Granadero y sus explosiones perforan',r['no'] and r['si'] and r['perf']==1,r)
        # ---- emboscada ----
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await juega('nadievio');n0=await ev("CAMP.C.mano.length");await ev("CAMP.C.ocuMato=CAMP.C.ronda");r2=await juega('nadievio');n1=await ev("CAMP.C.mano.length")
        chk('Nadie los vio: solo si un oculto mató, y robas 2',r=='quedo' and n1==n0+2,(r,r2,n0,n1))
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie().find(u=>u.cl!=='tirador'&&!u.oculto);C.mano.push('sombra');await CAMP.jugarCarta(C.mano.length-1,{u});const a=u.oculto;const z=CAMP.vivos()[0];z.hp=z.max=40;u.usado=false;await CAMP.atacar(u,z);return {a,b:u.oculto,ok:u.ocuAt===C.ronda}})()""")
        chk('Sombra: se oculta y se descubre al atacar',r['a'] and not r['b'],r)
        r=await ev("""(async()=>{const C=CAMP.C,R=CAMP.zom('El Reflector',false);C.grupos[0].push(R);const u=CAMP.enPie().find(u=>!u.oculto);C.mano.push('sombra');await CAMP.jugarCarta(C.mano.length-1,{u});R.hp=0;return u.oculto})()""");chk('Sombra no funciona con el Reflector vivo',r is False,r)
        r=await ev("""(async()=>{const C=CAMP.C,z=CAMP.vivos()[0];z.hp=z.max=20;z.blin=5;z.marca=1;C.mano.push('gracia');await CAMP.jugarCarta(C.mano.length-1);return {hp:z.hp,m:z.marca}})()""");chk('Tiro de gracia: 3 sin blindaje y sigue marcado',r=={'hp':17,'m':1},r)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie().find(u=>u.cl==='tirador');if(!u)return 'skip';u.usado=false;C.mano.push('paciencia');await CAMP.jugarCarta(C.mano.length-1,{u});const set=u.paciR===C.ronda;const z=CAMP.vivos()[0],d1=CAMP.dano(u,7,'bala');CAMP.docFin(u);const d2=CAMP.dano(u,7,'bala');return {set,x:u.paciX,d1,d2}})()""")
        if r!='skip': chk('Paciencia: si no dispara, su siguiente disparo hace el doble',r['set'] and r['x']==1 and r['d2']==2*r['d1'],r)
        # ---- fortín ----
        await abre('http://localhost:8766/index.html?prueba&nueva');ids=await ev(GRUPO)
        r=await ev(f"""(async ids=>{{const C=CAMP.C;const fr=CAMP.enPie().filter(u=>u.pos<3);fr.forEach(u=>{{u.blind=5}});const b=Math.min(6,fr.reduce((a,u)=>a+CAMP.blindDe(u),0));C.mano.push('contragolpe');await CAMP.jugarCarta(C.mano.length-1,{{z:CAMP.vivos().find(z=>z.id===ids[0])}});return {{b,hp:CAMP.vivos().filter(z=>ids.includes(z.id)).map(z=>z.hp)}}}})({ids!r})""")
        chk('Contragolpe: daño igual al Blindaje del frente, máximo 6',r['b']==6 and max(20-h for h in r['hp'])==6 and min(20-h for h in r['hp'])>=4,r)
        await juega('zonabatida');r=await ev("""(()=>{const C=CAMP.C;C.quien='heroe';const a=CAMP.docPre({supr:1,hp:9},3,'bala',0)[0],b=CAMP.docPre({supr:0,hp:9},3,'bala',0)[0];C.quien=null;return [a,b]})()""");chk('Zona batida: los suprimidos reciben +1',r==[4,3],r)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie().find(u=>u.pos===0),v=CAMP.enMesa?null:null;const w=CAMP.enPie().find(x=>x.pos===3);if(!u||!w)return 'skip';u.blind=2;w.blind=0;C.mano.push('relevoguardia');await CAMP.jugarCarta(C.mano.length-1,{u});return {u:u.pos,w:w.pos,wb:w.blind,ub:u.blind}})()""")
        if r!='skip': chk('Relevo de guardia: cambia con el de atrás y le pasa el Blindaje',r=={'u':3,'w':0,'wb':2,'ub':0},r)
        await juega('atrincherarse');r=await ev("CAMP.C.atrin===CAMP.C.ronda");chk('Atrincherarse queda activo esta ronda',r)
        # ---- asalto ----
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C,z=CAMP.vivos()[0];z.hp=z.max=9;C.mano.push('rematar');await CAMP.jugarCarta(C.mano.length-1,{z});const q=C.mano.includes('rematar');z.hp=2;await CAMP.jugarCarta(C.mano.length-1,{z});return {q,hp:z.hp}})()""");chk('Rematar: solo con 3 o menos y un soldado lo remata',r['q'] and r['hp']<=0,r)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano.push('carguen');await CAMP.jugarCarta(C.mano.length-1);const u=CAMP.enPie().find(u=>u.pos<3),w=CAMP.enPie().find(u=>u.pos>=3);const a=CAMP.docD(u),b=w?CAMP.docD(w):0;u.usado=false;const bl=u.blind;CAMP.resguardar(u);return {a,b,cub:u.blind===bl}})()""");chk('¡Carguen!: +2 al frente y no se resguardan',r=={'a':2,'b':0,'cub':True},r)
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C;C.mano.push('impetu');await CAMP.jugarCarta(C.mano.length-1);C.mano.push('sincuartel');await CAMP.jugarCarta(C.mano.length-1);const m0=C.muni,d0=C.mando;C.quien='heroe';const L=CAMP.vivos().slice(0,3);for(const z of L){z.hp=1;await CAMP.golpe(z,5,'bala')}C.quien=null;return {mun:C.muni-m0,mando:C.mando-d0,n:L.length}})()""")
        chk('Ímpetu +10 solo la primera baja; Sin cuartel +1 de Mando por baja, máximo 2',r['mun']==10 and r['mando']==min(2,r['n']),r)
        # ---- al quemarla ----
        await abre('http://localhost:8766/index.html?prueba&nueva')
        Q="""(k=>{const C=CAMP.C;C.mano.push(k);const n=C.mano.length,cob=C.heroCob;CAMP.quemarCarta(C.mano.length-1);return {dn:C.mano.length-n,cob:C.heroCob-cob}})"""
        r=await ev(Q+"('cafe')");chk('Café quemado: robas 1',r['dn']==0,r)
        r=await ev(Q+"('sacos')");chk('Sacos quemados: Cobertura 1',r['cob']==1,r)
        await ev(Q+"('molotov')");r=await ev("CAMP.vivos().some(z=>z.quema>0)");chk('Molotov quemada: un zombi queda ardiendo',r)
        await ev(Q+"('combustible')");r=await ev("(()=>{const C=CAMP.C;C.quien='heroe';const a=CAMP.docPre({hp:9},2,'fuego',0)[0];CAMP.docRev();const b=CAMP.docPre({hp:9},2,'fuego',0)[0];C.quien=null;return [a,b]})()");chk('Combustible quemado: tu próximo fuego +1, una vez',r==[3,2],r)
        await ev(Q+"('doblecarga')");r=await ev("(()=>{const C=CAMP.C;C.quien='heroe';const a=CAMP.docPre({hp:9},4,'expl',0)[0];C.quien=null;return a})()");chk('Doble carga quemada: próxima explosión +1',r==5,r)
        await ev(Q+"('rematar')");r=await ev("""(async()=>{const C=CAMP.C;C.ronda=2;C.zVisD=C.zVisD||{};CAMP.vivos().forEach(q=>{C.zVisD[q.id]=1});C.docIni=1;const z=CAMP.zom('Caminante',false);z.hp=z.max=9;C.grupos[0].push(z);await CAMP.docNuevos();return z.hp})()""");chk('Rematar quemado: el próximo que llega recibe 2',r==7,r)
        r=await ev("(()=>{const C=CAMP.C,m=C.muni;C.bajaR=C.ronda;C.mano.push('impetu');CAMP.quemarCarta(C.mano.length-1);return C.muni-m})()");pq=await ev("CAMP.parqueDe('impetu')")
        chk('Ímpetu quemado con baja: +10 además de su parque',r==pq+10,(r,pq))
        r=await ev("(()=>{const C=CAMP.C,m=C.muni;C.mano.push('garand');CAMP.quemarCarta(C.mano.length-1);return C.muni-m})()");chk('una carta sin efecto al quemarla solo da su parque',r==await ev("CAMP.parqueDe('garand')"),r)
        r=await ev("(()=>{CAMP.turbo=false;CAMP.C.mano.push('molotov');CAMP.pintar();const e=document.querySelector('.cMano .ct:last-child .pq');return e?e.className:''})()");chk('la insignia de parque de las que pagan al quemarlas brilla',r and 'qf' in r,r)
        await ev("CAMP.turbo=true")
        chk('sin errores de JS',not errs,errs)
        # ---- el bot ----
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1400)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(200)
        fin=[];jug={}
        for i in range(5):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.P.mazo.push('impetu','carguen','fosforo','pedirfuego','combustible','gasolina','rematar','sincuartel');const r=await CAMP.auto(1500);const s=CAMP.P.stats;const j={};CAMP.DOCS_NUEVAS.forEach(k=>{const v=(s.cj||{})[k];if(v)j[k]=v});return {fin:r.fin,j}})()"),170)
            fin.append(rb['fin'])
            for k,v in rb['j'].items(): jug[k]=jug.get(k,0)+v
        chk('el bot acaba 5 campañas y juega cartas de doctrina',all(fin) and sum(jug.values())>20,(fin,jug));chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,jug);await b.close()
asyncio.run(main())
