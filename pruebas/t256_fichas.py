# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t256_fichas: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# 13-dic: fichas de héroe reescritas (sin «infectados» en Francia), en español e inglés; ya no hay frases 'raro' ni vendedor 'infectado'
import asyncio,sys
from playwright.async_api import async_playwright
OK=[0,0]
def chk(n,c,x=None):OK[0 if c else 1]+=1;print(('OK  ' if c else 'MAL ')+n,'' if c else x)
async def fichas(b,lang,vp,tag):
    pg=await b.new_page(viewport=vp);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("try{localStorage.setItem('%s','%s')}catch(e){}"%(sys.argv[1],lang))
    await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(700)
    await pg.click('#mJugar');await pg.wait_for_timeout(1300)
    out=[]
    for i in range(4):
        f=await pg.query_selector_all('.fol');await f[i].click();await pg.wait_for_timeout(600)
        t=await pg.evaluate("()=>document.querySelector('#hoja .cB').innerText");out.append(t)  # solo la ficha (las pasivas sí hablan de «la horda», que es el mazo enemigo)
        if i in(0,2):await pg.screenshot(path=f'/tmp/ficha-{tag}-{lang}-{i}.png')
        desb=await pg.evaluate("()=>{const h=document.getElementById('hoja');return [h.scrollHeight,h.clientHeight]}")
        await pg.click('#eCerrar');await pg.wait_for_timeout(300)
    todo=' '.join(out)
    malas=['infectad','horda','contagio','mordida','infected','horde','bite wound','Saint-Lô']
    chk(f'{tag} {lang}: ninguna ficha habla de infectados/horda',not any(m in todo for m in malas),[m for m in malas if m in todo])
    if lang=='es':chk(f'{tag} es: salen las 4 historias nuevas',all(x in todo for x in ['nariz rota','cruz de su brazalete','33 tatuado','bufanda de lana gris','Indiana Harbor']),todo[:300])
    else:chk(f'{tag} en: las 4 traducidas',all(x in todo for x in ['broken nose','crooked','33 tattooed','gray wool scarf','Hold still','heartbeats']) and 'Hijo de' not in todo and 'Bajó a la mina' not in todo,todo[:400])
    chk(f'{tag} {lang}: sin errores',errs==[],errs);await pg.close()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for lang in('es','en'):
        await fichas(b,lang,{'width':1280,'height':720},'compu')
    await fichas(b,'es',{'width':844,'height':390},'cel')
    pg=await b.new_page();await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(600)
    src=await pg.content()
    chk("código: ya no se elige el grupo 'raro' ni el vendedor 'infectado'","clave='raro'" not in src and "?'infectado':" not in src)
    print('TOTAL',OK);await b.close()
asyncio.run(main())
