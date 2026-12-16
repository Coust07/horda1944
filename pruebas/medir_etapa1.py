# 16-dic: mide campañas del bot con las perillas reales (rangos, carácter, enemigos del mapa 1) y lo que se le pase en PRE.
# PRE se evalúa ANTES de nueva(), así las perillas valen desde que nacen los soldados.  uso: medir_etapa1.py N "CAMP.T.gusto=1"
import asyncio,sys,json,collections
from playwright.async_api import async_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 30
PRE=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('CON '+m.text[:300]) if m.type=='error' and 'Failed to load' not in m.text else None)
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800)
        R=await pg.evaluate("""async([N,PRE])=>{const out=[];for(let i=0;i<N;i++){CAMP.turbo=true;CAMP.T.rangos=1;CAMP.T.caracter=1;CAMP.T.enem1=1;if(PRE)eval(PRE);CAMP.nueva();const r=await CAMP.auto(900);const P=CAMP.P;r.rac=P.rac;r.vivos=P.plantel.filter(s=>!s.caido).length;r.salud=P.salud;r.st=P.stats;out.push(r)}return out}""",[N,PRE])
        fin=collections.Counter(str(r['fin']) for r in R);g=[r for r in R if r['fin']=='mapa1']
        m=lambda k,L:sum(r[k] for r in L)/max(1,len(L))
        print('N=%d PRE=[%s]'%(N,PRE));print('finales',dict(fin))
        print('GANADAS %d de %d (%.0f%%) · día %.1f · bajas %.2f · peleas %.1f · vivos %.1f · salud %.1f'%(len(g),N,100*len(g)/N,m('dia',g),m('bajas',g),m('peleas',g),m('vivos',g),m('salud',g)))
        print('TODAS: bajas %.2f · peleas %.1f · día %.1f · relevos %.2f · reservas %.2f'%(m('bajas',R),m('peleas',R),m('dia',R),sum((r['st'] or {}).get('relevos',0) for r in R)/N,sum((r['st'] or {}).get('reservas',0) for r in R)/N))
        print('SIN FINAL',sum(1 for r in R if not r['fin']),'errores',errs[:3])
        await b.close()
asyncio.run(main())
