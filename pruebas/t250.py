# ganchos reales: matar (suministros) y retirarse con un zombi vivo (escapan)
import asyncio
exec(open('/tmp/t150.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{window._tuto=1;localStorage.setItem('nmd_tuto',JSON.stringify({c:1,'tip-salir':1,'tip-cartas':1}))}")
    await dia(3,[['z','Rezagado',50],['z','Rezagado',2]])
    await E("async()=>{await _p.salir()}");await pg.wait_for_timeout(800)
    r=await E("async()=>{const e=_p.enes[0];_p.apuntar(e);await _p.golpear(5);await new Promise(r=>setTimeout(r,2600));const t=document.getElementById('tutoT');return [t&&t.classList.contains('on'),t&&t.querySelector('em')?.textContent,_p.sum,_p.enes.map(x=>x.hp),localStorage.getItem('nmd_tuto')]}")
    chk('al matar al primero: consejo de suministros',r[0] and ('SUMINISTROS' in (r[1] or '') or 'SUPPLIES' in (r[1] or '')),r)
    await E("()=>{const t=document.getElementById('tutoT');if(t)t.click()}")
    r=await E("async()=>{await _p.terminar();await new Promise(r=>setTimeout(r,3500));const t=document.getElementById('tutoT');return [_p.enes.length,t.classList.contains('on'),t.querySelector('em')?.textContent||t.querySelector('span').textContent]}")
    print('tras terminar',r)
    chk('sin errores',errs==[],errs)
    print('TOTAL',OK);await b.close()
asyncio.run(main())
