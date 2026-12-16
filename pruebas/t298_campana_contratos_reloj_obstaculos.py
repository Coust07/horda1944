# 16-dic: contratos y día de paga, camas y límite por familia, reloj de mañana/tarde/noche y obstáculos del mapa por familia.
# Con ?prueba las perillas vienen apagadas; aquí se prenden a mano.
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PRE="""window.ON=o=>Object.assign(CAMP.T,{contrato:1,reloj:1,obst:1,gusto:0,resv:0,rel:0,conv:0,elige5:0,rangos:1,caracter:0},o||{});
window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
window.NUE=(mas)=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;(mas||[]).forEach(a=>P.plantel.push(CAMP.sold(...a)));return P};0"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(PRE);ev=pg.evaluate
        t=await ev("['contrato','reloj','obst'].map(k=>CAMP.T[k]).concat([CAMP.camas(),CAMP.diaMax?0:0])");chk(t[:3]==[0,0,0] and t[3]==20,'con ?prueba las tres perillas vienen apagadas y el cupo sigue en 20 '+str(t))
        r=await ev("(()=>{NUE();return [CAMP.P.mapa.O.length,CAMP.relojHtml(),CAMP.sueldo(S(1))]})()");chk(r==[0,'',0],'apagado: sin obstáculos, sin reloj y nadie cobra')
        await ev("ON()")
        # ---------- contratos ----------
        r=await ev("(()=>{const P=NUE([['Rossi','granadero','C'],['Novak','lanzallamas','S'],['Murphy','ametrallador','D']]);S(8).car='lealtad';return [P.pagaEn,[1,5,6,7,8].map(i=>CAMP.sueldo(S(i))),CAMP.nomina(),CAMP.camas()]})()")
        chk(r==[5,[0,0,4,8,0],12,12],'los iniciales no cobran; uno normal cobra 4 por 4 días, un S cobra 8 y el de Lealtad nada; 12 camas '+str(r))
        r=await ev("(()=>{const P=CAMP.P,o=[];for(let i=0;i<3;i++){CAMP.salir();CAMP.regresar();o.push([P.dia,!!P.paga])}CAMP.salir();CAMP.regresar();o.push([P.dia,!!P.paga,P.paga&&P.paga.si,P.pagaEn,S(8).carV]);return o})()")
        chk(r[:3]==[[2,False],[3,False],[4,False]] and r[3][:2]==[5,True] and r[3][3]==9,'el día de paga llega el día 5 y el siguiente queda para el 9 '+str(r))
        chk(r[3][2]=={'6':0,'7':1} and r[3][4]==1,'con 10 raciones marca al S (8) y deja fuera a Rossi; al de Lealtad lo da a conocer '+str(r[3][2]))
        await ev("CAMP.turbo=false;CAMP.fase='bunker'");await pg.click('#mBeta');await pg.wait_for_timeout(300);await ev("CAMP.fase='bunker';CAMP.pintar()")
        t=await pg.inner_text('.cModal');chk('DÍA DE PAGA' in t and 'Novak' in t and 'Rossi' in t and 'Murphy' not in t,'la ventana de paga lista a los que cobran y no al de Lealtad')
        await pg.click('.cpg[data-i="6"]');await pg.wait_for_timeout(100);chk(await pg.locator('[data-a="pagaOk"]').is_disabled(),'si marcas más de lo que tienes, PAGAR se apaga')
        await pg.click('.cpg[data-i="7"]');await pg.wait_for_timeout(100);await pg.click('[data-a="pagaOk"]');await pg.wait_for_timeout(200)
        r=await ev("[CAMP.P.rac,S(6).seVa,S(7).seVa,!!CAMP.P.paga]");chk(r[1] is None and r[2]==7 and r[3] is False,'pagas a Rossi (−4) y Novak queda sin paga: se va el día 7 '+str(r))
        rac=r[0];chk('SIN PAGA' in (await pg.inner_text('.cPuerta')).upper(),'la ficha del que no cobró lleva el letrero SIN PAGA')
        r=await ev("(()=>{CAMP.turbo=true;const P=CAMP.P;CAMP.salir();CAMP.regresar();const a=!!S(7);CAMP.salir();CAMP.regresar();return [a,!!S(7),P.dia,P.stats.idos,P.nota.join(' ')]})()")
        chk(r[0] is True and r[1] is False and r[2]==7 and r[3]==1 and 'Novak' in r[4],'a los 2 días se va y la nota lo dice '+str(r[:4]))
        r=await ev("(()=>{const P=NUE([['Rossi','granadero','C']]);P.rac=20;for(let i=0;i<4;i++){CAMP.salir();CAMP.regresar()}P.paga.si[6]=0;CAMP.pagaCierra();const a=S(6).seVa,q=P.rac,k=CAMP.pagaUno(6);return [a,k,q-P.rac,S(6).seVa]})()")
        chk(r==[7,True,4,None],'al que quedó sin paga le puedes pagar antes de que se vaya '+str(r))
        # camas y límite por familia
        r=await ev("(()=>{const P=NUE();P.rac=30;const a=[CAMP.camas(),CAMP.camasMas(),CAMP.camas(),P.rac];S(5).caido=1;S(5).hp=0;a.push(CAMP.camasMas());S(5).caido=0;S(5).hp=5;a.push(CAMP.camasMas(),CAMP.camas(),P.rac,CAMP.camasMas());return a})()")
        chk(r==[12,True,16,24,False,True,20,14,False],'las camas pasan de 12 a 16 (−6) y a 20 (−10); sin Zapador vivo no se cava; no hay cuarto nivel '+str(r))
        r=await ev("(()=>{const P=NUE();for(let i=0;i<7;i++)P.plantel.push(CAMP.sold('X'+i,'granadero','D'));return [CAMP.hayCama(),P.plantel.length]})()");chk(r==[False,12],'con 12 soldados ya no hay cama: nadie toca la puerta')
        r=await ev("(()=>{const P=NUE();for(let i=0;i<4;i++)P.plantel.push(CAMP.sold('X'+i,'granadero','D'));const s=new Set();for(let i=0;i<300;i++)s.add(CAMP.recCl());return [CAMP.famN('granadero'),s.has('granadero'),s.size]})()")
        chk(r[0]==4 and r[1] is False and r[2]>=5,'con 4 Granaderos ya no llega otro de esa familia '+str(r))
        # ---------- reloj ----------
        r=await ev("(()=>{const P=NUE();const o=[[CAMP.horaAhora(),CAMP.momento()]];CAMP.salir();for(let h=0;h<=6;h++){P.hoy=h;o.push([CAMP.horaAhora(),CAMP.momento()])}return o})()")
        chk(r==[[5.5,'man'],[6,'man'],[9,'man'],[12,'tar'],[15,'tar'],[18,'noc'],[20,'noc'],[22,'noc']],'4 paradas de luz: 6 y 9 de la mañana, 12 y 15 de la tarde, y desde las 18 es de noche '+str(r))
        await ev("CAMP.turbo=false;CAMP.nueva();CAMP.salir()");await pg.wait_for_timeout(300)
        t=await pg.inner_text('.cReloj');chk('MAÑANA' in t and '06:00' in t,'el reloj se ve en la barra de arriba: '+t.replace('\n',' '))
        chk('PARADAS DE DÍA 4' in (await pg.inner_text('#camp')).upper(),'el mapa cuenta 4 paradas de día')
        # ---------- obstáculos ----------
        r=await ev("(()=>{CAMP.turbo=true;const n=[],t={};for(let i=0;i<80;i++){CAMP.nueva();const O=CAMP.P.mapa.O;n.push(O.length);O.forEach(o=>{t[o.t]=1;const nd=CAMP.P.mapa.N.find(x=>x.id===o.n);if(!nd||nd.t==='jefe'||nd.t==='ini'||nd.sec)t.mal=1})}return [Math.min(...n),Math.max(...n),Object.keys(t).sort()]})()")
        chk(r==[2,3,['ramas','rocas','tierra']],'cada mapa trae 2 o 3 obstáculos, de los tres tipos, en casillas normales '+str(r))
        r=await ev("""(()=>{const P=NUE();CAMP.salir();const M=P.mapa,nd=M.N.find(n=>n.c===2);M.O=[{n:nd.id,t:'tierra',ok:0}];P.pos=nd.id;const q=P.rac,l=P.lentes||0,a=CAMP.obstTiene(M.O[0]);
          const R=Math.random;Math.random=()=>.9;const b=CAMP.obstAbre();Math.random=R;return [a,b,P.rac-q,M.O[0].ok,CAMP.obstAbre(),P.stats.obst]})()""")
        chk(r==[True,True,3,1,False,1],'montículo: con Zapador se cava gratis, da 3 raciones y no se abre dos veces '+str(r))
        r=await ev("""(()=>{const P=NUE();CAMP.salir();const M=P.mapa,nd=M.N.find(n=>n.c===2);M.O=[{n:nd.id,t:'rocas',ok:0}];M.S=[];P.pos=nd.id;const e=M.E.length,a=CAMP.obstTiene(M.O[0]),b=CAMP.obstAbre();
          P.plantel.push(CAMP.sold('Rossi','granadero','C'));P.van[1]=6;const c=CAMP.obstAbre(),nu=M.E[M.E.length-1],d=M.N.find(n=>n.id===nu[1]);return [a,b,c,M.E.length-e,nu[0]===nd.id,d.c,nu[2],CAMP.alcanzables().some(x=>x.n===d&&!x.atajo)]})()""")
        chk(r==[False,False,True,1,True,4,3,True],'rocas: sin Granadero no se abren; con él sale un atajo que salta una casilla '+str(r))
        r=await ev("""(()=>{CAMP.T.ocultos=1;let v=null;for(let i=0;i<40&&!v;i++){const P=NUE([['Novak','lanzallamas','D']]);P.van[1]=6;CAMP.salir();const M=P.mapa,s=(M.S||[]).find(x=>!x.vis&&!x.ok);if(!s)continue;const de=s.de||s.from||s.n;const nd=M.N.find(n=>n.id===de);if(!nd)continue;
          M.O=[{n:nd.id,t:'ramas',ok:0}];P.pos=nd.id;const e=M.E.length,b=CAMP.obstAbre();v=[b,M.E.length>e||JSON.stringify(M.S).length>0]}CAMP.T.ocultos=0;return v})()""")
        chk(r is None or r[0] is True,'ramas: con Lanzallamas se queman'+('' if r else ' (sin camino oculto que probar en esta corrida)'))
        await ev("CAMP.turbo=false;CAMP.nueva();CAMP.salir();const M=CAMP.P.mapa;M.O=[{n:CAMP.alcanzables()[0].n.id,t:'rocas',ok:0}];CAMP.P.pos=M.O[0].n;CAMP.pintar()");await pg.wait_for_timeout(300)
        chk(await pg.locator('.nd.marca .ob.rocas').count()==1,'el obstáculo se ve en su casilla, por encima de la niebla')
        t=(await pg.inner_text('.cPie')).upper();chk('VOLAR LAS ROCAS' in t and 'FALTA UN GRANADERO' in t and await pg.locator('[data-a="obst"]').is_disabled(),'sin Granadero el botón sale apagado y dice quién falta')
        # ---------- el bot con todo prendido ----------
        R=await ev("""(async()=>{const out=[];ON({caracter:1,enem1:1,gusto:1,resv:1,rel:1});for(let i=0;i<40;i++){CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1200);const P=CAMP.P;r.paga=P.stats.paga||0;r.idos=P.stats.idos||0;r.obst=P.stats.obst||0;r.pend=!!P.paga;r.neg=P.rac<0;out.push(r)}return out})()""")
        chk(all(r['fin'] for r in R),'40 campañas del bot con todo prendido terminan')
        chk(not any(r['neg'] for r in R),'las raciones nunca quedan en negativo')
        print('   bot: paga %.1f raciones por campaña · se le van %.2f soldados · abre %.2f obstáculos'%(sum(r['paga'] for r in R)/40,sum(r['idos'] for r in R)/40,sum(r['obst'] for r in R)/40))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:4])
        await b.close()
asyncio.run(main())
