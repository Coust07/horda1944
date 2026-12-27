# t332 · v0.98–v0.99 (la base nueva abre por defecto; la anterior con ?vieja): letrero de versión en la esquina y partida aparte para cada base (no se mezclan los mazos).
import asyncio,sys,json
from playwright.async_api import async_playwright
B='http://localhost:8766/index.html'
async def main():
    ok=0;tot=0
    def chk(c,t):
        nonlocal ok,tot;tot+=1;ok+=1 if c else 0;print(('  ok  ' if c else '  MAL ')+t)
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720),locale='es-MX');pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def ir(q):
            await pg.goto(B+q,wait_until='domcontentloaded');await pg.wait_for_function("window.CAMP&&document.getElementById('nmdVer')",timeout=20000);await pg.wait_for_timeout(500)
        ver=await_ver=None
        await ir('?vieja&mudo');v0=await ev("document.getElementById('nmdVer').textContent")
        chk(v0.startswith('v') and ('base anterior' in v0 or 'old base' in v0),f'con ?vieja el letrero dice base anterior: «{v0}»')
        chk(await ev("CAMP.VERSION")==v0.split(' ')[0][1:],'el letrero usa el número de CAMP.VERSION')
        r=await ev("(()=>{const e=document.getElementById('nmdVer'),r=e.getBoundingClientRect(),s=getComputedStyle(e);return {der:innerWidth-r.right,aba:innerHeight-r.bottom,pe:s.pointerEvents,vis:r.width>20&&r.height>8}})()")
        chk(r['der']<12 and r['aba']<12 and r['pe']=='none' and r['vis'],f'está en la esquina de abajo a la derecha y no estorba los toques {r}')
        # partida en la base anterior
        await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');CAMP.abrir();CAMP.nueva()");await pg.wait_for_timeout(400)
        await ev("document.querySelector('#camp [data-a=\"iniRec\"]').click()");await pg.wait_for_timeout(1200)
        r=await ev("(()=>{const a=JSON.parse(localStorage.getItem('nmd1944_campana')||'null');return {a:!!a,mun:a&&a.mazo.filter(k=>/^mun/.test(k)).length,base:a&&a.base,n:!!localStorage.getItem('nmd1944_campana_nv')}})()")
        chk(r['a'] and r['mun']==7 and r['base']==0 and not r['n'],f'la base anterior guarda en su lugar, con sus 7 cartas de Munición {r}')
        # base nueva: no ve esa partida y guarda la suya
        await ir('?mudo');v1=await ev("document.getElementById('nmdVer').textContent")
        chk(v1.startswith('v0.99.') and 'base' not in v1 and 'admin' not in v1,f'SIN NADA en el link abre la base nueva: «{v1}»')
        chk(await ev("CAMP.T.trampas>0&&CAMP.T.pactos>0&&CAMP.T.doctrinas>0&&!!CAMP.T.cuartel&&!!CAMP.T.camBunker&&!CAMP.T.contrato&&!CAMP.T.reloj"),'y trae trampas, doctrinas, pactos y (desde v0.99.14) el cuartel; sin paga ni reloj')
        chk(await ev("CAMP.hayCamp()") is None,'con ?nueva no aparece la partida de la base anterior')
        await ev("CAMP.abrir();CAMP.nueva()");await pg.wait_for_timeout(400)
        await ev("document.querySelector('#camp [data-a=\"iniRec\"]').click()");await pg.wait_for_timeout(1200)
        r=await ev("(()=>{const a=JSON.parse(localStorage.getItem('nmd1944_campana')||'null'),n=JSON.parse(localStorage.getItem('nmd1944_campana_nv')||'null');return {a:a&&a.mazo.filter(k=>/^mun/.test(k)).length,n:!!n,mun:n&&n.mazo.filter(k=>/^mun/.test(k)).length,base:n&&n.base,cartas:n&&n.mazo.length,tr:n&&n.mazo.filter(k=>/^tr_/.test(k)).sort().join(',')}})()")
        chk(r['n'] and r['mun']==0 and r['base']==1 and r['cartas']==17,f'la base nueva guarda aparte un mazo de 17 sin Munición {r}')
        chk(r['tr']=='tr_cuerda,tr_minado','el mazo inicial trae 2 trampas: Campo minado y Cuerda de tropiezo')
        chk(r['a']==7,'y la partida de la base anterior sigue intacta')
        await ir('?admin&mudo');v2=await ev("document.getElementById('nmdVer').textContent")
        chk('admin' in v2,f'con ?admin lo dice: «{v2}»')
        await ir('?vieja&mudo')
        r=await ev("(()=>{const h=CAMP.hayCamp();CAMP.abrir();return {h:!!h,mun:CAMP.P.mazo.filter(k=>/^mun/.test(k)).length}})()")
        chk(r['h'] and r['mun']==7,f'de regreso con ?vieja sigue su partida con Munición {r}')
        # una partida de base nueva guardada en el lugar viejo (como las de antes de hoy) se pasa sola a su lugar
        await ev("(()=>{const n=JSON.parse(localStorage.getItem('nmd1944_campana_nv'));delete n.base;localStorage.setItem('nmd1944_campana',JSON.stringify(n));localStorage.removeItem('nmd1944_campana_nv')})()")
        await ir('?mudo')
        r=await ev("(()=>({v:!!localStorage.getItem('nmd1944_campana'),n:!!localStorage.getItem('nmd1944_campana_nv'),h:!!CAMP.hayCamp()}))()")
        chk((not r['v']) and r['n'] and r['h'],f'la partida de base nueva que estaba en el lugar viejo se pasa a su lugar y se puede continuar {r}')
        # una partida de base nueva empezada antes de la v0.99.2 (sin trampas) las recibe una sola vez al cargar
        await ev("(()=>{const n=JSON.parse(localStorage.getItem('nmd1944_campana_nv'));n.mazo=n.mazo.filter(k=>!/^tr_/.test(k));delete n.trIni;localStorage.setItem('nmd1944_campana_nv',JSON.stringify(n))})()")
        await ir('?mudo');a=await ev("(()=>{CAMP.abrir();return CAMP.P.mazo.filter(k=>/^tr_/.test(k)).length+'/'+CAMP.P.mazo.length})()")
        await ev("CAMP.guardar&&CAMP.guardar()");await ir('?mudo');b2=await ev("(()=>{CAMP.abrir();return CAMP.P.mazo.filter(k=>/^tr_/.test(k)).length+'/'+CAMP.P.mazo.length})()")
        chk(a=='2/17' and b2=='2/17',f'una partida ya empezada recibe las 2 trampas una sola vez ({a}, {b2})')
        chk(errs==[],f'sin errores de página {errs[:2]}')
        await pg.screenshot(path='/tmp/t332.png')
        await b.close()
    print(f'{ok}/{tot}');sys.exit(0 if ok==tot else 1)
asyncio.run(main())
