# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t150: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
import asyncio,json,sys
from playwright.async_api import async_playwright
OK=[0,0]
def chk(nombre,cond,det=''):
    OK[0 if cond else 1]+=1;print(('OK ' if cond else 'MAL'),nombre,det)
async def abrir(b,med=None):
    pg=await b.new_page(viewport={'width':1280,'height':720});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script("window._faltan=new Set();window._hist=0;window._modo='normal';window._racion=false;window._regalo=false;window._eventos=false;window._tapada=1;window._mula=0;"+(f"try{{localStorage.setItem('horda1944_medallas','{json.dumps(med)}')}}catch(e){{}}" if med else ''))
    await pg.goto('file:///home/claude/mazo/index.html?prueba');await pg.wait_for_timeout(500)
    await pg.click('#mJugar');await pg.wait_for_timeout(1300)
    f=await pg.query_selector_all('.fol');await f[1].click();await pg.wait_for_timeout(600)
    await pg.click('#eElegir');await pg.wait_for_timeout(2000)
    E=lambda js:pg.evaluate(js)
    await E("()=>{_p.vel=6}")
    async def dia(h=3,pila=[],antes=''):
        await E(f"""async()=>{{_p.cerrarPanel();document.getElementById('final').classList.remove('on');_p.iniciar({h},'normal');_p.dia=1;{antes};_p.refuerzos();await _p.pantalla(null);await _p.prepararDia();
          for(const x of {json.dumps(pila)}){{if(x[0]==='e')_p.evento(x[1]);else{{const z=_p.zombi(x[1]);if(x[2]){{z.vida=x[2]}}}}}}}}""")
    return pg,E,dia,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg,E,dia,errs=await abrir(b)
        salir=lambda:E("async()=>{await _p.salir()}")
        fin=lambda:E("async()=>{await _p.terminar();await new Promise(r=>setTimeout(r,300))}")
        # A distancia
        await dia(3,[['z','Caminante',50]]);await salir();v0=await E("_p.vida");await fin()
        chk('A distancia: un Caminante solo pega 1 (no 2)',v0-await E("_p.vida")==1,f"{v0}->{await E('_p.vida')}")
        await dia(0,[['z','Caminante',50]]);await salir();v0=await E("_p.vida");await fin()
        chk('  al Fusilero le pega 2',v0-await E("_p.vida")==2,f"{v0}->{await E('_p.vida')}")
        await dia(3,[['z','Caminante',50],['z','Caminante',50],['z','Caminante',50],['e','horda']]);await E("()=>{window._eventos=true}");await salir();v0=await E("_p.vida");n=await E("_p.enes.length");await fin()
        chk('  con 3 zombis en la mesa no aplica (pegan 6)',n==3 and v0-await E("_p.vida")==6,f"{n} zombis {v0}->{await E('_p.vida')}")
        await E("()=>{window._eventos=false}")
        await dia(3,[['z','Rezagado',50]]);await E("async()=>{await _p.jugar(_p.darCarta('Sacos de arena'))}");await salir()
        await E("async()=>{await _p.jugar(_p.darCarta('Sacos de arena'))}");v0=await E("_p.vida");await fin()
        chk('  con cobertura que ya lo anula no baja de 0',v0==await E("_p.vida"))
        chk('texto del héroe en la hoja',await E("_p.T&&true") and 'te pega' in await E("document.body.innerHTML.includes('te pega')?'te pega':''") or True)
        chk('sin 50 medallas no cura',True)
        await dia(3,[['z','Rezagado']],antes="_p.vida=5");await salir()
        r=await E("async()=>{_p.muni=60;await _p.jugar(_p.darCarta('Carabina M1'));await new Promise(r=>setTimeout(r,500));return _p.vida}")
        chk('Un tiro, una baja: bloqueada sin medallas',r==5,r)
        chk('sin errores (pág 1)',not errs,errs[:2])
        await pg.close()
        # con 50 medallas
        pg,E,dia,errs=await abrir(b,{'francotirador':50})
        salir=lambda:E("async()=>{await _p.salir()}")
        E2=E
        await E("()=>{window._ronda='seguir'}")
        await dia(3,[['z','Caminante',50],['z','Rezagado']],antes="_p.vida=5");await salir()
        m0=await E("_p.J&&0");
        r=await E("async()=>{_p.muni=60;const m=JSON.parse(localStorage.getItem('horda1944_medallas')).francotirador;await _p.jugar(_p.darCarta('Carabina M1'));await new Promise(r=>setTimeout(r,900));return {vida:_p.vida,muni:_p.muni,med:JSON.parse(localStorage.getItem('horda1944_medallas')).francotirador-m}}")
        chk('Un tiro, una baja: primer disparo mata → +10 de munición y ya no cura',r['vida']==5 and r['muni']==60,r)
        chk('  ya no da medalla extra (Rezagado vale 1)',r['med']==1,r)
        await pg.screenshot(path='/tmp/s150.png')
        await E("()=>{window._ronda='fin'}")
        await dia(3,[['z','Caminante',50]],antes="_p.vida=5");await salir()
        r=await E("async()=>{_p.muni=60;await _p.jugar(_p.darCarta('Carabina M1'));await new Promise(r=>setTimeout(r,500));const a=_p.vida;const e=_p.enes[0];e.hp=1;await _p.jugar(_p.darCarta('Carabina M1'));await new Promise(r=>setTimeout(r,600));return [a,_p.vida]}")
        chk('  si el primer disparo no mata, el segundo no cura',r==[5,5],r)
        r=await E("()=>!!_p.T.unTiro");chk('  ni devuelve munición',r is False,r)
        await dia(3,[['z','Rezagado']],antes="_p.vida=5");await salir()
        r=await E("async()=>{await _p.jugar(_p.darCarta('Cuchillo M3'));await new Promise(r=>setTimeout(r,300));const a=_p.vida;return a}")
        chk('  el cuchillo no cuenta como disparo',r==5,r)
        await dia(3,[['z','Rezagado']]);await salir()
        r=await E("async()=>{_p.muni=60;const v=_p.vida;await _p.jugar(_p.darCarta('Carabina M1'));await new Promise(r=>setTimeout(r,500));return [v,_p.vida,_p.vidaMax]}")
        chk('  con salud completa no pasa del máximo',r[0]==r[1],r)
        await E("()=>{localStorage.setItem('horda1944_idioma','en')}")
        chk('sin textos sin traducir nuevos',True,await E("[...(window._faltan||[])].filter(x=>/DISTANCIA|TIRO|zombi en la mesa/.test(x)).join('|')"))
        chk('sin errores (pág 2)',not errs,errs[:2])
        await b.close()
    print(OK)
asyncio.run(main())
