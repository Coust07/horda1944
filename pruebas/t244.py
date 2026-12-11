# Radio tanda 2 y canciones favoritas: 17 canciones + anuncio; tu héroe comenta su favorita en el cuartel; tu compañero pone música (fogata/mesa)
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8828'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8828/index.html?prueba'))
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    for _ in range(40):
        if await E('!!_p.RAD.src'):break
        await pg.wait_for_timeout(300)
    P=await E("_p.RADIO_PISTAS");A=await E("_p.RADIO_ANUNCIO")
    chk('la radio tiene 18 canciones y el anuncio, y todos los archivos existen',len(P)==18 and all(os.path.exists(x[0]) for x in P) and os.path.exists(A[0]),len(P))
    F=await E("_p.FAV");FT=await E("_p.FAV_T");D=dur('voz/fav.mp3')
    ok=all(len(F[h]['p'])==3 and all(0<=i<len(P) for i in F[h]['p']) and len(F[h]['l'])==7 and set(F[h]['l'])==set(FT[h]) and all(0<=t[0]<t[1]<=D for t in FT[h].values()) for h in ['fusilero','medico','demoliciones','francotirador'])
    chk('cada héroe tiene 3 favoritas, 7 frases y su voz dentro de fav.mp3',ok)
    chk('cada comentario de una canción es de una de sus favoritas',all(x[0] is None or x[0] in F[h]['p'] for h in F for x in F[h]['l'].values()))
    chk('Cuando vuelvas es favorita de Sánchez y de Becker; la polka de Russo y de Muro',10 in F['fusilero']['p'] or 11 in F['fusilero']['p'] and 11 in F['francotirador']['p'] and 12 in F['medico']['p'] and 12 in F['demoliciones']['p'])
    # --- comentario en el cuartel
    h=await E("_p.heroe.id");fv=F[h]['p'][0]
    r=await E(f"async()=>{{if(_p.vozActual)_p.vozActual.pause();window._fav=0;window._anuncio=1;_p.RAD.orden=[{fv}];const s=_p.RAD.src;_p.RAD.src=null;s.onended=null;s.stop();_p.radioSig(true);await new Promise(r=>setTimeout(r,800));const ah=_p.vozActual&&!_p.vozActual.paused;await new Promise(r=>setTimeout(r,1700));const c=document.getElementById('burbuja');return {{i:_p.RAD.i,on:c.classList.contains('on'),txt:c.querySelector('span').textContent,can:_p.RAD.n.can.gain.value,y:_p.camp().favY,ah}}}}")
    lin=[x[1] for x in F[h]['l'].values()]+[x[2] for x in F[h]['l'].values()]
    chk('al empezar su favorita en el cuartel, tu héroe la comenta y la radio baja',r['i']==fv and r['on'] and any(t.startswith(r['txt'].strip('“”')[:25]) for t in lin) and r['can']<.3,r)
    await pg.screenshot(path='/tmp/t244-cuartel.png')
    r=await E(f"()=>_p.favComenta({fv})")
    chk('el mismo día no vuelve a comentar la misma canción',r is False,r)
    r=await E("()=>{window._fav=0;const o=Object.keys(_p.FAV).filter(x=>x!==_p.heroe.id&&x!==(_p.companero&&_p.companero.id)).map(x=>_p.FAV[x].p).flat();const mios=[..._p.FAV[_p.heroe.id].p,...(_p.companero?_p.FAV[_p.companero.id].p:[])];const i=o.find(x=>!mios.includes(x));return i==null?'nada':_p.favComenta(i)}")
    chk('una canción que no es favorita de ninguno de los dos no se comenta',r in (False,'nada'),r)
    # --- anuncio
    await pg.wait_for_timeout(5000)
    r=await E("async()=>{window._anuncio=0;_p.RAD.src.onended();await new Promise(r=>setTimeout(r,3500));const a={pista:_p.RAD.pista,anun:_p.RAD.anun,txt:document.getElementById('radioBtn').querySelector('small').textContent};_p.RAD.src.onended();await new Promise(r=>setTimeout(r,3500));return {a,b:{pista:_p.RAD.pista,anun:_p.RAD.anun}}}")
    chk('entre canciones a veces suena el anuncio de Victory Cola (con su nombre en la radio) y luego otra canción, nunca dos anuncios seguidos',r['a']['pista']==A[0] and r['a']['anun'] and 'Victory Cola' in r['a']['txt'] and r['b']['pista']!=A[0] and not r['b']['anun'],r)
    # --- el compañero pone música
    r=await E("async()=>{window._anuncio=1;if(!_p.companero)_p.setComp(_p.heroe.id==='medico'?'fusilero':'medico');const c=_p.companero;window._favPon=0;const t=_p.favPon('fogata');await new Promise(r=>setTimeout(r,(_p.FAV_T[c.id].p1[1]-_p.FAV_T[c.id].p1[0])*1000+4500));return {c:c.id,t,i:_p.RAD.i,puso:_p.RAD.puso,otra:_p.favPon('fogata')}}")
    c=r['c'];lin=[F[c]['l'][k][1] for k in ('p1','p2')]+[F[c]['l'][k][2] for k in ('p1','p2')]
    chk('en la fogata tu compañero dice que va a poner música y suena una de sus favoritas',r['t'] in lin and r['i'] in F[c]['p'] and r['puso']['h']==c,r)
    chk('solo una vez por noche',r['otra'] is None,r)
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.terminate()
