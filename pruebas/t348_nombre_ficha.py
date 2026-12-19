# t348 · v0.99.19 · EL NOMBRE DE LA FICHA NO QUEDA TAPADO: la barra de XP caía encima del nombre (fondo negro al 60 %). Ahora las barras van arriba y el nombre debajo.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:800])
GEO="""(sel)=>[...document.querySelectorAll(sel)].map(e=>{const f=e.getBoundingClientRect(),b=e.querySelector('b'),R=k=>{const q=e.querySelector(k);if(!q)return null;const r=q.getBoundingClientRect();return [r.top-f.top,r.bottom-f.top]};
  const rg=document.createRange();rg.selectNodeContents(b);const t=rg.getBoundingClientRect(),pl=b.getBoundingClientRect();
  return {cbr:e.classList.contains('cbr'),txt:[t.top-f.top,t.bottom-f.top],placa:[pl.top-f.top,pl.bottom-f.top],fat:R('.fat'),xpb:R('.xpb'),em:R('em'),pch:R('.pch.ar'),nom:b.textContent}})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nom,vw,vh,q in (('compu',1280,720,'?nueva'),('celular',844,390,'?nueva&movil'),('con ?prueba',1280,720,'?prueba&nueva')):
            ctx=await b.new_context(viewport=dict(width=vw,height=vh))
            await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
            pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
            await pg.goto('http://localhost:8766/index.html'+q,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false")
            await ev("(async()=>{CAMP.P.plantel.forEach((s,i)=>{s.pel=3;s.xp=4;s.fat=i%3});CAMP.pintar();await new Promise(r=>setTimeout(r,400))})()")
            G=[g for g in await ev(GEO,'.ft.u') if g['xpb'] or g['fat']]
            if 'prueba' in q:
                T=await ev(GEO,'.ft.u');chk(f'{nom} · sin barras no hay cambio: ninguna ficha lleva cbr',len(T)>=5 and not G and not any(g['cbr'] for g in T),T[:2])
                chk(f'{nom} · sin errores JS',not errs,errs[:3]);await ctx.close();continue
            chk(f'{nom} · búnker: hay fichas con barras y llevan la clase cbr',len(G)>=5 and all(g['cbr'] for g in G),G[:2])
            chk(f'{nom} · búnker: ninguna barra pisa el nombre',all((not g['xpb'] or g['xpb'][1]<=g['txt'][0]+.6) and (not g['fat'] or g['fat'][1]<=g['txt'][0]+.6) for g in G),G[:2])
            chk(f'{nom} · búnker: el nombre cabe entero en su placa',all(g['txt'][0]>=g['placa'][0]-.5 and g['txt'][1]<=g['placa'][1]+.5 for g in G),G[:2])
            chk(f'{nom} · búnker: el tipo y el parche quedan debajo de la placa',all((not g['em'] or g['em'][0]>=g['placa'][1]-1) and (not g['pch'] or g['pch'][0]>=g['placa'][1]-1.5) for g in G),G[:2])
            await ev("(async()=>{const P=CAMP.P;CAMP.turbo=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,500))})()")
            G=[g for g in await ev(GEO,'.ft.u[data-a=u]') if g['xpb'] or g['fat']]
            chk(f'{nom} · pelea: ninguna barra pisa el nombre',len(G)>=1 and all(g['cbr'] and (not g['xpb'] or g['xpb'][1]<=g['txt'][0]+.6) and (not g['fat'] or g['fat'][1]<=g['txt'][0]+.6) for g in G),G[:2])
            Z=await ev("[...document.querySelectorAll('.ft.z')].map(e=>e.classList.contains('cbr'))")
            chk(f'{nom} · los zombis no cambian (sin cbr)',not any(Z),Z)
            chk(f'{nom} · sin errores JS',not errs,errs[:3])
            await ctx.close()
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
