# La historia larga del compañero en la fogata: se abre de noche, se contesta y sube la amistad
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8822'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8822/index.html?prueba'))
async def oir(pg,E,maxi=400):
  ops=0
  for _ in range(maxi):
    if not await E("_p.camp().pend==='h'||document.querySelector('#fogata').classList.contains('platica')"):break
    if await E("!!document.querySelector('#fogata .fogOps.on .fogOp')"):
      await pg.click('#fogata .fogOps.on .fogOp');ops+=1
    elif await E("document.querySelector('#fogata .fogDlg').classList.contains('on')"):
      await pg.click('#fogata .fogDlg')
    await pg.wait_for_timeout(60)
  await pg.wait_for_timeout(500);return ops
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{ponerIdioma('es');window._fogata=0;window._hist=1}")
    await dia(0,[['z','Caminante',500]]);await E("()=>_p.setComp('demoliciones')")
    await E("async()=>{await _p.salir()}");await E("async()=>{await _p.terminar();await new Promise(r=>setTimeout(r,400))}")
    await pg.click('#pVolver');await pg.wait_for_timeout(900)
    chk('si toca la historia, al volver de pelear hay noche de fogata con su historia pendiente',await E("_p.camp().noche===1&&_p.camp().pend==='h'"),await E("[_p.camp().noche,_p.camp().pend]"))
    t=await E("document.querySelector('#fogata .sentarse').textContent")
    chk('el botón dice ESCUCHAR SU HISTORIA',t=='ESCUCHAR SU HISTORIA',t)
    am0=await E("_p.camp().am||0")
    await E("()=>_p.setSon(true)");await pg.mouse.click(5,5)
    await pg.click('#fogata .sentarse');await pg.wait_for_timeout(1500)
    vz=await E("_p.vozActual?_p.vozActual.src.split('/').pop():''")
    org=await E("()=>{const v=_p.vozActual;if(!v)return '';const u=v.src;if(u.startsWith('blob:')){const k=Object.keys(_p.VOZ_BLOB||{}).find(k=>u.startsWith(_p.VOZ_BLOB[k]));return (k||'?').split('/').pop()+'#'+u.split('#')[1]}return u.split('/').pop()}")
    chk('Muro cuenta con su voz nueva (su tramo del archivo de la parte 1)',org.startswith('hist-demoliciones-1.mp3#t=0.5,'),org)
    tit=await E("document.querySelector('#fogata .fogTit').textContent")
    chk('el título dice la parte y su nombre',tit.startswith('SU HISTORIA 1/7') and 'TATUAJE' in tit,tit)
    txt=await E("document.querySelector('#fogata .fogDlg .dice').textContent")
    await pg.wait_for_timeout(1500);txt=await E("document.querySelector('#fogata .fogDlg .dice').textContent")
    chk('Muro empieza a contar (sin las indicaciones entre paréntesis)',len(txt)>20 and '(' not in txt,txt[:80])
    await pg.screenshot(path='/tmp/t235-cuenta.png')
    ops=await oir(pg,E)
    chk('a media plática contestas dos veces',ops==2,ops)
    c=await E("({hn:_p.camp().hn,am:_p.camp().am||0,pend:_p.camp().pend})")
    chk('terminó la parte 1 y subió la amistad',c['hn']==1 and c['am']>=am0+4 and not c['pend'],(am0,c))
    chk('lo que oíste queda guardado entre partidas',await E("_p.histOida('demoliciones')")==1)
    chk('esa misma noche ya no se abre otra parte',await E("_p.histParte()")==0)
    nota=await E("document.querySelector('#fogata .campPie').textContent")
    chk('una nota dice que te contó una parte (1/7)','1/7' in nota,nota)
    # sin forzar: el día 3 todavía no se abre la primera parte, el día 4 sí
    await E("()=>{window._hist=undefined;const c=_p.camp();c.hn=0;c.hD=0;_p.dia=3}")
    chk('sin forzar, el día 3 todavía no toca',await E("_p.histParte()")==0)
    await E("()=>{_p.dia=4}");chk('el día 4 toca la parte 1',await E("_p.histParte()")==1)
    await E("()=>{const c=_p.camp();c.hn=6;c.am=10;_p.dia=26}");chk('la parte 7 pide la amistad al tope',await E("_p.histParte()")==0)
    await E("()=>{_p.camp().am=16}");chk('con la amistad al tope, el día 26 toca la 7',await E("_p.histParte()")==7)
    # todas las partes de los 4 héroes tienen texto en los dos idiomas
    d=await E("""(()=>{let n=0,mal=[];for(const h in _p.HIST.cu)_p.HIST.cu[h].forEach((P,i)=>P.l.forEach(l=>{n++;const xs=l.d?[l.d]:[l.o.a,l.o.b,l.o.ra,l.o.rb];xs.forEach(x=>{if(!x||!x[0]||!x[1]||/[()]/.test(x[0]+x[1]))mal.push(h+i)})}));return {n,mal:mal.slice(0,5)}})()""")
    chk('las 28 pláticas tienen cada renglón en español e inglés y sin paréntesis',d['n']>300 and not d['mal'],d)
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
