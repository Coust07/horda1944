# Auditoría de sonido en el juego: (1) con un navegador que ignora el #t= (como el iPhone) ningún tramo suena desde 0;
# (2) en la mesa de juego (21, póker, dados, más o menos) no suena nada de zombis ni de armas; (3) los archivos de sonido existen y los tramos están bien
import asyncio,os,subprocess,time,json,random
srv=subprocess.Popen(['python3','-m','http.server','8824'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
src=open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8824/index.html?prueba')
# el navegador "de celular": quita el #t= de todo audio (empieza en 0) y anota todo lo que suena
src=src.replace('await pg.add_init_script("window._faltan','await pg.add_init_script("(()=>{const A0=window.Audio;window.Audio=function(s){return new A0(s?String(s).replace(/#t=.*$/,\'\'):s)};window.Audio.prototype=A0.prototype;window._suena=[];const P0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window._suena.push(this.src);return P0.call(this)}})();"+"window._faltan')
exec(src)
MALO=r"/(z-|arma-|grunido|muere|zarpazo|anom-|entidad|dem-)/"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);pg,E,dia,errs=await abrir(b)
    await E("()=>{ponerIdioma('es');_p.setSon(true)}");await pg.mouse.click(5,5);await pg.wait_for_timeout(2500)
    # (1) el tramo de una voz con el #t= ignorado: callado hasta llegar a su inicio
    r=await E("""async()=>{const a=_p.audio('voz/vend-cantina.mp3#t=5.27,9.66',1),m=[];for(let i=0;i<120;i++){m.push([a.muted,a.paused,a.currentTime]);await new Promise(r=>setTimeout(r,20))}
      return {fuera:m.filter(x=>!x[0]&&!x[1]&&x[2]<4.97).length,oido:m.filter(x=>!x[0]&&!x[1]&&x[2]>=5.2).length,src:a.src}}""")
    chk('celular: el clon empieza sin #t= (la prueba simula el fallo)','#t=' not in r['src'],r['src'])
    chk('celular: la voz nunca se oye fuera de su tramo y sí se oye su frase',r['fuera']==0 and r['oido']>10,r)
    r=await E("()=>['apostar','repartir','dados-agitar','dados-tirar','fumar','trago'].map(k=>{const a=_p.sfx(k);return a&&a.constructor.name})")
    chk('celular: los efectos del paquete suenan con WebAudio (tramo exacto)',all(x=='AudioBufferSourceNode' for x in r),r)
    # (2) la mesa: se juega todo un rato y se anota lo que suena
    await E("""()=>{window._mesa=0;_p.camp().dia=null;_p.vel=6;window._sfxLog=[];window._suena=[];
      window._espera=async()=>{for(let i=0;i<400;i++){if(!_p.MJ||_p.MJ.pide)return;await new Promise(r=>setTimeout(r,25))}};
      window._bots=()=>[...document.querySelectorAll('.mjBots button')].filter(b=>!b.disabled).map(b=>b.dataset.k)}""")
    await E("async()=>{await _p.irLugar(-1)}");await pg.wait_for_timeout(300)
    await pg.click('#juego .sentarse');await E("_espera()")
    jugadas=0
    for g in ['21','pk','dd','mm']*3:
      await E("()=>{_p.camp().cigs=20;_p.camp().manos=0}")
      if not await E(f"_p.mjClick('{g}')"):continue
      await E("_espera()")
      for _ in range(40):
        bs=await E("_bots()")
        if not bs or '21' in bs:break
        op=[x for x in bs if x not in ('no','fin','cobra')] or bs
        k=random.choice(op);await E(f"_p.mjClick('{k}')");await E("_espera()");jugadas+=1
      if '21' not in (await E("_bots()") or []):
        for k in ('no','fin','cobra'):
          if k in (await E("_bots()") or []):await E(f"_p.mjClick('{k}')");await E("_espera()")
    log=await E("window._sfxLog");su=await E("window._suena")
    malos=[x for x in log if __import__('re').search(r'^(z-|arma-|grunido|muere|zarpazo)',x)]+[x for x in su if __import__('re').search(MALO,x)]
    chk(f'mesa: se jugaron {jugadas} jugadas y sonaron fichas, cartas y dados',jugadas>20 and any(x in log for x in ['apostar','repartir']) ,(jugadas,sorted(set(log))))
    chk('mesa: no sonó nada de zombis, armas, demonios ni la Entidad',not malos,malos[:5])
    chk('mesa: ningún audio del paquete se cargó como archivo',not any('paquete' in x for x in su),[x for x in su if 'paquete' in x][:3])
    # el campamento (cuartel, tienda, cantina, fogata, mesa): tampoco suena nada de zombis
    await E("()=>{window._sfxLog=[];window._suena=[]}")
    for js in ["async()=>{await _p.pantalla('cuartel')}","()=>document.getElementById('irTienda').click()","()=>document.getElementById('bVolver')&&document.getElementById('bVolver').click()",
               "async()=>{await _p.irLugar(1)}","async()=>{await _p.irLugar(1)}","async()=>{await _p.irLugar(1)}"]:
      try:await E(js)
      except Exception as e:pass
      await pg.wait_for_timeout(1500)
    log=await E("window._sfxLog");su=await E("window._suena")
    malos=[x for x in log if __import__('re').search(r'^(z-|arma-|grunido|muere|zarpazo)',x)]+[x for x in su if __import__('re').search(MALO,x)]
    chk('campamento: al recorrerlo no suena nada de zombis ni armas',not malos,(malos[:5],sorted(set(log))))
    chk('sin errores',not errs,errs[:3]);await pg.close()
  # (3) archivos y tramos
  r=subprocess.run(['python3','auditar_sonido.py','--json','/tmp/aud237.json'],capture_output=True,text=True,cwd='/home/claude/mazo/pruebas')
  P=json.load(open('/tmp/aud237.json'));print(r.stdout.strip().splitlines()[0])
  for k,v in P.items():chk(f'archivos/tramos: {k} = 0',not v,v[:3])
  print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
