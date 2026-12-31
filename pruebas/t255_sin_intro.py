# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t255_sin_intro: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# 13-dic: la intro vieja ya no sale (tocar la pantalla de inicio lleva directo al menú) y el compañero ya no habla de que se muere
import asyncio
from playwright.async_api import async_playwright
OK=[0,0]
def chk(n,c,x=None):OK[0 if c else 1]+=1;print(('OK  ' if c else 'MAL ')+n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':1280,'height':720});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(1500)
    chk('al abrir sale la pantalla de inicio (toca para empezar)',await pg.evaluate("()=>document.getElementById('intro').classList.contains('on')"))
    await pg.click('#intro .ini p');await pg.wait_for_timeout(2500)
    r=await pg.evaluate("()=>[document.getElementById('intro').classList.contains('on'),!!document.querySelector('#intro .esc.ve'),document.getElementById('mJugar').getBoundingClientRect().width>0]")
    chk('al tocar: no corre la intro vieja y queda el menú',r==[False,False,True],r)
    chk('sin errores',errs==[],errs)
    await pg.close()
    pg=await b.new_page(viewport={'width':1280,'height':720});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("window._faltan=new Set();window._hist=0;window._modo='normal';window._eventos=false;window._mula=0;window._racion=false;")
    await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(600)
    await pg.click('#mJugar');await pg.wait_for_timeout(1300)
    f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(500);await pg.click('#eElegir');await pg.wait_for_timeout(4000)
    r=await pg.evaluate("()=>{const b=document.getElementById('burbuja');return b.classList.contains('on')?b.textContent:''}")
    chk('el compañero ya no dice frases de que se muere',not any(x in r for x in ['cura','cure','Duele','hurts','frío','cold','dejes','leave me']),r)
    chk('sin errores (cuartel)',errs==[],errs)
    print('TOTAL',OK);await b.close()
asyncio.run(main())
