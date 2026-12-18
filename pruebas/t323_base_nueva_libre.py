# BASE NUEVA, soldados sin Mando (etapa 67): atacar, resguardarse y curar no gastan Mando; las cartas sí; ¡Todos a una! y Fuego a discreción
# con su efecto nuevo; Telefonista roba 1; más zombis, 2ª oleada en la ronda 3 y jefes con más vida. Sin ?nueva todo sigue igual
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,x)
PREP="""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();
  const C=CAMP.C;while(C.cola.length)await CAMP.nuevaRonda&&0;return 1})()"""
async def abre(pg,ev,url):
    await pg.goto(url);await pg.wait_for_timeout(1500)
    await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
    await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar()})()""")
ATQ="""(async()=>{const C=CAMP.C;C.muni=200;const m0=C.mando;let n=0;for(const u of CAMP.enPie()){const z=CAMP.vivos().find(z=>CAMP.alcanza(u)&&!z.ocu&&!z.tierra);if(!z||u.usado)continue;const ok=await CAMP.atacar(u,z);if(ok!==false&&u.usado)n++;if(!CAMP.C)break}return {m0,m1:CAMP.C?CAMP.C.mando:null,n}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));ev=pg.evaluate
        await abre(pg,ev,'http://localhost:8766/index.html?prueba')
        r=await ev(ATQ);chk('sin ?nueva cada ataque de soldado gasta 1 de Mando',r['m1'] is None or (r['n']>=1 and r['m1']==r['m0']-min(r['n'],r['m0'])),r)
        z0=await ev("CAMP.T.libre");chk('sin ?nueva T.libre está apagada',z0==0,z0)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev(ATQ);chk('con ?nueva los soldados atacan sin gastar Mando',r['m1'] is None or (r['n']>=2 and r['m1']==r['m0']),r)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(()=>{const C=CAMP.C,u=CAMP.enPie().find(u=>!u.usado),m0=C.mando;CAMP.resguardar(u);return {m0,m1:C.mando,us:u.usado}})()""");chk('resguardarse tampoco gasta Mando',r['us'] and r['m1']==r['m0'],r)
        # una carta de orden sí gasta Mando
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['cubierto','todos','discrecion','garand','cafe'];const m0=C.mando;await CAMP.jugarCarta(0);return {m0,m1:C.mando,mano:C.mano.slice()}})()""");chk('las cartas de orden siguen gastando Mando',r['m1']==r['m0']-1,r)
        # ¡Todos a una!: disparar a esa agrupación no gasta munición esta ronda
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['todos','discrecion','garand','cafe','sacos'];C.muni=40;C.mando=3;const u=CAMP.enPie().find(u=>!u.usado&&CAMP.CL[u.cl].mun>0&&CAMP.alcanza(u));if(!u)return {skip:1};
          const z=CAMP.vivos().find(z=>!z.ocu&&!z.tierra);const us0=CAMP.enPie().filter(x=>x.usado).length;await CAMP.jugarCarta(0,{z});const us1=CAMP.enPie().filter(x=>x.usado).length,m=C.muni;
          const g=C.todosG,z2=(g||[]).find(x=>x.hp>0)||z;await CAMP.atacar(u,z2);return {us0,us1,mando:C.mando,m0:m,m1:CAMP.C?CAMP.C.muni:m,usado:u.usado,tx:CAMP.CARTAS.todos.x[0]}})()""")
        if not r.get('skip'):
            chk('¡Todos a una! ya no hace atacar a nadie: cuesta 2 de Mando y marca la agrupación',r['us0']==r['us1'] and r['mando']==1,r);chk('dispararle a esa agrupación no gasta munición',r['usado'] and r['m1']==r['m0'],r);chk('su texto es el nuevo','sin gastar munición' in r['tx'],r['tx'])
        # Fuego a discreción: +2 a cada ataque de soldado contra ese zombi
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['discrecion','garand','cafe','sacos','cubierto'];C.muni=100;C.mando=3;const z=CAMP.vivos().filter(z=>!z.ocu&&!z.tierra).sort((a,b)=>b.hp-a.hp)[0];z.hp=z.max=40;
          const u=CAMP.enPie().find(u=>!u.usado&&CAMP.alcanza(u)&&CAMP.CL[u.cl].d>0&&!CAMP.CL[u.cl].area);if(!u)return {skip:1};const a=CAMP.danoA?0:0;const h0=z.hp;await CAMP.jugarCarta(0,{z});const us=CAMP.enPie().filter(x=>x.usado).length;return {disc:z.disc===C.ronda,us,mando:C.mando}})()""")
        if not r.get('skip'): chk('Fuego a discreción marca al zombi sin hacer atacar a nadie',r['disc'] and r['us']==0 and r['mando']==1,r)
        v=await ev("({lin:CAMP.CL.telefonista.linea,tx:CAMP.CL.telefonista.x[0],z:CAMP.T.zLibre,j:CAMP.T.jefeLibre,o:CAMP.T.olaLibre})");chk('el Telefonista roba 1 y lo dice',v['lin']==1 and 'robas 1 carta' in v['tx'],v)
        # enemigos: 2 zombis más y jefes con 1.4 de vida
        r=await ev("""(()=>{const P=CAMP.P,T=CAMP.T,cu=()=>{let t=0;for(let i=0;i<40;i++){const o=CAMP.genOlas?CAMP.genOlas('combate',1,false):null;if(!o)return null;t+=o.reduce((a,g)=>a+g.reduce((b,x)=>b+x.length,0),0)}return t/40};T.libre=1;const a=cu();T.libre=0;const b=cu();T.libre=1;
          const j1=CAMP.zom(CAMP.DEMS[1]).max;T.libre=0;const j0=CAMP.zom(CAMP.DEMS[1]).max;T.libre=1;return {a,b,j1,j0}})()""")
        if r['a'] is not None: chk('con la base nueva llegan 2 zombis más por pelea',abs((r['a']-r['b'])-2)<.01,r)
        chk('los jefes de campaña tienen 1.4 de vida',r['j1']==round(r['j0']*1.4),r)
        chk('sin errores de JS',not errs,errs)
        # el bot acaba campañas con la base nueva
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        fin=[]
        for i in range(4):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);return {fin:r.fin,peleas:r.peleas}})()"),150);fin.append(rb['fin'])
        chk('el bot acaba 4 campañas con los soldados sin Mando',all(fin),fin);chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin);await b.close()
asyncio.run(main())
