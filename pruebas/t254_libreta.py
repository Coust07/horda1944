# RETIRADA en la v0.99.215 (31-dic-2026): entraba al juego de antes por «ELIGE A TU SOLDADO», que ya no existe. Se deja escrita como historia.
import sys;print('t254_libreta: retirada en la v0.99.215 (ya no hay pantalla de escoger soldado); ver t484');sys.exit(0)
# Libreta de campo y versiones de zombi (élite / holo)
import asyncio,json
from playwright.async_api import async_playwright
OK=[0,0]
def chk(n,c,x=None):OK[0 if c else 1]+=1;print(('OK  ' if c else 'MAL ')+n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for vista,(w,h) in [('compu',(1280,720)),('cel',(844,390))]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.add_init_script("window._faltan=new Set();window._hist=0;window._modo='normal';window._eventos=false;window._mula=0;window._racion=false;")
      await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(600)
      
      await pg.click('#mJugar');await pg.wait_for_timeout(1300)
      f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(500)
      await pg.click('#eElegir');await pg.wait_for_timeout(3500)
      # variantes
      r=await pg.evaluate("""()=>{window._var=1;const z=_p.ZOMBIS.find(x=>x.n==='Caminante');const out={};
        const R=Math.random;Math.random=()=>0.001;_p.dia=9;const h=_p.varianteZ(z);Math.random=()=>0.05;const e=_p.varianteZ(z);Math.random=()=>0.9;const n=_p.varianteZ(z);Math.random=R;
        const j=_p.varianteZ(Object.values(_p.JEFES)[0]);return [h.var,h.vida,h.atq,h.med,e.var,e.vida,e.atq,e.med,n.var||'',z.vida,j.var||'']}""")
      chk(f'[{vista}] holo (x2 vida, +2 atq, +3 med), élite (x1.5, +1, +2), normal intacto, jefes nunca',r==['h',16,4,4,'e',12,3,3,'',8,''],r)
      r=await pg.evaluate("()=>{const z={..._p.ZOMBIS.find(x=>x.n==='Caminante'),var:'h'};const a=_p.frenteEne(z);const e=_p.frenteEne({...z,var:'e'});return [a.includes('HOLO')&&a.includes('class=\"holo\"'),(e.includes('ÉLITE')||e.includes('ELITE'))]}")
      chk(f'[{vista}] la carta holo brilla y dice HOLO; la élite trae su sello',r==[True,True],r)
      # cuentas: porTipo viejo cuenta como normal; porVar separa
      await pg.evaluate("()=>{const S=_p.stats;S.fusilero={...(S.fusilero||{}),porTipo:{'Caminante':5,'Bruto':1,'El Payaso':1},porVar:{'Caminante':{e:1,h:1}}};S.medico={porTipo:{'Caminante':2}}}")
      r=await pg.evaluate("()=>[_p.libCuenta('Caminante'),_p.libTotales()]")
      chk(f'[{vista}] cuenta sumando héroes: Caminante 7 (5 normal, 1 élite, 1 holo)',r[0]=={'t':7,'n':5,'e':1,'h':1},r[0])
      T=r[1];chk(f'[{vista}] porcentaje: 3+1 de la horda + 1 jefe de {T["lug"]}',T['ten']==5 and T['pct']==int(5/T['lug']*100) and T['lug']==27*3+3+7+5,T)
      await pg.evaluate("()=>{_p.pantalla&&0}");await pg.wait_for_timeout(300)
      await pg.evaluate("()=>document.getElementById('cLib').click()");await pg.wait_for_timeout(1700)
      await pg.screenshot(path=f'/tmp/t254-{vista}-1.png')
      r=await pg.evaluate("()=>[document.getElementById('libreta').classList.contains('on'),document.querySelector('.libRes .libPct b').textContent,document.querySelectorAll('.libDer .libE').length,document.querySelectorAll('.libDer .libE.oculto').length]")
      chk(f'[{vista}] la libreta abre con el resumen y la primera página',r[0] and r[1].endswith('%') and r[2]>=2,r)
      await pg.click('.libSig');await pg.wait_for_timeout(600);await pg.screenshot(path=f'/tmp/t254-{vista}-2.png')
      r=await pg.evaluate("()=>document.querySelector('.libNum').textContent")
      chk(f'[{vista}] pasar de hoja',r.startswith('3'),r)
      await pg.click('.libCer');await pg.wait_for_timeout(500)
      chk(f'[{vista}] cerrar',not await pg.evaluate("()=>document.getElementById('libreta').classList.contains('on')"))
      chk(f'[{vista}] sin errores',errs==[],errs)
      await pg.close()
    print('TOTAL',OK);await b.close()
asyncio.run(main())
