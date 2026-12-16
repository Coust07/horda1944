# 16-dic: PASO 3b · LOS 7 DEMONIOS MENORES (doc «Familias al máximo»): El Impenitente, El Notario, La Comadrona, El Coro, El Sastre,
# El Tamborilero y El Huésped. Salen en el sorteo de élites. Con ?prueba la perilla T.demMenor viene apagada; aquí se prende.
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
window.llano=()=>{CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null})};
window.mata=async(z,t)=>{CAMP.C.quien=null;await CAMP.golpe(z,99,t||'bala');CAMP.limpia()};window.prev=(z,d,t,perf)=>CAMP.danoNuevo(z,d,t,!!perf,false,true);0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev(MAS)
        t0=await ev("(()=>{const R=Math.random;Math.random=()=>0;const e=CAMP.elElite(1,false);Math.random=R;return [CAMP.T.demMenor,CAMP.DEMONIOS.includes(e.n)]})()")
        sec='[Apagado]';chk(t0==[0,False],'con ?prueba la perilla viene apagada y ningún demonio menor sale de élite '+str(t0))
        await ev("Object.assign(CAMP.T,{demMenor:1,bestia3:1,caracter:0,rangos:0,gusto:0,contrato:0,fondo:1,alto:0,tipos:1});0")
        A=lambda g,extra='':"(async()=>{await arma(%s,%s,{sinBeng:1,cl:{1:'tirador'}%s});llano();CAMP.turbo=true;return true})()"%(g,F,extra)
        sec='[Élite]'
        r=await ev("(()=>{const R=Math.random;Math.random=()=>0;const e=CAMP.elElite(1,false);Math.random=R;return [e.n,e.elite,CAMP.DEMONIOS.length]})()")
        chk(r==['El Impenitente',1,7],'los 7 entran al sorteo de élites '+str(r))
        # ---------------- El Impenitente ----------------
        sec='[Impenitente]';await ev(A("[['El Impenitente']]"))
        r=await ev("(async()=>{const z=zn('El Impenitente');const a=[z.hp,prev(z,4,'bala'),/SIN BENDECIR/.test(CAMP.tagZ(z))];const L=[];for(let i=0;i<4;i++){await mata(z);L.push([z.hp>0?1:0,z.lev])}return a.concat([JSON.stringify(L),!!zn('El Impenitente')])})()")
        chk(r[:3]==[8,2,True],'sin bendecir, todo golpe le hace la mitad '+str(r[:3]))
        chk(r[3]=='[[1,1],[1,2],[1,3],[0,3]]' and r[4] is False,'al caer se levanta entero, hasta 3 veces; a la cuarta se queda muerto '+str(r[3:]))
        await ev(A("[['El Impenitente']]",",cl:{1:'tirador',4:'capellan'}"))
        r=await ev("(async()=>{const z=zn('El Impenitente');z.atq=0;const d=await pega(4,z);const a=[d,CAMP.dmBend(z),prev(z,4,'bala'),/BENDECIDO/.test(CAMP.tagZ(z))];await ronda(.5);const b=CAMP.dmBend(z);await ronda(.5);const c=CAMP.dmBend(z);z.bend=CAMP.C.ronda;await mata(z);return a.concat([b,c,!!zn('El Impenitente')])})()")
        chk(r[:4]==[2,True,4,True],'si el Capellán le dispara lo bendice: recibe el daño entero '+str(r[:4]))
        chk(r[4:]==[True,False,False],'la bendición dura 2 rondas, y si cae bendecido no se levanta '+str(r[4:]))
        # ---------------- El Notario ----------------
        sec='[Notario]';await ev(A("[['El Notario']]"))
        r=await ev("(async()=>{quieta();const C=CAMP.C;const a=[C.notF&&C.notF.f];await ronda(.5);const u=id=>!!un(id).usado;return a.concat([u(1),u(2),u(3),u(5),C.notF&&C.notF.f!=='tirador'])})()")
        chk(r[0]=='tirador','apunta a la familia con más soldados en la mesa (dos Tiradores) '+str(r[0]))
        chk(r[1:]==[True,True,False,False,True],'a la ronda siguiente esa familia no actúa, y apunta a otra '+str(r[1:]))
        # ---------------- La Comadrona ----------------
        sec='[Comadrona]';await ev(A("[['La Comadrona','Caminante','Caminante','Caminante']]"))
        r=await ev("(async()=>{quieta();const cs=zs().filter(z=>z.n==='Caminante');await mata(cs[0]);await mata(cs[1],'fuego');const a=CAMP.C.cadR;await ronda(.5);const n=zs().filter(z=>z.n==='Caminante');return [a,n.length,n.filter(z=>z.max===5).length]})()")
        chk(r==[1,2,1],'de cada cuerpo saca un zombi nuevo; lo que muere por fuego no le sirve '+str(r))
        # ---------------- El Coro ----------------
        sec='[Coro]';await ev(A("[['El Coro']]"))
        r=await ev("(async()=>{quieta();const a=[CAMP.coroDe({m:1}),CAMP.coroDe({m:0})];await ronda(0);const L=CAMP.C.mesa.filter(u=>u.usado&&u.oyeR===CAMP.C.ronda);return a.concat([L.length])})()")
        chk(r==[1,0,1],'mientras canta, tus cartas de orden cuestan 1 más y un soldado se queda escuchando '+str(r))
        await ev(A("[['El Coro']]",",cl:{1:'telefonista',4:'capellan'}"))
        r=await ev("(async()=>{quieta();const a=CAMP.coroDe({m:1});await ronda(0);return [a,CAMP.C.mesa.filter(u=>u.oyeR===CAMP.C.ronda).length]})()")
        chk(r==[0,0],'con Telefonista no te encarece y con Capellán nadie se queda escuchando '+str(r))
        # ---------------- El Sastre ----------------
        sec='[Sastre]';await ev(A("[['El Sastre','Caminante','Caminante']]"))
        r=await ev("(async()=>{quieta();const z=zn('El Sastre');const a=[prev(z,5,'bala'),prev(z,5,'bala',1),z.cost||0];CAMP.C.quien=null;const h=z.hp;await CAMP.golpe(z,3,'filo');const b=[h-z.hp,z.cost,prev(z,5,'bala'),/BLINDAJE 2/.test(CAMP.tagZ(z))];const cs=zs().filter(x=>x.n==='Caminante');await mata(cs[0]);const n1=zs().filter(x=>x.n==='Remendado chico').length;await mata(cs[1]);return a.concat(b,[n1,zs().filter(x=>x.n==='Remendado chico').length])})()")
        chk(r[:3]==[2,5,0],'blindaje 3 contra lo que no perfora; el Antitanque lo atraviesa '+str(r[:3]))
        chk(r[3:7]==[0,1,3,True],'cada golpe de filo le corta una costura: 1 menos de blindaje '+str(r[3:7]))
        chk(r[7:]==[0,1],'cada 2 zombis que mueren cose un Remendado chico '+str(r[7:]))
        # ---------------- El Tamborilero ----------------
        sec='[Tamborilero]';await ev(A("[['Caminante','El Tamborilero']]",",hp:90"))
        r=await ev("(async()=>{quieta();const z=zn('El Tamborilero'),C=CAMP.C;const m=(C.marcasP||[])[0]||{};const a=[z.hp,CAMP.dmLejos(z),await pega(3,z),await pega(2,z),m.k,m.d,/TAMBOR/.test(CAMP.ojoTx(m.pos))];const d=await ronda(.5);return a.concat([Object.values(d)[0]])})()")
        chk(r[:4]==[3,True,0,1],'está lejos: el Escopetero no lo alcanza y al Tirador cada golpe le cuenta 1 '+str(r[:4]))
        chk(r[4:7]==['tambor',4,True] and r[7] in(3,4),'cada ronda marca un puesto y al final cae fuego ahí '+str(r[4:]))
        r=await ev("(async()=>{quieta();const L=[];for(let i=0;i<8;i++){await ronda(.5);L.push(zn('El Tamborilero')?1:0)}return [L.join(''),CAMP.C.ronda]})()")
        chk(r[0]=='11111100' or r[0]=='11111110','a las 8 rondas el tambor se aleja '+str(r))
        # ---------------- El Huésped ----------------
        sec='[Huésped]';await ev(A("[['Caminante','El Huésped']]",",cl:{1:'tirador',4:'capellan'}"))
        r=await ev("(async()=>{quieta();const C=CAMP.C,z=zn('El Huésped'),id=C.hues&&C.hues.id;const a=[z.ocu,!!id,id!==4,un(id).usado,await pega(2,z),/SIN CUERPO/.test(CAMP.tagZ(z))];const d=await ronda(0);const b=[Object.keys(d).length,un(id).usado];C.mando=3;un(4).usado=false;CAMP.curar(un(4),un(id));return a.concat(b,[C.hues,!!zn('El Huésped')])})()")
        chk(r[:6]==[2,True,True,True,0,True],'no tiene cuerpo: no se le puede pegar; se mete en un soldado, que ya no obedece '+str(r[:6]))
        chk(r[6]==1 and r[7] is True,'en el turno enemigo el poseído golpea a su vecino '+str(r[6:8]))
        chk(r[8] is None and r[9] is False,'el Capellán lo saca al curar al poseído '+str(r[8:]))
        await ev(A("[['Caminante','El Huésped']]",",cl:{1:'tirador',3:'bar'}"))
        r=await ev("(async()=>{quieta();const C=CAMP.C;if(C.hues.id===3){C.hues.id=1}const d=await ronda(0);return Object.keys(d).length})()")
        chk(r==0,'con un BAR en la mesa el poseído no llega a golpear')
        r=await ev("(async()=>{const C=CAMP.C;await ronda(.5);await ronda(.5);const a=!!zn('El Huésped');await ronda(.5);return [a,!!zn('El Huésped'),CAMP.C.hues]})()")
        chk(r==[True,False,None],'a las 4 rondas se va solo '+str(r))
        await ev(A("[['Caminante','El Huésped']]"))
        r=await ev("(async()=>{CAMP.C.ola=CAMP.C.olas.length;await mata(zn('Caminante'));const g=await CAMP.reviso();return [g,!CAMP.C||!CAMP.vivos().length]})()")
        chk(r==[True,True],'si se queda solo en la mesa se va y la pelea se gana '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
