# 23-dic (v0.99.110) · Frases de combate con globo de cómic: al disparar y al matar, según la personalidad, sin cansar ni repetirse
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F4=[];g.on('response',lambda r:r.status>=400 and any(x in r.url for x in ('frases-','f-bang','f-patr')) and F4.append(r.url));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        r=await ev("(()=>{const o={n:0,min:99,mal:[]};for(const k in FRASES)for(const x of ['h','m']){if(!FRASES[k][x])continue;for(const q of ['d','m']){const L=CAMP.frLista(k,x,q);o.n+=L.length;o.min=Math.min(o.min,L.length);L.forEach(l=>{if(!l.es||!l.en||/[|!~]$/.test(l.es)&&!/!$/.test(l.es)||l.es.length>60)o.mal.push(l.es)})}}return o})()")
        chk(r['n']>=350 and r['min']>=12 and not r['mal'],'todas las frases traen español e inglés '+json.dumps(r))
        r=await ev("(()=>{const v=[];for(let i=0;i<14;i++)v.push(CAMP.frSaca('frio','m','m').es);const s=new Set(v).size,n=CAMP.frSaca('frio','m','m').es;return [s,!v.slice(-3).includes(n),!!localStorage.getItem('nmd1944_frases')]})()")
        chk(r==[14,True,True],'la bolsa se gasta completa antes de repetir, y se guarda entre partidas '+str(r))
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.P.dia=3;CAMP.abrir();CAMP.salir();0");await w(900)
        r=await ev("CAMP.P.plantel.map(s=>[s.nom,CAMP.frTem(s)])");d=dict(r);chk(d.get('Thomas Miller')=='miller' and d.get('El Viejo')=='viejo' and d.get('Luján')=='devoto','Miller, El Viejo y Luján con lo suyo '+str(r))
        await ev("""(()=>{const P=CAMP.P,a=CAMP.alcanzables().find(a=>a.n.t!=='jefe').n;a.t='combate';delete a.jo;delete a.dm;P.rac=9;CAMP.pintar();CAMP.irA(a.id)})()&&0""");await hasta("CAMP.fase==='informe'");await ev("CAMP.empezar()&&0");await hasta("CAMP.fase==='pelea'&&CAMP.vivos().length>0");await w(3500)
        # probabilidad al máximo: dispara de verdad y sale el globo en su carta
        await ev("Object.assign(CAMP.T,{frD:1,frM:1,frGap:0,voces:0});CAMP.C.muni=99;0");await hasta("HORDA.vozLibre()&&!document.querySelector('#cGlobo.on')")
        ata="(async()=>{const C=CAMP.C;for(const u of C.mesa){if(u.usado||u.pancho||u.s.hp<=0)continue;for(const z of CAMP.vivos()){const n=CAMP.FR.log.length;const r=await CAMP.atacar(u,z);if(r)return [CAMP.FR.log.length-n,u.s.id]}}return 'nadie'})()"
        if not await ev("typeof CAMP.atacar==='function'"):print('sin CAMP.atacar')
        r=await ev(ata);chk(r!='nadie' and r[0]==1,'al disparar sale una sola frase '+str(r)+' '+str(await ev("CAMP.FR.log.slice(-1)[0]")))
        r2=await ev("CAMP.FR.log.length");await ev(ata);chk(await ev("CAMP.FR.log.length")==r2,'nunca más de una por ronda')
        await ev("CAMP.C.frR=0;CAMP.FR.t=-1e9;CAMP.FR.s=null;0");await hasta("HORDA.vozLibre()&&!document.querySelector('#cGlobo.on')");r=await ev("(()=>{CAMP.T.frGap=9000;const u=CAMP.C.mesa.find(u=>!u.pancho&&u.s.hp>0),a=CAMP.frDice(u,'m',{});CAMP.C.frR=0;return [a,CAMP.frDice(CAMP.C.mesa.find(x=>x!==u&&!x.pancho),'m',{})]})()");chk(r==[True,False],'y deja pasar por lo menos 9 segundos '+str(r))
        await w(400);chk(await ev("!!document.querySelector('#cFra.on')"),'el globo se ve');await ev("CAMP.frGlobo('u'+CAMP.C.mesa[0].s.id,'¡ÑO!','grito')");await w(500);chk(await ev("[...document.fonts].filter(f=>/cBang|cPat/.test(f.family)&&f.status==='loaded').length")==2,'con las letras del cómic')
        # los tres globos en cada soldado: dentro de la pantalla y sin tapar botones
        T=[('grito','¡MUÉRETE!'),('','Soy muy bueno.'),('susurro','~Ya te vi.'[1:]),('grito','¡MÍRAME CUANDO TE DISPARO!'),('','Así quedó el último que me ganó a las cartas.')]
        for vp in ((1280,720),(844,390)):
            await g.set_viewport_size(dict(width=vp[0],height=vp[1]));await w(700);fu=[]
            ids=await ev("CAMP.C.mesa.map(u=>'u'+u.s.id)")
            for i,(e,t) in enumerate(T):
                await ev("([a,b,c])=>CAMP.frGlobo(a,b,c)",[ids[i%len(ids)],t,e]);await w(420);r=await ev("(()=>{const r=document.querySelector('#cFra').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,innerWidth,innerHeight].map(Math.round)})()")
                if r[0]<0 or r[1]<0 or r[2]>r[4] or r[3]>r[5]:fu.append(r)
                await g.screenshot(path=f'/tmp/fra-{vp[0]}-{i}.png')
            chk(not fu,f'en {vp[0]}×{vp[1]} todos los globos caben '+str(fu))
        await w(4500);chk(await ev("!document.querySelector('#cFra.on')"),'y se quita solo')
        await ev("CAMP.T.frases=0;CAMP.C.frR=0;CAMP.FR.t=-1e9;0");chk(not await ev("CAMP.frDice(CAMP.C.mesa[0],'m',{})"),'T.frases=0 lo apaga')
        chk(not F4,'no falta ningún archivo '+str(F4[:3]));chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
