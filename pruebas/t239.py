# Sánchez completo: frases fuera de la historia, sus líneas nuevas con la Entidad y lo que los demonios le dicen
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8825'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8825/index.html?prueba'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("()=>{ponerIdioma('es')}")
    await dia(2,[['z','Caminante',50]])   # juegas con Muro; Sánchez es de los otros
    ab=await E("_p.lineasAbandono().filter(l=>l.quien.includes('Sánchez')).map(l=>!!l.v)")
    chk('al irte, las 4 líneas de Sánchez tienen voz',ab==[True]*4,ab)
    qu=await E("_p.gritosQuedarse().filter(l=>l.quien.includes('Sánchez')).map(l=>!!l.v)")
    chk('su grito de guerra al quedarte tiene voz',qu==[True],qu)
    r=await E("""()=>{const H=_p.HIST;return{co:H.co.fusilero.map((x,i)=>!!_p.vozX('fusilero','co'+i)),
      cx:H.cx.map((x,i)=>x.de==='fusilero'?!!_p.vozX('fusilero','cx'+i):null).filter(x=>x!==null),q12:[!!_p.vozX('fusilero','qu1'),!!_p.vozX('fusilero','qu2')]}}""")
    chk('sus 14 comentarios tienen voz',len(r['co'])==14 and all(r['co']),r['co'])
    chk('sus 2 cruces tienen voz',r['cx']==[True,True],r['cx'])
    chk('alivio y alegría al quedarte con voz',all(r['q12']))
    await dia(0,[['z','Caminante',50]])   # ahora juegas con Sánchez
    g=await E("(()=>{const T=_p.tablasAudio();return _p.entGuion().filter(l=>l.k[0]==='H').map(l=>[l.k,!!T.ENT_TRAMOS.fusilero[l.k]])})()")
    chk('en la escena de la Entidad, todo lo nuevo de Sánchez tiene voz (Entidad y él)',len(g)==10 and all(x[1] for x in g),g)
    d=await E("(()=>{const T=_p.tablasAudio().DEM_TRAMOS;return ['heraldo','acechador','hurtador','espejo'].map(a=>[1,2,3].every(n=>T[a]['h-fusilero-'+n]))})()")
    chk('los 4 demonios tienen voz para sus 3 frases a Sánchez',d==[True]*4,d)
    du=await E("""async()=>{const o={};for(const f of ['hist-fusilero-x','ent2-fusilero','anom-heraldo-hist','anom-acechador-hist','anom-hurtador-hist','anom-espejo-hist']){const b=await fetch('voz/'+f+'.mp3').then(r=>r.arrayBuffer());const ac=new OfflineAudioContext(1,44100,44100);o[f]=(await ac.decodeAudioData(b)).duration}return o}""")
    T=await E("_p.tablasAudio()")
    mx={'hist-fusilero-x':max(t[1] for t in T['HISTVT']['fusilero']['x'].values()),'ent2-fusilero':max(t[1] for t in T['ENT_TRAMOS']['fusilero'].values())}
    for a in ['heraldo','acechador','hurtador','espejo']: mx['anom-'+a+'-hist']=max(t[1] for k,t in T['DEM_TRAMOS'][a].items() if k.startswith('h-'))
    chk('todos los tramos caben en sus archivos',all(mx[k]<=du[k]+.01 for k in mx),{k:(mx[k],round(du[k],2)) for k in mx})
    chk('sin errores',not errs,errs[:3]);await pg.close()
    print(f'\n{OK[0]} OK, {OK[1]} MAL')
try: asyncio.run(main())
finally: srv.kill()
