# t351 · v0.99.22 · ARTE DE RAÚL (tanda 32): los 10 eventos de la campaña con su arte propio (en compu el .png, en celular movil/…jpg) y la carta Corrección de tiro.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:900])
EV=['pozo','camion','puente','cocina','placas','deposito','espejo','contrato','circo','perro']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nom,vw,vh,q in (('compu',1280,720,'?nueva'),('celular',844,390,'?nueva&movil')):
            ctx=await b.new_context(viewport=dict(width=vw,height=vh));pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
            await pg.goto('http://localhost:8766/index.html'+q,wait_until='domcontentloaded');await pg.wait_for_timeout(3000)
            r=await ev("(E)=>E.map(k=>[k,CAMP.EV2[k]&&CAMP.EV2[k].img])",EV)
            esp=(lambda k:'movil/ev-'+k+'.jpg') if nom=='celular' else (lambda k:'ev-'+k+'.png')
            mal=[(k,v) for k,v in r if v!=esp(k)];chk(f'{nom} · los 10 eventos usan su arte propio',not mal,mal)
            r=await ev("CAMP.CARTAS.correccion.img");chk(f'{nom} · Corrección de tiro usa c-correccion.jpg',r=='c-correccion.jpg',r)
            fs=[esp(k) for k in EV]+['c-correccion.jpg']
            r=await ev("""async fs=>{const o={};await Promise.all(fs.map(f=>new Promise(res=>{const i=new Image();i.onload=()=>{o[f]=[i.naturalWidth,i.naturalHeight];res()};i.onerror=()=>{o[f]=0;res()};i.src=f})));return o}""",fs)
            w=1000 if nom=='celular' else 1200
            mal=[f for f,v in r.items() if not v or (f.startswith(('ev-','movil/')) and v[0]!=w)];chk(f'{nom} · los 11 archivos cargan y los eventos miden {w} de ancho',not mal,(mal,r))
            chk(f'{nom} · sin errores JS',not errs,errs[:3]);await ctx.close()
        print(len(OK),'OK,',len(MAL),'MAL');await b.close()
asyncio.run(main())
