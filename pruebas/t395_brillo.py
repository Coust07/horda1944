# 22-dic (v0.99.106) · UN BRILLO A LO LEJOS: el Explorador dice «Suministros, y nadie cuidándolos. Raro.» y hay un francotirador; 10 s para darle con la mira o −1/3 de salud
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720),has_touch=True);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("CAMP.T.cm1=0;(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.brillo=1;CAMP.P.binos=2;CAMP.abrir();CAMP.salir();0");await w(900)
        chk(await ev("CAMP.brTira().nom")=='Kaminski' and await ev("CAMP.brToca()"),'con Kaminski (tirador) en el pelotón sí puede salir')
        r=await ev("(()=>{const P=CAMP.P,s=CAMP.brTira(),v=P.van.slice();P.van=v.filter(i=>i!==s.id);const a=CAMP.brToca();P.van=v;P.brM=P.mapa.n;const b=CAMP.brToca();P.brM=0;localStorage.setItem('horda1944_reflejos','0');const c=CAMP.brToca();localStorage.removeItem('horda1944_reflejos');return [a,b,c]})()");chk(r==[False,False,False],'sin tirador, dos veces en el mismo mapa o con Reflejos apagado, no sale '+str(r))
        t=await ev("CAMP.exDice('ve_sumin').es");chk('nadie cuid' in t or 'Nadie alrededor' in t,'el Explorador dice la frase: '+t)
        chk(await hasta("!!CAMP.BR"),'y al terminar de decirla se abre la escena');await w(700);chk('Kaminski' in await ev("document.querySelector('.brT').textContent"),'dice quién apunta')
        async def apunta(dx=0):
            for i in range(70):
                q=await ev("(()=>{const b=CAMP.BR;return b?[b.px+b.ox,b.py+b.dy,CAMP.brEn()]:null})()")
                if not q:return
                await g.mouse.move(max(2,min(1278,q[0]+dx)),q[1]);await w(40)
                if i>22 and (q[2] or dx):break
        s0=await ev("CAMP.P.salud");await w(900);await apunta(200);await g.mouse.down();await g.mouse.up();await w(150);chk(await ev("!!CAMP.BR&&!CAMP.BR.fin") and 'CERROJO' in await ev("document.querySelector('.brL em').textContent"),'si fallas, recargas y sigues buscando')
        await w(1200);x0=await ev("CAMP.brTira().xpT||0");await apunta();await g.screenshot(path='/tmp/br-mira.png');await g.mouse.down();await g.mouse.up();await w(200);chk('LE DISTE' in await ev("document.querySelector('.brT').textContent"),'le disparas y se acaba');await w(2900)
        chk(not await ev("!!CAMP.BR") and await ev("CAMP.fase")=='mapa' and await ev("CAMP.P.salud")==s0,'regresas al mapa sin perder salud');chk((await ev("CAMP.brTira().xpT||0"))>x0,'el tirador gana la experiencia de una baja')
        # perder
        await ev("CAMP.P.brM=0;CAMP.brAbre()");await w(12600);r=await ev("[CAMP.P.salud,CAMP.P.saludMax]");chk('TE VIO' in await ev("document.querySelector('.brT').textContent") and r[0]==s0-round(r[1]/3),'a los 10 segundos dispara él: −1/3 de salud '+str([s0]+r));await w(3000)
        await ev("CAMP.P.salud=2;CAMP.brAbre()");await w(12600);chk(await ev("CAMP.P.salud")==1,'nunca te mata: te deja en 1');await w(3000)
        # con el dedo: la lente va arriba y se dispara al soltar encima de él
        await ev("CAMP.brAbre()");await w(1700)
        r=await ev("""(async()=>{const e=document.getElementById('brillo'),b=CAMP.BR,m=(t,x,y)=>e.dispatchEvent(new PointerEvent(t,{pointerType:'touch',pointerId:5,clientX:x,clientY:y,bubbles:true}));m('pointerdown',640,600);m('pointerup',640,600);const a=b.fin,c=b.cer;for(let i=0;i<90&&!CAMP.brEn();i++){m('pointermove',Math.max(2,Math.min(1278,b.px+b.ox)),b.py+b.dy+b.D*.62);await new Promise(r=>setTimeout(r,40))}m('pointerdown',b.x,b.y+b.D*.62);m('pointerup',b.x,b.y+b.D*.62);return [a,c,b.fin]})()""");chk(r==[0,0,1],'con el dedo: soltar en otro lado no gasta tiro; soltar encima de él, sí '+str(r));await w(3000)
        # si ya te metiste a pelear cuando acabó la frase, se guarda para otra vez
        await ev("CAMP.P.brM=0;CAMP.exDice('ve_sumin');const n=CAMP.P.mapa.N.find(x=>x.t==='combate');n.z=[['Caminante'],['Caminante']];CAMP.P.hoy=1;CAMP.prepararPelea(n,'combate',false);0");await w(4500);chk(not await ev("!!CAMP.BR||CAMP.P.brM"),'no interrumpe una pelea')
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
