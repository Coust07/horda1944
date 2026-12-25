# 24-dic (v0.99.124) · BETA 2 · COMBATE CON DADOS: clic izquierdo = qué hace, clic derecho (o dejar el dedo) = estadísticas (Raúl 10:08)
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t,flush=True)
    else: mal+=1;print('MAL',t,flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720),has_touch=True);await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(2000);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.modo(1);DADOS.empieza(['Caminante','Bruto','La Sirena']);0")
        for _ in range(300):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        async def turno(n):
            await ev("n=>{const D=DADOS.D,u=D.u.find(u=>u.n===n);D.sel=null;D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.est={};D.mano=['aliento','cabeza','mk2','cura','arenga'].map(DADOS._.copia);D.z.forEach((z,i)=>z.dist=i%3);DADOS.pinta()}",n);await w(500)
        T=lambda s:ev("s=>{const e=document.querySelector(s);return e?e.innerText.replace(/\\s+/g,' '):null}",s)
        cl=lambda s,i=0,bt=0:ev("([s,i,b])=>{const e=document.querySelectorAll(s)[i];e.dispatchEvent(new MouseEvent(b?'contextmenu':'click',{bubbles:true,cancelable:true,button:b}))}",[s,i,bt])
        cie=lambda:ev("document.querySelector('[data-dd=cierra]')?.click()")
        await turno('Kaminski');await cl('.mn .ddA',0);t=await T('.ba .dx');chk(t and '18, 19 o 20' in t and 'Crítico' in t and 'Tiro a la cabeza (la tienes)' in t and 'USAR' in t,'clic en la carta: explicación grande, combo y USAR: '+str(t))
        await cl('.mn .ddA',3);t=await T('.ba .dx');chk('Es de Luján' in t and 'Levanta a un caído' in t,'una que no es suya también se explica, y dice por qué no')
        r=await ev("[...document.querySelectorAll('.ddC.z')].map(e=>{const a=e.querySelector('.vi').getBoundingClientRect(),b=document.querySelector('.ba .dx').getBoundingClientRect();return a.top+a.height*.75<b.top||a.left>b.right})");await w(300);chk(all(await ev("[...document.querySelectorAll('.ddC.z')].map(e=>{const a=e.querySelector('.vi').getBoundingClientRect(),b=document.querySelector('.ba .dx').getBoundingClientRect();return a.top+a.height*.7<b.top||a.left>b.right})")),'la explicación no tapa la vida de los enemigos')
        await cl('.mn .ddA',3);chk(await T('.ba .dx') is None,'otro clic en la carta la quita')
        await cl('.ddB',0);t=await T('.ba .dx');chk(t and 'ataque base' in t,'el ataque base también se explica: '+str(t));await cl('.ddB',0)
        await cl('.ddC.z',1);t=await T('.ddS .ho');chk(t and 'CÓMO ATACA' in t.upper() and 'Barrida' in t and 'FUE DES' not in t,'clic izquierdo en un enemigo: sus habilidades');await cie()
        await cl('.ddC.z',1,2);t=await T('.ddS .ho');chk(t and 'Clase de armadura' in t and 'FUE' in t,'clic derecho: sus estadísticas');await cie()
        await cl('.ddC.u',0);t=await T('.ddS .ho');chk(t and 'SU PASIVA' in t.upper() and 'BARAJA' in t.upper() and 'Clase de armadura' not in t,'clic izquierdo en un soldado: lo que hace');await cie()
        await cl('.yo',0,2);t=await T('.ddS .ho');chk(t and 'Clase de armadura' in t,'clic derecho en el retrato: estadísticas');await cie()
        await cl('.mn .ddA',1,2);t=await T('.ddS .ho');chk(t and '4d10+4' in t and 'COMBOS' in t.upper(),'clic derecho en una carta de la mano: completa');await cie();chk(await ev("!DADOS.D.sel"),'y no la escoge')
        await turno('Luján');await ev("DADOS.D.u[1].hp=5;DADOS.pinta()");await cl('.mn .ddA',3);chk(await ev("(()=>{const a=document.querySelector('.ba .dx').getBoundingClientRect(),c=document.querySelector('.ddC.u.ap').getBoundingClientRect();return a.bottom<c.top})()"),'si escoges compañero, la explicación va arriba');await ev("document.querySelector('.ddC.u.ap').click()");await w(1800);chk(await ev("DADOS.D.u[1].hp>5"),'y la carta se juega igual')
        await turno('Kaminski');await ev("DADOS.D.i=DADOS.D.ord.findIndex(i=>DADOS.D.z.some(z=>z.id===i));DADOS.pinta()");await w(200);await cl('.mn .ddA',0);t=await T('.ba .dx');chk(t and '18, 19 o 20' in t and 'USAR' not in t,'en el turno de los zombis también puedes leer tus cartas')
        # con el dedo
        await turno('Kaminski');cdp=await c.new_cdp_session(g);q=await ev("(()=>{const r=document.querySelectorAll('.ddC.z')[1].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await cdp.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=q[0],y=q[1])]));await w(700);await cdp.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));await w(400);t=await T('.ddS .ho');chk(t and 'Clase de armadura' in t,'dejar el dedo medio segundo: estadísticas, y no se cierra al soltar');await cie();await w(100)
        await g.touchscreen.tap(*q);await w(300);t=await T('.ddS .ho');chk(t and 'CÓMO ATACA' in t.upper(),'un toque normal: habilidades');await cie()
        for n in await ev("DD_Z.map(z=>z.n)"):
            if not await ev("n=>{const z=DD_Z.find(z=>z.n===n);try{return !/undefined|NaN/.test(DADOS._.habil({f:z,img:z.img,cg:z.hab.map(()=>1),lg:3,est:{},lado:'z'}))}catch(e){return false}}",n):chk(False,'ficha de '+n)
        chk(True,'fichas de habilidades de todos los enemigos revisadas');chk(not E,'sin errores '+str(E[:3]));print(f'--- {ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
