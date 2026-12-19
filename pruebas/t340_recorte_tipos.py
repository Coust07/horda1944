# t340 · v0.99.10 · recorte: Practicante, Incendiario, Subfusilero, Telefonista y Guía ya no salen de reclutas en la base nueva; los que existen siguen sirviendo.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:400])
JS="""(()=>{CAMP.turbo=true;CAMP.T.elige5=0;CAMP.nueva();const T=CAMP.T,t0=T.tipos,n0=T.tipoNuevo;T.tipos=1;T.tipoNuevo=.9;const c={};for(let i=0;i<3000;i++){const k=CAMP.recCl();c[k]=(c[k]||0)+1}T.tipos=t0;T.tipoNuevo=n0;
 const s=CAMP.sold('Viejo','telefonista','D');return {rec:T.recorte,c,fuera:Object.keys(CAMP.FUERA),conv:JSON.stringify(CAMP.CONV_MAS),fam:CAMP.famDe('telefonista'),cl:s.cl,hp:s.hp}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        F=['practicante','incendiario','subfusilero','telefonista','guia']
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500);await pg.evaluate("CAMP.abrir()")
        r=await pg.evaluate(JS)
        chk('base nueva: recorte prendido',bool(r['rec']),r['rec'])
        chk('en 3000 reclutas no sale ninguno de los 5',not any(k in r['c'] for k in F),{k:r['c'].get(k) for k in F})
        chk('los demás tipos sí salen (Capellán, Cremador, Trinchero, Antitanque…)',all(r['c'].get(k,0)>0 for k in ['capellan','cremador','trinchero','antitanque','mortero','bar','minador']),r['c'])
        chk('«conviene llevar» ya no recomienda a los que se fueron',not any("'"+k+"'" in r['conv'].replace('"',"'") for k in F),r['conv'][:200])
        chk('un Telefonista de una partida vieja sigue existiendo y es de su familia',r['cl']=='telefonista' and r['fam']=='senalero' and r['hp']>0,r)
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(1500);await pg.evaluate("CAMP.abrir()")
        r=await pg.evaluate(JS)
        chk('base anterior: sin recorte, salen los 5',(not r['rec']) and all(r['c'].get(k,0)>0 for k in F),{k:r['c'].get(k) for k in F})
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
