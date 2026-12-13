# 13-dic: en la fogata las frases ya no se cortan con conexión lenta (uso: python3 t257_fogata_corte.py '{"width":844,"height":390}' victoria lento)
import asyncio,subprocess,time,json,sys
srv=subprocess.Popen(['python3','/home/claude/mazo/pruebas/srv_rango.py','8829'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
src=open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8829/index.html?prueba')
src=src.replace("p.chromium.launch()","p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])")
exec(src)
VP=json.loads(sys.argv[1]) if len(sys.argv)>1 else {'width':1280,'height':720}
MODO=sys.argv[2] if len(sys.argv)>2 else 'normal'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg,E,dia,errs=await abrir(b)
    await pg.set_viewport_size(VP)
    async def lento(route):
      await asyncio.sleep(1.5);await route.continue_()
    if 'lento' in sys.argv:
      cdp=await pg.context.new_cdp_session(pg);await cdp.send('Network.enable');await cdp.send('Network.setCacheDisabled',{'cacheDisabled':True});await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':300,'downloadThroughput':600000,'uploadThroughput':60000})
    await pg.add_init_script("1")
    await E("""()=>{ponerIdioma('es');window._fogata=1;window._hist=0;_p.setSon(true);
      window._log=[];const t0=performance.now();
      const P=HTMLMediaElement.prototype,op=P.pause,pl=P.play;
      P.pause=function(){window._log.push({ev:'pause',src:this.src.split('/').pop(),t:+this.currentTime.toFixed(2),ms:Math.round(performance.now()-t0),st:(new Error).stack.split('\\n').slice(2,5).join(' | ')});return op.call(this)};
      const ael=EventTarget.prototype.addEventListener;EventTarget.prototype.addEventListener=function(ty,fn,o){if(this instanceof HTMLMediaElement&&(ty==='ended'||ty==='error')){const el=this,f=fn;fn=function(e){window._log.push({ev:'EV-'+ty,src:el.src.split('/').pop(),t:+el.currentTime.toFixed(2),ms:Math.round(performance.now()-t0),err:el.error&&el.error.code,trusted:e.isTrusted});return f.apply(this,arguments)}}return ael.call(this,ty,fn,o)};
      P.play=function(){window._log.push({ev:'play',src:this.src.split('/').pop(),ms:Math.round(performance.now()-t0)});return pl.call(this)};
    }""")
    await dia(3,[["z","Caminante",500]]);await E("()=>{_p.vel=1}");await E("()=>_p.setComp('demoliciones')")
    await E("()=>{for(const c of ['granadero','ametrallador','camillero']){const s=_p.nuevoSoldado(c);_p.reclutar(s)}}")
    if MODO=='victoria': await E("()=>_p.fogVictoria('j',{n:'El Payaso'})")
    await E("async()=>{await _p.salir()}");await E("async()=>{await _p.terminar();await new Promise(r=>setTimeout(r,400))}")
    await pg.click('#pVolver');await pg.wait_for_timeout(1200)
    await pg.screenshot(path=f'/tmp/fog-{MODO}-{VP["width"]}-antes.png')
    await pg.click('#fogata .sentarse');
    clip=[];shots=0
    for i in range(120):
      await pg.wait_for_timeout(500)
      st=await E("()=>{const d=document.querySelector('#fogata .fogDlg'),s=d.querySelector('.dice'),r=d.getBoundingClientRect();return {on:d.classList.contains('on'),txt:s.textContent,sh:s.scrollHeight,ch:s.clientHeight,dh:d.scrollHeight,dch:d.clientHeight,top:r.top,bot:r.bottom,vh:innerHeight,hab:_p.fogHablando}}")
      if st['on'] and (st['bot']>st['vh']+1 or st['top']<0 or st['dh']>st['dch']+2): clip.append(st)
      if st['on'] and shots<3 and len(st['txt'])>60: await pg.screenshot(path=f'/tmp/fog-{MODO}-{VP["width"]}-{shots}.png');shots+=1
      if not st['hab'] and i>4: break
    log=await E("window._log")
    print('cortes de texto/caja:',len(clip),clip[:2])
    pauses=[l for l in log if l['ev']!='play']
    print('plays:',[ (l['src'][:40],l['ms']) for l in log if l['ev']=='play'])
    for l in pauses: print('PAUSE',l)
    print('errs',errs[:3])
try: asyncio.run(main())
finally: srv.terminate()
