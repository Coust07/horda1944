# La voz de la puerta: la Entidad lo presenta (PE), alguien querido habla desde el otro lado (PU) y la Entidad cierra (PF); todo con voz
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8826'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8826/index.html?prueba'))
QUIEN={0:'ERNESTO',1:'KOWALSKI',2:'SULLY',3:'REYES'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{ponerIdioma('es')}")
    dur=await E("""async()=>{const b=await fetch('voz/puerta.mp3').then(r=>r.arrayBuffer());const ac=new OfflineAudioContext(1,44100,44100);return (await ac.decodeAudioData(b)).duration}""")
    dur2=await E("""async()=>{const b=await fetch('voz/puerta-ent.mp3').then(r=>r.arrayBuffer());const ac=new OfflineAudioContext(1,44100,44100);return (await ac.decodeAudioData(b)).duration}""")
    for i in range(4):
      await dia(i,[['z','Caminante',50]])
      g=await E("(()=>{const G=_p.entGuion();const i=G.findIndex(l=>l.k==='PU');return {i,orden:G.slice(i-2,i+3).map(l=>l.k),quien:G[i]&&G[i].quien,v:G[i]&&G[i].v,ve:[G[i-1].v,G[i+1].v],qe:[G[i-1].q,G[i+1].q]}})()")
      ok=g['i']>0 and g['orden']==['HD1','PE','PU','PF','20e'] and g['qe']==['e','e'] and QUIEN[i] in (g['quien'] or '') and g['v'] and g['v']['tm'][1]<=dur+.01 and all(v and v['src']=='voz/puerta-ent.mp3' and v['tm'][1]<=dur2+.01 for v in g['ve'])
      chk(f'héroe {i}: la Entidad presenta a {g["quien"]}, él habla desde la puerta y ella cierra, todo con voz',ok,g)
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.terminate()
