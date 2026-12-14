# 14-dic: campaña beta v0.7. Eventos con decisión y trato, la tienda del Intendente, y la pasiva y la orden especial de Sánchez.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t273_campana_eventos_intendente_heroe','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate
        sec='[Eventos]'
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P,o=[],R=Math.random;let a;CAMP.evento('mochila');o.push(P.ev);a=P.rac;CAMP.resolverEv(0);o.push(P.rac-a,P.ev);"
          "CAMP.evento('mochila');a=[P.hoy,P.plantel.length];Math.random=()=>0;try{CAMP.resolverEv(1)}finally{Math.random=R}o.push(P.hoy-a[0],P.plantel.length-a[1]);"
          "CAMP.evento('mochila');a=[P.hoy,P.plantel.length];Math.random=()=>.9;try{CAMP.resolverEv(1)}finally{Math.random=R}o.push(P.hoy-a[0],P.plantel.length-a[1]);return o})()")
        chk(r==['mochila',2,None,1,1,1,0],'La mochila: te llevas la comida (+2 raciones), o gastas una parada buscando al dueño y a veces se une un recluta '+str(r))
        r=await ev("(()=>{const P=CAMP.P,o=[];P.salud=10;CAMP.evento('alambre');CAMP.resolverEv(0);o.push(P.salud);const h=P.hoy;CAMP.evento('alambre');CAMP.resolverEv(1);o.push(P.salud,P.hoy-h);return o})()")
        chk(r==[8,8,1],'El alambre: lo cruzas (−2 de salud) o lo rodeas (gastas una parada) '+str(r))
        r=await ev("(()=>{const P=CAMP.P,o=[];P.legado=[];P.amu=[];let n=P.mazo.length;CAMP.evento('trato');CAMP.resolverEv(0);o.push(n-P.mazo.length,P.legado.length);P.legado=[];P.salud=3;const v=P.plantel.filter(s=>!s.caido).length;CAMP.evento('trato');CAMP.resolverEv(1);o.push(v-P.plantel.filter(s=>!s.caido).length,P.legado.length,P.salud===P.saludMax);P.legado=[];n=P.mazo.length;CAMP.evento('trato');CAMP.resolverEv(2);o.push(n-P.mazo.length,P.legado.length);return o})()")
        chk(r==[1,1,1,1,True,0,0],'El trato: das una carta por un amuleto · das un nombre por un amuleto y toda tu salud · o apagas la radio '+str(r))
        r=await ev("(()=>{CAMP.nueva();CAMP.salir();const P=CAMP.P;let t=0;for(let i=0;i<60;i++){CAMP.evento();if(P.ev==='trato')t++;CAMP.resolverEv(P.ev==='trato'?2:0)}return t})()")
        chk(r==1,'el trato sale una sola vez por mapa '+str(r))
        sec='[Intendente]'
        r=await ev("(()=>{CAMP.nueva();const P=CAMP.P,o=[];CAMP.surtir();P.rac=20;let n=P.mazo.length;o.push(CAMP.comprar('carta'),P.mazo.length-n,20-P.rac,CAMP.comprar('carta'));const mj=P.tienda.mj;o.push(CAMP.comprar('mejora'),!!CAMP.CARTAS[P.mazo[mj[0]]].mej,20-P.rac);n=P.mazo.length;o.push(CAMP.comprar('quitar',0),n-P.mazo.length,20-P.rac);CAMP.surtir();P.rac=2;o.push(CAMP.comprar('carta'),P.rac);return o})()")
        chk(r==[True,1,4,False,True,True,9,True,1,12,False,2],'una carta por 4 raciones, mejorar una por 5, quitar una por 3; cada cosa una vez por visita y solo si te alcanza '+str(r))
        sec='[Sánchez]'
        await ev("arma([['Caminante'],['Caminante','Caminante']],{2:0,1:1},{sinBeng:1,pasiva:1,cl:{1:'ametrallador'}})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=CAMP.C.grupos[0][0],o=[];o.push(await pega(2,z));C.muni=0;await carta('mun10');await carta('mun10');o.push(!!C.bono3);await carta('mun10');o.push(!!C.bono3);C.muni=200;C.mando=3;un(1).usado=false;await CAMP.atacar(un(1),C.grupos[1][0]);o.push(!!C.bono3);o.push(await pega(2,z),!!C.bono3,await pega(2,z));return o})()")
        chk(r==[7,False,True,True,9,False,7],'pasiva: cada 3 cartas, el siguiente ataque a un solo zombi hace +2 (7 → 9); un ataque de área no lo gasta '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0,5:2})")
        r=await ev("(async()=>{const C=CAMP.C,o=[CAMP.amenazas().heroe];o.push(CAMP.ordenEspecial(),CAMP.amenazas().heroe,un(3).blind,CAMP.ordenEspecial());const d=await ronda(0);o.push(d.h||0,CAMP.amenazas().heroe,un(3).blind);return o})()")
        chk(r==[2,True,0,1,False,0,2,0],'¡Aguanten!: esta ronda frenan a 3 por agrupación y todos ganan Blindaje 1; una vez por pelea '+str(r))
        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(let i=0;i<10;i++){CAMP.turbo=true;CAMP.T.puesto=1;CAMP.T.pasiva=1;CAMP.T.frena=2;CAMP.nueva();const x=await CAMP.auto(1500);o.push(x.fin)}return o})()")
        chk('mapa1' in r,'10 campañas del bot completas con eventos y órdenes '+str(r))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
