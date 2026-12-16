# 16-dic: PASO 3 · LOS 10 ENEMIGOS NUEVOS (doc «Familias al máximo»). Francotirador infectado (oculto al fondo), El Obús (marca un puesto),
# La Barricada (tapa a su agrupación), El Devuelto (se levanta), La Marea (8 cuerpos en una ficha), La Procesión (Penitentes por una columna),
# El Carnicero (élite: Herida), El Susurrador, La Sirena y El Pánico (élite 6/25). Con ?prueba la perilla T.bestia3 viene apagada; aquí se prende.
import asyncio,sys,re,os,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);window.quieta=n=>{CAMP.vivos().forEach(z=>{if(!n||z.n===n)z.atq=0})};
window.llano=()=>{CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null})};window.pos=()=>Object.fromEntries(CAMP.C.mesa.map(u=>[u.s.id,u.pos]));
window.mata=async(z,t)=>{CAMP.C.quien=null;await CAMP.golpe(z,99,t||'bala');CAMP.limpia()};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev(MAS)
        t0=await ev("[CAMP.T.bestia3,CAMP.mapaPozo(1).includes('La Procesión')]")
        sec='[Apagado]';chk(t0==[0,False],'con ?prueba la perilla viene apagada y los nuevos no salen en el camino '+str(t0))
        await ev("Object.assign(CAMP.T,{bestia3:1,caracter:0,rangos:0,gusto:0,contrato:0,fondo:1,alto:0,tipos:1});0")
        A=lambda g,extra='':"(async()=>{llanoP=1;await arma(%s,%s,{sinBeng:1,cl:{1:'tirador'}%s});llano();CAMP.turbo=true;return true})()"%(g,F,extra)
        # ---------------- dónde salen ----------------
        sec='[Camino]'
        r=await ev("(()=>{const a=CAMP.mapaPozo(1),R=Math.random;Math.random=()=>0;const e=CAMP.elElite(1,false);Math.random=R;return [a.includes('La Procesión'),a.includes('El Susurrador'),CAMP.POZO_B3[2][1].includes('La Marea'),e.n,e.elite,e.hp,e.atq]})()")
        chk(r[:3]==[True,True,True],'con la perilla prendida salen en el camino del mapa 1 y del 2')
        chk(r[3]=='El Carnicero' and r[4]==1 and r[5]==20 and r[6]==4,'El Carnicero entra al sorteo de élites: 20 de vida y 4 de ataque '+str(r[3:]))
        r=await ev("(()=>{const z=CAMP.zom('El Pánico',false);return [z.hp,z.atq,z.elite]})()")
        chk(r==[25,6,1],'El Pánico es élite con 25 de vida y 6 de ataque '+str(r))
        # ---------------- Francotirador ----------------
        sec='[Francotirador]';await ev(A("[['Caminante','Francotirador infectado']]"))
        r=await ev("(async()=>{quieta('Caminante');const f=zn('Francotirador infectado');const a=[f.ocu,f.fondo,CAMP.llega(un(2),f),await pega(2,f),/OCULTO/.test(CAMP.tagZ(f))];const d=await ronda(0);return a.concat([Object.keys(d).join(),Object.values(d)[0],f.ocu])})()")
        chk(r[:5]==[1,1,False,0,True],'llega oculto y al fondo: ni el Tirador puede apuntarle '+str(r[:5]))
        chk(r[5] in('2','4') and r[6]==3 and r[7]==1,'oculto le dispara 3 a un soldado de atrás '+str(r[5:]))
        r=await ev("(async()=>{const f=zn('Francotirador infectado');await ronda(.9);const a=f.ocu;await ronda(.9);const b=f.ocu;return [a,b,CAMP.C.ronda,await pega(2,f)>0]})()")
        chk(r==[1,0,4,True],'a su 4.ª ronda se deja ver solo, y entonces el Tirador ya lo alcanza '+str(r))
        await ev(A("[['Caminante','Francotirador infectado']]",",cl:{1:'tirador',4:'rastreador'}"))
        r=await ev("(async()=>{quieta();const f=zn('Francotirador infectado');await ronda(.9);await ronda(.9);return f.ocu})()")
        chk(r==0,'con un Rastreador en la mesa queda ubicado en cuanto entra')
        await ev(A("[['Caminante','Francotirador infectado']]"))
        r=await ev("(()=>{const f=zn('Francotirador infectado');const a=f.ocu;CAMP.b3Bengala();return [a,f.ocu]})()")
        chk(r==[1,0],'la bengala lo delata')
        # ---------------- El Obús ----------------
        sec='[Obús]';await ev(A("[['Caminante','El Obús']]"))
        r=await ev("(async()=>{quieta('Caminante');const o=zn('El Obús');const a=[o.fondo,o.tiros,(CAMP.C.marcasP||[]).length];const d0=await ronda(0);const m=CAMP.C.marcasP[0],v=CAMP.C.mesa.find(u=>u.pos===m.pos);return a.concat([Object.keys(d0).length,m.d,o.tiros,CAMP.ojoTx(m.pos),(CAMP.amenazas().m[v.s.id]||{}).d,v.s.id,CAMP.blindDe(v)])})()")
        chk(r[:3]==[1,0,0] and r[3]==0,'no pega: se queda al fondo con su pieza '+str(r[:4]))
        chk(r[4]==6 and r[5]==1 and 'OBÚS' in r[6] and r[7]==6-r[9],'a su 2.ª ronda marca un puesto: se ve en el puesto y en el daño que viene '+str(r[4:]))
        vid=r[8];bl=r[9]
        r=await ev("(async()=>{const d=await ronda(.5);return [d[%d],(CAMP.C.marcasP||[]).length]})()"%vid)
        chk(r==[6-bl,0],'al final de esa ronda caen 6 en el puesto marcado (menos su blindaje) '+str(r))
        r=await ev("(async()=>{const o=zn('El Obús');await ronda(0);const n=CAMP.C.marcasP.length;o.hp=0;CAMP.limpia();const d=await ronda(.5);return [n,Object.keys(d).length]})()")
        chk(r==[1,0],'si lo tumbas antes de que caiga, el puesto marcado se salva '+str(r))
        await ev(A("[['Caminante','El Obús']]",",hp:90"))
        r=await ev("(async()=>{quieta('Caminante');const o=zn('El Obús');const t=[];for(let i=0;i<7;i++){await ronda(.3);t.push(o.tiros)}return [t.join(''),!!zn('El Obús'),!!CAMP.C]})()")
        chk(r[0].startswith('1122333') and r[1] is False and r[2],'trae 3 tiros: al acabárselos se retira '+str(r))
        # ---------------- La Barricada ----------------
        sec='[Barricada]';await ev(A("[['La Barricada','Caminante','Gaseado']]"))
        r=await ev("(async()=>{const b=zn('La Barricada'),c=zn('Caminante'),g=zn('Gaseado');g.atq=0;const a=[CAMP.trasBarr(c),CAMP.trasBarr(b),await pega(3,c),await pega(2,c),CAMP.danoNuevo(b,4,'bala',false,false,true),CAMP.danoNuevo(b,3,'filo',false,false,true),CAMP.danoNuevo(b,5,'fuego',false,false,true),CAMP.danoNuevo(b,4,'expl',false,false,true),/BARRICADA/.test(CAMP.tagZ(c))];const d=await ronda(.5);return a.concat([Object.keys(d).length])})()")
        chk(r[:4]==[True,False,0,0],'mientras esté en pie no se le puede pegar a los de su agrupación, ni de lejos '+str(r[:4]))
        chk(r[4:8]==[1,2,3,4],'la bala le hace 1; el filo y el fuego, la mitad; la explosión, completa '+str(r[4:8]))
        chk(r[8] and r[9]==0,'los que tapa tampoco te pegan cuerpo a cuerpo mientras el muro aguante '+str(r[8:]))
        r=await ev("(async()=>{const b=zn('La Barricada'),c=zn('Caminante');b.hp=0;CAMP.limpia();return [CAMP.trasBarr(c),await pega(3,c)>0]})()")
        chk(r==[False,True],'al caer el muro, ya se les puede pegar')
        # ---------------- El Devuelto ----------------
        sec='[Devuelto]';await ev(A("[['El Devuelto','Caminante']]"))
        r=await ev("(async()=>{quieta();const z=zn('El Devuelto'),mx=z.max;await mata(z);const a=[!!zn('El Devuelto'),CAMP.C.devs.length,CAMP.b3Pend()];await ronda(.5);const b=!!zn('El Devuelto');await ronda(.5);return a.concat([b,!!zn('El Devuelto'),z.hp===Math.ceil(mx/2),z.lev])})()")
        chk(r==[False,1,True,False,True,True,1],'muere y 2 rondas después se levanta con media vida '+str(r))
        r=await ev("(async()=>{const z=zn('El Devuelto');await mata(z);await ronda(.5);await ronda(.5);const a=z.lev;await mata(z);return [a,CAMP.C.devs.length]})()")
        chk(r==[2,0],'se levanta 2 veces como máximo '+str(r))
        await ev(A("[['El Devuelto','Caminante']]"))
        r=await ev("(async()=>{const z=zn('El Devuelto');await mata(z,'fuego');return (CAMP.C.devs||[]).length})()")
        chk(r==0,'lo que muere por fuego no se levanta')
        await ev(A("[['El Devuelto']]"))
        r=await ev("(async()=>{const z=zn('El Devuelto');await mata(z);const a=[!!CAMP.C,await CAMP.reviso()];await ronda(.5);return a.concat([!!CAMP.C,!!zn('El Devuelto')])})()")
        chk(r==[True,False,True,True],'si era el último, la pelea no se gana todavía: se levanta a la ronda siguiente '+str(r))
        # ---------------- La Marea ----------------
        sec='[Marea]';await ev(A("[['La Marea']]"))
        r=await ev("(async()=>{const z=zn('La Marea');const a=[z.hp,CAMP.mareaN(z),CAMP.atqZ(z),CAMP.danoNuevo(z,4,'bala',false,false,true),CAMP.danoNuevo(z,3,'bala',false,true,true),CAMP.danoNuevo(z,4,'expl',false,false,true),/×8/.test(CAMP.tagZ(z))];z.atq0=z.atq;const h=z.hp;z.hp=4;const q=CAMP.atqZ(z);z.hp=h;z.atq=0;await ronda(.5);return a.concat([q,z.hp])})()")
        chk(r[:3]==[16,8,4] and r[6],'8 Ahogados en una sola ficha: 16 de vida y pega 4 '+str(r[:3]))
        chk(r[3:6]==[2,16,16],'un tiro se lleva a uno solo; la ráfaga y la explosión se los llevan a todos '+str(r[3:6]))
        chk(r[7]==1 and r[8]==20,'con 2 cuerpos pega 1; cada ronda llegan 2 Ahogados más '+str(r[7:]))
        # ---------------- La Procesión ----------------
        sec='[Procesión]';await ev(A("[['La Procesión']]"))
        r=await ev("(async()=>{const C=CAMP.C,z=zs()[0];C.proc.pos=1;const a=[z.n,zs().length,C.proc.left,CAMP.ojoTx(1),CAMP.ojoTx(0),CAMP.b3Pend()];const d=await ronda(.5);return a.concat([Object.keys(d).join(),zs().length,C.proc.left])})()")
        chk(r[:3]==['Penitente',1,5] and r[3]=='PROCESIÓN' and r[4]=='' and r[5],'empieza con un Penitente y marca su columna; faltan 5 por llegar '+str(r[:6]))
        chk(r[6]=='3' and r[7]==2 and r[8]==4,'le pega solo al soldado de esa columna y cada ronda entra uno más '+str(r[6:]))
        r=await ev("(async()=>{const C=CAMP.C;for(const z of zs())await mata(z);const a=[zs().length,!!CAMP.C&&await CAMP.reviso()];await ronda(.5);return a.concat([zs().length,C.proc.left])})()")
        chk(r==[0,False,1,3],'aunque los tumbes a todos, la pelea sigue hasta que entren los 6 '+str(r))
        await ev(A("[['La Procesión']]"))
        r=await ev("(async()=>{const C=CAMP.C;C.proc.pos=1;un(3).pos=9;const d=await ronda(.5);return Object.keys(d).join()})()")
        chk(r=='h','si en su columna no hay nadie, te pegan a ti '+str(r))
        # ---------------- El Carnicero ----------------
        sec='[Carnicero]';await ev(A("[['El Carnicero']]"))
        r=await ev("(async()=>{const d=await ronda(0);const id=+Object.keys(d)[0],s=S(id);const a=[d[id]>0,s.her,s.hpMax];const q=CAMP.herCierra(s);return a.concat([q,s.hpMax,s.her])})()")
        chk(r==[True,2,28,2,30,0],'su golpe deja una Herida: 2 menos de vida máxima; al cerrarla vuelve '+str(r))
        await ev(A("[['El Carnicero']]",",cl:{1:'tirador',4:'practicante'}"))
        r=await ev("(async()=>{const d=await ronda(0);const id=+Object.keys(d)[0];return [d[id]>0,S(id).her||0,S(id).hpMax]})()")
        chk(r==[True,0,30],'con un Practicante en la mesa el golpe no deja secuela '+str(r))
        r=await ev("(()=>{const s=S(1);s.her=2;s.hpMax=28;CAMP.herMapa();return [s.her,s.hpMax]})()")
        chk(r==[0,30],'al cambiar de mapa las Heridas se cierran solas')
        # ---------------- El Susurrador ----------------
        sec='[Susurrador]';await ev(A("[['El Susurrador','Caminante']]"))
        r=await ev("(async()=>{quieta();const d1=await ronda(0);const a=[Object.keys(d1).length,un(1).sus];const d2=await ronda(0);return a.concat([Object.keys(d2).length,Object.values(d2)[0]>0,un(1).sus])})()")
        chk(r[:2]==[0,1],'no pega: le habla al oído a un soldado '+str(r[:2]))
        chk(r[2:]==[1,True,0],'a la segunda vez ese soldado golpea a su vecino '+str(r[2:]))
        r=await ev("(async()=>{await ronda(0);const a=un(1).sus;CAMP.C.mando=3;un(4).usado=false;CAMP.curar(un(4),un(1));return [a,un(1).sus]})()")
        chk(r==[1,0],'curar al soldado le quita el susurro '+str(r))
        await ev(A("[['El Susurrador','Caminante']]",",cl:{1:'tirador',4:'capellan'}"))
        r=await ev("(async()=>{quieta();await ronda(0);await ronda(0);return CAMP.C.mesa.filter(u=>u.sus>0).length})()")
        chk(r==0,'con un Capellán en la mesa nadie lo escucha')
        # ---------------- La Sirena ----------------
        sec='[Sirena]';await ev(A("[['La Sirena','Caminante']]"))
        r=await ev("(async()=>{quieta();const C=CAMP.C;C.sirM=1;const p0=pos();await ronda(0);const p1=pos();C.sirM=5;await ronda(0);const p2=pos();return [p0[1],p1[1],p1[3],C.sirM!=null,p1[5],p2[5],CAMP.b3Firme(un(5)),CAMP.b3Firme(un(2))]})()")
        chk(r[:3]==[0,1,0],'saca de su puesto al soldado que marcó: cambia con el de al lado '+str(r[:3]))
        chk(r[3] and r[4]==r[5] and r[6] and not r[7],'vuelve a marcar a otro; al Zapador con sus sacos no lo mueve '+str(r[3:]))
        # ---------------- El Pánico ----------------
        sec='[Pánico]';await ev(A("[['El Pánico']]"))
        r=await ev("(()=>{const p=pos(),f=%s;const ids=Object.keys(p);return [ids.filter(i=>p[i]!==f[i]).length,p[5],Object.values(p).sort().join(''),CAMP.C.panico]})()"%F)
        chk(r[0]>=2 and r[1]==2 and r[2]=='01234' and r[3] is None,'en cuanto sale revuelve la formación; el Zapador se queda en su puesto '+str(r))
        r=await ev("(async()=>{const p=pos();const d=await ronda(.5);const q=pos();return [JSON.stringify(p)===JSON.stringify(q),Object.values(d)[0]]})()")
        chk(r[0] and r[1] in(5,6),'solo lo hace esa vez; después pega 6 (menos blindaje) '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
