# reglas del expediente y el jefe Mammon en una pelea real (con bot)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800)
        r=await pg.evaluate("""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
          C.olas=[[['Portador','Soldado infectado','Perro infectado'].map(n=>CAMP.zom(n,false))],[]];C.grupos=C.olas[0];C.todos=[];await CAMP.empezar();C.muni=200;
          const [po,so,pe]=CAMP.vivos();await CAMP.golpe(pe,99,'bala');so.hp=1;await CAMP.golpe(so,5,'expl');po.hp=1;await CAMP.golpe(po,3,'bala');
          return [P.muertos,P.ident,CAMP.etapa('Portador'),CAMP.etapa('Perro infectado'),CAMP.etapa('Caminante')]})()""")
        print('reglas',r)
        r=await pg.evaluate("""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P;P.plantel.forEach(s=>{s.hp=s.hpMax=30});await CAMP.prepararPelea(P.mapa.N.find(n=>n.id==='jefe'),'jefe',false);
          const C=CAMP.C,j=C.olas[0][0][0];await CAMP.empezar();await CAMP.finRonda();return [j.n,j.img,j.anom,CAMP.C&&CAMP.C.mesa.some(u=>u.pancho),CAMP.C&&CAMP.C.dice]})()""")
        print('jefe',r)
        r=await pg.evaluate("(async()=>{const o=[];for(let i=0;i<15;i++){CAMP.nueva();o.push(await CAMP.auto(900))}return [o.map(x=>x.fin).join(','),Object.keys(CAMP.P.muertos).length,Object.keys(CAMP.P.ident)]})()")
        print('bot',r,'errores',errs[:3])
        await b.close()
asyncio.run(main())
