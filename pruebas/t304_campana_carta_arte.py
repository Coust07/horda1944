# 16-dic: LA CARTA CON EL ARTE DE RAÚL. Las sierras, lomas, pinos, ruinas y marcas de guerra de la carta del mapa salen de sus hojas
# (atlas con transparencia por tipo: mapa-<tipo>.png y movil/mapa-<tipo>.png) y la rosa de los vientos, de mapa-rosa.png.
# Mientras cargan, la carta se dibuja por código. Con ?prueba la perilla T.mapaArte viene apagada.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);ev=pg.evaluate
        await ev("localStorage.removeItem('nmd1944_campana');CAMP.T.elige5=0");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        r=await ev("(()=>{const A=CAMP.MAPA_ATL,t=['montes','lomas','pinos','ruinas','guerra'];return [CAMP.T.mapaArte,t.every(k=>A[k]&&A[k].r.length===12&&A[k].r.every(q=>q[0]>=0&&q[1]>=0&&q[2]>40&&q[3]>40&&q[0]+q[2]<=A[k].w&&q[1]+q[3]<=A[k].h)),!!A.rosa]})()")
        chk(r[0]==0,'con ?prueba la carta se sigue dibujando por código')
        chk(r[1] and r[2],'5 tipos de pieza con 12 recortes cada uno, todos dentro de su atlas, y la rosa de los vientos')
        r=await ev("Promise.all(Object.keys(CAMP.MAPA_ATL).flatMap(k=>['mapa-'+k+'.png','movil/mapa-'+k+'.png']).map(f=>fetch(f,{method:'HEAD'}).then(x=>x.ok)))")
        chk(len(r)==12 and all(r),'están los 6 archivos de compu y sus 6 copias de celular '+str(r.count(True)))
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;CAMP.T.niebla=0;CAMP.salir();CAMP.pintar();const c=document.querySelector('.cRelieve');return [CAMP.mapaArte(),!!c,CAMP.MAPA.relK]})()")
        chk(r[0] is False and r[1] and str(r[2]).endswith('|0'),'apagada, no carga nada y la carta sale dibujada por código '+str(r))
        await ev("CAMP.T.mapaArte=1;CAMP.pintar()");await pg.wait_for_timeout(4000)
        r=await ev("(()=>{CAMP.pintar();return [CAMP.mapaArte(),CAMP.MAPA_ART.n,String(CAMP.MAPA.relK).endsWith('|1')]})()")
        chk(r==[True,6,True],'prendida, carga los 6 atlas y la carta se vuelve a dibujar con el arte '+str(r))
        r=await ev("(()=>{const P=CAMP.P;P.limpios=P.mapa.N.map(n=>n.id);CAMP.pintar();const c=document.querySelector('.cRelieve');const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=40)if(d[i]>30)n++;return [c.width>600,n]})()")
        chk(r[0] and r[1]>500,'con el mapa terminado la carta queda entintada completa '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
