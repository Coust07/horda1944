# Frases de combate extra solo en texto: 12 al matar (4 con voz + 8 de texto) y 3 al recibir golpe
import asyncio
exec(open('/tmp/t150.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    req=[];pg.on('requestfailed',lambda r:req.append(r.url))
    await E("()=>{ponerIdioma('es')}")
    r=await E("()=>['fusilero','medico','demoliciones','francotirador'].map(h=>[DLG.heroe[h].mata.length,DLG.heroe[h].herido.length,DLG.heroe[h].mata.filter(x=>x.txt).length])")
    chk('cada héroe: 12 al matar (8 de texto) y 3 al recibir golpe',all(x==[12,3,8] for x in r),r)
    await dia(3,[['z','Rezagado',50]]);await E("async()=>{await _p.salir()}");await pg.wait_for_timeout(600)
    r=await E("""async()=>{if(_p.vozActual)_p.vozActual.pause();const R=Math.random;Math.random=()=>0.99;window._g=null;grito('mata',1);Math.random=R;await new Promise(r=>setTimeout(r,1800));return [document.querySelector('#charla span').textContent,_p.heroe?.id||null,_p.vozActual?[_p.vozActual.paused,_p.vozActual.ended,_p.vozActual.src.slice(-40)]:null,document.getElementById('charla').className]}""")
    print(r)
    chk('frase de texto al matar se muestra (Becker: «Ya, en silencio.»)','silencio' in r[0],r)
    r=await E("""async()=>{if(_p.vozActual)_p.vozActual.pause();await new Promise(r=>setTimeout(r,5200));const v0=_p.vida;const R=Math.random;Math.random=()=>0.0;_p.vida=v0;herir(2);Math.random=R;await new Promise(r=>setTimeout(r,1800));return document.querySelector('#charla span').textContent+' | '+(_p.vozActual?[_p.vozActual.paused,_p.vozActual.src.slice(-45)]:'')+' | '+_p.vida}""")
    chk('al recibir un golpe dice una de sus 3 frases',any(x in r for x in ['Descuidado','Me confié','Otra vez no']),r)
    chk('sin archivos de voz que falten',not [u for u in req if '/voz/' in u],req)
    chk('sin errores',errs==[],errs)
    print('TOTAL',OK);await b.close()
asyncio.run(main())
