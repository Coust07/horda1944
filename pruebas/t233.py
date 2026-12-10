# Marcos de imagen por rango y carta del héroe que se voltea con las pasivas
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8820'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8820/index.html?prueba'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{window._ronda='seguir'}")
    await dia(0,[['z','Caminante',60]])
    await E("async()=>{await _p.salir()}");await pg.wait_for_timeout(1300)
    for vp,(w,h) in [('pc',(1280,720)),('celh',(844,390)),('tabv',(768,1024))]:
      await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(400)
      for r in 'EDCBAS':
        await E(f"()=>{{window._rangoH='{r}';_p.pintarHCarta()}}");await pg.wait_for_timeout(450)
        d=await E("""(()=>{const el=document.getElementById('hCarta'),m=el.querySelector('.hc-marco');return {mi:el.classList.contains('mi'),src:m.getAttribute('src'),ok:m.complete&&m.naturalWidth>0}})()""")
        chk(f'{vp} rango {r}: marco de imagen cargado',d['mi'] and d['src']==f'marco-{r}.webp' and d['ok'],d)
        h0=await E("(()=>{const q=document.getElementById('hCarta').getBoundingClientRect();return [q.left-6,q.top-6,q.width+12,q.height+12]})()")
        await pg.screenshot(path=f'/tmp/t233-{vp}-{r}.png',clip={'x':max(0,h0[0]),'y':max(0,h0[1]),'width':h0[2],'height':h0[3]})
    await pg.set_viewport_size({'width':1280,'height':720});await pg.wait_for_timeout(400)
    await E("()=>{window._rangoH='B';_p.pintarHCarta()}");await pg.wait_for_timeout(300)
    await pg.click('#hCarta');await pg.wait_for_timeout(700)
    d=await E("""(()=>{const el=document.getElementById('hCarta');return {v:el.classList.contains('vuelta'),t:el.querySelector('.hc-dorso').textContent}})()""")
    chk('al tocar la carta se voltea y salen las pasivas',d['v'] and 'Bayoneta' in d['t'] or 'Bayonet' in d['t'],d)
    h0=await E("(()=>{const q=document.getElementById('hCarta').getBoundingClientRect();return [q.left-6,q.top-6,q.width+12,q.height+12]})()")
    await pg.screenshot(path='/tmp/t233-dorso.png',clip={'x':h0[0],'y':h0[1],'width':h0[2],'height':h0[3]})
    await pg.click('#hCarta');await pg.wait_for_timeout(700)
    chk('al tocarla otra vez regresa al frente',not await E("document.getElementById('hCarta').classList.contains('vuelta')"))
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
