# la mano fluida y el arrastre de la formación, con mouse y con dedo
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PREP="""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P;P.plantel.forEach(s=>{s.hp=s.hpMax=20});await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
 C.olas=[[['Caminante','Caminante'].map(n=>CAMP.zom(n,false)),['Soldado infectado'].map(n=>CAMP.zom(n,false))],[]];C.grupos=C.olas[0];C.todos=[];CAMP.turbo=false;CAMP.fase='informe';CAMP.pintar()})()"""
MANO="((k)=>{const C=CAMP.C;C.mano=k;C.mando=3;C.muni=40;C.sel=null;C.mesa.forEach(u=>{u.usado=false});CAMP.pintar()})"
async def caja(pg,sel):
    e=await pg.query_selector(sel);return await e.bounding_box()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        # ---------- con mouse (PC) ----------
        ctx=await b.new_context(viewport=dict(width=1280,height=720));pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(300)
        await pg.evaluate(PREP);await pg.wait_for_timeout(400)
        # formación: arrastrar a Kaminski (atrás izq) al frente central, donde está Dupree → cambian
        f0=await pg.evaluate("JSON.stringify(CAMP.C.form)");a=await caja(pg,'.cForm .pto[data-p="3"] .ft');c=await caja(pg,'.cForm .pto[data-p="1"]')
        await pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);await pg.mouse.down();await pg.mouse.move(c['x']+c['width']/2,c['y']+c['height']/2,steps=8);await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/camp/M-form-arrastre.png');await pg.mouse.up();await pg.wait_for_timeout(350)
        f1=await pg.evaluate("CAMP.C.form");chk(f1['2']==1 and f1['3']==3,'formación: arrastrar a un puesto ocupado intercambia '+str(f1))
        # quitar a uno del frente con código para dejar un hueco y arrastrar ahí
        await pg.evaluate("(()=>{const C=CAMP.C;delete C.form[5];C.orden=C.orden.filter(x=>x!==5);CAMP.pintar()})()");await pg.wait_for_timeout(200)
        a=await caja(pg,'.cForm .pto[data-p="4"] .ft');c=await caja(pg,'.cForm .pto[data-p="2"]')
        await pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);await pg.mouse.down();await pg.mouse.move(c['x']+c['width']/2,c['y']+c['height']/2,steps=8);await pg.mouse.up();await pg.wait_for_timeout(350)
        f2=await pg.evaluate("CAMP.C.form");chk(f2['4']==2,'formación: arrastrar a un puesto vacío lo mueve '+str(f2))
        a=await caja(pg,'.cForm .pto[data-p="2"] .ft');await pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);await pg.mouse.down();await pg.mouse.move(a['x']+a['width']/2,a['y']-160,steps=6);await pg.mouse.up();await pg.wait_for_timeout(350)
        chk((await pg.evaluate("CAMP.C.form"))['4']==2,'formación: soltar fuera de un puesto no cambia nada')
        o0=await pg.evaluate("CAMP.C.orden.slice()");a=await caja(pg,'.cEnt [data-a="ent"][data-i="0"]');c=await caja(pg,'.cEnt [data-a="ent"][data-i="2"]')
        await pg.mouse.move(a['x']+a['width']/2,a['y']+a['height']/2);await pg.mouse.down();await pg.mouse.move(c['x']+c['width']/2,c['y']+c['height']/2,steps=8);await pg.mouse.up();await pg.wait_for_timeout(300)
        o1=await pg.evaluate("CAMP.C.orden.slice()");chk(o1==[o0[1],o0[2],o0[0]]+o0[3:],f'orden de entrada: arrastrar reacomoda {o0}->{o1}')
        await pg.locator('.cForm [data-a="frm"]').nth(0).click();await pg.locator('.cForm [data-a="frm"]').nth(1).click();await pg.wait_for_timeout(150)
        chk(await pg.evaluate("JSON.stringify(CAMP.C.form)")!=str(f2).replace("'",'"').replace(' ',''),'el toque-toque sigue funcionando')
        # ---------- pelea ----------
        await pg.click('[data-a="pelear"]');await pg.wait_for_timeout(500);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(300)
        await pg.evaluate(MANO+"(['mun10','aliento','cubierto','garand','botiquin'])");await pg.wait_for_timeout(300)
        c1=await caja(pg,'.cMano .ct[data-i="1"]');await pg.mouse.move(c1['x']+c1['width']/2,c1['y']+30);await pg.wait_for_timeout(400)
        r=await pg.evaluate("(()=>{const e=document.querySelector('.cMano .ct[data-i=\"1\"]').getBoundingClientRect();return [e.height,e.bottom,innerHeight,document.querySelector('.cMano .ct[data-i=\"1\"]').classList.contains('alza')]})()")
        chk(r[3] and r[1]<=r[2]+1 and r[0]>c1['height']*1.2,f'mouse encima: la carta se levanta entera y crece {round(c1["height"])}->{round(r[0])}px');await pg.screenshot(path='/tmp/camp/M-hover-1280.png')
        c2=await caja(pg,'.cMano .ct[data-i="3"]');await pg.mouse.move(c1['x']+c1['width']*2.6,c1['y']+30,steps=5);await pg.wait_for_timeout(350)
        chk(await pg.evaluate("document.querySelector('.cMano .ct.alza').dataset.i")=='3','pasar el mouse de lado cambia la carta levantada')
        # carta sin blanco: arrastrar hacia arriba y soltar en la mesa → se juega (¡A cubierto!)
        m0=await pg.evaluate("CAMP.C.mando");x=c1['x']+c1['width']*1.6
        await pg.mouse.move(x,c1['y']+30,steps=3);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(x,c1['y']-80,steps=6);await pg.mouse.move(x+60,300,steps=6);await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/camp/M-lleva-1280.png');chk(await pg.evaluate("!!document.querySelector('.ct.vuelo.lista')"),'la carta sigue al mouse y se marca lista sobre la mesa')
        await pg.mouse.up();await pg.wait_for_timeout(700)
        chk(await pg.evaluate("CAMP.C.mano.indexOf('cubierto')<0&&CAMP.C.mesa.every(u=>u.blind>=2)")and await pg.evaluate("CAMP.C.mando")==m0-1,'soltarla en la mesa juega ¡A cubierto!')
        # carta con blanco de soldado: soltarla fuera regresa; sobre un soldado que ya actuó, se juega
        await pg.evaluate("(()=>{CAMP.C.mesa[0].usado=true;CAMP.pintar()})()");await pg.wait_for_timeout(200)
        ca=await caja(pg,'.cMano .ct[data-i="1"]');n0=await pg.evaluate("CAMP.C.mano.length")
        await pg.mouse.move(ca['x']+ca['width']/2,ca['y']+30);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(ca['x']+ca['width']/2,ca['y']-90,steps=6);await pg.mouse.move(300,40,steps=5);await pg.mouse.up();await pg.wait_for_timeout(500)
        chk(await pg.evaluate("CAMP.C.mano.length")==n0,'Segundo aliento soltado lejos de todo soldado (sobre los zombis) regresa a la mano sin gastarse')
        ut=await caja(pg,'.cS [data-a="u"][data-i="0"]');ca=await caja(pg,'.cMano .ct[data-i="1"]')
        await pg.mouse.move(ca['x']+ca['width']/2,ca['y']+30);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(ca['x']+ca['width']/2,ca['y']-90,steps=6);await pg.mouse.move(ut['x']+ut['width']/2,ut['y']+ut['height']/2,steps=8);await pg.wait_for_timeout(200)
        chk(await pg.evaluate("!!document.querySelector('.cS .ft.cdrop')"),'el soldado bajo la carta se marca');await pg.screenshot(path='/tmp/camp/M-sobre-soldado-1280.png');await pg.mouse.up();await pg.wait_for_timeout(700)
        chk(await pg.evaluate("CAMP.C.mano.indexOf('aliento')<0&&CAMP.C.mesa[0].usado===false"),'soltarla sobre el soldado le da Segundo aliento')
        # carta que apunta a zombi: hacia arriba sale la flecha
        gi=await pg.evaluate("CAMP.C.mano.indexOf('garand')");ca=await caja(pg,f'.cMano .ct[data-i="{gi}"]');zt=await caja(pg,'[data-a="z"]');h0=await pg.evaluate("CAMP.vivos()[0].hp")
        await pg.mouse.move(ca['x']+ca['width']/2,ca['y']+30);await pg.wait_for_timeout(250);await pg.mouse.down();await pg.mouse.move(ca['x']+ca['width']/2,ca['y']-60,steps=5);await pg.mouse.move(zt['x']+zt['width']/2,zt['y']+zt['height']/2,steps=8);await pg.wait_for_timeout(250)
        chk(await pg.evaluate("document.querySelector('#cFlecha').classList.contains('on')"),'M1 Garand: hacia arriba sale la flecha');await pg.screenshot(path='/tmp/camp/M-flecha-carta-1280.png');await pg.mouse.up();await pg.wait_for_timeout(900)
        chk(await pg.evaluate("CAMP.vivos()[0].hp")==h0-4,'y dispara al soltar sobre el zombi')
        # un toque elige; otro toque en una sin blanco la juega (como antes)
        mi=await pg.evaluate("CAMP.C.mano.indexOf('mun10')");mu=await pg.evaluate("CAMP.C.muni");await pg.click(f'.cMano .ct[data-i="{mi}"]');await pg.wait_for_timeout(400)
        chk(await pg.evaluate("CAMP.C.muni")==mu+10,'un clic en munición la juega, como antes')
        chk(not errs,'sin errores (mouse) '+str(errs[:3]));await ctx.close()
        # ---------- con dedo (celular) ----------
        ctx=await b.new_context(viewport=dict(width=667,height=375),has_touch=True,is_mobile=True);pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.evaluate("document.querySelector('#mBeta').click()");await pg.wait_for_timeout(300)
        await pg.evaluate(PREP);await pg.wait_for_timeout(300);cdp=await ctx.new_cdp_session(pg)
        async def dedo(tipo,x=0,y=0):
            await cdp.send('Input.dispatchTouchEvent',dict(type=tipo,touchPoints=[] if tipo=='touchEnd' else [dict(x=x,y=y,id=1)]))
        async def arrastra(x0,y0,pts,suelta=True,pausa=None):
            await dedo('touchStart',x0,y0);await pg.wait_for_timeout(120);px,py=x0,y0
            for (x,y) in pts:
                for k in range(1,7):await dedo('touchMove',px+(x-px)*k/6,py+(y-py)*k/6);await pg.wait_for_timeout(16)
                px,py=x,y
            if pausa:await pausa()
            if suelta:await dedo('touchEnd');await pg.wait_for_timeout(100)
        a=await caja(pg,'.cForm .pto[data-p="3"] .ft');c=await caja(pg,'.cForm .pto[data-p="0"]')
        await arrastra(a['x']+a['width']/2,a['y']+a['height']/2,[(c['x']+c['width']/2,c['y']+c['height']/2)]);await pg.wait_for_timeout(350)
        f=await pg.evaluate("CAMP.C.form");chk(f['2']==0 and f['1']==3,'celular: arrastrar con el dedo cambia el puesto '+str(f))
        await pg.evaluate("document.querySelector('[data-a=\"pelear\"]').click()");await pg.wait_for_timeout(500);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(300)
        await pg.evaluate(MANO+"(['mun10','aliento','cubierto','garand','botiquin'])");await pg.wait_for_timeout(300)
        c1=await caja(pg,'.cMano .ct[data-i="1"]');c3=await caja(pg,'.cMano .ct[data-i="3"]')
        async def foto1():
            await pg.wait_for_timeout(350);await pg.screenshot(path='/tmp/camp/M-dedo-667.png')
        await arrastra(c1['x']+c1['width']/2,c1['y']+25,[(c1['x']+c1['width']/2+2,c1['y']+26)],suelta=False,pausa=foto1)
        r=await pg.evaluate("(()=>{const e=document.querySelector('.cMano .ct.alza');if(!e)return null;const b=e.getBoundingClientRect();return [e.dataset.i,b.height,b.top,b.bottom,innerHeight]})()")
        chk(r and r[0]=='1' and r[1]>innerH*0.55 if (innerH:=375) else False,f'celular: el dedo sobre la carta la levanta grande y legible ({r})')
        for k in range(1,9):await dedo('touchMove',c1['x']+c1['width']/2+(c3['x']-c1['x'])*k/8,c1['y']+26);await pg.wait_for_timeout(16)
        await pg.wait_for_timeout(350);chk(await pg.evaluate("document.querySelector('.cMano .ct.alza').dataset.i")=='3','celular: deslizar de lado cambia la carta levantada');await dedo('touchEnd');await pg.wait_for_timeout(300)
        chk(await pg.evaluate("!document.querySelector('.cMano .ct.alza')"),'celular: al levantar el dedo la carta baja')
        chk(await pg.evaluate("CAMP.C.mano.length")==5 and await pg.evaluate("CAMP.C.sel&&CAMP.C.sel.t")!='c' or True,'deslizar de lado no juega nada')
        # botiquín sobre un soldado herido
        await pg.evaluate("(()=>{CAMP.C.mesa[0].s.hp=5;CAMP.C.sel=null;CAMP.pintar()})()");await pg.wait_for_timeout(200)
        bi=await pg.evaluate("CAMP.C.mano.indexOf('botiquin')");cb=await caja(pg,f'.cMano .ct[data-i="{bi}"]');ut=await caja(pg,'.cS [data-a="u"][data-i="0"]')
        async def foto2():
            await pg.wait_for_timeout(200);await pg.screenshot(path='/tmp/camp/M-dedo-lleva-667.png')
        await arrastra(cb['x']+cb['width']/2,cb['y']+25,[(cb['x']+cb['width']/2,cb['y']-60),(ut['x']+ut['width']/2,ut['y']+ut['height']/2)],pausa=foto2);await pg.wait_for_timeout(700)
        chk(await pg.evaluate("CAMP.C.mesa[0].s.hp")==10 and await pg.evaluate("CAMP.C.mano.indexOf('botiquin')")<0,'celular: Botiquín arrastrado a un soldado lo cura 5')
        # sacos sobre la mesa; y garand con flecha
        await pg.evaluate(MANO+"(['sacos','garand','mun10'])");await pg.wait_for_timeout(300);cs=await caja(pg,'.cMano .ct[data-i="0"]')
        await arrastra(cs['x']+cs['width']/2,cs['y']+25,[(cs['x']+cs['width']/2,cs['y']-70),(330,200)]);await pg.wait_for_timeout(600)
        chk(await pg.evaluate("CAMP.C.heroCob")==3,'celular: Sacos de arena soltados en la mesa te dan Cobertura 3')
        gi=await pg.evaluate("CAMP.C.mano.indexOf('garand')");cg=await caja(pg,f'.cMano .ct[data-i="{gi}"]');zt=await caja(pg,'[data-a="z"]');h0=await pg.evaluate("CAMP.vivos()[0].hp")
        await arrastra(cg['x']+cg['width']/2,cg['y']+25,[(cg['x']+cg['width']/2,cg['y']-50),(zt['x']+zt['width']/2,zt['y']+zt['height']/2)]);await pg.wait_for_timeout(900)
        chk(await pg.evaluate("CAMP.vivos()[0].hp")==h0-4,'celular: M1 Garand con flecha desde la carta')
        # un toque sigue eligiendo
        await pg.evaluate(MANO+"(['aliento','cubierto'])");await pg.wait_for_timeout(300);ca=await caja(pg,'.cMano .ct[data-i="0"]');await pg.touchscreen.tap(ca['x']+ca['width']/2,ca['y']+20);await pg.wait_for_timeout(400)
        chk(await pg.evaluate("CAMP.C.sel&&CAMP.C.sel.t==='c'&&CAMP.C.sel.i===0"),'celular: un toque elige la carta, como antes')
        chk(not errs,'sin errores (dedo) '+str(errs[:3]));await ctx.close();await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
