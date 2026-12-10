# La Entidad: aparece al caer la 4ª anomalía y, al tomar su mano, final de la puerta (quedarse y la última oleada: t236)
import asyncio
exec(open('/tmp/t150.py').read().split('async def main')[0])
async def preparar(E,dia,elige):
    await E(f"()=>{{window._ronda='fin';window._rapido=true;window._sinVoz=true;window._entElige='{elige}'}}")
    await dia(3,[['z','Caminante',50]],antes="_p.ecl.dia=1;_p.ecl.entro=1;_p.ecl.muertas=['heraldo','acechador','hurtador'];_p.ecl.ent=undefined")
    await E("()=>{_p.anomalia('espejo')}")
    await E("async()=>{_p.vida=60;await _p.salir()}")
async def main():
  # (10-dic) La Entidad es buena y ya no se pelea contra ella: quedarse = última oleada de los 4 demonios (lo prueba t236).
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    # unirte
    await preparar(E,dia,'unir');await pg.wait_for_timeout(2500)
    await E("async()=>{_p.apuntar(_p.enes.find(e=>e.c.anom));_p.golpear(999)}");await E("async()=>{for(let i=0;i<160&&!document.getElementById('final').classList.contains('on');i++)await new Promise(r=>setTimeout(r,500))}")
    fin=await E("document.getElementById('final').classList.contains('on')?document.querySelector('#final h2').textContent:''")
    chk('al unirte: final LA PUERTA',fin in ('LA PUERTA','THE DOOR'),fin)
    await pg.screenshot(path='/tmp/x5.png')
    await E("()=>{document.getElementById('final').classList.remove('on')}")
    chk('sin errores',not errs,errs[:3]);print(OK)
asyncio.run(main())
