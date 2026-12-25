# 22-dic (v0.99.108) · LA RAMA: 4 pasos, la bota baja sola; si pisa una rama, emboscada donde están y la casilla sigue pendiente
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append((str(e)+' '+str(getattr(e,'stack',''))[:400])));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        async def camina(bien):
            for _ in range(700):
                q=await ev("(()=>{const r=CAMP.RA;if(!r)return null;const p=r.pasos[Math.max(0,r.paso)],m=p.L.slice().sort((a,b)=>b[1]-a[1])[0];return [p.gx,Math.max(120,Math.min(1160,m[0]+m[1]/2)),r.fase]})()")
                if not q or q[2]=='fin':return
                await g.mouse.move(q[0] if bien else q[1],500);await w(40)
        await ev("CAMP.T.cm1=0;(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        await ev("""(document.querySelector('.ya')||{click(){}}).click();CAMP.T.brillo=0;CAMP.T.rama=1;CAMP.abrir();CAMP.salir();0""");await w(900)
        # se para en la primera casilla y la siguiente se vuelve de suministros
        await ev("""(()=>{const P=CAMP.P,a=P.mapa.N.find(n=>n.id===(P.mapa.E.find(e=>e[0]==='ini')||[])[1]);window.A=a.id;window.B=P.mapa.E.find(e=>e[0]===a.id&&e[2]!==1)[1];P.pos=a.id;P.limpios.push(a.id);const n=P.mapa.N.find(x=>x.id===B);n.t='sumin';P.mapa.vis=P.mapa.vis||{};P.mapa.vis[B]=1;P.rac=9;P.hoy=1;CAMP.guardar();CAMP.pintar()})()""")
        r=await ev("""(()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.id===B),al={n},o=[];o.push(CAMP.raToca(al));n.t='combate';o.push(CAMP.raToca(al));n.t='sumin';P.raM=P.mapa.n;o.push(CAMP.raToca(al));P.raM=0;P.evAc=P.dia;o.push(CAMP.raToca(al));P.evAc=0;localStorage.setItem('horda1944_reflejos','0');o.push(CAMP.raToca(al));localStorage.removeItem('horda1944_reflejos');const p=P.pos;P.pos='ini';o.push(CAMP.raToca(al));P.pos=p;return o})()""")
        chk(r==[True,False,False,False,False,False],'sale hacia casillas sin pelea; no hacia un combate, ni dos veces por mapa, ni el mismo día de otro evento, ni con Reflejos apagado, ni desde LA PUERTA '+str(r))
        await ev("CAMP.irA(B)&&0");await w(700);chk(await ev("!!CAMP.RA") and await ev("CAMP.P.pos===A&&CAMP.P.hoy===1&&CAMP.P.rac===9"),'se abre antes de gastar la parada y la ración')
        r=await ev("CAMP.RA.pasos.map(p=>{const s=CAMP.RA.sw,a=p.gx-s*.42,b=p.gx+s*.42;return [p.L.some(q=>q[0]<b&&q[0]+q[1]>a),p.L.length>1]})");chk(all(x==[False,True] for x in r),'los 4 pasos tienen un claro donde cabe la suela, y ramas alrededor')
        await camina(True);await w(300);chk('NADIE LOS OYÓ' in await ev("document.querySelector('#rama h2').textContent"),'4 pasos limpios: nadie los oyó');await w(2300)
        r=await ev("[CAMP.P.pos===B,CAMP.P.hoy,CAMP.P.rac>=8,!CAMP.RA,CAMP.C]");chk(r==[True,2,True,True,None],'siguen su camino y llegan a los suministros '+str(r))
        # si pisa
        await ev("""(()=>{const P=CAMP.P;CAMP.modal=null;P.pos=A;P.limpios=P.limpios.filter(x=>x!==B);P.raM=0;P.evAc=0;P.hoy=1;P.rac=9;CAMP.pintar();CAMP.irA(B)})()&&0""");await w(700);await camina(False);await w(250);chk(await ev("document.getElementById('rama').classList.contains('crac')"),'si pisa una rama: ¡CRAC!');await g.screenshot(path='/tmp/crac.png');await w(1000);chk('LOS OYERON' in await ev("document.querySelector('#rama h2').textContent"),'los oyeron')
        await hasta("!CAMP.RA&&!!CAMP.C");r=await ev("[CAMP.C.tipo,CAMP.C.nodo===A,CAMP.P.hoy,CAMP.P.rac]");chk(r==['emb',True,1,9],'empieza una emboscada ahí mismo, sin gastar parada ni ración '+str(r))
        await hasta("CAMP.fase==='pelea'&&!!document.querySelector('[data-a=fin]:not([disabled])')",15000);await w(2500);await ev("(async()=>{await CAMP.ganar();CAMP.pintar()})()");await w(600);r=await ev("[CAMP.P.pos===A,CAMP.P.limpios.includes(B),CAMP.P.mapa.N.find(x=>x.id===B).t,CAMP.alcanzables().some(a=>a.n.id===B)]");chk(r==[True,False,'sumin',True],'después de ganar, la casilla a la que iban sigue ahí '+str(r))
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
