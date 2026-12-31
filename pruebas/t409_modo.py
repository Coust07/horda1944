# 23-dic (v0.99.123) · BETA 2 · COMBATE CON DADOS: MANUAL o RÁPIDO (Raúl 20:29)
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t,flush=True)
    else: mal+=1;print('MAL',t,flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(2000);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.cfg.L=['Caminante','Rezagado'];DADOS.pinta();0")
        chk(await ev("DADOS.cfg.rap===0&&DADOS.cfg.mano===1&&DADOS.vel===1"),'empieza en MANUAL, como estaba')
        await g.click('[data-dd=arma]');await g.click('.ddMo [data-q="1"]');chk(await ev("DADOS.cfg.rap===1&&DADOS.cfg.mano===0&&DADOS.vel===2&&JSON.parse(localStorage.nmd1944_dados).rap===1"),'RÁPIDO se escoge al armar la baraja y se guarda')
        await g.click('[data-dd=va]')
        async def libre():
            for _ in range(300):
                await w(50)
                if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):return
        await libre();chk(await ev("!document.querySelector('[data-dd=vel]')&&document.querySelectorAll('.ddP .ddMo button').length===2"),'arriba salen los dos botones')
        T="(()=>{const D=DADOS.D,u=D.u.find(u=>u.n==='Kaminski');D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.cg.spring=5;D.z.forEach(z=>{z.dist=1;z.hp=z.max=300;z.f=Object.assign({},z.f,{ras:[],rea:null})});DADOS.pinta();DADOS.forza([15]);document.querySelector('.ddB').click();document.querySelector('.ddC.z.ap').click()})()"
        await ev(T);await w(250);r=await ev("[document.querySelector('.ddYa i')?.innerText,document.querySelector('.ddYa b')?.innerText,!!document.querySelector('#ddLz.me')]");chk(r==['15','¡PEGA!',False] or r==['15','HIT!',False],'el d20 sale con su número de golpe, sin mesa '+str(r));await w(700);chk(await ev("DADOS.D.z.some(z=>z.hp<300)&&!DADOS.ocup"),'en menos de un segundo ya pegó');await w(900);chk(await ev("!document.querySelector('.ddYa')"),'el número se quita solo')
        await g.click('.ddP .ddMo [data-q="0"]');await ev(T);await w(900);chk(await ev("DADOS.cfg.mano===1&&DADOS.vel===1&&!!document.querySelector('#ddLz.me')||DADOS._&&!!document.querySelector('.me')"),'a media pelea vuelves a MANUAL y los dados se quedan en tu mano, esperando')
        await ev("DADOS.modo(0)");R=[]
        for q in (1,0):
            await g.reload(wait_until='domcontentloaded');await w(1800);R.append(await ev("""async q=>{document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.modo(q);DADOS.cfg.mano=0;const E=ms=>new Promise(r=>setTimeout(r,ms)),A=DADOS._;DADOS.empieza(['Caminante','Rezagado']);const t=performance.now();while(DADOS.D&&!DADOS.D.fin&&performance.now()-t<140000){await E(10);const D=DADOS.D;if(DADOS.ocup||D.ini||D.i<0)continue;const u=D.u.find(q=>q.id===(D.xtA||D.ord[D.i]));if(!u||u.hp<=0)continue;const o=A.opciones(u)[0];if(o)await A.usa(u,o,o.f);else await A.pasa()}const D=DADOS.D;return [D.fin,D.ronda,Math.round((performance.now()-t)/100)/10,Math.round((performance.now()-t)/D.ronda/100)/10]}""",q))
        chk(R[0][0] and R[1][0] and R[0][3]<R[1][3]*.6,'pelea completa [resultado, rondas, segundos, segundos por ronda] rápido '+str(R[0])+' contra normal con dados solos '+str(R[1]))
        chk(not E,'sin errores '+str(E[:3]));print(f'--- {ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
