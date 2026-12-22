# t385 · v0.99.91 · BETA 2: TODAS LAS CARTAS + combos + mazo de prueba. Comprueba en pelea que cada combo hace lo que dice. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:600])
# mesa limpia: 3 zombis de 60 en una agrupación y los soldados que se pidan; mz = la mano exacta
PON="""async(o)=>{CAMP.turbo=true;CAMP.arena();const A=CAMP.ARN.cfg;A.tab='zombis';A.zs=['Caminante','Caminante','Caminante'];A.noche=0;A.he=o.he||'medico';A.sq=(o.sq||['zapador','escopetero','tirador','tirador','capellan']).map(c=>[c,'C']);A.mz=null;A.pri=[];CAMP.T.azar=0;await CAMP.arVa();const C=CAMP.C;C.grupos=[C.grupos.flat().concat(C.olas.slice(1).flat(2)).slice(0,3)];C.olas=[C.grupos,[]];C.ola=1;window.G=C.grupos[0];G.forEach(z=>{z.hp=z.max=60;z.quema=0;z.supr=0;z.marca=0;z.atq=2});C.mando=9;C.muni=200;C.mano=[];C.tr=[];CAMP.P.plantel.forEach(s=>{s.hp=s.hpMax=60;s.car=null});while(C.cola.length)await CAMP.entra(C.cola.shift());C.mesa.forEach(u=>{u.usado=false;u.blind=0;u.fijo=0;u.oculto=false});CAMP.P.ident={};window.J=async(k,b)=>{C.mano.push(k);const i=C.mano.length-1,q=b===undefined?undefined:typeof b==='number'?{z:G[b]}:b;await CAMP.jugarCarta(i,q)};window.V=()=>G.map(z=>60-z.hp);return [C.mesa.map(u=>[u.cl,u.pos]),G.length]}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");camp=await ev("localStorage.getItem(CAMP.CLAVE)")
        async def j(js,**o):
            r=await pg.evaluate(PON,o)
            if r[1]!=3:print('mesa',r)
            return await ev("(async()=>{const C=CAMP.C;"+js+"})()")
        # --- el catálogo
        await ev("CAMP.turbo=false;CAMP.arena()");r=await ev("({t:CAMP.caTodas().length,s:CAMP.caSolas(),mal:CAMP.COMBOS.filter(c=>c.k.concat(c.q||[]).some(k=>!CAMP.CARTAS[k])).map(c=>c.n),m:CAMP.mazoHe('fusilero').length})")
        chk('102 cartas, 17 en el inicial y todos los combos usan cartas que existen',r['t']==102 and r['m']==17 and not r['mal'],r);print('sin combo',len(r['s']),r['s'])
        await ev("document.querySelector('[data-a=caAb]').click()");await pg.wait_for_timeout(300)
        chk('salen todas con su dibujo',await ev("document.querySelectorAll('.caG .caI .ct').length")==102)
        for t,n in (('fuego',11),('arti',11),('emb',16),('fortin',19),('asalto',25),('sin',20)):
            await ev(f"document.querySelector('[data-a=caT][data-id2={t}]').click()");chk('familia '+t,await ev("document.querySelectorAll('.caG .caI').length")==n)
        await ev("document.querySelector('[data-a=caT][data-id2=combos]').click()");chk('salen los combos',await ev("document.querySelectorAll('[data-sc=ca] .caB').length")==await ev("CAMP.COMBOS.length"))
        r=await ev("(()=>{const mal=[];CAMP.COMBOS.forEach((c,i)=>{CAMP.ARN.cfg.mz=null;CAMP.ARN.cfg.pri=[];CAMP.ARN.vc.t='combos';CAMP.pintar();document.querySelector(`[data-sc=ca] [data-a=caP][data-id2=\"${i}\"]`).click();const A=CAMP.ARN.cfg;if(!c.k.every(k=>A.mz.includes(k))||A.pri.length!==c.k.length||(c.h&&A.he!==c.h))mal.push(c.n)});return mal})()");chk('PROBARLO mete las cartas de cada combo',not r,r)
        await ev("CAMP.turbo=true");r=await ev("(async()=>{const mal=[];for(let i=0;i<CAMP.COMBOS.length;i++){const c=CAMP.COMBOS[i];CAMP.arena();const A=CAMP.ARN.cfg;A.mz=null;A.pri=[];CAMP.ARN.vc={t:'combos',k:'garand',m:0};CAMP.pintar();document.querySelector(`[data-sc=ca] [data-a=caP][data-id2=\"${i}\"]`).click();await CAMP.arVa();const m=CAMP.C?CAMP.C.mano.slice():[];const q=c.k.filter(k=>!m.includes(k));if(q.length)mal.push([c.n,q,m]);CAMP.C&&CAMP.arFin(0,1)}return mal})()");chk('las cartas del combo salen en la primera mano',not r,r)
        await ev("CAMP.arena();CAMP.ARN.cfg.mz=null;CAMP.ARN.cfg.pri=[];CAMP.ARN.vc={t:'todas',k:'katana',m:0};CAMP.turbo=false;CAMP.pintar();document.querySelector('[data-a=caM]').click()");r=await ev("[CAMP.ARN.cfg.mz.length,CAMP.ARN.cfg.mz.includes('katana')]");chk('+ A MI MAZO agrega',r==[18,True],r)
        await ev("CAMP.turbo=true");r=await ev("(async()=>{await CAMP.arVa();return CAMP.P.mazo.length})()");chk('la pelea usa tu mazo, sin cartas de más',r==18,r);await ev("CAMP.arFin(0,1)")
        # --- lo que dice cada combo, medido
        r=await j("await J('fosforo',0);return [V(),G[0].quema]");r2=await j("await J('gasolina',0);await J('fosforo',0);return [V(),G[0].quema]");chk('Infierno: 3 → 6 y arden 3',r[0]==[3,3,3] and r2==[[6,6,6],3],[r,r2])
        r=await j("await J('molotov',0);const q=G[0].quema;await J('combustible',0);const a=V(),q2=G[0].quema;await J('soplar');return [q,q2,a,V(),G[0].quema]");chk('Echarle leña: +2 rondas y cobra sin gastar',r[1]==r[0]+2 and r[3][0]>r[2][0] and r[4]==r[1],r)
        r=await j("await J('granada',0);return V()");r2=await j("await J('molotov',0);const a=V();await J('granada',0);return V().map((x,i)=>x-a[i])");r3=await j("await J('molotov',0);const a=V();await J('petardos');return V().map((x,i)=>x-a[i])");chk('Brasas y dinamita: 4 → 6; petardos 2 → 4',r==[4,4,4] and r2==[6,6,6] and r3==[4,4,4],[r,r2,r3])
        r=await j("await J('molotov',0);await J('tr_bidon');await J('reguero');G[0].hp=1;const a=[G[1].hp,G[2].hp];await CAMP.golpe(G[0],5,'bala');return [a,[G[1].hp,G[2].hp]]");chk('Reacción en cadena: el Bidón da 3 de fuego',r[1][0]==r[0][0]-3 and r[1][1]==r[0][1]-3,r)
        r=await j("G[0].quema=2;const a=CAMP.atqZ?CAMP.atqZ(G[0]):null;await J('humonegro');await J('zanja');return [a,CAMP.atqZ?CAMP.atqZ(G[0]):null,C.humoN,C.zanja]");chk('Llegan quemados: el que arde pega 1 menos',r[2]==1 and r[3]==1 and (r[0] is None or r[1]==r[0]-1),r)
        r=await j("await J('doblecarga');await J('crater');await J('granada',0);return [V(),G.map(z=>z.supr)]");chk('Carga completa: 4 → 6 y pegan menos',r[0]==[6,6,6] and all(x>=1 for x in r[1]),r)
        r=await j("await J('pedirfuego',0);const a=V();await CAMP.finRonda();return [a,V()]",sq=['zapador','escopetero','ametrallador','senalero','capellan']);r2=await j("await J('pedirfuego',0);await CAMP.finRonda();return V()",sq=['zapador','zapador','zapador','capellan','capellan']);chk('Fuego a la orden: 6 con Señalero, 4 sin él',min(r[1])>=6 and min(r2)==4,[r,r2])
        r=await j("await J('marcado',0);await J('gracia');return [V(),G[0].marca]");chk('Tiro de gracia: 3 o más y sigue marcado',r[0][0]>=3 and r[0][1]==0 and r[1]>0,r)
        r=await j("await J('contragolpe',0);const a=V();await J('cubierto');await J('contragolpe',0);return [a,V(),C.mesa.filter(u=>u.pos<3).map(u=>u.blind+u.fijo)]");chk('El muro pega: 0 → 6 a los tres',r[0]==[0,0,0] and r[1]==[6,6,6],r)
        r=await j("await J('firmes');await J('atrincherarse');G.forEach(z=>z.atq=0);await CAMP.finRonda();const a=V();C.mando=9;await J('contragolpe',0);return V().map((x,i)=>x-a[i])");chk('De aquí no me muevo: el Blindaje sigue a la otra ronda',r==[6,6,6],r)
        r=await j("await J('zonabatida');await J('browning',0);const a=V();await J('garand',0);return [a,V()[0]-a[0]]",he='fusilero');r2=await j("await J('garand',0);return V()[0]",he='fusilero');chk('Zona batida: el Garand sube de 4 a 7 contra un suprimido',r2==4 and r[1]==7,[r,r2])
        r=await j("await J('springfield',0);return V()[0]");r2=await j("await J('cobertura',0);await J('marcado',0);await J('springfield',0);return V()[0]");chk('Tiro al suprimido: 6 → 11',r==6 and r2==11,[r,r2])
        r=await j("const d0=C.mesa.filter(u=>u.pos<3).map(u=>CAMP.danoVer(u).d);await J('carguen');return [d0,C.mesa.filter(u=>u.pos<3).map(u=>CAMP.danoVer(u).d)]");chk('¡A la carga!: +2 al frente',all(y-x==2 for x,y in zip(*r)),r)
        r=await j("CAMP.P.plantel.forEach(s=>{s.pr=[];s.car=null});C.mando=2;C.muni=0;await J('sincuartel');await J('impetu');const m=C.mando;G[0].hp=3;await J('rematar',0);return [m,C.mando,C.muni,G[0].hp]");chk('Cadena de bajas: regresa 1 de Mando y da 10',r[1]==r[0]+1 and r[2]==10 and r[3]<=0,r)
        r=await j("await J('hacha',0);return V()[0]");r2=await j("await J('petardos');const a=V()[0];await J('hacha',0);return V()[0]-a");chk('Al herido, el hacha: 3 → 6',r==3 and r2==6,[r,r2])
        r=await j("C.mando0=C.mando;await J('luger',0);return V()[0]");r2=await j("C.mando0=C.mando;await J('cubierto');await J('luger',0);return V()[0]");chk('Orden y Luger: 3 → 6',r==3 and r2==6,[r,r2])
        r=await j("C.mano=['garand','ac_mira','ac_espe','ac_carg'];for(let i=0;i<3;i++)await CAMP.jugarCarta(1,{w:0});const m=C.muni;await CAMP.jugarCarta(0,{z:G[0]});return [V()[0],m-C.muni]",he='fusilero');chk('Arma completa: el Garand pega 12 y otros 12 con 10 de munición',r==[24,10],r)
        r=await j("await J('cafe');await J('humo');await J('relevo');return C.bono3||0",he='fusilero');chk('Tres cartas gratis: Sánchez da +2',r==1,r)
        r=await j("const u=C.mesa.find(u=>u.cl==='tirador');const d=()=>CAMP.danoVer(u).d,a=d();await J('trazadora',{u});await J('mira',{u});const b=d();await J('paciencia',{u});G.forEach(z=>z.atq=0);await CAMP.finRonda();return [a,b,d(),u.paciX]",sq=['zapador','escopetero','zapador','tirador','capellan']);chk('El tiro de su vida: +4 y al doble',r[1]==r[0]+4 and r[2]>=2*r[1]-1,r)
        r=await j("G.forEach(z=>z.prov=1);await J('thompson',0);return V()",sq=['zapador','escopetero','zapador','senalero','capellan']);chk('Todos juntos: Thompson 2 → 3',r==[3,3,3],r)
        await ev("CAMP.C&&CAMP.arFin(0,1);CAMP.turbo=false");chk('tu campaña guardada no se tocó',await ev("localStorage.getItem(CAMP.CLAVE)")==camp);chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
