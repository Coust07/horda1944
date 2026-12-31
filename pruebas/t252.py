# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t252: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# El juego abre el prólogo (iframe) al empezar partida, con tu héroe y compañero, y al acabar entra al cuartel del día 1
# Necesita el sitio servido por http con la carpeta prologo/ junto al juego (python3 -m http.server 8766 en /tmp/sitio)
import asyncio
from playwright.async_api import async_playwright
OK=[0,0]
def chk(n,c,x=None):
  OK[0 if c else 1]+=1;print(('OK  ' if c else 'MAL ')+n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for vista,(w,h) in [('compu',(1280,720)),('cel',(844,390))]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script("window._prol=1;window._faltan=new Set();window._hist=0;window._modo='normal';window._eventos=false;window._mula=0;")
      await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{ponerIdioma('es');localStorage.removeItem('nmd_prologo_visto')}")
      await pg.click('#mJugar');await pg.wait_for_timeout(1300)
      f=await pg.query_selector_all('.fol');await f[2].click();await pg.wait_for_timeout(600)
      await pg.click('#eElegir');await pg.wait_for_timeout(3500)
      r=await pg.evaluate("()=>{const f=document.getElementById('prolF');return f?[f.src.split('?')[1],_p.heroe.id,getComputedStyle(f).zIndex,document.getElementById('cuartel').classList.contains('on')]:null}")
      chk(f'[{vista}] al elegir héroe se abre el prólogo con tu héroe y compañero (antes del cuartel)',r and ('h='+r[1]) in r[0] and 'juego=1' in r[0] and not r[3],r)
      fr=pg.frame_locator('#prolF')
      fx=[x for x in pg.frames if 'prologo' in x.url][0]
      await fx.wait_for_function("document.getElementById('cargando').style.display==='none'||getComputedStyle(document.getElementById('cargando')).display==='none'",timeout=60000)
      r=await fx.evaluate("()=>[getComputedStyle(document.getElementById('panel')).display,H,C,L,document.getElementById('toca').textContent]")
      chk(f'[{vista}]   dentro: sin panel de prueba, mismo héroe/compañero e idioma',r[0]=='none' and r[3]=='es',r)
      await pg.screenshot(path=f'/tmp/t252-{vista}-portada.png')
      await fx.evaluate("()=>document.body.click()");await pg.wait_for_timeout(2500)
      r=await fx.evaluate("()=>[getComputedStyle(document.getElementById('saltar')).display,PRIMERA]")
      chk(f'[{vista}]   la 1ª vez no se puede saltar',r==['none',True],r)
      await pg.screenshot(path=f'/tmp/t252-{vista}-v1.png')
      # simular el final (lo que hace el montaje al terminar)
      await fx.evaluate("()=>alJuego()");await pg.wait_for_timeout(3600)
      r=await pg.evaluate("()=>[!!document.getElementById('prolF'),document.getElementById('cuartel').classList.contains('on'),_p.dia,localStorage.getItem('nmd_prologo_visto')]")
      chk(f'[{vista}] al terminar se cierra y entras al cuartel del día 1 (y queda visto)',r==[False,True,1,'1'],r)
      chk(f'[{vista}] sin errores',errs==[],errs)
      await pg.close()
    # segunda partida: ya se puede saltar
    pg=await b.new_page(viewport={'width':1280,'height':720});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("window._prol=1;window._faltan=new Set();window._hist=0;window._modo='normal';window._eventos=false;window._mula=0;localStorage.setItem('nmd_prologo_visto','1');")
    await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(600)
    await pg.click('#mJugar');await pg.wait_for_timeout(1300)
    f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(600)
    await pg.click('#eElegir');await pg.wait_for_timeout(3500)
    fx=[x for x in pg.frames if 'prologo' in x.url][0]
    await fx.wait_for_function("getComputedStyle(document.getElementById('cargando')).display==='none'",timeout=60000)
    await fx.evaluate("()=>document.body.click()");await pg.wait_for_timeout(2500)
    r=await fx.evaluate("()=>getComputedStyle(document.getElementById('saltar')).display")
    chk('2ª partida: aparece SALTAR',r!='none',r)
    await fx.evaluate("()=>document.getElementById('saltar').click()");await pg.wait_for_timeout(4000)
    r=await fx.evaluate("()=>[montOn,getComputedStyle(document.getElementById('saltar')).display]")
    print('   tras saltar el cómic:',r)
    await fx.evaluate("()=>{if(montOn)document.getElementById('saltar').click()}");await pg.wait_for_timeout(3600)
    r=await pg.evaluate("()=>[!!document.getElementById('prolF'),document.getElementById('cuartel').classList.contains('on')]")
    chk('  SALTAR (cómic y montaje) te lleva al cuartel',r==[False,True],r)
    chk('sin errores',errs==[],errs)
    print('TOTAL',OK);await b.close()
asyncio.run(main())
