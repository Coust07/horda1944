# BASE NUEVA, eventos (etapa 70): los 22 eventos nuevos con todas sus opciones, sin errores; efectos clave; no se repiten;
# y sin ?nueva siguen los 3 de siempre
import asyncio,sys,json
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:400])
PREP="""(()=>{CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';P.fuera=true;P.rac=20;
  const v=P.van.map(id=>P.plantel.find(s=>s.id===id));v.forEach(s=>{s.fat=4;s.hp=Math.max(1,s.hp-2)});v[0].rg='E';
  if(!v.some(s=>s.cl==='capellan')){v[1].cl='capellan'}return v.map(s=>[s.id,s.cl])})()"""
FORZAR="""((k)=>{const P=CAMP.P;P.evHechos=Object.keys(CAMP.EV2).concat(['mochila','alambre','trato']).filter(x=>x!==k);P.ev=null;CAMP.evento2();CAMP.turbo=false;CAMP.pintar();CAMP.turbo=true;return {ev:P.ev,ops:(P.evD||{}).ops||[],btn:document.querySelectorAll('.cModal [data-a=ev]').length}})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        # sin ?nueva: los de siempre
        await abre('http://localhost:8766/index.html?prueba');await ev(PREP)
        r=await ev("(()=>{const s=new Set();for(let i=0;i<30;i++){CAMP.P.ev=null;CAMP.evento&&0;}return 1})()")
        r=await ev("(()=>{const s=new Set();for(let i=0;i<40;i++){CAMP.P.trato=0;CAMP.P.ev=null;CAMP.abrirEv?0:0;window.__e=1;CAMP.EV2;}return CAMP.T.ev30})()");chk('sin ?nueva T.ev30 está apagada',r==0,r)
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PREP)
        keys=await ev("Object.keys(CAMP.EV2)");chk('hay 27 eventos nuevos (22 + 5 de demonio)',len(keys)==27,keys)
        # cada evento y cada opción
        malos=[];vistos=0
        for k in keys:
            await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PREP)
            CIR="(()=>{CAMP.T.ocultos=1;const P=CAMP.P;for(let i=0;i<20;i++){P.mapa=CAMP.genMapa(1);P.pos='ini';if(P.mapa.S&&P.mapa.S.length)break}return (P.mapa.S||[]).length})()"
            if k=='circo': await ev(CIR)
            r=await ev(FORZAR+"('%s')"%k)
            if r['ev']!=k:
                malos.append((k,'no salió',r));continue
            if r['btn']!=len(r['ops']) or len(r['ops'])<2: malos.append((k,'botones',r))
            for j in range(len(r['ops'])):
                await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PREP)
                if k=='circo': await ev(CIR)
                r2=await ev(FORZAR+"('%s')"%k)
                if r2['ev']!=k or j>=len(r2['ops']): continue
                e0=len(errs)
                rr=await ev("""((j)=>{CAMP.resolverEv(j);const m=CAMP.modal;return {fase:CAMP.fase,ev:CAMP.P.ev,m:m?(m.t||'')+'|'+(m.x||'').replace(/<[^>]+>/g,'').slice(0,90):null,evc:!!(m&&m.evc)}})(%d)"""%j)
                vistos+=1
                if len(errs)>e0 or rr['ev'] or not (rr['m'] or rr['fase']=='informe'): malos.append((k,j,rr,errs[e0:]))
                if rr['evc']:
                    n0=await ev("CAMP.P.mazo.length");await ev("CAMP.evCiega(1)");n1=await ev("CAMP.P.mazo.length")
                    if n1!=n0+1: malos.append((k,j,'ciega no dio carta'))
        chk('las opciones de los 22 eventos se resuelven sin errores',not malos,malos);print('opciones probadas',vistos)
        # efectos clave
        async def evento(k,j):
            await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PREP);r=await ev(FORZAR+"('%s')"%k);return r
        await evento('pozo',1);a=await ev("CAMP.P.rac");await ev("CAMP.resolverEv(1)");b2=await ev("CAMP.P.rac");chk('pozo: llenar cantimploras da +2 raciones',b2==a+2,(a,b2))
        await evento('puente',0);a=await ev("CAMP.P.hoy");await ev("CAMP.resolverEv(0)");b2=await ev("CAMP.P.hoy");chk('puente de uno en uno: pierdes una parada',b2==a+1,(a,b2))
        # depósito: +20 de munición al empezar la próxima pelea
        await evento('deposito',0);await ev("CAMP.resolverEv(0)")
        r=await ev("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();return {m:CAMP.C.muni,prox:P.prox}})()""");chk('depósito: la próxima pelea empieza con +20 de munición',r['m']>=20 and not (r['prox'] or {}).get('muni'),r)
        # canción: +1 de Mando en la ronda 1
        await evento('cancion',1);await ev("CAMP.resolverEv(1)")
        r=await ev("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();return {m:CAMP.C.mando,T:CAMP.T.mando}})()""");chk('canción: +1 de Mando en la ronda 1',r['m']==r['T']+1,r)
        # niebla a ciegas: la próxima pelea de combate es emboscada
        await evento('niebla',1);await ev("CAMP.resolverEv(1)")
        r=await ev("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');P.mapa.E.push([P.pos,n.id,0]);await CAMP.irA(n.id);return {t:CAMP.C&&CAMP.C.tipo}})()""");chk('niebla a ciegas: la próxima pelea es emboscada',r['t']=='emb',r)
        # carta guardada: +1 de daño en la próxima pelea
        await evento('carta',1);sid=await ev("CAMP.P.evD.s");await ev("CAMP.resolverEv(1)")
        r=await ev("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const s=P.plantel.find(q=>q.id===%d);const u={s,pos:0,pancho:false};return {a:s.evAhora,d:CAMP.evD(u)}})()"""%sid);chk('la carta guardada da +1 de daño en la próxima pelea',r['a']==1 and r['d']>=1,r)
        # novato junto al veterano: +1 lado a lado
        await evento('novato',1);d=await ev("CAMP.P.evD");await ev("CAMP.resolverEv(1)")
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(q=>q.id===%d),v=P.plantel.find(q=>q.id===%d);return {ls:s.lazo,lv:v.lazo}})()"""%(d['s'],d['v']));chk('novato: los dos quedan ligados',r['ls']==d['v'] and r['lv']==d['s'],r)
        # foto: ya no puede ser Pancho
        await evento('foto',0);sid=await ev("CAMP.P.evD.s");await ev("CAMP.resolverEv(0)");r=await ev("CAMP.P.plantel.find(q=>q.id===%d).noPancho"%sid);chk('foto: ya no puede volverse Pancho',r==1,r)
        # encargo abierto: el Intendente cobra 1 más en este mapa
        await evento('encargo',0);n0=await ev("CAMP.P.mazo.length");await ev("CAMP.resolverEv(0)");r=await ev("({n:CAMP.P.mazo.length,im:CAMP.P.intMas})");chk('encargo abierto: carta fuerte y el Intendente cobra 1 más',r['n']==n0+1 and r['im']==1,r)
        # perro: amuleto al legado
        await evento('perro',0);await ev("CAMP.resolverEv(0)");r=await ev("(CAMP.P.legado||[]).map(o=>o.k)");chk('perro: te deja el amuleto «El perro»',r==['perro'],r)
        # placas
        await evento('placas',0);await ev("CAMP.resolverEv(0)");r=await ev("CAMP.P.placas");chk('placas: queda prendido el recuerdo del nombre',r==1,r)
        # camión: pelea de 3 zombis y al ganar 1 de 3 cartas
        await evento('camion',0);await ev("CAMP.resolverEv(0)")
        r=await ev("({fase:CAMP.fase,n:CAMP.C.olas.flat(2).length,olas:CAMP.C.olas.length,ec:CAMP.C.evCartas})");chk('camión: pelea corta de 3 zombis en una sola oleada',r['fase']=='informe' and r['n']==3 and r['olas']==1,r)
        r=await ev("""(async()=>{await CAMP.empezar();CAMP.vivos().forEach(z=>z.hp=0);CAMP.C.olas=[CAMP.C.olas[0]];CAMP.C.ola=9;await CAMP.ganar();return {fase:CAMP.fase,c:(CAMP.P.premio||{}).cartas}})()""");chk('camión: al ganar eliges 1 de 3 cartas',r['fase']=='premio' and r['c'] and len(r['c'])==3,r)
        # no se repiten en la campaña
        await abre('http://localhost:8766/index.html?prueba&nueva');await ev(PREP)
        r=await ev("(()=>{const P=CAMP.P,L=[];for(let i=0;i<40;i++){P.ev=null;CAMP.modal=null;CAMP.evento2();L.push(P.evHechos[P.evHechos.length-1]);P.ev=null;P.evD=null}return L})()")
        rep=[x for x in set(r) if r.count(x)>1 and x!='mochila']
        chk('los eventos no se repiten en una campaña (la mochila es el respaldo cuando ya no quedan)',not rep and len(set(r))>=20,(rep,r[:25]))
        chk('sin errores de JS',not errs,errs)
        # el bot
        await abre('http://localhost:8766/index.html?prueba&nueva')
        fin=[];evs={}
        for i in range(5):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);return {fin:r.fin,ev:CAMP.P.stats.ev||{}}})()"),150)
            fin.append(rb['fin'])
            for k2,v in rb['ev'].items(): evs[k2]=evs.get(k2,0)+v
        chk('el bot acaba 5 campañas con los eventos nuevos',all(fin),fin);chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,evs);await b.close()
asyncio.run(main())
