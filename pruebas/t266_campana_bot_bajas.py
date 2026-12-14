import asyncio,sys,collections
from playwright.async_api import async_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 30
PRE=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800)
        R=await pg.evaluate("""async([N,PRE])=>{const out=[];for(let i=0;i<N;i++){CAMP.turbo=true;CAMP.nueva();if(PRE)eval(PRE);const r=await CAMP.auto(900);r.atras=CAMP.P.stats.bajasAtras||0;r.salud=CAMP.P.salud;out.push(r)}return out}""",[N,PRE])
        fin=collections.Counter(r['fin'] for r in R);g=[r for r in R if r['fin']=='mapa1']
        print(dict(fin),'| ganadas: día %.1f bajas %.2f (atrás %.2f) peleas %.1f salud %.1f'%tuple(sum(r[k] for r in g)/max(1,len(g)) for k in('dia','bajas','atras','peleas','salud')),'| todas: bajas %.2f atrás %.2f'%(sum(r['bajas'] for r in R)/len(R),sum(r['atras'] for r in R)/len(R)),'errores',errs[:2])
        await b.close()
asyncio.run(main())
