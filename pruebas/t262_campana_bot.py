import asyncio,sys,json,collections
from playwright.async_api import async_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 30
PRE=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('CON '+m.text[:300]) if m.type=='error' and 'Failed to load' not in m.text else None)
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800)
        R=await pg.evaluate("""async([N,PRE])=>{const out=[];for(let i=0;i<N;i++){CAMP.turbo=true;CAMP.nueva();if(PRE)eval(PRE);const r=await CAMP.auto(900);r.col=Math.max(0,...CAMP.P.limpios.map(id=>id==='jefe'?7:CAMP.P.mapa.N.find(n=>n.id===id).c));r.rac=CAMP.P.rac;r.vivos=CAMP.P.plantel.filter(s=>!s.caido).length;if(!r.fin){const C=CAMP.C;r.dump=JSON.stringify({fase:CAMP.fase,pos:CAMP.P.pos,hoy:CAMP.P.hoy,salud:CAMP.P.salud,C:C&&{r:C.ronda,tipo:C.tipo,mando:C.mando,muni:C.muni,mesa:C.mesa.map(u=>[u.cl,u.s.hp,u.blind+u.fijo,u.oculto]),cola:C.cola.length,z:C.grupos.map(g=>g.map(z=>[z.n,z.hp,z.atq])),mano:C.mano}})};out.push(r)}return out}""",[N,PRE])
        fin=collections.Counter(r['fin'] for r in R);print('finales',dict(fin))
        g=[r for r in R if r['fin']=='mapa1']
        if g: print('ganadas: día medio %.1f (min %d, max %d) · bajas %.1f · peleas %.1f'%(sum(r['dia'] for r in g)/len(g),min(r['dia'] for r in g),max(r['dia'] for r in g),sum(r['bajas'] for r in g)/len(g),sum(r['peleas'] for r in g)/len(g)))
        pz=[r for r in R if r['fin']!='mapa1']
        if pz: print('perdidas: día %.1f · col %.1f · bajas %.1f · peleas %.1f · rac %.1f'%tuple(sum(r[k] for r in pz)/len(pz) for k in('dia','col','bajas','peleas','rac')))
        [print('SIN FINAL',r['dia'],r.get('dump')) for r in R if not r['fin']];print('pasos max',max(r['pasos'] for r in R),'errores',errs[:3])
        await b.close()
asyncio.run(main())
