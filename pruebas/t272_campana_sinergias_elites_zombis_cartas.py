# 14-dic: campaña beta v0.7. Sinergias con nombre (estado, pareja, puesto), élites con afijo, Mammon fase 2,
# 6 zombis traídos del juego principal y 6 cartas nuevas. Una comprobación por cada cosa que dice su texto.
# ids: 1 Miller (señalero D), 2 Kaminski (tirador D), 3 Dupree (escopetero E), 4 Luján (camillero D), 5 El Viejo (zapador C)
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA="""window.arma=async(grupos,form,o)=>{o=o||{};CAMP.turbo=true;CAMP.T.frena=o.frena==null?2:o.frena;CAMP.T.puesto=o.puesto?1:0;CAMP.T.pasiva=o.pasiva?1:0;CAMP.T.grave=o.grave?1:0;CAMP.nueva();if(o.heroe)CAMP.ponHeroe(o.heroe);CAMP.salir();const P=CAMP.P,S=id=>P.plantel.find(s=>s.id==id);
 for(const id in (o.cl||{}))S(id).cl=o.cl[id];for(const id in (o.pas||{}))S(id).pas=o.pas[id];
 P.plantel.forEach(s=>{s.hp=s.hpMax=o.hp||30});P.amu=(o.amu||[]).slice();
 await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),o.tipo||'combate',false);const C=CAMP.C;
 if(grupos){C.olas=[grupos.map(g=>g.map(n=>CAMP.zom(n,false))),[]];C.grupos=C.olas[0];C.todos=[]}
 for(const k in C.form)delete C.form[k];Object.assign(C.form,form);C.orden=o.orden||Object.keys(form).map(Number);await CAMP.empezar();
 while(C.cola.length)await CAMP.entra(C.cola.shift());
 if(o.sinBeng)C.grupos.flat().forEach(z=>z.prov=0);
 C.muni=200;C.mando=3;if(!o.natural)C.mano=[];return true};
window.hp=()=>Object.fromEntries(CAMP.P.plantel.map(s=>[s.id,s.hp]));
window.ronda=async(rnd)=>{const a=hp(),h=CAMP.P.salud,R=Math.random;if(rnd!=null)Math.random=()=>rnd;try{await CAMP.finRonda()}finally{Math.random=R}
 const b=hp(),d={};for(const k in a)if(a[k]!==b[k])d[k]=a[k]-b[k];if(CAMP.P.salud!==h)d.h=h-CAMP.P.salud;return d};
window.un=id=>CAMP.C.mesa.find(u=>u.s.id===id);window.zs=()=>CAMP.vivos();window.zn=n=>CAMP.vivos().find(z=>z.n===n);
window.gordo=()=>CAMP.vivos().forEach(z=>{z.hp=z.max=60});
window.pega=async(id,z)=>{const C=CAMP.C,h=z.hp;un(id).usado=false;C.mando=3;await CAMP.atacar(un(id),z);return h-z.hp};
window.carta=async(k,obj)=>{const C=CAMP.C;C.mano=[k];const m=C.mando;await CAMP.jugarCarta(0,obj);return {queda:C.mano.filter(x=>x===k).length,mando:m-C.mando}};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate
        sec='[Sinergias de estado]'
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0,5:4},{cl:{3:'lanzallamas',5:'granadero'}})")
        r=await ev("(async()=>{gordo();const g=CAMP.C.grupos[0];await CAMP.atacar(un(3),g[0]);const h=g.map(z=>z.hp);await CAMP.atacar(un(5),g[0]);return [g.map((z,i)=>h[i]-z.hp),g.map(z=>z.quema),!!CAMP.P.sin.avivar]})()")
        chk(r==[[6,6],[3,3],True],'Avivar: explosión sobre zombis que arden hace +2 (4 → 6) y arden una ronda más '+str(r))
        await ev("arma([['Soldado infectado','Caminante']],{1:0,2:4},{cl:{1:'ametrallador'},sinBeng:1})")
        r=await ev("(async()=>{gordo();const g=CAMP.C.grupos[0];await CAMP.atacar(un(1),g[0]);return [await pega(2,g[0]),!!CAMP.P.sin.fijo]})()")
        chk(r==[9,True],'Blanco fijo: bala de un tiro contra un suprimido hace +2 (7 → 9) '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{1:0,3:4},{cl:{3:'granadero'}})")
        r=await ev("(async()=>{gordo();const g=zs().slice(),h=g.map(z=>z.hp);await CAMP.atacar(un(3),g[0]);return [g.map((z,i)=>h[i]-z.hp),g.every(z=>z.prov>0)]})()")
        chk(r==[[5,5,5],True],'Todos juntos: área contra los que jaló la bengala hace +1 a cada uno (4 → 5) '+str(r))
        sec='[Vínculos]'
        await ev("arma([['Rezagado','Caminante']],{3:0,5:1},{sinBeng:1})");r=await ev("(async()=>{await CAMP.atacar(un(3),zn('Rezagado'));return [un(3).blind,un(5).blind]})()")
        chk(r==[1,1],'Trinchera: Zapador junto a Escopetero; si el Escopetero mata, los dos ganan Blindaje 1 '+str(r))
        await ev("arma([['Corredor','Corredor','Corredor']],{1:0,5:1})");a=await ev("CAMP.amenazas().m[1].d")
        await ev("arma([['Corredor','Corredor','Corredor']],{1:0,5:2})");b2=await ev("CAMP.amenazas().m[1].d")
        chk([a,b2]==[0,6],'Parapeto: Señalero junto a Zapador recibe 1 menos de cada provocado (0 en vez de 3; separados, 6 sin los sacos) '+str([a,b2]))
        o=[]
        for pos in (3,4):
            await ev("arma([['Soldado infectado','Caminante']],{1:0,2:%d},{cl:{1:'ametrallador'},sinBeng:1})"%pos);o.append(await ev("(async()=>{gordo();const g=CAMP.C.grupos[0];await CAMP.atacar(un(1),g[0]);await pega(2,g[0]);return un(2).oculto})()"))
        chk(o==[True,False],'Fuego cruzado: Tirador junto a Ametrallador sigue oculto al dispararle a un suprimido; separados se descubre '+str(o))
        await ev("arma([['Soldado infectado','Soldado infectado']],{3:0,5:1},{cl:{3:'lanzallamas',5:'granadero'}})")
        r=await ev("(async()=>{gordo();const g=CAMP.C.grupos[0];await CAMP.atacar(un(3),g[0]);await CAMP.atacar(un(5),g[0]);const a=un(5).gran;un(5).usado=false;CAMP.C.mando=3;await CAMP.atacar(un(5),g[0]);return [a,un(5).gran]})()")
        chk(r==[2,1],'Tormenta: Granadero junto a Lanzallamas no gasta su primera granada sobre zombis que arden; la segunda sí '+str(r))
        await ev("arma([['Caminante']],{3:0,4:3})");r=await ev("(()=>{un(3).s.hp=10;CAMP.curar(un(4),un(3));return [un(3).s.hp,un(3).blind]})()")
        chk(r==[13,1],'Mano en el hombro: el Camillero detrás de un soldado, al curarlo, le da Blindaje 1 '+str(r))
        sec='[Bonos de puesto]'
        o=[]
        for n,pu in ((3,1),(4,1),(3,0)):
            await ev("arma([%s],{3:1},{puesto:%d})"%(str(['Caminante']*n),pu));o.append(await ev("CAMP.amenazas().heroe"))
        chk(o==[0,2,2],'El ancla: el del frente centro frena a 3 de su agrupación (con 4 se cuela uno; sin el bono se cuela el tercero) '+str(o))
        await ev("arma([['Caminante'],['Caminante']],{3:0,5:1},{puesto:1})");r=await ev("(async()=>{gordo();const C=CAMP.C;return [await pega(3,C.grupos[0][0]),await pega(3,C.grupos[1][0])]})()")
        chk(r==[6,5],'Flanco: +1 contra la agrupación de su sector (5 → 6) '+str(r))
        o=[]
        for f in (0,1):
            await ev("arma([['Caminante']],{2:3,3:%d},{puesto:1})"%f);o.append(await ev("(async()=>{gordo();return await pega(2,zs()[0])})()"))
        chk(o==[8,7],'Por encima del hombro: el de atrás hace +1 de bala si el puesto de enfrente está ocupado (7 → 8) '+str(o))
        r=await ev("Object.keys(CAMP.SIN).length");chk(r==12,'son 12 sinergias con nombre (con «Tiro limpio»)')

        sec='[Élites con afijo]'
        await ev("arma([['Caminante'],['Rezagado']],{1:0,2:3})")
        r=await ev("(async()=>{const C=CAMP.C,e=CAMP.eliteAfijo('Caminante',false,'acor');C.grupos.push([e]);const o=[e.elite,e.max,e.atq,/Acorazado|Armored/.test(e.nom)];let h=e.hp;await CAMP.golpe(e,5,'bala');o.push(h-e.hp);e.hp=10;await CAMP.golpe(zn('Rezagado'),99,'bala');o.push(e.hp);un(1).cd=0;un(1).usado=false;zs().forEach(z=>z.prov=0);await carta('bengala');o.push(e.prov);return o})()")
        chk(r==[1,17,3,True,3,10,0],'un élite con afijo: +60 % de vida y +4, +1 de ataque, su reacción prestada (Acorazado: balas −2), la bengala no lo jala y no se remienda '+str(r))
        r=await ev("(()=>{const s=new Set();for(let i=0;i<60;i++){const z=CAMP.genOlas('elite',3,false)[0][0][0];s.add(z.n==='El Remendado'?'R':z.afk);if(z.n==='Rezagado'||z.n==='Mula de carga')s.add('MAL')}return [...s].sort()})()")
        chk('R' in r and 'MAL' not in r and len(r)>=4,'el élite del mapa puede ser El Remendado o un zombi con afijo (varios afijos) '+str(r))
        await ev("arma([['Caminante']],{2:0})");r=await ev("(async()=>{const C=CAMP.C,e=CAMP.eliteAfijo('Caminante',false,'fenix');C.grupos.push([e]);const m=e.max;await CAMP.golpe(e,99,'fuego');return [e.hp>0,e.max>m]})()")
        chk(r==[True,True],'afijo Fénix: si muere por fuego se levanta más fuerte '+str(r))

        sec='[Mammon fase 2]'
        await ev("arma(null,{1:0,3:1,5:2,2:3,4:4},{tipo:'jefe'})")
        r=await ev("(async()=>{const C=CAMP.C,j=zs().find(z=>z.jefe),o=[];await CAMP.nuevaRonda();o.push(C.mano.length,(C.jaula||[]).length);j.hp=Math.floor(j.max/2);await CAMP.nuevaRonda();o.push(C.mano.length,(C.jaula||[]).length);await CAMP.nuevaRonda();o.push(C.mano.length,(C.jaula||[]).length);return o})()")
        chk(r==[5,0,4,1,4,2],'entero no roba cartas; a la mitad de su vida te quita una carta de la mano cada ronda y la guarda '+str(r))

        sec='[Zombis nuevos]'
        await ev("arma([['Bruto']],{3:0})");r=await ev("(async()=>{const a=zs()[0].atq,o=[];for(let i=0;i<3;i++){o.push(CAMP.amenazas().m[3]?CAMP.amenazas().m[3].d:0);o.push((await ronda(0))[3]||0)}return [a,o]})()")
        chk(r[1]==[r[0],r[0],0,0,r[0],r[0]],'Bruto: pega una ronda sí y otra no, y la vista previa lo avisa '+str(r))
        await ev("arma([['Médico infectado','Soldado infectado','Caminante']],{3:0},{frena:0})");r=await ev("(async()=>{const s=zn('Soldado infectado'),c=zn('Caminante');s.hp=4;c.hp=7;await ronda(0);return [s.hp,c.hp]})()")
        chk(r==[7,7],'Médico infectado: al acabar su turno cura 3 al más herido de su agrupación '+str(r))
        await ev("arma([['Aullador']],{3:0})");r=await ev("(async()=>{const a=zs().map(z=>[z.n,z.hp]);await CAMP.nuevaRonda();return [a,zs().length]})()")
        chk(len(r[0])==2 and r[0][1]==['Caminante',5] and r[1]==2,'Aullador: al llegar llama a un Caminante (5 de vida) a su agrupación, una sola vez '+str(r))
        await ev("arma([['Oficial infectado','Caminante','Rezagado']],{3:0},{frena:0})");r=await ev("(()=>{const o=zn('Oficial infectado').atq;return [CAMP.amenazas().m[3].d,o]})()")
        chk(r[0]==r[1]+3+2,'Oficial infectado: los demás de su agrupación pegan +1 (Caminante 3, Rezagado 2) '+str(r))
        await ev("arma([['Emboscador']],{3:0},{natural:1})");r=await ev("(async()=>{const C=CAMP.C,o=[C.mano.length];await CAMP.finRonda();o.push(C.mano.length);zs()[0].hp=0;CAMP.C.grupos=[[CAMP.zom('Rezagado',false)]];await CAMP.finRonda();o.push(C.mano.length);return o})()")
        chk(r==[5,4,5],'Emboscador: cada vez que ataca, tu siguiente mano trae una carta menos '+str(r))
        await ev("arma([['Mula de carga','Caminante']],{3:0})");r=await ev("(async()=>{const o=[];o.push(await ronda(0));await ronda(0);o.push(zs().map(z=>z.n));await ronda(0);o.push(zs().map(z=>z.n),CAMP.P.muertos['Mula de carga']||0);return o})()")
        chk(r[0]=={'3':2} and r[1]==['Mula de carga','Caminante'] and r[2]==['Caminante'] and r[3]==0,'Mula de carga: no ataca y huye a la tercera ronda sin contar como baja '+str(r))
        await ev("arma([['Mula de carga','Caminante']],{3:0})");r=await ev("(async()=>{const C=CAMP.C,a=C.rac;await CAMP.golpe(zn('Mula de carga'),99,'bala');return C.rac-a})()");chk(r==3,'si la matas antes, deja 3 raciones '+str(r))

        sec='[Cartas nuevas]'
        await ev("arma([['Soldado infectado','Caminante'],['Caminante']],{3:0},{sinBeng:1})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,g=C.grupos[0],o=[];let s=await carta('molotov',{z:g[0]});o.push(g.map(z=>60-z.hp),g.map(z=>z.quema),s.mando,60-C.grupos[1][0].hp);g.forEach(z=>{z.hp=60;z.quema=0});C.mando=3;s=await carta('granada',{z:g[0]});o.push(g.map(z=>60-z.hp),s.mando);return o})()")
        chk(r==[[2,2],[2,2],1,0,[4,4],1],'Bomba molotov: 2 de fuego a la agrupación y arde · Granada Mk 2: 4 de explosión a la agrupación · 1 de Mando cada una '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{3:0})");r=await ev("(async()=>{const a=CAMP.amenazas().heroe;const s=await carta('humo');const b=CAMP.amenazas().heroe;const d=await ronda(0);return [a,b,s.mando,d.h||0,CAMP.amenazas().heroe]})()")
        chk(r==[2,0,0,0,2],'Granada de humo: esta ronda nadie se te cuela; la siguiente ya sí '+str(r))
        await ev("arma([['Caminante','Caminante']],{3:0})");r=await ev("(async()=>{const g=zs().slice(),h=g.map(z=>z.hp);await carta('alambre',{u:un(3)});await ronda(0);const a=g.map((z,i)=>h[i]-z.hp);await ronda(0);return [a,g.map((z,i)=>h[i]-z.hp)]})()")
        chk(r==[[3,0],[6,0]],'Alambre de púas: cada ronda, el primer zombi que le pega a ese puesto recibe 3 '+str(r))
        await ev("arma([['Caminante']],{3:0,5:1,2:3})");r=await ev("(async()=>{const C=CAMP.C;await carta('relevo');const m=C.mando;const a=CAMP.mover(un(3),2),b=CAMP.mover(un(5),0),d1=m-C.mando,c=CAMP.mover(un(2),4);return [a,b,d1,c,m-C.mando]})()")
        chk(r==[True,True,0,True,1],'Relevo: dos movimientos gratis esta ronda; el tercero ya cuesta '+str(r))
        await ev("arma([['Caminante']],{3:0,2:3},{sinBeng:1})");r=await ev("(async()=>{const z=zs()[0],h=z.hp;const a=await carta('bayoneta',{u:un(2)});const b2=await carta('bayoneta',{u:un(3)});await ronda(0);return [a.queda,b2.queda,h-z.hp]})()")
        chk(r==[1,0,1],'Bayoneta: solo para un soldado del frente; devuelve 1 de daño a quien le pega '+str(r))
        r=await ev("['molotov','granada','humo','alambre','relevo','bayoneta'].every(k=>!!CAMP.CARTAS[k+'+agil'])");chk(r,'las 6 cartas nuevas también se pueden mejorar')

        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(let i=0;i<8;i++){CAMP.turbo=true;CAMP.T.puesto=1;CAMP.T.pasiva=1;CAMP.T.frena=2;CAMP.nueva();const x=await CAMP.auto(1500);o.push(x.fin)}return o})()")
        chk(all(x in('mapa1','caiste','sinpeloton','tiempo','infectado') for x in r) and 'mapa1' in r,'8 campañas del bot completas con todo activo '+str(r))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
