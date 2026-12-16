# 16-dic: FAMILIAS Y TIPOS. Cada clase de antes es una familia con 3 tipos: el de siempre y dos nuevos (16 tipos nuevos).
# Las sinergias, las cartas, las pasivas de rango, los obstáculos y el tope van por familia; el arma y el truco son del tipo.
# Con ?prueba la perilla T.tipos viene apagada (los reclutas salen solo del tipo base); aquí los tipos se ponen a mano.
import asyncio,sys,json,re,os,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);window.idx=id=>CAMP.C.mesa.indexOf(un(id));
window.prev=(id,z)=>CAMP.prevAtq({t:'u',i:idx(id)},z).d;window.quieta=z=>{z.atq=0};
window.llano=()=>{CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null})};
window.sel=id=>{CAMP.C.sel={t:'u',i:idx(id)};CAMP.pintar();return document.querySelector('#camp').textContent};
window.CLIC=q=>{const e=document.querySelector(q);if(!e)return false;e.click();return true};0"""
NUEVOS=['antitanque','rastreador','bazuquero','mortero','incendiario','cremador','subfusilero','trinchero','bar','pesada','minador','parapetero','practicante','capellan','telefonista','guia']
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev('window.juega=window.carta;0');await ev(UT);await ev(MAS)
        t0=await ev("CAMP.T.tipos");await ev("Object.assign(CAMP.T,{caracter:0,rangos:0,gusto:0,contrato:0});0")
        A=lambda g,extra='':"(async()=>{await listo([],{g:%s,form:%s,sinBeng:1,turbo:1%s});llano();return true})()"%(g,F,extra)
        # ---------------- los datos ----------------
        sec='[Datos]';r=await ev("(()=>{const N=%s,F=CAMP.FAM,T=CAMP.TIPOS_DE;return [Object.keys(F).length,Object.keys(T).length,Object.values(T).every(l=>l.length===2),N.every(c=>CAMP.CL[c]&&CAMP.CL[c].n.length===2&&CAMP.CL[c].x.length===2&&CAMP.CL[c].x[0].length>30&&CAMP.CL[c].x[1].length>30),N.every(c=>(CAMP.PASIVAS_C[c]||[]).length===2&&CAMP.PASIVAS_C[c].every(o=>o[1].length===2&&o[2].length===2)),N.every(c=>CAMP.PRF[c]===CAMP.PRF[F[c]]),N.filter(c=>!CAMP.CL[F[c]])]})()"%NUEVOS)
        chk(r[0]==24 and r[1]==8 and r[2],'8 familias de 3 tipos: 24 tipos en total '+str(r[:3]))
        chk(r[3] and r[4] and r[5] and r[6]==[],'los 16 tipos nuevos traen nombre y texto en los dos idiomas, 2 pasivas de veteranía y las pasivas de rango de su familia')
        chk(t0==0,'con ?prueba la perilla de los tipos viene apagada')
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const base=Object.keys(CAMP.TIPOS_DE),a=new Set(),b=new Set();CAMP.T.tipos=0;for(let i=0;i<300;i++)a.add(CAMP.recCl());CAMP.T.tipos=1;let n=0;for(let i=0;i<600;i++){const c=CAMP.recCl();b.add(c);if(!base.includes(c))n++}CAMP.T.tipos=0;return [[...a].every(c=>base.includes(c)),b.size,n]})()")
        chk(r[0] and r[1]==24 and 220<r[2]<380,'apagada, los reclutas salen del tipo base; prendida, la mitad sale de uno de los dos tipos nuevos de su familia '+str(r))
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.plantel.push(CAMP.sold('Uno','antitanque','D'),CAMP.sold('Dos','rastreador','D'),CAMP.sold('Tres','telefonista','D'));CAMP.turbo=false;const t=P.plantel.find(s=>s.nom==='Tres');return [CAMP.famN('tirador'),CAMP.famN('antitanque'),CAMP.famN('guia'),/s-telefonista/.test(t.rt||''),/s-antitanque/.test(P.plantel.find(s=>s.nom==='Uno').rt||''),(()=>{const g={id:901,nom:'Viejo',cl:'guia',sx:'m',rt:'ret/s-senalero-m1.jpg'};CAMP.retPon(g);const c={id:902,nom:'Sana',cl:'practicante',rt:'ret/s-camillero-h2.jpg',sx:'h'};return [g.rt,CAMP.fotoS(c)]})()]})()")
        chk(r[0]==3 and r[1]==3 and r[2]==2,'el tope por familia cuenta a todos sus tipos (1 Tirador + Antitanque + Rastreador = 3 Tiradores) '+str(r))
        chk(r[3] and r[4],'cada tipo usa sus propios retratos (16-dic: ya llegaron los de Telefonista, Guía y Practicante)')
        chk(r[5][0].startswith('ret/s-guia-m') and '/s-practicante-h' in r[5][1],'al soldado guardado con el retrato prestado de su familia se le cambia por uno de su tipo, del mismo sexo '+str(r[5]))
        r=await ev("(()=>{CAMP.T.rangos=1;const m={};for(const c of ['bar','telefonista','guia','trinchero','incendiario'])m[c]=[...new Set(Array.from({length:80},()=>CAMP.sold('X',c,'A').pr.slice(0,2)).flat())];CAMP.T.rangos=0;CAMP.P.plantel=CAMP.P.plantel.filter(s=>s.nom!=='X');return [m,Object.keys(m).every(c=>!m[c].some(k=>(CAMP.PR_NO[c]||[]).includes(k))),m.bar.length]})()")
        chk(r[1] and r[2]==3,'a cada tipo no le toca la pasiva de rango de su familia que no le sirve (al BAR, ni Barrido ni Cañón caliente) '+str(r[0].get('bar')))
        # ---------------- Antitanque ----------------
        sec='[Antitanque]';await ev(A("[['Artillero blindado','El Portero','Caminante'],['El Buzo']]",",cl:{1:'antitanque'}"))
        r=await ev("(async()=>{const a=zn('Artillero blindado'),c=zn('Caminante'),bz=zn('El Buzo'),o=[prev(1,a),await pega(1,a),await pega(2,a),await pega(1,c),await pega(2,c),await pega(1,bz),await pega(2,bz)];return o})()")
        chk(r==[5,5,3,5,5,5,3],'5 perforante: le entra completo al blindado, al que cubre la puerta del Portero y al Buzo; el Tirador de 7 se queda en 3, 5 y 3 '+str(r))
        # ---------------- Rastreador ----------------
        sec='[Rastreador]';await ev(A("[['Perro infectado']]",",cl:{1:'rastreador'}"))
        r=await ev("(async()=>{const z=zn('Perro infectado');quieta(z);const o=[un(2).oculto,await pega(1,z),CAMP.kz0(z).olf,CAMP.kz(z).olf===undefined];await ronda(.99);o.push(un(2).oculto);await ronda(.99);o.push(un(2).oculto,CAMP.kz(z).olf);return o})()")
        chk(r[:4]==[True,3,1,True],'3 de bala y el zombi pierde su reacción '+str(r[:4]))
        chk(r[4] is True and r[5] is False and r[6]==1,'esa ronda el Perro no olfatea al Tirador oculto; a la siguiente ya volvió a olfatear '+str(r[4:]))
        await ev(A("[['Tanquista infectado','Caminante']]",",cl:{1:'rastreador'}"))
        r=await ev("(async()=>{const z=zn('Tanquista infectado');await pega(1,z);z.hp=1;await juega('molotov',{z});return [zs().some(x=>x.n==='Tanquista infectado'),!!z.renacio]})()")
        chk(r==[False,False],'el Tanquista al que hirió no renace del fuego '+str(r))
        # ---------------- Bazuquero ----------------
        sec='[Bazuquero]';await ev(A("[['Caminante','Caminante','Caminante']]",",cl:{1:'bazuquero'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const h=g.map(z=>z.hp),p=prev(1,g[0]);await pega(1,g[0]);const d=g.map((z,i)=>h[i]-z.hp),n1=CAMP.tipoNo(un(1));await ronda();const n2=(CAMP.tipoNo(un(1))||[])[1],x=await pega(1,g[0]);await ronda();const y=await pega(1,g[0]);return [p,d,n1,n2,x,y]})()")
        chk(r[0]==8 and r[1]==[8,2,2],'8 de explosión a uno y 2 al resto de su agrupación '+str(r[:2]))
        chk(r[2] is None and r[3]=='RECARGA' and r[4]==0 and r[5]==8,'la ronda siguiente recarga y no dispara; a la otra vuelve a tirar '+str(r[2:]))
        # ---------------- Mortero ----------------
        sec='[Mortero]';await ev(A("[['Caminante','Caminante','Caminante'],['Caminante']]",",cl:{2:'mortero',1:'mortero'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const h=g.map(z=>z.hp),a=await pega(2,g[0]),m=CAMP.C.mort.length,mk=g[0].mor,fr=[CAMP.alcanza(un(1)),await pega(1,g[3])];await ronda();return [a,m,mk,fr,g.map((z,i)=>h[i]-z.hp),CAMP.C.mort.length,g[0].mor]})()")
        chk(r[0]==0 and r[1]==1 and r[2]==1,'la granada no pega al tirarla: queda en el aire y la agrupación queda marcada '+str(r[:3]))
        chk(r[3]==[False,0],'desde el frente no puede emplazarlo '+str(r[3]))
        chk(r[4]==[3,3,3,0] and r[5]==0 and r[6]==0,'cae al empezar tu siguiente turno: 3 a toda la agrupación marcada y nada a la otra '+str(r[4:]))
        await ev(A("[['Caminante','Caminante'],['Caminante']]",",cl:{2:'mortero'}"))
        r=await ev("(async()=>{const g=zs();g[2].atq=0;g[0].hp=g[1].hp=3;g[0].atq=g[1].atq=4;await pega(2,g[0]);const d=await ronda(.5);return [Object.keys(d).length>0,zs().length]})()")
        await ev(A("[['Caminante','Caminante'],['Caminante']]",",cl:{2:'mortero'},pas:{2:'espoleta'}"))
        r2=await ev("(async()=>{const g=zs();g[2].atq=0;g[0].hp=g[1].hp=3;g[0].atq=g[1].atq=4;await pega(2,g[0]);const d=await ronda(.5);return [Object.keys(d).length>0,zs().length]})()")
        chk(r==[True,1] and r2==[False,1],'sin pasiva, los marcados alcanzan a pegar antes de que caiga; con Espoleta corta cae al terminar tu turno y ya no pegan '+str([r,r2]))
        # ---------------- Incendiario ----------------
        sec='[Incendiario]';await ev(A("[['Caminante','Caminante']]",",cl:{2:'incendiario'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const o=[CAMP.alcanza(un(2)),un(2).gran,CAMP.marcasU(un(2)).includes('●●●')];const m=CAMP.C.muni;const h=g.map(z=>z.hp);await pega(2,g[0]);o.push(g.map((z,i)=>h[i]-z.hp),g.map(z=>z.quema),m-CAMP.C.muni,un(2).gran);await pega(2,g[0]);await pega(2,g[0]);const h2=g.map(z=>z.hp);await pega(2,g[0]);o.push(un(2).gran,g.map((z,i)=>h2[i]-z.hp));return o})()")
        chk(r[0] and r[1]==3 and r[2],'ataca desde atrás y lleva 3 botellas, que se ven en su ficha '+str(r[:3]))
        chk(r[3]==[1,1] and r[4]==[2,2] and r[5]==0 and r[6]==2,'1 de fuego a toda la agrupación, arde 2 rondas y no gasta munición '+str(r[3:7]))
        chk(r[7]==0 and r[8]==[2,0],'sin botellas saca la pistola: 2 de bala a uno '+str(r[7:]))
        # ---------------- Cremador ----------------
        sec='[Cremador]';await ev(A("[['Caminante','Caminante']]",",cl:{3:'cremador'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const d=await pega(3,g[0]);const o=[d,g[0].quema,g[1].quema||0];g[0].hp=1;await ronda();o.push(zs().length,g[1].quema>0,CAMP.alcanza(Object.assign({},un(3),{pos:3})));return o})()")
        chk(r[:3]==[4,3,0],'4 de fuego a uno solo y lo deja ardiendo 3 rondas '+str(r[:3]))
        chk(r[3]==1 and r[4] and r[5] is False,'si muere ardiendo, el fuego salta al siguiente de su agrupación; solo ataca desde el frente '+str(r[3:]))
        await ev(A("[['Tanquista infectado','Caminante']]",",cl:{3:'cremador'}"))
        r=await ev("(async()=>{const z=zn('Tanquista infectado');z.hp=2;await pega(3,z);return [zs().some(x=>x.n==='Tanquista infectado'),!!z.renacio]})()")
        chk(r==[False,False],'con el Cremador en pie, lo que muere ardiendo no se vuelve a levantar '+str(r))
        # ---------------- Subfusilero ----------------
        sec='[Subfusilero]';await ev(A("[['Caminante','Caminante','Caminante']]",",cl:{3:'subfusilero'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const h=()=>g.map(z=>z.hp);let a=h();const p=prev(3,g[0]);await pega(3,g[0]);let b=h();const o=[p,a.map((x,i)=>x-b[i])];un(3).usado=false;CAMP.C.mando=3;a=h();await CAMP.atacar(un(3),g[0],{otro:g[1]});b=h();o.push(a.map((x,i)=>x-b[i]));g[0].hp=2;a=h();await pega(3,g[0]);b=h();o.push(a.map((x,i)=>x-b[i]).filter(x=>x>0).sort());return o})()")
        chk(r[0]==6 and r[1]==[6,0,0],'dos ráfagas de 3 al mismo zombi '+str(r[:2]))
        chk(r[2]==[3,3,0],'apuntando entre dos, una ráfaga a cada uno '+str(r[2]))
        chk(r[3]==[3,3],'si la primera lo mata, la segunda se va al siguiente de la agrupación '+str(r[3]))
        # ---------------- Trinchero ----------------
        sec='[Trinchero]';await ev(A("[['Centinela ciego','Caminante']]",",cl:{3:'trinchero'}"))
        r=await ev("(async()=>{const z=zn('Centinela ciego');zs().forEach(quieta);const m=CAMP.C.muni,d=await pega(3,z),o=[d,m-CAMP.C.muni,z.sang,z.oyo===CAMP.C.ronda];let h=z.hp;await ronda();o.push(h-z.hp);h=z.hp;await ronda();o.push(h-z.hp);h=z.hp;await ronda();o.push(h-z.hp);return o})()")
        chk(r[:4]==[4,0,2,False],'4 de filo, sin munición y sin ruido (el Centinela ciego no lo oye); el zombi queda sangrando '+str(r[:4]))
        chk(r[4:]==[2,2,0],'pierde 2 por ronda, 2 rondas '+str(r[4:]))
        # ---------------- BAR ----------------
        sec='[BAR]';await ev(A("[['Carroñero']]",",cl:{1:'bar'}"))
        r=await ev("(async()=>{const z=zn('Carroñero');z.atq=6;const d=await pega(1,z),o=[d,CAMP.atqZ?0:0,z.supr,CAMP.kz0(z).roba,CAMP.kz(z).roba===undefined];const m=CAMP.C.muni;await ronda(.5);o.push(m-CAMP.C.muni);const m2=CAMP.C.muni;await ronda(.5);o.push(m2-CAMP.C.muni);return o})()")
        chk(r[0]==3 and r[2]==2 and r[3]==5 and r[4],'3 de bala a uno y lo suprime fuerte: pega 2 menos y pierde su ataque especial '+str(r[:5]))
        chk(r[5]==0 and r[6]==5,'callado, el Carroñero no te arranca munición esa ronda; a la siguiente sí '+str(r[5:]))
        await ev(A("[['Carroñero']]",",cl:{1:'bar'}"))
        r=await ev("(async()=>{const z=zn('Carroñero');z.elite=1;await pega(1,z);return [z.supr,z.calla==null]})()")
        chk(r==[2,True],'a un élite solo le baja el golpe: no lo calla '+str(r))
        # ---------------- Ametralladora pesada ----------------
        sec='[Pesada]';await ev(A("[['Caminante','Caminante']]",",cl:{2:'pesada'}"))
        r=await ev("(async()=>{const g=zs();g.forEach(quieta);const o=[(CAMP.tipoNo(un(2))||[])[1],await pega(2,g[0])];await ronda();const h=g.map(z=>z.hp);o.push(CAMP.tipoNo(un(2)));await pega(2,g[0]);o.push(g.map((z,i)=>h[i]-z.hp),g.map(z=>z.supr));await ronda();CAMP.C.mando=3;CAMP.mover(un(2),4);o.push((CAMP.tipoNo(un(2))||[])[1],await pega(2,g[0]));CAMP.C.mando=3;CAMP.C.movio=false;CAMP.mover(un(2),0);o.push(CAMP.alcanza(un(2)));return o})()")
        chk(r[0]=='EMPLAZA' and r[1]==0,'la ronda que entra no dispara: la está emplazando '+str(r[:2]))
        chk(r[2] is None and r[3]==[4,4] and r[4]==[1,1],'después, 4 de bala a toda la agrupación y los que hiere pegan 1 menos '+str(r[2:5]))
        chk(r[5]=='EMPLAZA' and r[6]==0 and r[7] is False,'si se mueve, esa ronda no dispara; y al frente no puede emplazarla '+str(r[5:]))
        # ---------------- Minador ----------------
        sec='[Minador]';await ev(A("[['Caminante']]",",cl:{5:'minador'}"))
        r=await ev("(async()=>{const z=zs()[0];z.atq=1;const mi=()=>CAMP.C.mesa.filter(u=>u.mina).map(u=>u.pos).sort();CAMP.C.mesa.forEach(u=>u.mina=0);await CAMP.rondaTipos();const a=mi();await CAMP.rondaTipos();await CAMP.rondaTipos();const b=mi();await CAMP.rondaTipos();const c=mi(),h=z.hp;await ronda(.5);return [a.length,b,c,h-z.hp,mi().length,un(5).sacos||0]})()")
        chk(r[0]==1 and r[1]==[0,1,2] and r[2]==[0,1,2],'cada ronda pone una mina delante de un soldado del frente, y nunca atrás '+str(r[:3]))
        chk(r[3]==5 and r[4]==3,'el primer zombi que ataca al minado recibe 5, y al turno siguiente el Minador repone la mina '+str(r[3:5]))
        await ev(A("[['Caminante']]",",cl:{5:'minador'},pas:{5:'dosminas'}"))
        r=await ev("(async()=>{CAMP.C.mesa.forEach(u=>u.mina=0);await CAMP.rondaTipos();return CAMP.C.mesa.filter(u=>u.mina).length})()")
        chk(r==2,'con Dos minas pone 2 por ronda '+str(r))
        # ---------------- Parapetero ----------------
        sec='[Parapetero]';await ev("(async()=>{await listo([],{g:[['Caminante']],form:{3:1,5:2},sinBeng:1,turbo:1,cl:{5:'parapetero'}});llano();return true})()")
        r=await ev("(async()=>{const z=zs()[0];z.atq=5;const o=[CAMP.blindDe?0:0,un(5).fijo,un(5).cub,!!CAMP.cubDe(un(3)),CAMP.marcasU(un(3)).includes('◈')];const d=await ronda(.5);o.push(d);return o})()")
        chk(r[1]==2 and r[2]==1 and r[3] and r[4],'Blindaje 2 y cubre a su vecino, que lleva la marca del escudo '+str(r[1:5]))
        chk(r[5]=={'5':3},'el golpe que iba para el vecino le pega al Parapetero (5 menos su blindaje 2) y el vecino sale limpio '+str(r[5]))
        await ev(A("[['Caminante']]",",cl:{5:'parapetero'}"))
        r=await ev("(()=>{zs().forEach(quieta);CAMP.turbo=false;const a=un(5).cub,t=sel(5).includes('CUBRIR');CLIC('[data-a=tCubre]');const b=un(5).cub;CAMP.C.sel={t:'u',i:idx(5)};CAMP.pintar();CLIC('[data-a=tCubre]');const c=un(5).cub;CAMP.turbo=true;return [a,t,b,c]})()")
        chk(r[1] and sorted([r[0],r[2]])==[1,4] and r[3]==r[0],'con CUBRIR cambia de vecino: el de al lado o el de atrás '+str(r))
        # ---------------- Practicante ----------------
        sec='[Practicante]';await ev("(async()=>{await listo([],{g:[['Caminante']],form:{1:0,4:4},sinBeng:1,turbo:1,grave:1,cl:{4:'practicante'}});llano();return true})()")
        r=await ev("(async()=>{const z=zs()[0];S(1).hp=10;CAMP.curar(un(4),un(1));const o=[S(1).hp];un(1).fijo=0;S(1).hp=1;z.atq=9;await ronda(.5);o.push(S(1).graves,un(1).grave>0);z.atq=0;un(4).usado=false;CAMP.C.mando=3;CAMP.curar(un(4),un(1));o.push(S(1).graves,S(1).hp,un(1).grave||0);return o})()")
        chk(r[0]==12,'su orden cura 2 '+str(r[0]))
        chk(r[1]==1 and r[2] and r[3]==0 and r[4]==2 and r[5]==0,'al levantar a un herido de gravedad no le cuenta la cruz '+str(r[1:]))
        await ev("(async()=>{await listo([],{g:[['Caminante']],form:{1:0,4:4},sinBeng:1,turbo:1,grave:1});llano();return true})()")
        r=await ev("(async()=>{const z=zs()[0];un(1).fijo=0;S(1).hp=1;z.atq=9;await ronda(.5);z.atq=0;un(4).usado=false;CAMP.C.mando=3;CAMP.curar(un(4),un(1));return [S(1).graves,S(1).hp]})()")
        chk(r==[1,3],'el Camillero sigue igual: cura 3 y la cruz sí cuenta '+str(r))
        # ---------------- Capellán ----------------
        sec='[Capellán]';await ev(A("[['Caminante']]",",cl:{4:'capellan'}"))
        r=await ev("(()=>{zs().forEach(quieta);un(1).pancho=true;S(1).hp=20;un(2).sangra=2;un(2).acido=1;un(3).sangra=2;const m=CAMP.C.mando;CAMP.curar(un(4),un(1));const o=[un(1).pancho,S(1).hp,un(2).sangra,un(2).acido,un(3).sangra,m-CAMP.C.mando];un(4).usado=false;un(5).pancho=true;CAMP.curar(un(4),un(5));o.push(un(5).pancho);return o})()")
        chk(r[0] is False and r[1]==22 and r[5]==1,'su orden cura 2 y le devuelve el nombre a un Pancho, por 1 de Mando '+str(r))
        chk(r[2]==0 and r[3]==0 and r[4]==2,'le quita el sangrado y el ácido a toda su fila (la de atrás), no a la otra '+str(r[2:5]))
        chk(r[6] is False,'aunque el Pancho esté entero, lo puede nombrar '+str(r[6]))
        # ---------------- Telefonista ----------------
        sec='[Telefonista]';await ev(A("[['La Interferencia','Usurero','Emboscador']]",",cl:{1:'telefonista'}"))
        r=await ev("(async()=>{const C=CAMP.C;zs().forEach(z=>{z.atq=1});C.mano=[];C.mando=3;const o=[CAMP.tipoOrden(un(1)),C.mano.length,C.mando,un(1).usado,CAMP.hayTel()];await ronda(.5);o.push(C.jam,C.usuK==null,C.mano.length>=CAMP.T.mano);return o})()")
        chk(r[:4]==[True,2,2,True],'su orden: robas 2 cartas por 1 de Mando '+str(r[:4]))
        chk(r[4] and r[5]==0 and r[6] and r[7],'con él en la mesa la Interferencia no te quita Mando, el Usurero no te encarece y el Emboscador no te quita carta '+str(r[4:]))
        await ev(A("[['La Interferencia','Usurero','Emboscador']]"))
        r=await ev("(async()=>{const C=CAMP.C;zs().forEach(z=>{z.atq=1});await ronda(.5);return [C.jam,C.usuK!=null||C.mano.every(k=>!(CAMP.CARTAS[k].m>0)),C.mano.length<CAMP.T.mano]})()")
        chk(r[0]==1 and r[2],'sin Telefonista sí lo hacen '+str(r))
        # ---------------- Guía ----------------
        sec='[Guía]';await ev(A("[['Caminante']]",",cl:{1:'guia'}"))
        r=await ev("(async()=>{const C=CAMP.C;zs().forEach(quieta);C.mando=3;const d0=CAMP.danoVer(un(3)).d,o=[CAMP.tipoOrden(un(1)),C.guia,C.mando];CAMP.mover(un(3),2);o.push(C.mando,C.guia,CAMP.danoVer(un(3)).d-d0,CAMP.danoVer(un(5)).d>0,un(5).guiaR===C.ronda);CAMP.mover(un(2),4);o.push(C.mando,C.guia);CAMP.mover(un(3),1);o.push(C.mando);const L=CAMP.porqueD?CAMP.porqueD(un(3)):null;await ronda();o.push(CAMP.danoVer(un(3)).d-d0,C.guia||0);return o})()")
        chk(r[:3]==[True,2,2],'su orden cuesta 1 de Mando y da 2 movimientos '+str(r[:3]))
        chk(r[3]==2 and r[4]==1 and r[5]==1 and r[7],'el movimiento sale gratis y los dos que cambian de puesto hacen 1 más '+str(r[3:8]))
        chk(r[8]==2 and r[9]==0 and r[10]==1,'el segundo también es gratis; el tercero ya cuesta Mando '+str(r[8:11]))
        chk(r[11]==0 and r[12]==0,'el premio dura esa ronda '+str(r[11:]))
        # ---------------- la familia manda ----------------
        sec='[Familia]';await ev(A("[['Caminante']]",",cl:{2:'antitanque',5:'minador',3:'subfusilero'}"))
        r=await ev("(async()=>{zs().forEach(quieta);const z=zs()[0];const a=await juega('trazadora',{u:un(2)});const o=[un(2).traz>0];z.hp=1;un(3).blind=0;un(5).blind=0;await pega(3,z);o.push(!!CAMP.P.sin.trinchera);return o})()")
        chk(r[0],'las cartas van por familia: las trazadoras le sirven al Antitanque')
        chk(r[1],'las sinergias van por familia: un Subfusilero que mata junto a un Minador hace Trinchera')
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;const m=CAMP.sold('Topo','minador','D');P.plantel.push(m);P.van=[1,2,3,m.id];CAMP.turbo=false;const q=CAMP.obstQuien({t:'tierra'});return [q&&q.cl,!!CAMP.ofLinea(m,'ob_ve'),(CAMP.ofLinea(m,'ob_abre')||{}).cl]})()")
        chk(r[0]=='minador' and r[1] and r[2]=='zapador','los obstáculos van por familia: el Minador cava el bulto de tierra y habla con las frases del Zapador '+str(r))
        # ---------------- en pantalla ----------------
        sec='[Pantalla]';await ev(A("[['Caminante','Caminante']]",",cl:{1:'telefonista',3:'trinchero',5:'guia',2:'mortero'}"))
        r=await ev("(async()=>{zs().forEach(quieta);const z=zs()[0];await pega(3,z);await pega(2,z);CAMP.turbo=false;const t1=sel(1),b1=!!document.querySelector('[data-a=tOrden]'),t5=sel(5);CAMP.C.sel=null;CAMP.pintar();const zt=document.querySelector('#camp .cZ').textContent;CAMP.C.zoomS=null;CAMP.turbo=true;return [t1.includes('LÍNEA'),b1,t5.includes('GUIAR'),/MORTERO/.test(zt),/SANGRA 2/.test(zt)]})()")
        chk(r[0] and r[1] and r[2],'el Telefonista trae su botón LÍNEA y el Guía su botón GUIAR '+str(r[:3]))
        chk(r[3] and r[4],'en la ficha del zombi se ve que le va a caer el mortero y que sangra '+str(r[3:]))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
