# 14-dic: AUDITORÍA de la beta de campaña. Una comprobación por cada cosa que dice una carta, una clase o un zombi:
# ataques y habilidades de los 8 soldados, las 10 cartas, las reacciones de los 13 zombis, El Remendado, Mammon,
# y todas las formas en que el héroe recibe daño (regla nueva «te rebasan»: de cada agrupación se frena a T.frena zombis).
# ids del pelotón inicial: 1 Miller (señalero D), 2 Kaminski (tirador D), 3 Dupree (escopetero E), 4 Luján (camillero D), 5 El Viejo (zapador C)
# puestos: 0 frente izq, 1 frente centro, 2 frente der, 3 retaguardia izq, 4 retaguardia der
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA="""window.arma=async(grupos,form,o)=>{o=o||{};CAMP.turbo=true;CAMP.T.frena=o.frena==null?2:o.frena;CAMP.T.puesto=o.puesto?1:0;CAMP.T.pasiva=o.pasiva?1:0;CAMP.T.grave=o.grave?1:0;CAMP.nueva();CAMP.salir();const P=CAMP.P;
 for(const id in (o.cl||{}))P.plantel.find(s=>s.id==id).cl=o.cl[id];for(const id in (o.rg||{}))P.plantel.find(s=>s.id==id).rg=o.rg[id];
 P.plantel.forEach(s=>{s.hp=s.hpMax=o.hp||30});
 await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),o.tipo||'combate',!!o.noche);const C=CAMP.C;
 if(grupos){C.olas=[grupos.map(g=>g.map(n=>CAMP.zom(n,!!o.noche))),[]];C.grupos=C.olas[0];C.todos=[]}
 for(const k in C.form)delete C.form[k];Object.assign(C.form,form);C.orden=o.orden||Object.keys(form).map(Number);await CAMP.empezar();
 if(!o.poco)while(C.cola.length)await CAMP.entra(C.cola.shift());
 if(o.sinBeng){C.grupos.flat().forEach(z=>z.prov=0)}
 C.muni=o.muni==null?200:o.muni;C.mando=o.mando==null?3:o.mando;C.mano=o.mano||[];return true};
window.hp=()=>Object.fromEntries(CAMP.P.plantel.map(s=>[s.id,s.hp]));
window.ronda=async(rnd)=>{const a=hp(),h=CAMP.P.salud,R=Math.random;if(rnd!=null)Math.random=()=>rnd;try{await CAMP.finRonda()}finally{Math.random=R}
 const b=hp(),d={};for(const k in a)if(a[k]!==b[k])d[k]=a[k]-b[k];if(CAMP.P.salud!==h)d.h=h-CAMP.P.salud;return d};
window.un=id=>CAMP.C.mesa.find(u=>u.s.id===id);window.zs=()=>CAMP.vivos();window.zn=n=>CAMP.vivos().find(z=>z.n===n);
window.gordo=()=>CAMP.vivos().forEach(z=>{z.hp=z.max=60});
window.carta=async(k,obj)=>{const C=CAMP.C;C.mano=[k];const m=C.mando,mu=C.muni;await CAMP.jugarCarta(0,obj);return {queda:C.mano.length,mando:m-C.mando,muni:C.muni-mu,desc:C.desc.includes(k),msg:C.msg}};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate

        # ================= SOLDADOS =================
        sec='[Señalero]'
        await ev("arma([['Caminante','Rezagado','Soldado infectado'],['Caminante','Perro infectado']],{1:0})")
        r=await ev("(()=>{const C=CAMP.C,pv=zs().filter(z=>z.prov>0);return {n:pv.map(z=>z.n),junta:C.grupos[C.grupos.length-1].every(z=>z.prov>0)&&C.grupos[C.grupos.length-1].length===pv.length,cd:un(1).cd,fijo:un(1).fijo,rez:zn('Rezagado').prov}})()")
        chk(len(r['n'])==3 and 'Soldado infectado' in r['n'] and 'Rezagado' not in r['n'],'al entrar la bengala jala a 3, los que más pegan, y nunca al Rezagado '+str(r['n']))
        chk(r['junta'],'los 3 forman una agrupación nueva');chk(r['fijo']==2,'Blindaje 2 fijo');chk(r['cd']==2,'la bengala queda en espera 2 rondas')
        esp=await ev("zs().filter(z=>z.prov>0).reduce((a,z)=>a+Math.max(0,z.atq-2),0)+zs().filter(z=>!z.prov).reduce((a,z)=>a+Math.max(0,z.atq-2),0)")
        r=await ev("ronda(0)");chk(r=={'1':esp} or (esp==0 and r=={}),'los provocados le pegan a él y su blindaje les quita 2 a cada uno; a ti no te toca nada '+str(r)+' esperado '+str(esp))
        r=await ev("({p:zs().filter(z=>z.prov>0).length,cd:un(1).cd})");chk(r['p']==0 and r['cd']==1,'la provocación dura un turno enemigo y la espera baja 1 por ronda '+str(r))
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0],a=[z.hp,C.muni,C.mando];await CAMP.atacar(un(1),z);return [a[0]-z.hp,a[1]-C.muni,a[2]-C.mando]})()")
        chk(r==[2,10,1],'pistola: 2 de bala, gasta 10 de munición y 1 de Mando '+str(r))

        sec='[Tirador]'
        await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:3})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,o=[un(2).oculto];const z=zs().find(z=>z.prov>0),h=z.hp,mu=C.muni;await CAMP.atacar(un(2),z);o.push(h-z.hp,mu-C.muni,un(2).oculto);un(2).usado=false;const y=zs().find(x=>x!==z);y.prov=0;await CAMP.atacar(un(2),y);o.push(un(2).oculto);return o})()")
        chk(r[0] is True,'entra oculto');chk(r[1]==7 and r[2]==20,'7 de bala, gasta 20 '+str(r[1:3]));chk(r[3] is True,'si le dispara a un provocado sigue oculto');chk(r[4] is False,'si le dispara a otro queda a la vista')
        await ev("arma([['Caminante']],{2:0},{rg:{2:'S'}})");r=await ev("(async()=>{gordo();const z=zs()[0],h=z.hp;await CAMP.atacar(un(2),z);return h-z.hp})()")
        chk(r==10,'rango S: +3 de daño (7 → 10) '+str(r))
        await ev("arma([['Caminante']],{2:0},{rg:{2:'E'}})");r=await ev("(async()=>{gordo();const z=zs()[0],h=z.hp;await CAMP.atacar(un(2),z);return h-z.hp})()")
        chk(r==6,'rango E: −1 de daño (7 → 6) '+str(r))

        sec='[Granadero]'
        await ev("arma([['Caminante','Caminante','Rezagado'],['Caminante']],{3:3},{cl:{3:'granadero'}})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,g=C.grupos[0],o=[],u=un(3);for(let i=0;i<3;i++){const h=g.map(z=>z.hp),h2=C.grupos[1][0].hp,mu=C.muni;u.usado=false;C.mando=3;const ok=await CAMP.atacar(u,g[0]);o.push([ok,g.map((z,j)=>h[j]-z.hp),h2-C.grupos[1][0].hp,mu-C.muni,u.gran])}return o})()")
        chk(r[0]==[True,[4,4,4],0,0,1],'granada: 4 de explosión a toda la agrupación y solo a esa, sin munición, desde atrás '+str(r[0]))
        chk(r[1][1]==[4,4,4] and r[1][4]==0,'lleva 2 granadas');chk(r[2]==[True,[1,0,0],0,10,0],'sin granadas: pistola a uno (2 de bala, −1 por rango E = 1), gasta 10 '+str(r[2]))

        sec='[Lanzallamas]'
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0},{cl:{3:'lanzallamas'},frena:0})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,g=C.grupos[0],mu=C.muni;await CAMP.atacar(un(3),g[0]);const o=[g.map(z=>60-z.hp),g.map(z=>z.quema),mu-C.muni];for(let i=0;i<3;i++){const h=g[0].hp;await CAMP.finRonda();o.push(h-g[0].hp)}return o})()")
        chk(r[0]==[2,2] and r[1]==[2,2] and r[2]==20,'2 de fuego a toda la agrupación, la deja ardiendo 2 rondas, gasta 20 '+str(r[:3]))
        chk(r[3:]==[2,2,0],'arder: 2 de daño al empezar el turno enemigo, dos rondas y se apaga '+str(r[3:]))
        await ev("arma([['Caminante']],{3:3},{cl:{3:'lanzallamas'}})");r=await ev("(async()=>{const C=CAMP.C;const ok=await CAMP.atacar(un(3),zs()[0]);return [ok,C.mando,C.muni]})()")
        chk(r==[False,3,200],'desde atrás no ataca y no gasta nada '+str(r))

        sec='[Escopetero]'
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,g=C.grupos[0],mu=C.muni;await CAMP.atacar(un(3),g[0]);const o=[60-g[0].hp,60-g[1].hp,mu-C.muni];un(3).usado=false;const h=g.map(z=>z.hp);await CAMP.atacar(un(3),g[0],true);o.push(g.map((z,j)=>h[j]-z.hp).sort());return o})()")
        chk(r[:3]==[5,0,10],'6 de bala a uno (−1 por rango E = 5), gasta 10 '+str(r[:3]));chk(r[3]==[2,3],'repartido: mitad y mitad entre dos (2 y 3) '+str(r[3]))

        sec='[Ametrallador]'
        await ev("arma([['Caminante','Soldado infectado'],['Caminante']],{1:0,3:1},{cl:{1:'ametrallador'},frena:0})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,g=C.grupos[0],mu=C.muni;await CAMP.atacar(un(1),g[0]);return [g.map(z=>60-z.hp),g.map(z=>z.supr),C.grupos[1][0].supr,mu-C.muni,g.map(z=>z.atq)]})()")
        chk(r[0]==[2,2] and r[3]==20,'ráfaga: 2 de bala a toda la agrupación, gasta 20 '+str(r));chk(r[1]==[1,1] and r[2]==0,'los que hiere quedan suprimidos, los demás no')
        d=await ev("ronda(0)");chk(d.get('1')==sum(r[4])-2,'suprimidos pegan 1 menos cada uno este turno '+str(d)+' atq '+str(r[4]))
        r2=await ev("CAMP.C.grupos[0].map(z=>z.supr)");chk(r2==[0,0],'la supresión se quita al acabar el turno')

        sec='[Zapador]'
        await ev("arma([['Caminante']],{5:0,3:1},{orden:[5,3]})");r=await ev("[un(5).fijo,un(3).fijo,un(5).sacos]")
        chk(r==[1,1,0],'Blindaje 1 para él y para el de al lado, aunque el zapador entre primero '+str(r))
        await ev("arma([['Caminante']],{5:0,3:2,2:4},{orden:[5,3,2]})");r=await ev("[un(5).fijo,un(3).fijo,un(2).fijo,un(5).sacos]")
        chk(r==[1,0,0,1],'sin nadie junto a él, guarda los sacos del vecino '+str(r))
        r=await ev("(()=>{CAMP.mover(un(3),1);const a=[un(3).fijo,un(5).sacos];CAMP.C.movio=false;CAMP.C.mando=3;CAMP.mover(un(2),3);return a.concat([un(2).fijo])})()")
        chk(r==[1,0,0],'se los pone al primero que queda junto a él, y solo a uno '+str(r))
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0],mu=C.muni;await CAMP.atacar(un(5),z);const o=[60-z.hp,mu-C.muni];un(5).usado=false;un(5).pos=4;o.push(await CAMP.atacar(un(5),z));return o})()")
        chk(r==[4,0,False],'pala: 3 de filo (+1 por rango C = 4), sin munición; desde atrás no alcanza '+str(r))

        sec='[Camillero]'
        await ev("arma([['Caminante']],{4:4,3:0})")
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P,o=[];un(3).s.hp=10;CAMP.curar(un(4),un(3));o.push(un(3).s.hp,C.mando,un(4).usado);un(4).usado=false;un(3).s.hp=29;CAMP.curar(un(4),un(3));o.push(un(3).s.hp);un(4).usado=false;C.mando=3;CAMP.curar(un(4),un(3));o.push(C.mando,un(4).usado);{const z=zs()[0],h=z.hp,mu=C.muni;const ok=await CAMP.atacar(un(4),z);o.push([ok!==false,h-z.hp,mu-C.muni,un(4).usado]);un(4).usado=false;C.mando=3}P.salud=5;CAMP.curarH(un(4));o.push(P.salud,C.mando);un(4).usado=false;P.salud=P.saludMax;CAMP.curarH(un(4));o.push(C.mando,un(4).usado);return o})()")
        chk(r[:3]==[13,2,True],'cura 3 a un compañero por 1 de Mando '+str(r[:3]));chk(r[3]==30,'no pasa de la salud máxima');chk(r[4:6]==[3,False],'a uno entero no lo cura ni gasta nada')
        chk(r[6][0] and r[6][1]>=1 and r[6][2]==10 and r[6][3],'si no cura, dispara su pistola: 2 de bala menos su rango, gasta 10 y usa su orden '+str(r[6]));chk(r[7:9]==[8,2],'te cura 3 a ti también '+str(r[7:9]));chk(r[9:]==[2,False],'si estás entero no gasta nada')
        r=await ev("(()=>{CAMP.nueva();CAMP.salir();const P=CAMP.P;P.plantel.forEach(s=>s.hp=1);P.salud=2;CAMP.regresar();const a=[P.plantel[0].hp,P.salud];CAMP.salir();P.plantel.forEach(s=>s.hp=1);P.plantel.find(s=>s.cl==='camillero').caido=1;CAMP.regresar();return a.concat([P.plantel[0].hp])})()")
        chk(r==[5,10,4],'al volver al búnker: tú +8; los soldados +3, y +1 más con el camillero vivo '+str(r))

        sec='[Órdenes]'
        await ev("arma([['Caminante']],{3:0})");r=await ev("(async()=>{const C=CAMP.C;CAMP.resguardar(un(3));const o=[un(3).blind,C.mando,un(3).usado];await CAMP.finRonda();o.push(un(3).blind,un(3).usado,C.mando);return o})()")
        chk(r==[2,2,True,0,False,3],'RESGUARDAR: Blindaje 2 esta ronda por 1 de Mando; la ronda nueva lo quita y devuelve el Mando '+str(r))

        # ================= CARTAS =================
        sec='[Cartas]'
        await ev("arma([['Soldado infectado','Artillero blindado']],{1:0,2:3,3:1,4:4,5:2},{sinBeng:1,muni:0})")
        r=await ev("carta('mun10')");r2=await ev("carta('mun20')");chk(r['muni']==10 and r2['muni']==20 and r['mando']==0 and r['desc'],'Munición x10 y x20: suman eso, sin Mando, y van al descarte '+str([r['muni'],r2['muni']]))
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=zn('Soldado infectado'),a=zn('Artillero blindado');C.muni=0;const s=await carta('garand',{z});C.muni=30;const h=z.hp,t=await carta('garand',{z});const h2=a.hp,v=await carta('garand',{z:a});return [s.queda,t.queda,h-z.hp,t.muni,t.mando,h2-a.hp]})()")
        chk(r[0]==1,'M1 Garand sin munición: no se juega');chk(r[1:5]==[0,4,-10,0],'M1 Garand: disparas tú, 4 de bala, 10 de munición, sin Mando '+str(r[1:5]));chk(r[5]==2,'y al Artillero blindado le entra 2 menos')
        r=await ev("(async()=>{gordo();const C=CAMP.C;C.muni=200;C.mando=3;un(3).pos=3;un(2).pos=1;const g=C.grupos[0],h=g.map(z=>z.hp);const s=await carta('todos',{z:g[0]});return [s.mando,C.mesa.map(u=>[u.s.id,u.usado]),h.reduce((a,x,i)=>a+x-g[i].hp,0),un(2).oculto]})()")
        us=dict(r[1]);chk(r[0]==2,'¡Todos a una!: cuesta 2 de Mando');chk(us[1] and us[2] and us[5] and not us[4] and not us[3],'atacan los que alcanzan (señalero, tirador, zapador); el camillero y el escopetero atrás no '+str(r[1]))
        chk(r[2]>0,'y hacen daño a esa agrupación: '+str(r[2]))
        await ev("arma([['Caminante']],{1:0,2:3,3:1,4:4,5:2},{sinBeng:1})")
        r=await ev("(async()=>{const C=CAMP.C,b0=C.mesa.map(u=>u.blind);const s=await carta('cubierto');return [s.mando,C.mesa.map(u=>u.blind)]})()");chk(r==[1,[2,2,2,2,2]],'¡A cubierto!: 1 de Mando, Blindaje 2 a todos '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;C.mando=3;const a=await carta('aliento',{u:un(3)});un(3).usado=true;const b=await carta('aliento',{u:un(3)});return [a.queda,a.mando,b.queda,b.mando,un(3).usado]})()")
        chk(r==[1,0,0,1,False],'Segundo aliento: solo sobre uno que ya actuó; 1 de Mando y vuelve a actuar '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P;un(3).s.hp=30;const n0=P.mazo.filter(k=>k==='botiquin').length;const a=await carta('botiquin',{u:un(3)});P.salud=P.saludMax;const b=await carta('botiquin',{h:1});un(3).s.hp=10;const c=await carta('botiquin',{u:un(3)});const n1=P.mazo.filter(k=>k==='botiquin').length;P.mazo.push('botiquin');P.salud=4;const d=await carta('botiquin',{h:1});return [a.queda,b.queda,c.queda,un(3).s.hp,n0-n1,c.desc,d.queda,P.salud]})()")
        chk(r[:2]==[1,1],'Botiquín: si el herido (o tú) está entero, no se gasta');chk(r[2:6]==[0,15,1,False],'cura 5 a un soldado y sale de tu baraja para siempre '+str(r[2:6]));chk(r[6:]==[0,9],'o te cura 5 a ti '+str(r[6:]))
        r=await ev("(async()=>{gordo();const C=CAMP.C,o=[];const a=await carta('trazadora',{u:un(5)});const b=await carta('trazadora',{u:un(4)});const c=await carta('trazadora',{u:un(2)});const d=await carta('trazadora',{u:un(2)});const z=zs()[0],h=z.hp;C.mando=3;await CAMP.atacar(un(2),z);return [a.queda,b.queda,c.queda,c.desc,d.queda,h-z.hp,un(2).traz]})()")
        chk(r[:2]==[1,1],'Munición trazadora: no se gasta en quien no dispara balas de un tiro (zapador, camillero)');chk(r[2:4]==[0,True] and r[5]==9,'al Tirador: +2 toda la pelea (7 → 9) '+str(r));chk(r[4]==1 and r[6]==2,'una por soldado: la segunda no se gasta')
        r=await ev("(async()=>{const C=CAMP.C,o=[];CAMP.C.heroCob=0;const s=await carta('sacos');o.push(s.queda,s.mando,C.heroCob);return o})()");chk(r==[0,0,3],'Sacos de arena: Cobertura 3 para ti, sin Mando '+str(r))
        await ev("arma([['Caminante','Caminante'],['Rezagado']],{1:0,3:1},{sinBeng:1})")
        r=await ev("(async()=>{const C=CAMP.C,u=un(1),o=[u.cd,u.usado];const s=await carta('bengala');o.push(s.queda,s.mando,zs().filter(z=>z.prov>0).length,u.usado);zs().forEach(z=>{if(z.n!=='Rezagado')z.hp=0});C.grupos=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length);u.cd=0;const t=await carta('bengala');o.push(t.queda,u.cd);return o})()")
        chk(r[:6]==[2,False,0,0,2,False],'Bengala de señales: la vuelve a prender aunque esté en espera, sin Mando y sin gastar su orden '+str(r[:6]));chk(r[6:]==[1,0],'si no hay a quién jalar (solo Rezagados), no se gasta '+str(r[6:]))
        await ev("arma([['Caminante']],{1:0},{poco:1})");r=await ev("CAMP.C.mano.length+CAMP.C.mazo.length+CAMP.C.desc.length")
        await ev("arma([['Caminante']],{1:0})");r=await ev("(async()=>{const C=CAMP.C;await CAMP.nuevaRonda();const a=[C.mano.length,C.mando];C.mano=['sacos','sacos','sacos','sacos','sacos'];const d0=C.desc.length;await CAMP.nuevaRonda();return a.concat([C.mano.length,C.desc.length-d0>=5||C.mazo.length>0,C.heroCob])})()")
        chk(r[:3]==[5,3,5] and r[3] and r[4]==0,'cada ronda: mano nueva de 5 (la anterior al descarte), 3 de Mando y tu Cobertura vuelve a 0 '+str(r))

        # ================= ZOMBIS =================
        sec='[Zombis]'
        await ev("arma([['Perro infectado']],{1:0,2:3},{cl:{1:'ametrallador'}})");a=await ev("(async()=>{await ronda(0.99);return un(2).oculto})()")
        await ev("arma([['Perro infectado']],{1:0,2:3},{cl:{1:'ametrallador'}})");b2=await ev("(async()=>{await ronda(0);return un(2).oculto})()")
        chk(a is False and b2 is True,'Perro: olfatea al oculto; con buena tirada lo descubre, con mala no '+str([a,b2]))
        o=[]
        for rnd in (0,0.99):
            await ev("arma([['Enfermera infectada']],{2:0})");o.append(await ev("(async()=>{const R=Math.random,P=CAMP.P,i=P.inf;Math.random=()=>%s;try{await CAMP.golpe(zs()[0],99,'bala')}finally{Math.random=R}return i-P.inf})()"%rnd))
        chk(o==[1,0],'Enfermera: a veces suelta suero al morir y te baja 1 la infección '+str(o))
        o=[]
        for tipo in ('expl','bala','fuego'):
            await ev("arma([['Portador','Rezagado']],{2:0})");o.append(await ev("(async()=>{await CAMP.golpe(zn('Portador'),99,'%s');return zs().filter(z=>z.n==='Caminante').map(z=>z.hp)})()"%tipo))
        chk(o==[[5,5],[],[]],'Portador: solo si muere por explosión salen 2 Caminantes (de 5) en su agrupación '+str(o))
        await ev("arma([['Tanquista infectado']],{2:0})");r=await ev("(async()=>{const z=zs()[0],a=[z.max,z.atq];await CAMP.golpe(z,99,'fuego');a.push(z.hp,z.max,z.atq,zs().length);await CAMP.golpe(z,99,'fuego');a.push(zs().length);return a})()")
        chk(r[2]==r[3]==round(r[0]*1.5+0.001) and r[4]==r[1]+1 and r[5]==1 and r[6]==0,'Tanquista: si muere por fuego se levanta una sola vez, con ×1.5 de vida y +1 de ataque '+str(r))
        await ev("arma([['Tanquista infectado']],{2:0})");r=await ev("(async()=>{await CAMP.golpe(zs()[0],99,'bala');return zs().length})()");chk(r==0,'Tanquista: por bala muere normal')
        await ev("arma([['Comando infectado'],['Caminante']],{1:0,3:1},{sinBeng:1})");r=await ev("(async()=>{un(1).blind=5;un(3).blind=5;const a=zn('Comando infectado').atq;const d=await ronda(0);return [a,d]})()")
        chk(r[1]=={'1':r[0]},'Comando: ignora el blindaje (al Caminante sí lo frena) '+str(r))
        await ev("arma([['Corneta','Caminante']],{1:0})");r=await ev("[zs().length,zs().filter(z=>z.prov>0).length,CAMP.C.grupos[CAMP.C.grupos.length-1].length]")
        chk(r==[3,2,3],'Corneta: si la bengala lo jala, llama a un Caminante de refuerzo a esa agrupación '+str(r))
        await ev("arma([['Artillero blindado']],{2:0})");r=await ev("(async()=>{gordo();const z=zs()[0],o=[];for(const [d,t] of [[5,'bala'],[1,'bala'],[5,'expl'],[5,'filo'],[5,'fuego']]){const h=z.hp;await CAMP.golpe(z,d,t);o.push(h-z.hp)}return o})()")
        chk(r==[3,0,5,5,5],'Artillero: las balas le hacen 2 menos (mínimo 0); explosión, filo y fuego entran completos '+str(r))
        await ev("arma([['Gaseado']],{1:0,2:3,4:4},{cl:{1:'ametrallador'}})");r=await ev("(async()=>{un(1).blind=9;un(4).blind=9;const d=await ronda(0.5);return [d,CAMP.blancos(zs()[0],0).map(u=>u.s.id).sort()]})()")
        chk(r[0]=={} and r[1]==[1,4],'Gaseado: le pega a cualquiera de las dos filas, no ve al oculto y el blindaje sí lo frena '+str(r))
        await ev("arma([['Caminante']],{2:0},{noche:1})");r=await ev("(()=>{const z=zs()[0],d=CAMP.zom('Caminante',false);return [z.atq-d.atq,z.max,Math.round(d.max*1.25)]})()")
        chk(r[0]==1 and r[1]==r[2],'de noche: +1 de ataque y +25 % de vida '+str(r))

        sec='[El Remendado]'
        await ev("(async()=>{for(let i=0;i<60;i++){await arma(null,{1:0,3:1},{tipo:'elite'});if(zs().some(z=>z.n==='El Remendado'))break}})()")
        r=await ev("(async()=>{const C=CAMP.C,e=zs().find(z=>z.elite),o=[e.n,e.max,e.atq,e.prov];zs().filter(z=>!z.elite).forEach(z=>{z.n='Caminante';z.cad=null});e.hp=10;const v=zs().find(z=>!z.elite);await CAMP.golpe(v,99,'bala');o.push(e.hp);e.hp=e.max-1;const w=zs().find(z=>!z.elite);if(w)await CAMP.golpe(w,99,'bala');o.push(e.hp===e.max);const r0=C.rac;return o})()")
        chk(r[0]=='El Remendado' and r[1]==24 and r[2]==4,'24 de vida y pega 4 '+str(r[:3]));chk(r[3]==0,'la bengala no lo jala');chk(r[4]==13,'se remienda 3 cada vez que muere otro zombi');chk(r[5],'sin pasar de su vida máxima')

        sec='[Mammon]'
        await ev("arma(null,{1:0,3:1,5:2,2:3,4:4},{tipo:'jefe'})")
        r=await ev("(async()=>{const C=CAMP.C,j=zs().find(z=>z.jefe),o=[j.n,j.max,j.atq,j.prov,C.mesa.filter(u=>u.pancho).length];CAMP.T.frena=0;await CAMP.finRonda();const p=C.mesa.filter(u=>u.pancho);o.push(p.length);const u=p[0];u.usado=false;u.pos=0;C.mesa.forEach(x=>{if(x!==u&&x.pos===0)x.pos=u.pos});gordo();const z=zs().find(z=>!z.jefe),h=z.hp,mu=C.muni;await CAMP.atacar(u,z);o.push(h-z.hp,mu-C.muni);u.pos=3;u.usado=false;o.push(await CAMP.atacar(u,z));const m=C.mando;CAMP.nombrar(u);o.push(u.pancho,m-C.mando);return o})()")
        chk(r[0].startswith('Mammon') and r[1]==48 and r[2]==3,'48 de vida y pega 3 '+str(r[:3]));chk(r[3]==0,'la bengala no lo jala');chk(r[4]==0 and r[5]==1,'en la ronda 1 no roba; desde la 2 roba un nombre por ronda '+str(r[4:6]))
        chk(r[6] in (1,2,3,4,5) and r[7]==0,'«Pancho» solo da culatazos: 2 de daño (más rango), sin munición '+str(r[6:8]));chk(r[8] is False,'y solo desde el frente');chk(r[9:]==[False,1],'decir su nombre cuesta 1 de Mando y lo recupera')
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P;const s=P.plantel[4];s.caido=P.mapa.n;s.hp=0;const j=zs().find(z=>z.jefe);j.hp=1;C.muni=50;await carta('garand',{z:j});return [P.fin,CAMP.fase,s.caido,s.hp]})()")
        chk(r==['mapa1','fin',0,1],'si Mammon cae, los demás huyen, ganas el mapa y los caídos regresan con 1 de vida '+str(r))

        # ================= EL HÉROE =================
        sec='[Héroe]'
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0})")
        r=await ev("(async()=>{const am=CAMP.amenazas(),g=CAMP.C.grupos[0];const d=await ronda(0);return [am.heroe,am.hn,Object.keys(am.cu).length,am.cu[g[2].id]||0,am.m[3].d,d]})()")
        chk(r[5]=={'3':4,'h':2},'TE REBASAN: agrupación de 3: tu soldado frena a 2 y el tercero te pega a ti '+str(r[5]));chk(r[:5]==[2,1,1,1,4],'y la vista previa lo avisaba: tú −2, el tercero con su letrero, el soldado −4 '+str(r[:5]))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0})");r=await ev("(async()=>{await CAMP.golpe(CAMP.C.grupos[0][0],99,'bala');return [CAMP.amenazas().heroe,await ronda(0)]})()")
        chk(r==[0,{'3':4}],'si matas a uno de los tres, ya no se cuela nadie '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante'],['Caminante','Caminante']],{3:1})");r=await ev("ronda(0)")
        chk(r=={'3':8,'h':2},'dos agrupaciones sobre un solo soldado: de cada una frena a 2, y solo se cuela el tercero de la de 3 '+str(r))
        await ev("arma([['Portador','Caminante']],{3:0})");r=await ev("(async()=>{const a=CAMP.amenazas().heroe;await CAMP.golpe(zn('Portador'),99,'expl');return [a,zs().length,CAMP.amenazas().heroe,Object.keys(CAMP.amenazas().cu).length]})()")
        chk(r==[0,3,2,1],'reventar al Portador con explosión deja 3 en su agrupación: ahora uno se te cuela '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{1:0})");r=await ev("(async()=>{const a=await ronda(0);return [a,CAMP.amenazas().heroe]})()")
        chk('h' not in r[0] and r[1]==2,'los de la bengala no se cuelan ese turno; al siguiente ya son una agrupación de 3 y el tercero va por ti '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante'],['Caminante','Caminante']],{3:0,5:1})");r=await ev("ronda(0)")
        chk(r=={'3':2,'5':2,'h':2},'con otro soldado cubriendo su sector, solo se cuela el tercero de la agrupación grande (los sacos del zapador les quitan 1 a los dos) '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante'],['Rezagado','Rezagado']],{1:0})");r=await ev("(async()=>[zs().filter(z=>z.prov>0).length,CAMP.amenazas().heroe,await ronda(0)])()")
        chk(r[0]==3 and r[1]==0 and 'h' not in r[2],'los que jaló la bengala no cuentan: el señalero aguanta a sus 3 y además frena a otros 2 '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0})");r=await ev("(async()=>{await carta('sacos');const a=CAMP.amenazas().heroe;const d=await ronda(0);return [a,d,CAMP.C.heroCob]})()")
        chk(r[0]==0 and 'h' not in r[1] and r[2]==0,'Sacos de arena te tapa el golpe del que se cuela '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0},{frena:0})");r=await ev("ronda(0)");chk(r=={'3':6},'con la perilla en 0 vuelve la regla anterior (todo al soldado) '+str(r))
        await ev("arma([['Caminante','Caminante']],{2:0})");r=await ev("ronda(0)");chk(r=={'h':4},'si no hay ningún soldado a la vista (solo el tirador oculto), todos te pegan a ti '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0})");r=await ev("(async()=>{CAMP.P.salud=2;await CAMP.finRonda();return [CAMP.P.fin,CAMP.P.salud]})()");chk(r==['caiste',0],'si tu salud llega a 0 se acaba la campaña '+str(r))
        r=await ev("(async()=>{CAMP.nueva();CAMP.salir();const P=CAMP.P;P.rac=0;const s=P.salud;const n=CAMP.alcanzables().map(a=>a.n).find(n=>n.t!=='combate'&&n.t!=='elite'&&n.t!=='rescate'&&n.t!=='jefe')||CAMP.alcanzables()[0].n;await CAMP.irA(n.id);return s-P.salud})()")
        chk(r in (2,4),'sin raciones, cada parada te quita 2 de salud (hambre) '+str(r))

        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
