# 15-dic · beta 0.17 · CARÁCTER de los soldados, tanda 1: 24 habilidades innatas (11 buenas, 7 de doble filo, 6 malas).
# Reparto al azar por soldado, «?» hasta que se activa o termina su primera pelea, daño / blindaje / golpes recibidos,
# el porqué que cuadra con el número de la ficha, el número rojo de lo que va a recibir, y la interfaz.
import asyncio,sys,re,io,os,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"   # Miller (señalero) frente izq · Dupree (escopetero) frente centro · El Viejo (zapador) frente der · Kaminski (tirador) atrás izq · Luján (camillero) atrás der
MAS="""window.FZ={};window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
if(!CAMP._n0){CAMP._n0=CAMP.nueva;CAMP.nueva=()=>{CAMP._n0();CAMP.P.plantel.forEach(s=>{const c=CAMP.CARACTER[s.car];if(c&&c.hp){s.hpMax-=c.hp;s.hp=s.hpMax}s.car=null;s.carV=0;if(FZ[s.id])CAMP.carPon(s,FZ[s.id])})}}
window.suma=L=>L.reduce((t,x,i)=>t+(i?parseInt(String(x[0]).replace('−','-').replace('+','')):+x[0]),0);
window.cuadra=id=>{const u=un(id);return suma(CAMP.porqueD(u))===CAMP.danoVer(u).d};
window.cuadraB=id=>{const u=un(id);return CAMP.porqueB(u).reduce((t,x)=>t+parseInt(x[0]),0)===CAMP.blindDe(u)};
// pelea con caracteres forzados: fz={id:clave}; o.g = agrupaciones; o.cl = clases; deja a los zombis gordos y quietos salvo que o.atq diga cuánto pegan
window.pelea=async(fz,o)=>{o=o||{};FZ=fz||{};CAMP.T.caracter=1;await arma(o.g||[['Caminante','Caminante','Caminante']],o.form||"""+F+""",Object.assign({sinBeng:1},o));FZ={};
 CAMP.vivos().forEach(z=>{z.hp=z.max=o.zhp||60;z.atq=o.atq||0});CAMP.turbo=true;return true};
window.dv=id=>CAMP.danoVer(un(id)).d;window.vida=(id,h)=>{S(id).hp=h};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        r=await ev("[CAMP.T.caracter,(CAMP.nueva(),CAMP.P.plantel.every(s=>!s.car)),document.querySelectorAll('#camp .crc').length]")
        sec='[Apagado]';chk(r==[0,True,0],'con ?prueba viene apagado: nadie trae carácter ni sale la etiqueta (las pruebas viejas no cambian) '+str(r))
        await ev(ARMA);await ev(MAS)
        # ---------------- catálogo y reparto ----------------
        sec='[Reparto]';r=await ev("(()=>{const K=CAMP.CARACTER,t={b:0,d:0,m:0};for(const k in K)t[K[k].t]++;return [Object.keys(K).length,t,Object.values(K).every(c=>c.n.length===2&&c.x.length===2&&c.n[0]&&c.x[1])]})()")
        chk(r[0]==28 and r[1]=={'b':15,'d':7,'m':6} and r[2],'28 caracteres: 15 buenos (11 de siempre más «Lealtad», que solo sale con contratos, «Duro de roer», que solo sale con heridas, y «De oficio» y «Curado», que no entran al sorteo), 7 de doble filo y 6 malos, todos con nombre y texto en español e inglés '+str(r[:2]))
        r=await ev("""(()=>{CAMP.T.caracter=1;CAMP._n0();const K=CAMP.CARACTER,t={b:0,d:0,m:0},cls=Object.keys(CAMP.CL),malo=[],hpm=[];let n=0,vis=0;const usados=new Set();
          for(let i=0;i<4000;i++){const cl=cls[i%8],rg='EDCBAS'[i%6],s=CAMP.sold('X'+i,cl,rg);n++;t[K[s.car].t]++;usados.add(s.car);if(s.carV)vis++;if(!CAMP.carOk(s.car,cl))malo.push([cl,s.car]);const e=CAMP.HP[rg]+(K[s.car].hp||0);if(s.hpMax!==e||s.hp!==e)hpm.push([s.car,rg,s.hpMax,s.hp])}
          return [n,t.b/n,t.d/n,t.m/n,usados.size,malo.length,hpm.length,vis,hpm.slice(0,3)]})()""")
        chk(abs(r[1]-.45)<.035 and abs(r[2]-.30)<.035 and abs(r[3]-.25)<.035,'el reparto sale 45 %% buenas, 30 %% de doble filo y 25 %% malas (en 4000 soldados: %.0f / %.0f / %.0f)'%(r[1]*100,r[2]*100,r[3]*100))
        chk(r[4]==24 and r[5]==0,'salen los 24, y nunca uno que su clase no pueda usar (Camillero sin los de ataque; «De retaguardia» no le toca al que solo ataca de frente)')
        chk(r[6]==0,'los de vida máxima ya vienen aplicados al nacer: Espalda ancha +2, Mula +3, Cristal −2, Blando −2 '+str(r[8]))
        chk(r[7]==0,'todos nacen con el carácter en «?»')
        r=await ev("(()=>{CAMP.T.caracter=1;CAMP._n0();const P=CAMP.P;return [P.plantel.length,P.plantel.every(s=>!!CAMP.CARACTER[s.car]),P.plantel.map(s=>s.car).join()]})()")
        chk(r[0]==5 and r[1],'los cinco del inicio también traen el suyo: '+r[2])
        r=await ev("(()=>{CAMP.T.caracter=1;CAMP._n0();const s=CAMP.P.plantel[0],a=s.car,h=s.hpMax;CAMP.carPon(s);CAMP.carPon(s,'blando');return [a===s.car,h===s.hpMax]})()")
        chk(r==[True,True],'el carácter es para toda la campaña: no se vuelve a repartir ni a sumar su vida')
        # ---------------- daño ----------------
        sec='[Daño]'
        await ev("pelea({2:'acorralado',3:'fresco',5:'derrotista'})")
        r=await ev("(()=>{const a=[dv(2),dv(3),dv(5)];vida(2,15);vida(3,29);vida(5,15);const b=[dv(2),dv(3),dv(5)];vida(2,16);vida(5,16);return [a,b,[dv(2),dv(5)],cuadra(2),cuadra(3),cuadra(5)]})()")
        chk(r[0]==[7,7,4] and r[1]==[9,5,2] and r[2]==[7,4],'Acorralado +2 con media vida o menos · Fresco +2 solo con la vida completa · Derrotista −2 con media vida o menos '+str(r[:3]))
        chk(r[3] and r[4] and r[5],'el porqué suma lo mismo que el número de la ficha')
        await ev("pelea({2:'emboscado',3:'emboscado'})")
        r=await ev("(async()=>{const a=[un(2).oculto,dv(2),dv(3),cuadra(2),cuadra(3)];un(2).oculto=false;const b=dv(2);un(2).oculto=true;await CAMP.finRonda();return [a,b,[dv(2),dv(3)]]})()")
        chk(r[0][0] and r[0][1]==10 and r[1]==7 and r[2][0]==10,'Emboscado: el Tirador oculto hace +3 (10); a la vista, nada '+str(r))
        chk(r[0][2]==7 and r[2][1]==5 and r[0][3] and r[0][4],'Emboscado en quien no se oculta: +2 la ronda en que entra (7) y después su daño normal (5)')
        await ev("pelea({3:'sangrecal'},{zhp:60})")
        r=await ev("(async()=>{const z=zs(),a=[dv(3)];for(let i=0;i<4;i++){const q=CAMP.vivos()[0];if(!q)break;q.hp=1;await pega(3,q);a.push(dv(3))}return [a,cuadra(3)]})()")
        chk(r[0][:4]==[5,6,7,8] and r[1],'Sangre caliente: +1 por cada zombi que mata, hasta +3 '+str(r[0]))
        await ev("pelea({2:'temerario',3:'cristal',5:'mula',1:'primera'})")
        r=await ev("[dv(2),dv(3),dv(5),dv(1),cuadra(2),cuadra(3),cuadra(5),cuadra(1)]");chk(r==[10,7,3,4,True,True,True,True],'Temerario +3 · Cristal +2 · Mula −1 · De primera línea +2 al frente '+str(r[:4]))
        await ev("pelea({2:'primera',1:'retaguardia'})")
        r=await ev("(()=>{const a=[dv(2),dv(1)];const u2=un(2),u1=un(1);u2.pos=0;u1.pos=3;return [a,[dv(2),dv(1)],cuadra(2),cuadra(1)]})()")
        chk(r[0]==[5,1] and r[1]==[9,4] and r[2] and r[3],'De primera línea y De retaguardia: +2 en su fila y −2 en la otra (nunca menos de 1) '+str(r[:2]))
        await ev("pelea({2:'arranque'})")
        r=await ev("(async()=>{const z=zs()[0],C=CAMP.C,m0=C.muni,h0=z.hp;un(2).usado=false;C.mando=3;const a=await CAMP.atacar(un(2),z);const x=[a,z.hp===h0,C.muni===m0,C.mando,un(2).usado,dv(2),!!CAMP.noAtaca(un(2))];await CAMP.finRonda();const d=await pega(2,zs()[0]);return [x,dv(2),d,cuadra(2),!!CAMP.noAtaca(un(2))]})()")
        chk(r[0][:5]==[False,True,True,3,False] and r[0][6],'Arranque lento: en su primera ronda en la mesa no ataca, y no gasta Mando ni munición '+str(r[0]))
        chk(r[1]==11 and r[2]==11 and r[3] and not r[4],'…y desde la siguiente su arma hace ×1.5: el rifle de 7 pega 11, y el porqué cuadra '+str(r[1:3]))
        await ev("pelea({2:'cazador',3:'supersticioso',5:'miedogrande'})")
        r=await ev("(async()=>{const z=zs();z[0].elite=1;const pv=(id,q)=>CAMP.prevAtq({t:'u',i:CAMP.C.mesa.indexOf(un(id))},q).d;const a=[pv(2,z[0]),pv(2,z[1]),pv(3,z[0]),pv(3,z[1]),pv(5,z[0]),pv(5,z[1])];const b=[await pega(2,z[0]),await pega(2,z[1]),await pega(3,z[0]),await pega(3,z[1])];const h=z[0].hp,m=CAMP.C.muni;un(5).usado=false;CAMP.C.mando=3;const c=await CAMP.atacar(un(5),z[0]);return [a,b,[c,z[0].hp===h,CAMP.C.mando],await pega(5,z[1])]})()")
        chk(r[0][:4]==[9,7,3,7] and r[1]==[9,7,3,7],'Cazador +2 contra élites · Supersticioso +2 contra comunes y −2 contra élites; lo previsto es lo que pega '+str(r[:2]))
        chk(r[0][4]==0 and r[2]==[False,True,3] and r[3]==4 and r[0][5]==4,'Miedo a los grandes: al élite no le ataca (previsto 0, no gasta Mando) y a los demás sí '+str([r[0][4:],r[2],r[3]]))
        await ev("pelea({2:'asusta'})")
        r=await ev("(async()=>{const z=zs()[0];vida(2,8);const a=!!CAMP.noAtaca(un(2)),d=await pega(2,z);vida(2,7);const h=z.hp;un(2).usado=false;CAMP.C.mando=3;const c=await CAMP.atacar(un(2),z);return [a,d,!!CAMP.noAtaca(un(2)),c,z.hp===h]})()")
        chk(r==[False,7,True,False,True],'Se asusta: con una cuarta parte de la vida o menos (7 de 30) ya no ataca; con 8 todavía sí '+str(r))
        # armas de agrupación: la mitad
        await ev("pelea({3:'temerario',5:'mula',1:'acorralado'},{cl:{3:'ametrallador',5:'lanzallamas',1:'granadero'}})")
        r=await ev("(async()=>{vida(1,10);const a=[dv(3),dv(5),dv(1),cuadra(3),cuadra(5),cuadra(1)];const z=zs(),h=z.map(x=>x.hp);await pega(3,z[0]);const d3=z.map((x,i)=>h[i]-x.hp);const h2=z.map(x=>x.hp);await pega(1,z[0]);return [a,d3,z.map((x,i)=>h2[i]-x.hp)]})()")
        chk(r[0][:3]==[4,1,5] and r[0][3] and r[0][4] and r[0][5],'con armas que le pegan a toda la agrupación el bono vale la mitad: ráfaga con Temerario 2→4, lanzallamas con Mula 2→1, granada con Acorralado 4→5 '+str(r[0][:3]))
        chk(r[1]==[4,4,4] and r[2]==[5,5,5],'…y eso es lo que recibe cada zombi de la agrupación '+str(r[1:]))
        await ev("pelea({1:'miedogrande'},{cl:{1:'granadero'}})")
        r=await ev("(async()=>{const z=zs();z[1].elite=1;const h=z.map(x=>x.hp);await pega(1,z[0]);const a=z.map((x,i)=>h[i]-x.hp);const g=un(1).gran,m=CAMP.C.mando;CAMP.C.grupos=[[z[1]]];CAMP.C.olas=[CAMP.C.grupos,[]];un(1).usado=false;CAMP.C.mando=3;const c=await CAMP.atacar(un(1),z[1]);return [a,c,un(1).gran===g]})()")
        chk(r[0]==[4,0,4] and r[1]==False and r[2],'Miedo a los grandes con granada: le pega a la agrupación pero no al élite; si solo queda el élite, no la avienta '+str(r))
        # ---------------- blindaje ----------------
        sec='[Blindaje]';await ev("pelea({3:'agradecido',2:'malajustado',1:'curtido'},{g:[['Caminante']]})")
        r=await ev("(()=>{const C=CAMP.C,a=[CAMP.blindDe(un(1)),CAMP.porqueB(un(1)).map(x=>x[0]+' '+x[1]).join(' · '),cuadraB(1),S(1).carV];C.mando=3;const b3=CAMP.blindDe(un(3)),b2=CAMP.blindDe(un(2));CAMP.resguardar(un(3));CAMP.resguardar(un(2));return [a,CAMP.blindDe(un(3))-b3,CAMP.blindDe(un(2))-b2,cuadraB(3),cuadraB(2),S(3).carV,S(2).carV]})()")
        chk(r[0][0]==3 and 'Curtido' in r[0][1] and r[0][2] and r[0][3]==1,'Curtido: el Señalero entra con su Blindaje 2 y 1 más, y el porqué lo separa («%s»)'%r[0][1])
        chk(r[1]==4 and r[2]==1 and r[3] and r[4] and r[5]==1 and r[6]==1,'al resguardarse (Blindaje 2): Agradecido recibe 4 y Mal ajustado 1; el porqué del blindaje cuadra '+str(r[1:3]))
        await ev("pelea({3:'malajustado',1:'agradecido'},{form:{5:1,3:0,1:2,2:3,4:4}})")
        r=await ev("[CAMP.blindDe(un(3)),CAMP.blindDe(un(1)),un(5).sacos,CAMP.blindDe(un(5))]")
        chk((r[0]==0 or r[1]==3) and r[2]==0 and r[3]==1,'los sacos del Zapador (+1 al de al lado): al Mal ajustado no le queda nada y al Agradecido le quedan 2; los sacos se gastan igual '+str(r))
        # ---------------- golpes recibidos ----------------
        sec='[Golpes]'
        for car,atq,esp,txt in (('temerario',3,4,'Temerario recibe 1 más de cada golpe: de 3 le entran 4'),('pielfina',3,4,'Piel fina: de un golpe de 3 le entran 4'),('pielfina',2,2,'Piel fina: un golpe de 2 se queda en 2'),('pieldura',5,2,'Piel dura con la vida completa: de 5 le entran 2')):
            await ev("pelea({3:'%s'},{g:[['Caminante']],form:{3:0,1:1,5:2,2:3,4:4},atq:%d,grave:1})"%(car,atq))
            r=await ev("(async()=>{const am=CAMP.amenazas().m[3],d=await ronda(0);return [am&&am.d,d[3]||0,S(3).carV]})()")
            chk(r[0]==esp and r[1]==esp,'%s (el número rojo decía %s y recibió %s)'%(txt,r[0],r[1]))
        await ev("pelea({3:'pieldura'},{g:[['Caminante','Caminante']],form:{3:0,1:1,5:2,2:3,4:4},atq:5,grave:1})")
        r=await ev("(async()=>{const am=CAMP.amenazas().m[3],d=await ronda(0);return [am.d,d[3]]})()");chk(r==[7,7],'Piel dura solo vale mientras está entero: dos golpes de 5 le quitan 2 y luego 5; el número rojo ya lo decía '+str(r))
        await ev("pelea({3:'terco'},{g:[['Caminante']],form:{3:0,1:1,5:2,2:3,4:4},atq:9,grave:1})")
        r=await ev("(async()=>{vida(3,6);await ronda(0);const a=[S(3).hp,un(3).terco,S(3).carV];await ronda(0);return [a,S(3).hp,CAMP.tendido(un(3)),(S(3).graves||0)]})()")
        chk(r[0]==[1,1,1] and r[1]==0 and r[2] and r[3]==1,'Terco: el golpe que lo tumbaría lo deja con 1, una vez por pelea; el siguiente ya lo tiende '+str(r))
        # ---------------- se descubre ----------------
        sec='[Se descubre]';await ev("pelea({2:'cristal',3:'cicatriza',5:'espalda',1:'fresco'})")
        r=await ev("(async()=>{const a=[1,2,3,5].map(id=>S(id).carV||0),n=CAMP.carNom(S(2)),p=CAMP.porqueD(un(2)).map(x=>x[1]).join('|');await pega(2,zs()[0]);const b=[S(2).carV,CAMP.carNom(S(2)),CAMP.porqueD(un(2)).map(x=>x[1]).join('|'),CAMP.C.msg];return [a,n,p,b]})()")
        chk(r[0]==[0,0,0,0] and r[1]=='???' and '???' in r[2],'al llegar a la mesa nadie lo enseña: en el porqué su renglón dice «???» ('+r[2]+')')
        chk(r[3][0]==1 and r[3][1]=='Cristal' and 'Cristal' in r[3][2] and 'Cristal' in r[3][3],'en cuanto se activa (su primer disparo) se descubre: «%s»'%r[3][3])
        r=await ev("(async()=>{vida(3,20);CAMP.vivos().forEach(z=>z.hp=0);CAMP.C.grupos=[];CAMP.C.ola=CAMP.C.olas.length;CAMP.turbo=true;await CAMP.ganar();const R=CAMP.P.premio;R.botin=null;CAMP.P.asc=[];CAMP.turbo=false;CAMP.pintar();return [[1,2,3,5].map(id=>S(id).carV),S(3).hp,R.nuevos.filter(x=>x[1]==='car').map(x=>x[0]).sort().join(),document.querySelector('#camp .cModal .caja').textContent]})()")
        chk(r[0]==[1,1,1,1] and r[2]=='1,3,5','al terminar su primera pelea se descubren los que seguían en «?» (los que ya se habían mostrado no se repiten)')
        chk(r[1]==22,'Cicatriza solo: al terminar la pelea recupera 2 (20 → 22)')
        chk('Ya conoces a' in r[3] and 'Cicatriza solo' in r[3] and 'Espalda ancha' in r[3],'la pantalla de victoria te los presenta con su texto')
        await ev("CAMP.modal=null");await ev("pelea({3:'cicatriza',2:'fresco'})")
        r=await ev("(async()=>{S(3).carV=1;vida(3,20);CAMP.regresar(true);const P=CAMP.P;return [S(3).hp>=22,S(2).carV,(P.nota||[]).join(' ')]})()")
        chk(r[0] and r[1]==1 and 'conociste' in r[2] and 'Fresco' in r[2],'si te retiras también cuenta como pelea: se descubren y Cicatriza solo cura')
        # ---------------- interfaz ----------------
        sec='[Interfaz]';await ev("pelea({2:'acorralado',3:'temerario',5:'blando',1:'miedogrande'},{g:[['Caminante']]})")
        r=await ev("""(async()=>{S(2).carV=1;S(3).carV=1;S(5).carV=1;CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,200));const t=id=>{const e=document.querySelector('#camp .cS [data-id="u'+id+'"] .crc');return e?[e.className,e.textContent,Math.round(e.getBoundingClientRect().width)]:null};
          const a=[t(2),t(3),t(5),t(1)];vida(2,10);CAMP.pintar();const buf=document.querySelector('#camp .cS [data-id="u2"] .bd.atq').className;const q=CAMP.porque(un(3),1),q1=CAMP.porque(un(1),1);return [a,buf,q,q1]})()""")
        chk(r[0][0][:2]==['crc crB','▲'] and r[0][1][:2]==['crc crD','◆'] and r[0][2][:2]==['crc crM','▼'] and r[0][3][:2]==['crc crQ','?'],'la ficha lleva su etiqueta: ▲ verde bueno, ◆ ámbar doble filo, ▼ rojo malo y «?» si aún no se sabe '+str([x[:2] for x in r[0]]))
        chk(all(x[2]>=12 for x in r[0]),'la etiqueta se alcanza a ver en la ficha (%s px)'%r[0][0][2])
        chk('buf' in r[1],'cuando el carácter le sube el daño, su número brilla en verde como con cualquier otro bono')
        chk('Temerario' in r[2] and 'recibe 1 más' in r[2] and '???' in r[3] and 'Miedo' not in r[3],'el porqué cierra con su carácter completo; el que no se ha mostrado sale como «???» sin decir cuál es')
        r=await ev("""(async()=>{CAMP.C.sel=null;CAMP.turbo=true;await CAMP.ganar();CAMP.P.premio=null;CAMP.fase='bunker';CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,150));
          const f=[...document.querySelectorAll('#camp .ft.u .crc')].map(e=>e.className).length;document.querySelector('#camp [data-a="pelo"]').click();await new Promise(r=>setTimeout(r,250));let z='';for(const b of [...document.querySelectorAll('#camp .pxL [data-a="pxSel"]')].map(e=>e.dataset.i)){document.querySelector('#camp .pxL [data-a="pxSel"][data-i="'+b+'"]').click();await new Promise(r=>setTimeout(r,120));z+=document.querySelector('#camp .pxE').textContent}return [f,!!document.querySelector('#camp .cModal.pxM .pxE')&&z.includes('Temerario'),z.toLowerCase().includes('de doble filo')&&z.includes('recibe 1 más de cada golpe')]})()""")
        chk(r[0]>=4 and r[1] and r[2],'en el búnker cada soldado lleva su etiqueta, y el expediente de VER PELOTÓN enseña a cada uno con su carácter completo '+str(r))
        r=await ev("(()=>{CAMP.abrir&&0;const a=document.createElement('div');return 0})()")
        r=await ev("""(async()=>{const b=[...document.querySelectorAll('#camp [data-a]')].find(e=>e.dataset.a==='cierra'||e.dataset.a==='zoomx');if(b)b.click();await new Promise(r=>setTimeout(r,100));const y=[...document.querySelectorAll('#camp [data-a="ayuda"]')][0];if(y)y.click();await new Promise(r=>setTimeout(r,150));return document.querySelector('#camp').textContent.includes('cada soldado nace con una habilidad propia')})()""")
        chk(r,'el «?» de cómo se juega explica el carácter')
        # ---------------- el bot y la partida guardada ----------------
        sec='[Bot]';r=await ev("""(async()=>{CAMP.T.caracter=1;let fin={},car={},nA=0;for(let i=0;i<6;i++){CAMP.turbo=true;CAMP._n0();const x=await CAMP.auto(1800);fin[x.fin||'SIN']=(fin[x.fin||'SIN']||0)+1;CAMP.P.plantel.forEach(s=>{car[s.car]=1;if(s.hp>s.hpMax||!(s.hpMax>0))nA++})}return [fin,Object.keys(car).length,nA]})()""")
        chk('SIN' not in r[0] and r[2]==0,'el bot termina 6 campañas con el carácter encendido, sin atorarse y sin vidas raras '+json.dumps(r[0]))
        r=await ev("""(()=>{CAMP.T.caracter=1;CAMP.turbo=false;CAMP._n0();const P=CAMP.P;P.plantel.forEach(s=>{const c=CAMP.CARACTER[s.car];if(c.hp){s.hpMax-=c.hp;s.hp=s.hpMax}delete s.car;delete s.carV});localStorage.setItem('nmd1944_campana',JSON.stringify(P));return P.plantel.map(s=>s.hpMax)})()""")
        await pg.reload();await pg.wait_for_timeout(800);await pg.click('#mBeta');await pg.wait_for_timeout(500)
        r2=await ev("(()=>{CAMP.T.caracter;const P=CAMP.P;return [CAMP.T.caracter,P.plantel.map(s=>s.car||null)]})()")
        chk(r2[0]==0 and all(x is None for x in r2[1]),'una partida guardada de antes, abierta con el carácter apagado, queda igual')
        r3=await ev("(()=>{CAMP.T.caracter=1;const b=document.querySelector('#camp');return 0})()")
        await ev("CAMP.T.caracter=1;0");await pg.evaluate("(()=>{const P=CAMP.P;P.plantel.forEach(s=>CAMP.carPon(s));return 0})()")
        r4=await ev("(()=>{const P=CAMP.P,K=CAMP.CARACTER;return P.plantel.every((s,i)=>!!K[s.car]&&s.hp>=1&&s.hp<=s.hpMax)})()")
        chk(r4,'…y con el carácter encendido cada soldado de esa partida recibe el suyo (con su vida ajustada)')
        chk(not errs,'sin errores de JS '+str(errs[:2]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
