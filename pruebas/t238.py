# La voz nueva de Muro fuera de su historia: abandono, quedarse, comentarios y cruces (voz/hist-demoliciones-x.mp3)
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8824'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8824/index.html?prueba'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{ponerIdioma('es')}")
    await dia(0,[['z','Caminante',50]])   # juegas con el Sargento; Muro es uno de los otros
    ab=await E("_p.lineasAbandono().filter(l=>l.quien.includes('Muro')).map(l=>l.v&&l.v.src+'|'+l.v.tm)")
    chk('al irte, las 4 líneas de Muro tienen voz (ab1..ab4)',len(ab)==4 and all(ab) and all('hist-demoliciones-x' in x for x in ab),ab)
    qu=await E("_p.gritosQuedarse().filter(l=>l.quien.includes('Muro')).map(l=>!!l.v)")
    chk('al quedarte, el grito de guerra de Muro tiene voz (qu3)',qu==[True],qu)
    r=await E("""()=>{const H=_p.HIST;return{co:H.co.demoliciones.map((x,i)=>!!_p.vozX('demoliciones','co'+i)),
      cx:H.cx.map((x,i)=>x.de==='demoliciones'?!!_p.vozX('demoliciones','cx'+i):null).filter(x=>x!==null),
      q12:[!!_p.vozX('demoliciones','qu1'),!!_p.vozX('demoliciones','qu2')]}}""")
    chk('los 14 comentarios de Muro tienen voz',len(r['co'])==14 and all(r['co']),r['co'])
    chk('sus 2 cruces tienen voz',r['cx']==[True,True],r['cx'])
    chk('su alivio y su alegría al quedarte tienen voz (qu1, qu2)',all(r['q12']))
    await E("()=>{_p.setComp('demoliciones');_p.camp().hn=7;window._co=0}")
    u=await E("()=>{const t=_p.comentario('fogata',null,1);return _p.ultCo&&_p.ultCo.t===t&&_p.ultCo.v?_p.ultCo.v.src:null}")
    chk('el comentario que sale recuerda su tramo de voz',u and 'hist-demoliciones-x' in u,u)
    await E("()=>{window._sinVoz=false}")
    s=await E("""async()=>{window._co=0;let n=0;for(let i=0;i<12;i++){const t=_p.comentario('combate',null,1);if(_p.ultCo&&_p.ultCo.v)n++}return n}""")
    chk('en combate los comentarios de Muro salen con voz',s>0,s)
    d=await E("""async()=>{const b=await fetch('voz/hist-demoliciones-x.mp3').then(r=>r.arrayBuffer());const ac=new OfflineAudioContext(1,44100,44100);const au=await ac.decodeAudioData(b);
      return [au.duration,Math.max(...Object.values(_p.HIST.vt.demoliciones.x).map(t=>t[1]))]}""")
    chk('todos los tramos caben en el archivo',d[1]<=d[0]+.01,d)
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
