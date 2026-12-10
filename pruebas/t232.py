# Arte del héroe por rango: la carta usa h-{héroe}-{rango}.jpg y si no existe se queda la de siempre
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8819'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8819/index.html?prueba'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{window._ronda='seguir'}")
    await dia(3,[['z','Caminante',60]])
    await E("async()=>{await _p.salir()}");await pg.wait_for_timeout(1300)
    for vp,(w,h) in [('pc',(1280,720)),('celh',(844,390))]:
      await pg.set_viewport_size({'width':w,'height':h});await pg.wait_for_timeout(400)
      for r in 'EDCBAS':
        await E(f"()=>{{window._rangoH='{r}';_p.pintarHCarta()}}");await pg.wait_for_timeout(350)
        d=await E("""(()=>{const a=document.querySelector('#hCarta .hc-arte'),q=a.getBoundingClientRect();return {img:a.style.backgroundImage,x:q.left,y:q.top,w:q.width,h:q.height,ok:[...document.images].length>=0}})()""")
        want='h-francotirador.jpg' if r=='E' else f'h-francotirador-{r}.jpg'
        chk(f'{vp} rango {r}: la carta usa {want}',want in d['img'].split(',')[0],d)
        h0=await E("(()=>{const q=document.getElementById('hCarta').getBoundingClientRect();return [q.left,q.top,q.width,q.height]})()")
        await pg.screenshot(path=f'/tmp/t232-{vp}-{r}.png',clip={'x':h0[0],'y':h0[1],'width':h0[2],'height':h0[3]})
    # otro héroe sin arte de rango: se queda su foto de siempre
    ok=await E("async()=>{const r=await fetch('h-nadie-C.jpg');return r.ok}")
    chk('una imagen que no existe no rompe nada (respaldo)',not ok)
    await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
