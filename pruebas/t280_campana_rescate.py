# 15-dic: la parada de RESCATE se nota. El informe dice a quién vas a sacar, la pelea lo anuncia, la victoria abre con el
# rescatado y él marcha contigo si hay lugar; con la salida completa eliges quién regresa a la puerta, o lo dejas esperando.
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
PREP="""window.resc=async(o)=>{o=o||{};CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P;if(o.cae)(P.plantel.find(s=>s.id===o.cae)).caido=1;if(o.llena)CAMP.T.reserva=5;else CAMP.T.reserva=20;
 const n=P.mapa.N.find(n=>n.t==='rescate')||P.mapa.N.find(n=>n.c===2);await CAMP.prepararPelea(n,'rescate',false);CAMP.turbo=!!o.turbo;CAMP.pintar();return true};
window.gana=async(turbo)=>{CAMP.turbo=true;await CAMP.empezar();const C=CAMP.C;C.grupos.flat().forEach(z=>z.hp=0);C.olas.flat(2).forEach(z=>z.hp=0);await CAMP.ganar();CAMP.turbo=!!turbo;CAMP.pintar();return true};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=1141,height=898));errs=[];ev=pg.evaluate
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(PREP)
        sec='[Informe]';await ev("resc()")
        r=await ev("(()=>{const C=CAMP.C,e=document.querySelector('#camp .cResc');return [CAMP.fase,!!C.resc,!!e,e&&e.textContent.includes(C.resc.nom),!!(e&&e.querySelector('i').style.backgroundImage.includes('e-prisionero'))]})()")
        chk(r==['informe',True,True,True,True],'el informe de una parada de rescate dice a quién vas a sacar, con su imagen '+str(r))
        await ev("(async()=>{CAMP.turbo=true;const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);CAMP.turbo=false;CAMP.pintar()})()")
        r=await ev("[!!CAMP.C.resc,!!document.querySelector('#camp .cResc')]");chk(r==[False,False],'en un combate normal no sale '+str(r))
        sec='[Pelea]';await ev("resc()");await ev("(async()=>{CAMP.turbo=true;await CAMP.empezar();CAMP.turbo=false;CAMP.pintar()})()");await pg.wait_for_timeout(300)
        r=await ev("/RESCATE|RESCUE/.test(document.querySelector('#camp .cMid .plc').textContent)");chk(r,'la placa de la ronda recuerda que es un rescate')
        sec='[Salida completa]';await ev("resc()");nom=await ev("CAMP.C.resc.nom");cl=await ev("CAMP.C.resc.cl");await ev("gana()");await pg.wait_for_timeout(300)
        r=await ev("(()=>{const P=CAMP.P,R=P.premio,e=document.querySelector('#camp .cRescP');return [CAMP.fase,P.plantel.length,R.recluta.nom,R.recluta.cl,!!R.recVa,P.van.length,!!e,document.querySelectorAll('#camp .cRescV .ft').length,!!document.querySelector('#camp .bot3')]})()")
        chk(r==['premio',6,nom,cl,False,5,True,5,False],'al ganar, la victoria abre con el rescatado (el mismo del informe) antes del botín; con 5 en la salida te deja elegir '+str(r))
        await pg.click('#camp .cRescV .ft[data-i="3"]');await pg.wait_for_timeout(300)
        r=await ev("(()=>{const P=CAMP.P,R=P.premio;return [P.van.includes(6),P.van.includes(3),P.van.length,P.plantel.some(s=>s.id===3&&!s.caido),!!R.recOk,!!document.querySelector('#camp .bot3')]})()")
        chk(r==[True,False,5,True,True,True],'tocas a Dupree: regresa a la puerta (sigue en el pelotón) y el rescatado toma su lugar; después viene el botín '+str(r))
        await pg.click('#camp .bot3 .opB');await pg.wait_for_timeout(300)
        r=await ev("(()=>{const t=document.querySelector('#camp .cModal .caja').textContent;return [/marcha contigo|marches with you/.test(t),/regresó a la puerta|went back to the door/.test(t)]})()");chk(r==[True,True],'el resumen final lo dice '+str(r))
        await pg.click('#camp [data-a="sigue"]');await pg.wait_for_timeout(300)
        r=await ev("(async()=>{const P=CAMP.P;CAMP.turbo=true;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===3)||P.mapa.N.find(n=>n.c===2),'combate',false);const C=CAMP.C;const o=[CAMP.fase,C.orden.includes(6),C.orden.includes(3),C.orden.length,Object.keys(C.form).length];return o})()")
        chk(r==['informe',True,False,5,5],'en la siguiente pelea ya forma con el pelotón '+str(r))
        sec='[Que espere]';await ev("resc()");await ev("gana()");await pg.wait_for_timeout(300);await pg.click('#camp [data-a="recok"]');await pg.wait_for_timeout(300)
        r=await ev("(()=>{const P=CAMP.P;return [P.van.includes(6),P.van.length,P.plantel.length,!!document.querySelector('#camp .bot3')]})()");chk(r==[False,5,6,True],'«que espere en la puerta»: se queda en el pelotón, fuera de esta salida '+str(r))
        sec='[Hay lugar]';await ev("resc({cae:3})");await ev("gana()");await pg.wait_for_timeout(300)
        r=await ev("(()=>{const P=CAMP.P,R=P.premio;return [!!R.recVa,P.van.includes(6),document.querySelectorAll('#camp .cRescV .ft').length,/marcha contigo|marches with you/.test(document.querySelector('#camp .cRescP').textContent)]})()")
        chk(r==[True,True,0,True],'si ya cayó alguien, el rescatado marcha contigo de inmediato, sin preguntar '+str(r))
        await pg.click('#camp [data-a="recok"]');await pg.wait_for_timeout(250);r=await ev("!!document.querySelector('#camp .bot3')");chk(r,'y sigue el botín')
        sec='[Sin lugar]';await ev("resc({llena:1})")
        r=await ev("[!!CAMP.C.resc,!!document.querySelector('#camp .cResc'),/no cabe|no room/.test((document.querySelector('#camp .cResc')||{}).textContent||'')]");chk(r==[False,True,True],'con el pelotón lleno el informe avisa que no cabe nadie '+str(r))
        await ev("gana()");r=await ev("[CAMP.P.plantel.length,!!CAMP.P.premio.recluta]");chk(r==[5,False],'y no se suma nadie '+str(r));await ev("CAMP.T.reserva=20")
        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(let i=0;i<18;i++){CAMP.turbo=true;CAMP.nueva();const x=await CAMP.auto(1800);o.push([x.fin,CAMP.P.plantel.length,(CAMP.P.stats.pt||{}).rescate||0]);if(i>=5&&o.some(q=>q[2]>0&&q[1]>5))break}return o})()")
        chk(all(x[0] for x in r) and any(x[2]>0 and x[1]>5 for x in r),'el bot recorre campañas completas con rescates sin trabarse '+str(r))
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
