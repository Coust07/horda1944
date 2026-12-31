# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t259b_pelea_dura: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# 13-dic: pelea a medias con jefe + 2 zombis, uno en llamas, soldado en la mesa y daño hecho; recargar y seguir igual
import asyncio,sys,time,subprocess
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','-m','http.server','8862'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
HI=int(sys.argv[1]) if len(sys.argv)>1 else 1
VP=dict(width=int(sys.argv[2]),height=int(sys.argv[3])) if len(sys.argv)>3 else dict(width=844,height=390)
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
FOTO="""({vida:_p.vida,muni:_p.muni,ronda:_p.ronda,estado:_p.estado,
 enes:_p.enes.map(e=>[e.c.n,e.hp,!!e.llamas,e.bufoV||0]).join('|'),mano:_p.mano.map(k=>k.c.n).join('|'),
 nmazo:_p.mazo.length,ndesc:_p.desc.length,obj:_p.enes.indexOf(_p.ene),mesa:_p.enMesa.map(m=>m.s.nom).join('|'),
 vivoOk:!_p.J.vivo||_p.enes.some(e=>e.c===_p.J.vivo),enDom:_p.enes.every(e=>e.k.e.isConnected)})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=VP);pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:print('CON',m.text[:400]) if 'RETIRADA' in m.text else None)
        await ctx.add_init_script("window._sinVoz=true;window._tuto=false;window._ronda=t=>{(window._rl=window._rl||[]).push(t);return 'otra'}")
        await pg.goto('http://localhost:8862/index.html?prueba');await pg.wait_for_timeout(700)
        await pg.click('#mJugar');await pg.wait_for_timeout(1300)
        f=await pg.query_selector_all('.fol');await f[HI].click();await pg.wait_for_timeout(600)
        await pg.click('#eElegir');await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{_p.vel=4;_p.turbo=true;_p.vida=40}")
        await pg.evaluate("()=>document.getElementById('irBatalla').click()");await pg.wait_for_timeout(1500)
        await pg.click('#pSalir');await pg.wait_for_timeout(2500)
        await pg.evaluate("_p.accion(async()=>{await _p.robarEnemigo({..._p.JEFES.sacristan});await _p.robarEnemigo();_p.enes[_p.enes.length-1].llamas=true;_p.enes[_p.enes.length-1].k.e.classList.add('llamas');const s=_p.reclutar(_p.nuevoSoldado());await _p.llamarSoldado(s)})")
        await pg.wait_for_timeout(2500)
        for _ in range(3):
            i=await pg.evaluate("""(()=>{const m=_p.mano;let i=m.findIndex(k=>k.c.t==='mun');if(i<0)i=m.findIndex(k=>k.c.t==='arma'&&(+k.c.v||0)<=_p.muni&&!k.c.gasolina);return i})()""")
            if i is None or i<0: break
            await pg.evaluate(f"_p.accion(()=>_p.jugar(_p.mano[{i}]))");await pg.wait_for_timeout(1200)
        previo=await pg.evaluate(FOTO);print('PREVIO',previo)
        chk(previo['mesa']!='','hay soldado en la mesa')
        await pg.reload();await pg.wait_for_timeout(900);await pg.evaluate("()=>{_p.vel=4;_p.turbo=true}")
        await pg.click('#mSeguir');await pg.wait_for_timeout(3500)
        p2=await pg.evaluate(FOTO)
        for k in previo: chk(previo[k]==p2[k],f'(a media ronda) {k}: {previo[k]} = {p2[k]}')
        await pg.evaluate("_p.accion(()=>_p.finRonda())");await pg.wait_for_timeout(4000)
        antes=await pg.evaluate(FOTO);print('ANTES',antes,await pg.evaluate("window._rl"))
        chk(antes['estado']=='combate' and antes['ronda']==2,'sigue en combate, ronda 2')
        await pg.reload();await pg.wait_for_timeout(900)
        await pg.evaluate("()=>{_p.vel=4;_p.turbo=true}")
        await pg.click('#mSeguir');await pg.wait_for_timeout(3500)
        despues=await pg.evaluate(FOTO);print('DESPUÉS',despues)
        for k in antes:
            chk(antes[k]==despues[k],f'{k}: {antes[k]} = {despues[k]}')
        await pg.screenshot(path=f'/tmp/aud/t259b-{HI}-{VP["width"]}.png')
        await pg.evaluate("_p.accion(()=>_p.finRonda())");await pg.wait_for_timeout(4000)
        r=await pg.evaluate(FOTO);print('TRAS RONDA',r)
        chk(r['ronda']==3 or r['estado']!='combate','la pelea sigue después de cargar')
        chk(not errs,'sin errores JS '+str(errs[:3]))
        await b.close()
    srv.terminate();print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
