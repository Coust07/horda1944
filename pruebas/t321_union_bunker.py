# 17-dic · unión, etapa 3: UN SOLO BÚNKER. El cuartel principal es la pantalla central y lee día, raciones, salud e infección de la campaña;
# BATALLA pasa a ser LA PUERTA (tu pelotón, el cuartel de la beta y SALIR) y TIENDA abre al Intendente de la campaña.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){};window._modo='normal'")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));E=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba&u1');await pg.wait_for_timeout(1500)
        await E("()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.T.elige5=1}")
        await pg.click('#mJugar');await pg.wait_for_timeout(1200)
        f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(600);await pg.click('#eElegir');await pg.wait_for_timeout(3000)
        sec='[Inicio]'
        r=await E("[!!document.querySelector('[data-a=iniRec]'),document.getElementById('cuartel').classList.contains('on')]")
        chk(r==[True,True],'tras elegir a Sánchez: pelotón encima y el cuartel debajo '+str(r))
        await E("document.querySelector('[data-a=iniRec]').click()");await pg.wait_for_timeout(1200)
        r=await E("(()=>{const t=document.querySelector('.cTop .tit');const c=document.querySelector('[data-a=cerrar]');return [t&&t.innerText,c&&c.innerText]})()")
        chk(r[0]=='LA PUERTA' and r[1]=='AL BÚNKER','el búnker de la campaña se llama LA PUERTA y su botón vuelve AL BÚNKER '+str(r))
        sec='[Cuartel]'
        await E("CAMP.P.rac=23;CAMP.P.dia=4;CAMP.P.salud=9;CAMP.P.inf=5;CAMP.guardar()")
        await E("document.querySelector('[data-a=cerrar]').click()");await pg.wait_for_timeout(1200)
        r=await E("""(()=>{const q=s=>document.querySelector(s);return [q('#cuartel').classList.contains('on'),q('#cuartel .nSumC').textContent,q('#cuartel .sum .lg').innerText,q('#cuartel .calN').textContent,q('#chipC small').innerText,q('#irBatalla span').innerText,q('#irTienda span').innerText,getComputedStyle(q('#cReini')).display]})()""")
        chk(r[0],'al cerrar quedas en el cuartel')
        chk(r[1]=='23' and r[2]=='RACIONES','el cuartel muestra las raciones de la campaña '+str(r[1:3]))
        chk(r[3]=='21','el calendario va en el día de la campaña (día 4 = 21 de junio) '+r[3])
        chk(r[4].startswith('SALUD 9/12'),'la salud es la de la campaña '+r[4])
        chk(r[5]=='LA PUERTA' and r[6]=='INTENDENTE' and r[7]=='none','BATALLA→LA PUERTA, TIENDA→INTENDENTE, sin reinicio del juego viejo '+str(r[5:]))
        r=await E("(()=>{const c=document.querySelector('#cuartel .infec small');return c&&c.innerText})()")
        chk(r=='5/10','la infección es la de la campaña '+str(r))
        sec='[Puertas]'
        await pg.click('#irBatalla');await pg.wait_for_timeout(900)
        r=await E("[document.querySelector('#cRaiz,.cRaiz')?1:0,!!document.querySelector('[data-a=salir]')]")
        chk(r[1],'LA PUERTA abre tu pelotón con SALIR')
        await E("document.querySelector('[data-a=cerrar]').click()");await pg.wait_for_timeout(900)
        await pg.click('#irTienda');await pg.wait_for_timeout(900)
        r=await E("!!document.querySelector('[data-a=tCompra]')")
        chk(r,'INTENDENTE abre la tienda de la campaña')
        sec='[Salas]'
        await E("(()=>{const c=document.querySelector('[data-a=tX]');c&&c.click()})()");await pg.wait_for_timeout(800)
        r=await E("[document.getElementById('camp').classList.contains('on'),document.getElementById('cuartel').classList.contains('on')]")
        chk(r==[False,True],'al cerrar la tienda del Intendente regresas al búnker '+str(r))
        # 18-dic: las salas son lugares del búnker con flechas, como la fogata y la mesa
        vistos=[]
        for i in range(6):
            fl=await pg.query_selector('#camp.on .cFl.der') or await pg.query_selector('.pant.on .flecha.der')
            await fl.click();await pg.wait_for_timeout(1300)
            vistos.append(await E("[document.querySelector('.pant.on').id,document.getElementById('camp').classList.contains('on'),document.getElementById('camp').classList.contains('on')?((document.querySelector('.cSalaT h2')||{}).textContent||''):'']"))
        chk([v[0] for v in vistos]==['fogata','juego','salaRadio','salaEnf','salaHom','cuartel'],'con las flechas: cuartel → fogata → mesa → radio → enfermería → homenaje → cuartel '+str([v[0] for v in vistos]))
        chk(vistos[2][1:]==[True,'RADIO Y MENSAJERO'] and vistos[3][1:]==[True,'ENFERMERÍA'] and vistos[4][1:]==[True,'HOMENAJE'],'cada sala se ve con su fondo y su nombre '+str(vistos[2:5]))
        chk(vistos[5][1]==False,'al volver al cuartel la sala se cierra')
        sec='[Menú]'
        await E("(()=>{const c=document.querySelector('[data-a=tX]')||document.querySelector('[data-a=cerrar]');c&&c.click()})()");await pg.wait_for_timeout(500)
        await E("(()=>{const c=document.querySelector('[data-a=cerrar]');c&&c.click()})()");await pg.wait_for_timeout(800)
        await E("_p.pantalla('menu')");await pg.wait_for_timeout(1000)
        await pg.click('#mSeguir');await pg.wait_for_timeout(1500)
        r=await E("[document.getElementById('cuartel').classList.contains('on'),document.querySelector('#cuartel .nSumC').textContent]")
        chk(r[0] and r[1]=='23','CONTINUAR te deja en el cuartel con tu campaña '+str(r))
        sec='[Recarga]'
        await pg.goto('http://localhost:8766/index.html?prueba&u1');await pg.wait_for_timeout(1500)
        await E("()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')}")
        await pg.click('#mSeguir');await pg.wait_for_timeout(1500)
        r=await E("[document.querySelector('#cuartel .nSumC').textContent,document.querySelector('#chipC b').innerText,document.querySelector('#chipC small').innerText]")
        chk(r[0]=='23' and r[1]=='FUSILERO' and r[2].startswith('SALUD 9/12'),'al volver a abrir el juego, CONTINUAR muestra a Sánchez con su campaña '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
