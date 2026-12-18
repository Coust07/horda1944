# BASE NUEVA, pactos con demonios (etapa 73): ofertas (radio, 5 eventos de demonio, guarida), los 6 pactos con su premio
# y su precio, máximo 3, romperlos con el Capellán, el marco quemado y el bot. Sin ?nueva no existen
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:400])
ABRE="localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()"
NUEVA="(()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();return 1})()"
PELEA="""(async()=>{const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=9;C.muni=100;
 CAMP.vivos().forEach(z=>{if(/Reflector/.test(z.n))z.hp=0});CAMP.vivos().forEach(z=>{z.blin=0;z.quema=0;z.supr=0;z.marca=0;z.ocu=0;z.tierra=0;z.af={};z.prov=0});const big=CAMP.zom('Caminante',false);big.hp=big.max=999;C.grupos.push([big]);return 1})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1400);await ev(ABRE);await pg.wait_for_timeout(200);await ev(NUEVA)
        await abre('http://localhost:8766/index.html?prueba')
        r=await ev("({T:CAMP.T.pactos,o:CAMP.EVS.trato.o.length,e:!!CAMP.EV2.espejo&&CAMP.EV2.espejo.cond()})");chk('sin ?nueva no hay pactos',not r['T'] and r['o']==3 and not r['e'],r)
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(()=>{const ok=(k,p)=>CAMP.pacOk(k,p);return {h:[ok('garand','hambrienta'),ok('cafe','hambrienta')],s:[ok('cubierto','sinnombre'),ok('cafe','sinnombre'),ok('garand','sinnombre')],c:[ok('granada','ceniza'),ok('cafe','ceniza')],p:[ok('botiquin','prestada'),ok('cafe','prestada')],m:ok('garand+cal','eco'),t:ok('tr_emb','susurro')}})()""")
        chk('cada pacto solo en sus cartas',r=={'h':[True,False],'s':[True,False,False],'c':[True,False],'p':[False,True],'m':False,'t':False},r)
        r=await ev("""(()=>{const a=CAMP.pacGen('garand','hambrienta'),b=CAMP.pacGen('cubierto','sinnombre'),A=CAMP.CARTAS[a],B=CAMP.CARTAS[b];return {a,d:A.d,d0:CAMP.CARTAS.garand.d,m:B.m,mej:A.mej,base:A.base,x:/Precio:/.test(A.x[0]),n:A.n[0]}})()""")
        chk('la carta con pacto: +50 %, 0 de Mando y el precio escrito',r['d']==-(-r['d0']*3//2) and r['m']==0 and r['mej']=='pac_hambrienta' and r['base']=='garand' and r['x'],r)
        # la oferta
        r=await ev("""(()=>{const P=CAMP.P;CAMP.pacOfrece('susurro');const M=CAMP.modal||null;return {of:P.pacOf&&P.pacOf.is.length,p:P.pacOf&&P.pacOf.p}})()""")
        chk('la oferta enseña hasta 3 cartas tuyas',r['of']==3 and r['p']=='susurro',r)
        r=await ev("""(()=>{const P=CAMP.P,j=P.pacOf.is[0],k=P.mazo[j];CAMP.pacElige(0);return {k,nk:P.mazo[j],n:CAMP.pacN(),of:P.pacOf}})()""")
        chk('aceptar pone el pacto en la carta elegida',r['nk']==r['k']+'+pac_susurro' and r['n']==1 and r['of'] is None,r)
        r=await ev("""(()=>{const P=CAMP.P,m=P.mazo.join();CAMP.pacOfrece('eco');CAMP.pacElige(-1);return {igual:P.mazo.join()===m,n:CAMP.pacN()}})()""");chk('rechazarlo no cambia nada',r=={'igual':True,'n':1},r)
        r=await ev("""(()=>{const P=CAMP.P;CAMP.pacOfrece('eco');CAMP.pacElige(0);CAMP.pacOfrece('prestada');CAMP.pacElige(0);const n=CAMP.pacN();CAMP.pacOfrece('susurro');return {n,of:P.pacOf}})()""");chk('máximo 3 pactos en la baraja',r=={'n':3,'of':None},r)
        r=await ev("""(()=>{const P=CAMP.P,k=P.mazo.find(k=>CAMP.CARTAS[k].pac);delete CAMP.CARTAS[k];CAMP.pacAsegura();return !!CAMP.CARTAS[k]})()""");chk('al cargar una partida se rehacen las cartas con pacto',r)
        # romper con el Capellán
        r=await ev("""(()=>{const P=CAMP.P,i=P.mazo.findIndex(k=>CAMP.CARTAS[k].pac),k=P.mazo[i];P.rac=10;P.tienda=null;CAMP.surtir();const sin=CAMP.comprar('romper',i);const s=P.plantel[0],c0=s.cl;s.cl='capellan';const con=CAMP.comprar('romper',i);s.cl=c0;return {sin,con,k:P.mazo[i],base:CAMP.CARTAS[k].base,rac:P.rac}})()""")
        chk('solo el Capellán rompe un pacto, por 3 raciones',(not r['sin']) and r['con'] and r['k']==r['base'] and r['rac']==7,r)
        # ---- en la pelea ----
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PELEA)
        r=await ev("""(async()=>{const P=CAMP.P,C=CAMP.C,k=CAMP.pacGen('garand','hambrienta');const z=CAMP.vivos()[0];z.hp=z.max=40;const s0=P.salud;C.mano.push(k);await CAMP.jugarCarta(C.mano.length-1,{z});return {dmg:40-z.hp,d:CAMP.CARTAS[k].d,sal:s0-P.salud}})()""")
        chk('Hambrienta: +50 % de daño y te quita 1 de salud',r['dmg']>=r['d'] and r['sal']==1,r)
        r=await ev("""(async()=>{const C=CAMP.C,k=CAMP.pacGen('cubierto','sinnombre'),m0=C.mando;C.mano.push(k);await CAMP.jugarCarta(C.mano.length-1);const pa=CAMP.enPie().filter(u=>u.pancho).length;CAMP.pacRonda();const pb=CAMP.enPie().filter(u=>u.pancho).length;return {m:m0-C.mando,pa,pb}})()""")
        chk('Sin nombre: no cuesta Mando y deja a un «Pancho» hasta tu turno',r=={'m':0,'pa':1,'pb':0},r)
        r=await ev("""(async()=>{const C=CAMP.C,k=CAMP.pacGen('granada','prestada');const g=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length&&g[0].hp<999).sort((a,b)=>b.length-a.length)[0];g.forEach(z=>{z.hp=z.max=30});const m0=C.mando;C.mano.push(k);await CAMP.jugarCarta(C.mano.length-1,{z:g[0]});const hp=g.map(z=>z.hp),m=m0-C.mando;C.mano.push(k);const n=C.mano.length;await CAMP.jugarCarta(C.mano.length-1,{z:g[0]});return {hp,m,otra:C.mano.length===n,desc:C.desc.filter(x=>x==='granada').length}})()""")
        chk('Prestada: el efecto dos veces, un solo pago, y solo una vez por pelea',all(h==22 for h in r['hp']) and r['m']==1 and r['otra'] and r['desc']==0,r)
        r=await ev("""(async()=>{const C=CAMP.C,k=CAMP.pacGen('cafe','eco');C.mano.push(k);const n0=C.mano.length;await CAMP.jugarCarta(C.mano.length-1);const v=C.mano.includes(k),n1=C.mano.length;await CAMP.jugarCarta(C.mano.lastIndexOf(k));return {v,dn:n1-n0,otra:C.mano.includes(k),uso:C.ecoUso}})()""")
        chk('Eco: vuelve a la mano la primera vez de la ronda y marca la infección',r['v'] and r['dn']==2 and not r['otra'] and r['uso']==1,r)
        r=await ev("""(async()=>{const C=CAMP.C,k=CAMP.pacGen('granada','ceniza');const g=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length&&g[0].hp<999).sort((a,b)=>b.length-a.length)[0];g.forEach(z=>{z.hp=z.max=30;z.prov=0});const fr=CAMP.enPie().filter(u=>u.pos<3),h0=fr.map(u=>u.s.hp);C.mano.push(k);await CAMP.jugarCarta(C.mano.length-1,{z:g[0]});return {hp:g.map(z=>z.hp),fr:fr.map((u,i)=>h0[i]-u.s.hp)}})()""")
        chk('Ceniza: +2 a cada enemigo y 1 a cada soldado del frente',all(h==24 for h in r['hp']) and all(x==1 for x in r['fr']) and len(r['fr'])>0,r)
        r=await ev("""(async()=>{const C=CAMP.C,k=CAMP.pacGen('cafe','susurro');C.mano.push(k);const n0=C.mano.length;await CAMP.jugarCarta(C.mano.length-1);return {dn:C.mano.length-n0,s:C.susR===C.ronda}})()""")
        chk('Susurro: robas 2 más y esta ronda frenan a uno menos',r=={'dn':3,'s':True},r)
        r=await ev("""(()=>{const C=CAMP.C;C.mano.push(CAMP.pacGen('cafe','eco'));CAMP.turbo=false;CAMP.pintar();const L=document.querySelectorAll('.cMano .ct.pac'),e=L[L.length-1],s=e&&e.querySelector('.pacSello');CAMP.turbo=true;return {e:!!e,s:s?s.textContent:''}})()""")
        chk('la carta con pacto lleva marco quemado y el sello de su demonio',r=={'e':True,'s':'L'},r)
        # ---- ofertas: radio y eventos ----
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev("(()=>{const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini'})()")
        r=await ev("""(()=>{const P=CAMP.P;P.ev='trato';CAMP.resolverEv(3);const of=P.pacOf;P.pacOf=null;return {of:!!of,p:of&&of.p,o:CAMP.EVS.trato.o.length}})()""");chk('la voz en la radio ofrece un pacto como cuarta opción',r['of'] and r['o']==4,r)
        E="""(k,i,s)=>{const P=CAMP.P;P.ev=k;P.evD={ops:CAMP.EV2[k].o.map((o,j)=>j),s};CAMP.resolverEv(i);return 1}"""
        r=await ev("(()=>{const f=%s;f('espejo',0);const of=CAMP.P.pacOf;CAMP.P.pacOf=null;return of&&of.p})()"%E);chk('El espejo: Mirarte ofrece Eco',r=='eco',r)
        r=await ev("(()=>{const f=%s;f('espejo',1);const C=CAMP.C;return {n:C.olas.flat(2).map(z=>z.n),a:C.evAmu}})()"%E);chk('El espejo: Romperlo es pelea contra 2 Ecos con amuleto',r=={'n':['Eco','Eco'],'a':1},r)
        await ev("(()=>{CAMP.P.pos='ini'})()")
        r=await ev("(()=>{const f=%s;f('contrato',0);const a=CAMP.P.pacOf&&CAMP.P.pacOf.p;CAMP.P.pacOf=null;f('contrato',1);const b=CAMP.P.pacOf&&CAMP.P.pacOf.p;CAMP.P.pacOf=null;f('contrato',2);return {a,b,af:CAMP.P.eliteAf}})()"%E)
        chk('El contrato: Prestada, Sin nombre o un afijo más al próximo élite',r=={'a':'prestada','b':'sinnombre','af':1},r)
        r=await ev("(()=>{const f=%s;const P=CAMP.P,s=P.plantel.find(q=>P.van.includes(q.id));const r0=P.rac;f('moneda',0,s.id);const a=[P.rac-r0,P.monedaP];f('moneda',1,s.id);return {a,ev:s.evNext}})()"%E)
        chk('La moneda: +5 raciones y Pancho, o +2 de daño a un soldado',r['a']==[5,1] and r['ev']==2,r)
        r=await ev("(()=>{const f=%s;const P=CAMP.P,h=P.hoy;f('detras',2);return {c:P.cuelaProx,h:P.hoy-h}})()"%E);chk('El que camina detrás: se te cuela uno en la próxima pelea',r=={'c':1,'h':0},r)
        r=await ev("""(async()=>{const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;return {p:C.cola.concat(C.mesa||[]).some(u=>u.pancho),c:C.cuelaEv,mp:P.monedaP,cp:P.cuelaProx}})()""")
        chk('al empezar la pelea: el Pancho de la moneda y el que se cuela',r=={'p':True,'c':1,'mp':0,'cp':0},r)
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev("(()=>{const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini'})()")
        r=await ev("(()=>{const P=CAMP.P,c=CAMP.EV2.toque.o[2].req();const s=P.plantel.find(q=>q.cl==='senalero');return {c,hay:!!s}})()");chk('El toque: contestar con la bengala pide un Señalero',r['c']==r['hay'],r)
        r=await ev("(()=>{const f=%s;f('toque',2);const of=CAMP.P.pacOf;CAMP.P.pacOf=null;return of&&of.p})()"%E);chk('El toque: la bengala ofrece Ceniza en cartas de área',r=='ceniza' or r is None,r)
        r=await ev("(()=>{const f=%s;f('detras',0);return {t:CAMP.C&&CAMP.C.tipo,f:CAMP.C&&CAMP.C.evFuerte}})()"%E);chk('El que camina detrás: la emboscada es pelea de élite con carta fuerte',r=={'t':'elite','f':1},r)
        r=await ev("CAMP.PAC_GUA");chk('cada guarida ofrece su pacto: Notario Prestada, Comadrona Eco, Sastre Hambrienta',r=={'El Notario':'prestada','La Comadrona':'eco','El Sastre':'hambrienta'},r)
        chk('sin errores de JS',not errs,errs)
        # ---- el bot ----
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1400);await ev(ABRE);await pg.wait_for_timeout(200)
        fin=[];st={}
        for i in range(5):
            rb=await asyncio.wait_for(ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mazo.push(CAMP.pacGen('garand','hambrienta'),CAMP.pacGen('cafe','eco'),CAMP.pacGen('granada','ceniza'));const r=await CAMP.auto(1500);const s=P.stats;return {fin:r.fin,pj:s.pj||{},pa:s.pa||{},po:s.po||{}}})()"""),170)
            fin.append(rb['fin'])
            for g in ['pj','pa','po']:
                for k,v in rb[g].items(): st[g+':'+k]=st.get(g+':'+k,0)+v
        chk('el bot acaba 5 campañas jugando cartas con pacto',all(fin) and sum(v for k,v in st.items() if k.startswith('pj'))>10,(fin,st));chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,st);await b.close()
asyncio.run(main())
