# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t259_pelea_guardada: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# 13-dic: cerrar la app a media pelea y al CONTINUAR seguir en la misma pelea (Raúl: «que se quede donde estaba la pelea»)
import asyncio,json,sys,time,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8861'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
HI=int(sys.argv[1]) if len(sys.argv)>1 else 0
VP=dict(width=int(sys.argv[2]),height=int(sys.argv[3])) if len(sys.argv)>3 else dict(width=1280,height=720)
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
FOTO="""({dia:_p.dia,vida:_p.vida,muni:_p.muni,ronda:_p.ronda,estado:_p.estado,
 enes:_p.enes.map(e=>[e.c.n,e.hp,!!e.llamas]).join('|'),mano:_p.mano.map(k=>k.c.n).join('|'),
 nmazo:_p.mazo.length,ndesc:_p.desc.length,obj:_p.enes.indexOf(_p.ene)})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=VP);pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("window._sinVoz=true;window._tuto=false")
        await pg.goto('http://localhost:8861/index.html?prueba');await pg.wait_for_timeout(700)
        await pg.click('#mJugar');await pg.wait_for_timeout(1300)
        f=await pg.query_selector_all('.fol');await f[HI].click();await pg.wait_for_timeout(600)
        await pg.click('#eElegir');await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{_p.vel=4;_p.turbo=true}")
        await pg.evaluate("()=>document.getElementById('irBatalla').click()");await pg.wait_for_timeout(1500)
        await pg.click('#pSalir');await pg.wait_for_timeout(2500)
        chk(await pg.evaluate("_p.estado")=='combate','en combate')
        # juega 2 cartas por la vía normal (accion)
        for _ in range(2):
            i=await pg.evaluate("""(()=>{const m=_p.mano;let i=m.findIndex(k=>k.c.t==='mun');if(i<0)i=m.findIndex(k=>k.c.t==='arma'&&(+k.c.v||0)<=_p.muni);return i})()""")
            if i is None or i<0: break
            await pg.evaluate(f"_p.accion(()=>_p.jugar(_p.mano[{i}]))");await pg.wait_for_timeout(900)
        antes=await pg.evaluate(FOTO);print('ANTES',antes)
        g=await pg.evaluate("JSON.parse(localStorage.getItem('horda1944_partida')||'null')")
        chk(g and g.get('pelea'),'la pelea quedó guardada')
        chk(g and len(g['pelea']['enes'])==len(antes['enes'].split('|')),'guardó los zombis')
        # cerrar y volver a abrir
        await pg.reload();await pg.wait_for_timeout(900)
        t=await pg.inner_text('#mSeguir');chk('COMBATE' in t.upper() or 'COMBAT' in t.upper(),'CONTINUAR dice EN COMBATE: '+t.replace('\n',' '))
        await pg.evaluate("()=>{_p.vel=4;_p.turbo=true}")
        await pg.click('#mSeguir');await pg.wait_for_timeout(3000)
        despues=await pg.evaluate(FOTO);print('DESPUÉS',despues)
        for k in ('dia','vida','muni','ronda','estado','enes','mano','nmazo','ndesc','obj'):
            chk(antes[k]==despues[k],f'{k}: {antes[k]} = {despues[k]}')
        vis=await pg.evaluate("(()=>{const r=document.getElementById('bFin').getBoundingClientRect();return r.width>4&&getComputedStyle(document.getElementById('bFin')).visibility!=='hidden'})()")
        chk(vis,'se ve TERMINAR RONDA')
        nE=await pg.evaluate('_p.enes.every(e=>e.k.e.isConnected)');chk(nE,'las cartas de zombi están en la mesa')
        await pg.screenshot(path=f'/tmp/aud/t259-{HI}-{VP["width"]}.png')
        # la pelea sigue: termina la ronda y juega
        await pg.evaluate("_p.accion(()=>_p.finRonda())");await pg.wait_for_timeout(2500)
        r=await pg.evaluate(FOTO);print('TRAS RONDA',r)
        chk(r['estado'] in ('combate','fin','cuartel'),'la ronda terminó: '+r['estado'])
        g=await pg.evaluate("JSON.parse(localStorage.getItem('horda1944_partida')||'null')")
        if r['estado']=='combate': chk(g and g.get('pelea') and g['pelea']['ronda']==r['ronda'],'guardó la ronda nueva')
        else: chk(not g or not g.get('pelea'),'al acabar la pelea ya no queda pelea guardada')
        chk(not errs,'sin errores JS '+str(errs[:3]))
        await b.close()
    srv.terminate();print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
