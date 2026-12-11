# Voces de la mesa: variantes por momento, sin repetir hasta decirlas todas, luego repite a veces y nunca la misma seguida
import asyncio,os,subprocess,time,json
srv=subprocess.Popen(['python3','-m','http.server','8829'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
exec(open('/tmp/t150.py').read().split('async def main')[0].replace('file:///home/claude/mazo/index.html?prueba','http://localhost:8829/index.html?prueba'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg,E,dia,errs=await abrir(b)
    await E("async()=>{ponerIdioma('es');window._mesa=0;_p.camp().dia=null;_p.setComp('demoliciones');await _p.irLugar(-1)}");await pg.wait_for_timeout(400)
    # dos variantes falsas de «j_gana» con el mismo tramo, para probar la mecánica
    await E("()=>{const h=FOG.h.demoliciones,t=FOG.t['fog-demoliciones'];h.j_gana_2=h.j_gana;t.j_gana_2=t.j_gana;h.j_gana_3=h.j_gana;t.j_gana_3=t.j_gana}")
    await E("()=>{window._fav=0;window._favPon=0}");await pg.click('#juego .sentarse');await pg.wait_for_timeout(900)
    chk('Jack habla en la mesa (tiene voz)',await E("!!_p.MJ&&_p.MJ.voz"))
    D="(k,s)=>{if(_p.vozActual)_p.vozActual.pause();const r=mjDecir(k,s);return r?_p.MJ.ultK:null}"
    await E(f"()=>{{window._D={D}}}")
    r=[await E("_D('j_gana')") for _ in range(3)]
    chk('las 3 variantes salen antes de repetir alguna',sorted(r)==['j_gana','j_gana_2','j_gana_3'],r)
    await E("()=>{window._mv=0.9}")
    chk('ya dichas todas: a veces se calla (no habla en cada mano)',await E("_D('j_gana')") is None)
    await E("()=>{window._mv=0.1}")
    r2=[await E("_D('j_gana')") for _ in range(6)]
    chk('luego repite, pero nunca la misma dos veces seguidas',all(x for x in r2) and all(r2[i]!=r2[i+1] for i in range(5)) and r2[0]!=r[-1],r2)
    await E("_D('j_inv')")
    chk('la invitación no se repite en la misma sentada',await E("_D('j_inv',true)") is None)
    b1=await E("_D('j_siete')");b2=await E("_D('j_siete',true)")
    chk('un momento con una sola frase también puede repetirla',b1=='j_siete' and b2=='j_siete',[b1,b2])
    v=await E("()=>{const V=mjVariantes('j_gana');return [V.length,mjVariantes('j_ganas').includes('j_gana'),mjVariantes('j_gana').includes('j_ganas')]}")
    chk('j_gana y j_ganas no se mezclan',v==[3,False,False],v)
    chk('sin voz (sonido apagado) no dice nada',await E("()=>{_p.setSon(false);const r=mjDecir('j_gana',true);_p.setSon(true);return r}") is False)
    r=await E("()=>{const o={};for(const h of ['fusilero','medico','demoliciones','francotirador']){_p.setComp(h);o[h]=['j_inv','j_ganas','j_gana','j_trampa','j_blof','j_tepasas','j_sepasa','j_dados','j_siete','j_pierde'].map(k=>mjVariantes(k).length).join('')}_p.setComp('demoliciones');return o}")
    chk('frases reales: 2 o 3 por momento en los cuatro (3 al ganar o perder la mano; siete y ojos de serpiente, 1)',all(v=='2332222211' for v in r.values()),r)
    r=await E("()=>{_p.setComp('medico');const a=mjVariantes('j_tepasas!'),b=mjVariantes('j_tepasas');_p.setComp('demoliciones');return [a,b]}")
    chk('si no salió el número de su frase, dice una variante sin número',r==[['j_tepasas_2'],['j_tepasas','j_tepasas_2']],r)
    r=await E("()=>{const T=FOG.t['fog-demoliciones'],H=FOG.h.demoliciones;return ['j_gana_2','j_ganas_3','j_dados_2'].map(k=>[T[k]&&T[k][1]-T[k][0]>1.5,H[k]&&H[k][1].length>10])}")
    chk('cada frase nueva tiene su tramo de voz y su texto en español',all(a and b for a,b in r),r)
    r=await E("async()=>{const a=new Audio('voz/fog-demoliciones.mp3');await new Promise(r=>{a.onloadedmetadata=r;a.onerror=r});return a.duration}")
    chk('el audio de Jack ya trae las frases nuevas al final',r>380,r)
    chk('sin errores',errs==[],errs)
    await b.close()
  srv.terminate()
asyncio.run(main())
