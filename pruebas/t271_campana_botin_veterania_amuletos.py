# 14-dic: campaña beta v0.6. Botín 1 de 3 tras cada pelea (con mejoras de carta), veteranía (rasgo, pasiva de clase, apodo)
# y amuletos con cupo de 3 (los de élite y «lo que dejan» los caídos). Una comprobación por cada cosa que dice su texto.
# ids: 1 Miller (señalero D), 2 Kaminski (tirador D), 3 Dupree (escopetero E), 4 Luján (camillero D), 5 El Viejo (zapador C)
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA="""window.arma=async(grupos,form,o)=>{o=o||{};CAMP.turbo=true;CAMP.T.frena=o.frena==null?2:o.frena;CAMP.T.puesto=o.puesto?1:0;CAMP.T.pasiva=o.pasiva?1:0;CAMP.T.grave=o.grave?1:0;CAMP.nueva();CAMP.salir();const P=CAMP.P,S=id=>P.plantel.find(s=>s.id==id);
 for(const id in (o.cl||{}))S(id).cl=o.cl[id];for(const id in (o.rg||{}))S(id).rg=o.rg[id];for(const id in (o.pas||{}))S(id).pas=o.pas[id];for(const id in (o.ras||{}))S(id).ras=o.ras[id];
 P.plantel.forEach(s=>{s.hp=s.hpMax=o.hp||30});P.amu=(o.amu||[]).slice();
 await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),o.tipo||'combate',false);const C=CAMP.C;
 if(grupos){C.olas=[grupos.map(g=>g.map(n=>CAMP.zom(n,false))),o.ola2?[o.ola2.map(n=>CAMP.zom(n,false))]:[]];C.grupos=C.olas[0];C.todos=[]}
 for(const k in C.form)delete C.form[k];Object.assign(C.form,form);C.orden=o.orden||Object.keys(form).map(Number);if(o.mazo)C.mazo=o.mazo.slice();await CAMP.empezar();
 if(!o.poco)while(C.cola.length)await CAMP.entra(C.cola.shift());
 if(o.sinBeng)C.grupos.flat().forEach(z=>z.prov=0);
 if(o.muni!=null)C.muni=o.muni;else if(!o.natural)C.muni=200;C.mando=3;if(!o.natural)C.mano=[];return true};
window.hp=()=>Object.fromEntries(CAMP.P.plantel.map(s=>[s.id,s.hp]));
window.ronda=async(rnd)=>{const a=hp(),h=CAMP.P.salud,R=Math.random;if(rnd!=null)Math.random=()=>rnd;try{await CAMP.finRonda()}finally{Math.random=R}
 const b=hp(),d={};for(const k in a)if(a[k]!==b[k])d[k]=a[k]-b[k];if(CAMP.P.salud!==h)d.h=h-CAMP.P.salud;return d};
window.un=id=>CAMP.C.mesa.find(u=>u.s.id===id);window.zs=()=>CAMP.vivos();window.zn=n=>CAMP.vivos().find(z=>z.n===n);
window.gordo=()=>CAMP.vivos().forEach(z=>{z.hp=z.max=60});
window.pega=async(id,z,rep)=>{const C=CAMP.C,h=z.hp,m=C.mando,mu=C.muni;const ok=await CAMP.atacar(un(id),z,rep);return [h-z.hp,m-C.mando,mu-C.muni,ok]};
window.carta=async(k,obj)=>{const C=CAMP.C;C.mano=[k];const m=C.mando,mu=C.muni;await CAMP.jugarCarta(0,obj);return {queda:C.mano.filter(x=>x===k).length,mano:C.mano.length,mando:m-C.mando,muni:C.muni-mu,desc:C.desc.includes(k)}};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate

        # ================= BOTÍN =================
        sec='[Botín]'
        await ev("arma([['Caminante']],{3:0})")
        r=await ev("(async()=>{const P=CAMP.P;await CAMP.golpe(zs()[0],99,'bala');CAMP.C.ola=CAMP.C.olas.length;await CAMP.ganar();const b=P.premio.botin;return [CAMP.fase,b.map(o=>o.t),b[1].t==='mejora'&&!!CAMP.CARTAS[P.mazo[b[1].i]+'+'+b[1].m]]})()")
        chk(r[0]=='premio' and r[1][0]=='carta' and r[1][1]=='mejora' and r[1][2] in('rac','vendas') and r[2],'al ganar eliges 1 de 3: carta nueva, mejora para una carta tuya, o provisiones '+str(r[1]))
        r=await ev("(()=>{const P=CAMP.P,b=P.premio.botin,k0=P.mazo[b[1].i],n0=P.mazo.length;CAMP.tomarBotin(1);return [P.mazo[b[1].i]===k0+'+'+b[1].m,P.mazo.length-n0,P.premio.botin,!!CAMP.CARTAS[P.mazo[b[1].i]].mej]})()")
        chk(r==[True,0,None,True],'la mejora cambia esa carta de tu baraja por su versión mejorada, sin sumar cartas '+str(r))
        r=await ev("(()=>{const P=CAMP.P,o=[];P.premio={botin:[{t:'carta',k:'sacos'},{t:'rac',v:3},{t:'vendas'}]};let n=P.mazo.length;CAMP.tomarBotin(0);o.push(P.mazo.length-n);P.premio={botin:[{t:'carta',k:'sacos'},{t:'rac',v:3},{t:'vendas'}]};let r0=P.rac;CAMP.tomarBotin(1);o.push(P.rac-r0);P.premio={botin:[{t:'carta',k:'sacos'},{t:'rac',v:3},{t:'vendas'}]};P.salud=5;P.plantel.forEach(s=>s.hp=10);CAMP.tomarBotin(2);o.push(P.salud,P.plantel[0].hp);return o})()")
        chk(r==[1,3,8,12],'carta: +1 a la baraja · provisiones: +3 raciones · vendas: tú +3 y cada soldado +2 '+str(r))
        await ev("arma(null,{1:0,3:1},{tipo:'elite'})");r=await ev("(()=>{const b=CAMP.armarBotin('elite');return !!CAMP.CARTAS[b[0].k].mej})()")
        chk(r,'en élite, la carta nueva ya viene mejorada')
        sec='[Mejoras de carta]'
        await ev("arma([['Soldado infectado','Artillero blindado']],{3:0},{sinBeng:1})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=zn('Soldado infectado'),a=zn('Artillero blindado'),o=[];let h=z.hp;let s=await carta('garand+cal',{z});o.push(h-z.hp,s.muni);h=z.hp;s=await carta('garand+lig',{z});o.push(h-z.hp,s.muni);s=await carta('garand+inc',{z});o.push(z.quema);h=a.hp;s=await carta('garand+perf',{z:a});o.push(h-a.hp);return o})()")
        chk(r==[6,-10,4,0,2,4],'Garand: Calibrada 6 de daño · Ligera sin munición · Incendiaria deja ardiendo 2 · Perforante le entra completa al Artillero '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P,o=[];C.mazo=['sacos','sacos','sacos'];C.desc=[];let s=await carta('mun10+llena');o.push(s.muni);s=await carta('mun10+emp');o.push(s.muni,s.mano);C.mando=3;s=await carta('cubierto+agil');o.push(s.mano,s.mando);C.mando=3;s=await carta('cubierto+parq');o.push(s.muni);C.heroCob=0;s=await carta('sacos+atr');o.push(C.heroCob);un(3).s.hp=10;s=await carta('botiquin+doble',{u:un(3)});o.push(un(3).s.hp);un(3).s.hp=10;P.inf=4;s=await carta('botiquin+est',{u:un(3)});o.push(un(3).s.hp,P.inf);return o})()")
        chk(r==[20,10,1,1,1,10,5,17,15,3],'Caja llena +20 · Bien empacada roba 1 · Ágil roba 1 · Con parque +10 · Atrincherada Cobertura +2 · Dosis doble cura 7 · Estabilizadora −1 de infección '+str(r))

        # ================= VETERANÍA =================
        sec='[Veteranía]'
        r=await ev("(()=>{CAMP.nueva();const P=CAMP.P,s=P.plantel[1],n=[],o=[];s.pel=1;CAMP.veterania(s,n);o.push(!!s.ras,(P.asc||[]).length);s.pel=2;CAMP.veterania(s,n);o.push(!!CAMP.RASGOS[s.ras],(P.asc||[]).length);s.pel=3;CAMP.veterania(s,n);o.push((P.asc||[]).includes(s.id));CAMP.elegirPasiva(s.id,1);o.push(s.pas,(P.asc||[]).length);const h=s.hpMax;s.pel=5;CAMP.veterania(s,n);o.push(!!s.apo,s.hpMax-h,n.map(x=>x[1]).join());return o})()")
        chk(r==[False,0,True,0,True,'cazalideres',0,True,1,'ras,apo'],'a las 2 peleas gana un rasgo, a las 3 eliges su pasiva, a las 5 apodo y +1 de vida '+str(r))
        r=await ev("(()=>{CAMP.nueva();const P=CAMP.P,cam=P.plantel[3],set=new Set();for(let i=0;i<60;i++){cam.ras=null;cam.pel=2;CAMP.veterania(cam,[]);set.add(cam.ras)}return [...set].sort()})()")
        chk('sangre' not in r and 'rematador' not in r and len(r)>=2,'los rasgos de daño no le tocan a quien no pega de un golpe (camillero) '+str(r))
        sec='[Rasgos]'
        await ev("arma([['Caminante','Caminante','Caminante'],['Caminante']],{2:0},{ras:{2:'sangre'}})");r=await ev("(async()=>{gordo();const C=CAMP.C;const a=await pega(2,C.grupos[0][0]);un(2).usado=false;C.mando=3;const b=await pega(2,C.grupos[1][0]);return [a[0],b[0]]})()")
        chk(r==[9,7],'Sangre fría: +2 contra agrupaciones de 3 o más '+str(r))
        await ev("arma([['Caminante']],{2:0},{ras:{2:'rematador'}})");r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0];const a=await pega(2,z);un(2).usado=false;C.mando=3;const b=await pega(2,z);return [a[0],b[0]]})()")
        chk(r==[7,10],'Rematador: +3 a los zombis heridos '+str(r))
        await ev("arma([['Caminante']],{2:0,3:1},{ras:{2:'camarada',3:'parque'},natural:1,poco:1})");r=await ev("[CAMP.C.mano.length,CAMP.C.muni]")
        chk(r==[6,10],'Buen camarada: al entrar robas 1 · Parque propio: al entrar +10 de munición '+str(r))
        await ev("arma([['Caminante']],{2:0},{ras:{2:'suertudo'}})");r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0],R=Math.random,o=[];Math.random=()=>0;try{o.push((await pega(2,z))[1])}finally{Math.random=R}un(2).usado=false;Math.random=()=>.9;try{o.push((await pega(2,z))[1])}finally{Math.random=R}return o})()")
        chk(r==[0,1],'Suertudo: a veces su orden no gasta Mando '+str(r))
        sec='[Pasivas]'
        await ev("arma([['Soldado infectado','Soldado infectado','Caminante']],{1:0},{pas:{1:'humo'}})");r=await ev("(async()=>{const a=CAMP.amenazas().m[1].d;const d=await ronda(0);return [a,d]})()")
        chk(r[0]==0 and r[1]=={},'Señalero · Humo rojo: los que jala pegan 1 menos (3 y 3 y 2 contra Blindaje 2 → nada) '+str(r))
        await ev("arma([['Soldado infectado']],{1:0,2:3},{pas:{1:'marcar'},sinBeng:1})");r=await ev("(async()=>{gordo();const z=zs()[0];const a=await pega(1,z);const m=z.marca;const b=await pega(2,z);return [a[0],m,b[0],z.marca||0]})()")
        chk(r==[2,1,10,0],'Señalero · Marcar: su disparo marca y el siguiente ataque hace +3 (7 → 10), una vez '+str(r))
        await ev("arma([['Caminante']],{2:0,5:1},{pas:{2:'respira'}})");r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0];const a=await pega(2,z);await CAMP.finRonda();const b=await pega(2,z);await CAMP.finRonda();await CAMP.finRonda();const c=await pega(2,z);return [a[0],b[0],c[0]]})()")
        chk(r==[7,7,10],'Tirador · Respira y dispara: +3 solo si la ronda pasada no actuó '+str(r))
        await ev("(async()=>{for(let i=0;i<60;i++){await arma(null,{2:0,5:1},{tipo:'elite',pas:{2:'cazalideres'}});if(zs().some(z=>z.n==='El Remendado'))break}})()");r=await ev("(async()=>{gordo();zs().filter(z=>!z.elite).forEach(z=>{z.n='Caminante';z.cad=null});const C=CAMP.C,e=zs().find(z=>z.elite),n=zs().find(z=>!z.elite);const a=await pega(2,e);un(2).usado=false;C.mando=3;const b=await pega(2,n);return [a[0],b[0]]})()")
        chk(r==[14,7],'Tirador · Cazalíderes: daño doble a élites '+str(r))
        await ev("arma([['Caminante','Caminante','Rezagado']],{3:3},{cl:{3:'granadero'},pas:{3:'bolsa'}})");r=await ev("un(3).gran");chk(r==3,'Granadero · Bolsa extra: 3 granadas')
        await ev("arma([['Soldado infectado','Soldado infectado','Rezagado']],{3:3},{cl:{3:'granadero'},pas:{3:'metralla'}})");r=await ev("(async()=>{const g=CAMP.C.grupos[0].slice(),h=g.map(z=>z.hp);await CAMP.atacar(un(3),g[0]);return g.map((z,i)=>h[i]-z.hp)})()")
        chk(r[0]==6 and r[1]==6,'Granadero · Metralla: si la granada mata a uno (el Rezagado), los demás reciben 2 más (4 → 6) '+str(r))
        await ev("arma([['Soldado infectado','Caminante']],{3:0},{cl:{3:'lanzallamas'},pas:{3:'tierra'}})");r=await ev("(async()=>{gordo();await CAMP.atacar(un(3),zs()[0]);return zs().map(z=>z.quema)})()");chk(r==[3,3],'Lanzallamas · Tierra quemada: arde 3 rondas '+str(r))
        await ev("arma([['Soldado infectado','Caminante']],{3:3},{cl:{3:'lanzallamas'},pas:{3:'boquilla'}})");r=await ev("(async()=>{gordo();const g=CAMP.C.grupos[0];const ok=await CAMP.atacar(un(3),g[0]);return [ok,g.map(z=>60-z.hp)]})()")
        chk(r==[True,[2,0]],'Lanzallamas · Boquilla larga: ataca desde atrás, a uno solo '+str(r))
        await ev("arma([['Caminante'],['Caminante']],{3:0,5:1},{pas:{3:'quemarropa'}})");r=await ev("(async()=>{gordo();const C=CAMP.C;const a=await pega(3,C.grupos[0][0]);un(3).usado=false;C.mando=3;const b=await pega(3,C.grupos[1][0]);return [a[0],b[0]]})()")
        chk(r==[7,5],'Escopetero · A quemarropa: +2 contra la agrupación de su sector '+str(r))
        await ev("arma([['Rezagado','Rezagado','Rezagado','Caminante']],{3:0},{pas:{3:'corredera'}})");r=await ev("(async()=>{const C=CAMP.C,g=C.grupos[0];const a=await pega(3,g[0]);const u1=un(3).usado;const b=await pega(3,g[1]);const u2=un(3).usado;return [a[1],u1,b[1],b[3],u2]})()")
        chk(r==[1,False,0,True,True],'Escopetero · Corredera rápida: si mata dispara otra vez gratis, una sola vez por ronda '+str(r))
        await ev("arma([['Soldado infectado','Soldado infectado']],{1:0},{cl:{1:'ametrallador'},pas:{1:'cinta'},frena:0})");r=await ev("(async()=>{gordo();const m0=CAMP.C.muni;await CAMP.atacar(un(1),zs()[0]);const d=await ronda(0);return [d,m0-CAMP.C.muni]})()")
        chk(r[0]=={'1':2} and r[1]==20,'Ametrallador · Cinta larga: los que hiere pegan 2 menos (3 → 1 cada uno) '+str(r))
        await ev("arma([['Soldado infectado']],{1:0},{cl:{1:'ametrallador'},pas:{1:'rafaga'}})");r=await ev("(async()=>{gordo();return (await pega(1,zs()[0]))[2]})()");chk(r==10,'Ametrallador · Ráfaga corta: gasta 10 de munición '+str(r))
        await ev("arma([['Perro infectado','Caminante']],{5:0},{pas:{5:'mina'}})");r=await ev("(async()=>{const a=un(5).mina;const d=await ronda(0);return [a,zs().map(z=>z.n),d,un(5).mina]})()")
        chk(r[0]==1 and r[1]==['Caminante'] and r[2]=={'5':1} and r[3]==0,'Zapador · Mina: el primer zombi que lo ataca recibe 5 (el Perro muere sin pegar) '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{5:0},{pas:{5:'muro'}})");a=await ev("CAMP.amenazas().heroe")
        await ev("arma([['Caminante','Caminante','Caminante','Caminante']],{5:0},{pas:{5:'muro'}})");b2=await ev("CAMP.amenazas().heroe")
        chk([a,b2]==[0,2],'Zapador · Muro: frena a 3 de su agrupación; el cuarto sí se cuela '+str([a,b2]))
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0,4:4},{pas:{4:'morfina'},hp:4})");r=await ev("(async()=>{const d=await ronda(0);const a=un(3)?un(3).s.hp:0;un(3).s.hp=2;await ronda(0);return [a,CAMP.P.plantel[2].caido>0]})()")
        chk(r==[1,True],'Camillero · Morfina: una vez por pelea, el que iba a caer se queda en 1; la segunda ya no '+str(r))
        await ev("arma([['Caminante']],{4:4,3:0},{pas:{4:'manos'}})");r=await ev("(()=>{un(3).s.hp=10;CAMP.curar(un(4),un(3));return un(3).s.hp})()");chk(r==15,'Camillero · Manos firmes: cura 5 '+str(r))

        # ================= AMULETOS =================
        sec='[Amuletos]'
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0,5:1},{hp:3,frena:0})")
        r=await ev("(async()=>{const P=CAMP.P;await ronda(0);const l=(P.legado||[]).map(o=>o.k);CAMP.tomarAmu(null);return [l,P.amu.slice(),(P.legado||[]).length]})()")
        chk(r[0]==['cartuchos'] and r[1]==['cartuchos'] and r[2]==0,'cuando un soldado cae deja su objeto (el Escopetero, los cartuchos rojos) y lo puedes guardar '+str(r))
        r=await ev("(()=>{const P=CAMP.P;P.amu=['reloj','oro','foto'];P.legado=[{k:'mira',nom:'X'}];CAMP.tomarAmu(null);const a=P.amu.slice();P.legado=[{k:'mira',nom:'X'}];CAMP.tomarAmu(1);const b=P.amu.slice();P.legado=[{k:'pala',nom:'Y'}];CAMP.dejarAmu();return [a,b,P.legado.length,P.amu.length]})()")
        chk(r[0]==['reloj','oro','foto'] and r[1]==['reloj','foto','mira'] and r[2:]==[0,3],'solo caben 3: para guardar el cuarto hay que soltar uno; también puedes dejarlo '+str(r))
        await ev("arma(null,{1:0,3:1},{tipo:'elite'})");r=await ev("(async()=>{const P=CAMP.P,C=CAMP.C;C.grupos=[];C.ola=C.olas.length;await CAMP.ganar();return [(P.legado||[]).length,(P.legado||[{}])[0].elite,!CAMP.AMU[(P.legado||[{}])[0].k].de]})()")
        chk(r==[1,1,True],'ganar a un élite suelta un amuleto general '+str(r))
        await ev("arma([['Caminante']],{3:0},{amu:['reloj'],ola2:['Caminante']})");r=await ev("(async()=>{const C=CAMP.C,o=[];for(let i=0;i<4;i++){await CAMP.finRonda();o.push([C.ronda,C.ola])}return o})()")
        chk(r[2]==[4,1] and r[3]==[5,2],'El reloj: la segunda oleada llega una ronda más tarde (ronda 5 en vez de 4) '+str(r))
        await ev("arma([['Caminante']],{3:0},{amu:['baraja','cartuchos'],natural:1,poco:1})");r=await ev("[CAMP.C.mano.length,CAMP.C.muni]");chk(r==[7,10],'La baraja: 2 cartas más en la ronda 1 · Los cartuchos rojos: +10 de munición al empezar '+str(r))
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0},{amu:['rosario'],hp:4,frena:0})");r=await ev("(async()=>{await ronda(0);return CAMP.P.plantel[2].hp})()");chk(r==1,'El rosario: el que iba a caer se queda en 1 '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0},{amu:['foto']})");r=await ev("(async()=>{const a=await ronda(0);const b=await ronda(0);return [a.h||0,b.h||0]})()");chk(r==[0,2],'La foto: el primer golpe que se te cuela en la pelea no te hace daño; el segundo sí '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0},{amu:['eslabon']})");r=await ev("(async()=>{const a=CAMP.amenazas().heroe;await ronda(0);return [a,CAMP.amenazas().heroe]})()");chk(r==[0,2],'El eslabón: en la ronda 1 nadie se te cuela; en la 2 ya sí '+str(r))
        await ev("arma([['Caminante']],{3:1},{amu:['pala','oro','brazalete']})");r=await ev("(async()=>{const P=CAMP.P,C=CAMP.C;const d=await ronda(0);P.plantel.forEach(s=>s.hp=10);const r0=P.rac;C.grupos=[];C.ola=C.olas.length;await CAMP.ganar();return [d,P.rac-r0,P.plantel[0].hp]})()")
        chk(r[0]=={'3':1} and r[1]==3 and r[2]==11,'Su pala: Blindaje 1 al del frente centro · Diente de oro: +1 ración por pelea · Su brazalete: cura 1 a todos al ganar '+str(r))
        await ev("arma([['Soldado infectado','Artillero blindado','Caminante','Caminante','Perro infectado','Rezagado']],{1:0,3:3},{amu:['armonica','mira','anilla','mechero','casquillo'],cl:{3:'granadero'}})")
        r=await ev("(async()=>{const C=CAMP.C,o=[zs().filter(z=>z.prov>0).length];gordo();const z=zn('Soldado infectado');C.muni=100;let h=z.hp;await carta('garand',{z});o.push(h-z.hp);h=z.hp;await CAMP.golpe(z,4,'expl');o.push(h-z.hp);z.quema=1;h=z.hp;await CAMP.finRonda();o.push(h-z.hp);const R=Math.random,m=C.muni;Math.random=()=>0;try{await CAMP.golpe(zn('Rezagado'),99,'bala')}finally{Math.random=R}o.push(C.muni-m);return o})()")
        chk(r==[4,6,5,3,10],'La armónica: la bengala jala a 4 en vez de 3 · La mira: Garand +2 · La anilla: explosiones +1 · El mechero: arder hace 3 · El casquillo: +10 de munición '+str(r))

        # ================= EL BOT JUEGA CAMPAÑAS COMPLETAS =================
        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(let i=0;i<8;i++){CAMP.turbo=true;CAMP.nueva();const x=await CAMP.auto(1400);const P=CAMP.P;o.push([x.fin,P.mazo.filter(k=>CAMP.CARTAS[k].mej).length,P.plantel.filter(s=>s.ras).length,P.plantel.filter(s=>s.pas).length,(P.amu||[]).length,P.mazo.every(k=>!!CAMP.CARTAS[k])])}return o})()")
        chk(all(x[5] for x in r) and any(x[1]>0 for x in r) and any(x[2]>0 for x in r) and any(x[3]>0 for x in r),'8 campañas del bot sin errores: toma mejoras, sus soldados ganan rasgos y pasivas '+str([x[:5] for x in r]))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
