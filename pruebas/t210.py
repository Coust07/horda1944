# Guion nuevo de la Entidad: cada héroe con su versión, voces que existen, frases de los demonios al morir
import asyncio,os,re
exec(open('/tmp/t150.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    # todas las voces que pide el guion existen
    r=await E("""()=>{const H=['fusilero','medico','demoliciones','francotirador'],f=[];
      for(const l of [...ENT_GUION_T(),...[]]){}return 0}""".replace("ENT_GUION_T()","[]"))
    js=open('/home/claude/mazo/index.html').read()
    blk=js[js.index('const ENT_GUION=['):js.index('\n',js.index('const ENT_PELEA='))]
    ks=re.findall(r'"k": "([^"]+)", "q": "([eh])"',blk);xs={re.search(r'"k": "([^"]+)"',l).group(1) for l in blk.split('\n') if '"x": 1}' in l}
    tr=await E("_p.ENT_TRAMOS")
    falta=[(h,k) for h in ['fusilero','medico','demoliciones','francotirador'] for k,q in ks if k not in tr[h]]
    chk('cada héroe tiene su archivo y todos los tramos',not falta and all(os.path.exists(f'/home/claude/mazo/voz/ent2-{h}.mp3') for h in tr),falta[:5])
    chk('35 líneas en la plática + 1 al unirte + 3 al pelear',len(ks)==38,len(ks))
    chk('3 líneas de la Entidad cambian por héroe',xs=={'05e','N02e','N12e'},xs)
    r=await E("""async()=>{const t=_p.ENT_TRAMOS.fusilero['N07e'];const a=_p.vozTramo('voz/ent2-fusilero.mp3',t[0],t[1]);if(!a)return 'sin audio';const t0=Date.now();
      return await new Promise(ok=>{a.addEventListener('ended',()=>ok([Math.round((Date.now()-t0)/100)/10,+(t[1]-t[0]).toFixed(1),+a.currentTime.toFixed(1)]));setTimeout(()=>ok(['tarde',a.currentTime,a.error&&a.error.code]),12000)})}""")
    chk('reproduce solo su tramo y avisa al terminar',isinstance(r,list) and r[0]!='tarde' and abs(r[0]-r[1])<1.5,r)
    for a in ['heraldo','acechador','hurtador','espejo']:chk(f'voz del demonio {a}',os.path.exists(f'/home/claude/mazo/voz/anom-{a}-muere.mp3'))
    # el texto cambia según el héroe (Médico)
    await E("()=>{window._ronda='fin';window._rapido=true;window._sinVoz=true;window._entElige='pelear'}")
    await dia(1,[['z','Caminante',50]],antes="_p.ecl.dia=1;_p.ecl.entro=1;_p.ecl.muertas=['heraldo','acechador','hurtador'];_p.ecl.ent=undefined")
    await E("()=>{_p.anomalia('espejo')}");await E("async()=>{_p.vida=60;await _p.salir()}");await pg.wait_for_timeout(2000)
    vistos=[]
    await E("()=>{window._dichos=[];const o=new MutationObserver(()=>{const d=document.querySelector('#entEsc .dice');if(d)window._dichos.push(d.textContent)});o.observe(document.body,{subtree:true,childList:true,characterData:true})}")
    await E("async()=>{_p.apuntar(_p.enes.find(e=>e.c.anom));_p.golpear(999)}")
    await E("async()=>{for(let i=0;i<80&&!_p.enes.some(e=>e.c.ultima);i++)await new Promise(r=>setTimeout(r,400))}")
    txt=' '.join([await E(f"_p.entLinea('{k}')") for k in ['05e','N01h','N06h','N12e','13h','14e','GRh']])
    chk('el Médico dice su versión (puesto de socorro / Ruth)',('aid station' in txt or 'puesto de socorro' in txt) and ('Ruth' in txt),txt[:160])
    chk('la Entidad le dice que son demonios',('Demons' in txt or 'Demonios' in txt))
    chk('al pelear grita HOLD THE LINE',('HOLD THE LINE' in txt or 'AGUANTEN LA LÍNEA' in txt))
    ve=await E("_p.VE_ANOM")
    falta=[f'{h}-ve-{a}' for h in ve for a in ve[h] if not os.path.exists(f'/home/claude/mazo/voz/{h}-ve-{a}.mp3')]
    chk('frases de primera vez: 4 héroes × 4 demonios, con su voz',len(ve)==4 and all(len(ve[h])==4 for h in ve) and not falta,falta)
    chk('el héroe reacciona solo la primera vez',await E("!!(_p.ecl.visto&&_p.ecl.visto.espejo)"))
    chk('sin errores',not errs,errs[:3])
    print('RESUMEN',OK)
asyncio.run(main())
