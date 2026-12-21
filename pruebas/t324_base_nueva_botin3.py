# BASE NUEVA, botín de 1 entre 3 y reclutas de 1 entre 3 (etapa 68); el bot elige y juega órdenes. Sin ?nueva todo sigue igual
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,x)
async def abre(pg,ev,url,tipo='combate'):
    await pg.goto(url);await pg.wait_for_timeout(1500)
    await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
    await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='%s')||P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'%s',false);await CAMP.empezar();
      CAMP.vivos().forEach(z=>z.hp=0);CAMP.C.olas=[];CAMP.C.ola=9;await CAMP.ganar();CAMP.turbo=false;CAMP.pintar()})()"""%(tipo,tipo))
    await pg.wait_for_timeout(500)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));ev=pg.evaluate
        await abre(pg,ev,'http://localhost:8766/index.html?prueba')
        r=await ev("({fase:CAMP.fase,t:(CAMP.P.premio.botin||[]).map(o=>o.t)})");chk('sin ?nueva el botín sigue con una sola carta',r['fase']=='premio' and r['t'] and r['t'][0]=='carta',r)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({fase:CAMP.fase,b:CAMP.P.premio.botin,n:CAMP.P.mazo.length,rz:CAMP.T.rareza})")
        b0=(r['b'] or [{}])[0];ks=b0.get('ks') or []
        chk('con ?nueva la primera opción del botín trae 3 cartas distintas',b0.get('t')=='cartas' and len(ks)==3 and len(set(ks))==3,r);chk('con la base nueva las rarezas van apagadas',r['rz']==0 and all('@' not in k for k in ks),r)
        tx=await ev("(document.querySelector('.vb .vbP[data-i=\"0\"]')||{}).textContent||''");chk('la opción dice «Elige 1 de 3»','Elige 1 de 3' in tx,tx)
        chk('el botón del botín empieza apagado',await ev("document.querySelector('.vb .vbBt').disabled"))
        await pg.click('.vb .vbP[data-i="0"]');await pg.wait_for_timeout(300)
        chk('tocar el panel lo marca y no lo toma todavía',await ev("!!document.querySelector('.vb .vbP.sel')&&!CAMP.P.premio.elige3"))
        await pg.click('.vb .vbBt');await pg.wait_for_timeout(400)
        g=await ev("({n:document.querySelectorAll('.v3 .v3C[data-a=b3s]').length,no:!!document.querySelector('.v3 .v3No[data-a=b3][data-i=\"-1\"]'),pq:[...document.querySelectorAll('.v3 .v3Pl')].map(e=>e.textContent),of:CAMP.P.stats.of,dis:document.querySelector('.v3 .v3Si').disabled})")
        chk('salen las 3 cartas con lo que dan al quemarlas, «Seguir sin carta» y «Añadir» apagado',g['n']==3 and g['no'] and g['dis'] and all('QUEMAR' in t for t in g['pq']),g);chk('se cuentan las 3 ofrecidas',sum((g['of'] or {}).values())==3,g)
        await pg.click('.v3 .v3C[data-a="b3s"][data-i="1"]');await pg.wait_for_timeout(400)
        z=await ev("({n:CAMP.P.mazo.length,sel:[...document.querySelectorAll('.v3 .v3C')].map(e=>e.classList.contains('sel')),dis:document.querySelector('.v3 .v3Si').disabled,tx:document.querySelector('.v3 .v3Si').textContent})")
        chk('tocar una carta la marca, no la toma, y el botón dice su nombre',z['n']==r['n'] and z['sel']==[False,True,False] and not z['dis'] and 'Añadir' in z['tx'] and 'al mazo' in z['tx'],z)
        await pg.screenshot(path='/tmp/camp/v3-1280.png')
        await pg.click('.v3 .v3C[data-a="b3s"][data-i="1"]');await pg.wait_for_timeout(300)
        chk('tocarla otra vez la abre en grande',await ev("!!document.querySelector('.cModal[data-a=okz] .zc')"))
        await pg.click('.cModal .zElige [data-a="okz"]');await pg.wait_for_timeout(300)
        chk('y se cierra sin tomar nada',await ev("!document.querySelector('.cModal[data-a=okz]')&&CAMP.P.mazo.length")==r['n'])
        await pg.click('.v3 .v3Si');await pg.wait_for_timeout(400)
        r2=await ev("({n:CAMP.P.mazo.length,ult:CAMP.P.mazo[CAMP.P.mazo.length-1],el:CAMP.P.stats.el,e3:CAMP.P.premio&&CAMP.P.premio.elige3})")
        chk('te llevas la que tocaste',r2['n']==r['n']+1 and r2['ult']==ks[1] and sum((r2['el'] or {}).values())==1 and not r2['e3'],r2)
        # ninguna
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva');n0=await ev("CAMP.P.mazo.length")
        await pg.click('.vb .vbP[data-i="0"]');await pg.wait_for_timeout(200);await pg.click('.vb .vbBt');await pg.wait_for_timeout(300);await pg.click('.v3 .v3No');await pg.wait_for_timeout(300)
        r3=await ev("({n:CAMP.P.mazo.length,e3:CAMP.P.premio&&CAMP.P.premio.elige3,sig:!!document.querySelector('[data-a=sigue]')})");chk('con NINGUNA la baraja no cambia y ya puedes seguir',r3['n']==n0 and not r3['e3'] and r3['sig'],r3)
        # élite: la primera ya viene mejorada
        e=await ev("(()=>{let ok=0;for(let i=0;i<20;i++){const b=CAMP.armarBotin('elite');if(b[0].t==='cartas'&&b[0].ks[0].includes('+')&&!b[0].ks[1].includes('+'))ok++}return ok})()");chk('en élite la primera de las 3 ya viene mejorada',e==20,e)
        # rescate: 3 a elegir
        await abre(pg,ev,'http://localhost:8766/index.html?prueba&nueva','rescate')
        r=await ev("({r3:(CAMP.P.premio.rec3||[]).map(s=>[s.id,s.cl,s.nom]),pl:CAMP.P.plantel.length,rec:!!CAMP.P.premio.recluta,n:document.querySelectorAll('.cRescV.r3 [data-a=rec3]').length})")
        chk('en un rescate salen 3 reclutas de tipos distintos',len(r['r3'])==3 and len(set(x[1] for x in r['r3']))==3 and r['n']==3 and not r['rec'],r)
        if len(r['r3'])==3:
            idq=r['r3'][2][0];await pg.click(f'.cRescV.r3 [data-a="rec3"][data-i="{idq}"]');await pg.wait_for_timeout(400)
            r2=await ev("({pl:CAMP.P.plantel.length,rec:CAMP.P.premio.recluta&&CAMP.P.premio.recluta.id,r3:CAMP.P.premio.rec3,en:CAMP.P.plantel.some(s=>s.id===%d)})"%idq)
            chk('el que tocas entra al plantel y los otros dos no',r2['pl']==r['pl']+1 and r2['rec']==idq and r2['en'] and not r2['r3'],r2)
        await abre(pg,ev,'http://localhost:8766/index.html?prueba','rescate')
        r=await ev("({r3:CAMP.P.premio.rec3,rec:!!CAMP.P.premio.recluta})");chk('sin ?nueva el rescate sigue dando un solo recluta',not r['r3'] and r['rec'],r)
        chk('sin errores de JS',not errs,errs)
        # el bot: acaba campañas, toma cartas y juega órdenes
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        fin=[];cj={};el=0
        for i in range(5):
            rb=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);const s=CAMP.P.stats;return {fin:r.fin,cj:s.cj||{},el:Object.values(s.el||{}).reduce((a,b)=>a+b,0)}})()"),150)
            fin.append(rb['fin']);el+=rb['el']
            for k,v in rb['cj'].items(): cj[k]=cj.get(k,0)+v
        ords=sum(cj.get(k,0) for k in ['cafe','marcado','todos','aliento','discrecion','cobertura','firmes','granada','molotov'])
        chk('el bot acaba 5 campañas',all(fin),fin);chk('el bot ya juega órdenes además del arma',ords>=10,cj);chk('sin errores de JS con el bot',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL',fin,cj,'elegidas',el);await b.close()
asyncio.run(main())
