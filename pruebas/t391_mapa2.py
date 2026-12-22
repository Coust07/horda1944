# t391 · v0.99.101 · BETA 2 · MAPA 2: los 36 enemigos por familia y sus escuadras, con resultados exactos. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:500])
LIB=r"""
window.esp=ms=>new Promise(r=>setTimeout(r,ms));
// arma una pelea exacta: g = agrupaciones de nombres. 5 soldados con 12 de vida, a la vista y sin blindaje, y la primera ronda del mapa 2 ya corrida
window.M2=async(g,o={})=>{CAMP.turbo=true;CAMP.T.azar=0;CAMP.T.puesto=0;if(CAMP.C)CAMP.arFin(0);CAMP.arena();const A=CAMP.ARN.cfg;A.pk=1;A.tab='zombis';A.zs=['Caminante'];CAMP.arVa();for(let i=0;i<300&&!(CAMP.C&&CAMP.fase==='pelea'&&!CAMP.C.turnoZ);i++)await esp(5);await esp(20);
 const C=CAMP.C;C.ronda=1;C.camp=0;C.campR=0;C.grupos=g.map(q=>q.map(n=>{const z=CAMP.zom(n);z.b3V=1;z.b3R=1;z.fp=1;z.adiYa=1;return z}));C.olas=[C.grupos];C.ola=1;C.tr=[];CAMP.P.ident={};window.Z=C.grupos.flat();C.mesa.forEach(u=>{u.blind=0;u.fijo=0;u.oculto=false;u.pq=null;u.s.hp=u.s.hpMax=12;u.usado=false;u.sacos=0;u.cd=9});C.mesa.sort((a,b)=>a.pos-b.pos);
 CAMP.P.salud=CAMP.P.saludMax=99;if(!o.sin)await CAMP.f2Ronda();return C};
window.HP=()=>CAMP.C.mesa.slice().sort((a,b)=>a.pos-b.pos).map(u=>u.s.hp);window.FIN=async()=>{CAMP.C.mesa.forEach(u=>{u.oculto=false;u.blind=0;u.fijo=0;if(u.pq)u.pq=null});await CAMP.finRonda();if(CAMP.C)CAMP.C.mesa.forEach(u=>{u.oculto=false})};
window.PZ=p=>CAMP.C.mesa.find(u=>u.pos===p&&u.s.hp>0);window.GA=async(L,d,t)=>{CAMP.C.area=1;CAMP.C.pasa=1;for(const z of L)await CAMP.golpe(z,d,t||'expl');CAMP.C.area=0;CAMP.C.pasa=0};window.G1=(z,d,t,pf)=>CAMP.golpe(z,d,t||'bala',pf);
window.QUIETO=()=>Z.forEach(z=>{z.atq=0});window.AT=z=>CAMP.f2At(z);1"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and E.append(m.text[:300]))
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await pg.evaluate(LIB)
        async def t(n,g,js,q,o='{}'):
            try:r=await pg.evaluate("async([g,o])=>{const C=await M2(g,o),P=CAMP.P;"+js+"}",[g,{} if o=='{}' else o])
            except Exception as e:r='ERROR '+str(e)[:400]
            chk(n,r==q,(r,'se esperaba',q))
        FZ='Bombero quemado';RU='Rueda de carro'
        # --- la lista
        r=await pg.evaluate("[CAMP.F2.length,CAMP.F2.reduce((o,q)=>(o[q[4]]=(o[q[4]]||0)+1,o),{}),CAMP.F2.filter(q=>q[9]).length,CAMP.F2_ESC.length,CAMP.F2.every(q=>q[7]&&q[8])]")
        chk('36 enemigos, 10 élites y minijefes, 10 escuadras, texto en los dos idiomas',r[0]==36 and r[2]==10 and r[3]==10 and r[4],r);print(r[1])
        r=await pg.evaluate("(()=>{CAMP.arena();return [1,2,3,4,5].map(n=>{CAMP.P.mapa.n=n;return [0,1,2].flatMap(t=>CAMP.mapaPozo(t)).filter(x=>CAMP.F2N[x]).length})})()");chk('la campaña no cambia: ninguno sale en el mapa todavía',r==[0]*5,r)
        # --- quién le da a quién
        await t('Fogonero: 1 más a las máquinas, nada a los demás',[['Fogonero',RU],[FZ,'Perro de chatarra']],"const a=Z.map(AT);await G1(Z[0],50);return [a,AT(Z[1])]",[[0,1,0,0],0])
        await t('Mensajero: 1 más a los zombis, no a él ni a las máquinas',[['Mensajero en llamas',FZ],[RU,'Caminante']],"return Z.map(AT)",[0,1,0,1])
        await t('Cura de hollín: 1 más a los demonios',[['Cura de hollín','Brasas'],[FZ]],"return Z.map(AT)",[0,1,0])
        await t('Pregonero: 2 más a los élites',[['Pregonero','Tanque podrido'],[FZ]],"return Z.map(AT)",[0,2,0])
        await t('El Colgado: 1 más a los que disparan',[['El Colgado','Fusilero de ceniza','Ametralladora fundida'],[FZ,'Cañón de carne']],"return Z.map(AT)",[0,1,1,0,1])
        await t('dos ayudantes iguales no se suman',[['Fogonero','Fogonero',RU]],"return Z.map(AT)",[0,0,1])
        await t('dos ayudas distintas sí se suman',[['Fogonero','Pregonero','Tanque podrido']],"return Z.map(AT)",[0,0,3])
        # --- campanas
        await t('la campana suena en la ronda 2 y no en la 3',[['Campanero',FZ]],"const L=[AT(Z[1])];Z[0].atq=0;await FIN();L.push(AT(Z[1]));await FIN();L.push(AT(Z[1]));return L",[0,1,0])
        await t('con la Campana rota el toque dura también la 3',[['Campanero','Campana rota',FZ]],"await FIN();const a=AT(Z[2]);await FIN();return [a,AT(Z[2])]",[1,1])
        await t('Silencio calla la campana',[['Campanero',FZ]],"C.silencio=1;await FIN();return AT(Z[1])",0)
        await t('Maestro: el toque cura 2 a todos',[['Campanero','Maestro de campanas',FZ]],"Z.forEach(z=>z.hp-=5);const a=Z.map(z=>z.hp);QUIETO();await FIN();return Z.map((z,i)=>z.hp-a[i])",[2,2,2])
        await t('sin Campanero, el Maestro toca en la ronda 3',[['Maestro de campanas',FZ]],"QUIETO();Z[1].atq=5;await FIN();const a=AT(Z[1]);await FIN();return [a,AT(Z[1])]",[0,1])
        # --- cañón
        await t('Cañón: marca al de más vida y a las 2 rondas le pega 9',[['Cañón de carne','Caminante']],"Z[1].atq=0;PZ(3).s.hp=12;C.mesa.forEach(u=>u.s.hp=u.pos===3?12:8);Z[0].mk=null;await CAMP.f2Ronda();const m=Z[0].mk.p[0];await FIN();const a=HP();await FIN();return [m,a,HP()]",[3,[8,8,8,12,8],[8,8,8,3,8]])
        await t('Cañón: si quitas al soldado no le pega a nadie',[['Cañón de carne']],"C.mesa.forEach(u=>u.s.hp=u.pos===1?12:8);Z[0].mk=null;await CAMP.f2Ronda();await FIN();const u=PZ(1);u.s.hp=0;await FIN();return HP().filter(h=>h>0)",[8,8,8,8])
        await t('Cañón escondido: el tiro solo no le entra, la ráfaga sí, y solo ya no se esconde',[['Cañón de carne',FZ]],"await G1(Z[0],4);const a=Z[0].hp;await GA(Z,2,'bala');const b=Z[0].hp;await G1(Z[1],50);await G1(Z[0],3);return [a,b,Z[0].hp,CAMP.trasBarr(Z[0])]",[14,12,9,False])
        await t('Cañón: con 5 de daño en una ronda vuelve a contar',[['Cañón de carne','Caminante']],"Z[1].atq=0;await FIN();const a=Z[0].mk.r-C.ronda;await GA([Z[0]],3,'bala');const b=Z[0].mk.r-C.ronda;await GA([Z[0]],2,'bala');const c=Z[0].mk.r-C.ronda;await FIN();return [a,b,c,HP().every(h=>h===12)]",[0,0,2,True])
        # --- perros
        await t('Perro mecha: a las 2 rondas explota, 5 y 2 a los de al lado',[['Perro mecha','Caminante','Caminante']],"Z[1].atq=Z[2].atq=0;await FIN();const a=HP();await FIN();return [a,HP(),Z[0].hp<=0]",[[12]*5,[7,10,12,10,12],True])
        await t('Perro mecha: si lo matas explota entre los suyos, 3 a cada uno',[['Perro mecha','Bombero quemado','Bombero quemado'],['Bombero quemado']],"await G1(Z[0],9);return Z.map(z=>z.hp)",[-4,12,12,15])
        await t('Perro mecha: suprimido se atrasa',[['Perro mecha','Caminante']],"Z[1].atq=0;await FIN();Z[0].supr=1;await FIN();return [HP(),Z[0].hp>0]",[[12]*5,True])
        await t('Perro de chatarra: 2 menos de bala, y muerde',[['Perro de chatarra']],"await G1(Z[0],4);const a=Z[0].hp;await FIN();return [a,HP()[0],PZ(0).sangra>0]",[4,9,True])
        # --- batería
        await t('Alambre vivo: enreda 2 rondas y curarlo lo suelta',[['Alambre vivo']],"C.mando=9;const u=PZ(0);await FIN();const a=CAMP.f2NoMv(u,1);await FIN();const b=CAMP.f2NoMv(u,1);u.sangra=0;CAMP.limpiaEst(u);return [a,b,CAMP.f2NoMv(u,1)]",[True,True,False])
        await t('Incendiario: cada golpe que hiere quita 1 de blindaje',[['Incendiario infectado']],"const u=PZ(0);u.fijo=0;await CAMP.finRonda();u.fijo=3;u.blind=0;return [CAMP.blindDe(u),u.s.hp]",[2,10])
        await t('Ametralladora: 3 de 1, y el blindaje cuenta en cada tiro',[['Ametralladora fundida']],"const h=()=>HP().reduce((a,b)=>a+b,0),a=h();await FIN();const b=h();C.mesa.forEach(u=>u.fijo=1);await CAMP.finRonda();return [a-b,b-h()]",[3,0])
        await t('Humo: la mitad al tiro solo, completa el área, y se va en 3 rondas',[['Humo de fábrica',FZ],[RU]],"QUIETO();await G1(Z[1],7);const a=15-Z[1].hp;await GA([Z[1]],3);const b=15-a-Z[1].hp;await FIN();await FIN();const v=Z[0].hp>0;await FIN();return [a,b,v,Z[0].hp]",[4,3,True,0])
        await t('Tiro de hollín: 3 al que siga en el puesto',[['El Tiro de hollín']],"const p=Z[0].mk.p[0];await FIN();return [PZ(p).s.hp,HP().filter(h=>h===12).length]",[9,4])
        await t('Tiro de hollín: prefiere al enredado',[['El Tiro de hollín']],"PZ(4).enr=5;Z[0].mk=null;const L=new Set();for(let i=0;i<20;i++){await CAMP.f2Ronda();L.add(Z[0].mk.p[0])}return [...L]",[4])
        # --- ceniza
        await t('Cuerda de presos: 4, 6, 6, 4 de ataque según cuántos queden',[['Cuerda de presos']],"return [16,12,8,4].map(h=>{Z[0].hp=h;return CAMP.atqZ?CAMP.atqZ(Z[0]):0})",[4,6,6,4])
        await t('Cuerda de presos: el tiro solo se lleva uno, la ráfaga les da a todos',[['Cuerda de presos']],"await G1(Z[0],9);const a=Z[0].hp;await GA(Z,2,'bala');return [a,Z[0].hp]",[12,6])
        await t('Brasas: por fuego se vuelven a prender una vez; por bala no',[['Brasas'],['Brasas']],"await GA([Z[0]],3,'fuego');const a=Z[0].hp;await GA([Z[0]],3,'fuego');await GA([Z[1]],3,'expl');return [a,Z[0].hp,Z[1].hp]",[15,0,0])
        await t('Carretero: con 3 muertos vuelca 3 a todo el frente',[['Carretero de cadáveres','Caminante'],['Caminante','Caminante']],"Z[0].atq=0;for(const z of Z.slice(1))await G1(z,99);const a=Z[0].cuer;await FIN();return [a,HP(),Z[0].cuer]",[3,[9,9,9,12,12],0])
        await t('Cocinero: todos se curan 1',[['Cocinero del frente',FZ],[RU]],"QUIETO();Z.forEach(z=>z.hp-=4);await FIN();return Z.map(z=>z.max-z.hp)",[3,3,3])
        await t('Cura de hollín: los demonios se curan 1',[['Cura de hollín','Humo de fábrica'],[FZ]],"QUIETO();Z.forEach(z=>z.hp-=4);await FIN();return Z.map(z=>z.max-z.hp)",[4,3,4])
        await t('Mensajero: se quema 2 por ronda',[['Mensajero en llamas']],"Z[0].atq=0;await FIN();return Z[0].hp",7)
        # --- fragua
        await t('Fogonero: no le entra el fuego',[['Fogonero']],"await G1(Z[0],5,'fuego');CAMP.prende(Z[0],2);return [Z[0].hp,Z[0].quema]",[10,0])
        await t('Estufa: pone al rojo al que más pega',[['Estufa de campaña',FZ],['Caminante']],"return Z.map(AT)",[0,2,0])
        await t('Soldador: avisa en la ronda 2 y en la 3 los junta',[['El Soldador','Soldado de plomo','Fundido a medias']],"QUIETO();Z[1].atq=2;Z[2].atq=4;C.mesa.forEach(u=>u.s.hp=u.s.hpMax=99);await FIN();const s=!!Z[0].sol;await FIN();const v=C.grupos.flat().filter(z=>z.hp>0),x=v.find(z=>z.dos);return [s,v.length,x&&[x.hp,x.atq,CAMP.kz?CAMP.kz(x).blin:0]]",[True,2,[24,6,1]])
        await t('Soldador: si tumbas a uno no suelda',[['El Soldador','Soldado de plomo','Fundido a medias']],"QUIETO();await FIN();await G1(Z[2],99);await FIN();return C.grupos.flat().filter(z=>z.hp>0).some(z=>z.dos)",False)
        await t('Lanzallamas: en la ronda 2 barre el frente',[['Lanzallamas infectado']],"Z[0].atq=0;await FIN();const a=HP();await FIN();return [a,HP()]",[[12]*5,[10,10,10,12,12]])
        await t('Lanzallamas: con explosión revienta su tanque',[['Lanzallamas infectado',FZ],[FZ]],"await GA([Z[0]],99,'expl');return Z.map(z=>z.hp).slice(1)",[11,15])
        await t('Lanzallamas: con bala no revienta',[['Lanzallamas infectado',FZ]],"await G1(Z[0],99);return Z[1].hp",15)
        await t('Soldado de plomo: blindaje 1',[['Soldado de plomo']],"await G1(Z[0],4);await G1(Z[0],4,'bala',1);return Z[0].hp",3)
        # --- convoy
        await t('Mecánico: la placa va a una máquina y se come un golpe',[['Mecánico infectado',FZ,RU]],"const a=Z.map(z=>!!z.placa);await G1(Z[2],2);const b=Z[2].hp;await G1(Z[2],8);return [a,b,Z[2].hp]",[[False,False,True],13,5])
        await t('Tanque: 5 al suyo y 3 al de al lado; las balas 3 menos',[['Tanque podrido']],"await G1(Z[0],7);const a=Z[0].hp;await FIN();return [a,HP()]",[20,[7,9,12,12,12]])
        await t('Rueda de carro: 2 y 2',[[RU]],"await FIN();return HP()",[10,10,12,12,12])
        await t('Tren blindado: un tiro de 2 por compañero vivo',[['Tren blindado','Caminante','Caminante']],"Z.forEach(z=>z.atq=0);await FIN();return HP().reduce((a,b)=>a+b,0)",56)
        # --- minijefes
        await t('Fundidor: cada caído le da 2 de blindaje, hasta 4',[['El Fundidor']],"const L=[];for(const p of [0,1,2]){CAMP.caer(PZ(p));L.push((Z[0].af||{}).blin||0)}return L",[2,4,4])
        await t('Fundidor: en la ronda 2 vierte 3 a una fila completa',[['El Fundidor']],"Z[0].atq=0;await FIN();const f=Z[0].mk.p;await FIN();return [0,1,2,3,4].every(i=>PZ(i).s.hp===(f.includes(i)?9:12))",True)
        await t('Trompeta: con la campana levanta 3 Cenicientos',[['La Trompeta','Campanero']],"QUIETO();await FIN();return C.grupos.flat().filter(z=>z.n==='Ceniciento').length",3)
        await t('Trompeta sola: en la ronda 4',[['La Trompeta']],"QUIETO();const L=[];for(let i=0;i<3;i++){await FIN();L.push(C.grupos.flat().filter(z=>z.n==='Ceniciento').length)}return L",[0,0,3])
        await t('Fundición: fabrica en la ronda 3 y el fuego la cura',[['La Fundición']],"QUIETO();Z[0].hp=40;await G1(Z[0],5,'fuego');const a=Z[0].hp;await FIN();await FIN();return [a,C.grupos.flat().filter(z=>z.n==='Soldado de plomo').length]",[45,1])
        await t('Locomotora: no se le pega antes, atropella una fila y llega en la 3',[['La Locomotora','Caminante']],"Z[1].atq=0;await G1(Z[0],9);const a=Z[0].hp;await FIN();const f=Z[0].mk.p,b=HP();await FIN();const h=HP().map((h,i)=>12-h-(f.includes(i)?5:0));await G1(Z[0],9);return [a,b,h,Z[0].hp,C.ronda,C.grupos.flat().filter(z=>z.n==='Ceniciento').length]",[46,[12]*5,[0]*5,37,3,3])
        # --- el poste
        await t('El Colgado: el frente no lo alcanza, los de atrás sí; si queda solo, baja',[['El Colgado',FZ]],"const r=[0,1,2,3,4].map(p=>CAMP.f2Poste(PZ(p),Z[0]));await G1(Z[1],99);return [r,CAMP.f2Poste(PZ(1),Z[0])]",[[True,True,True,False,False],False])
        # --- lo que avisa la carta es lo que pasa
        for nm,g,pre in [('Cañón',[['Cañón de carne','Caminante']],"Z[1].atq=0;await FIN();"),('barrida',[['Lanzallamas infectado']],"await FIN();C.mesa.forEach(u=>u.s.hp=12);"),('carreta',[['Carretero de cadáveres']],"Z[0].cuer=3;"),('mecha',[['Perro mecha']],"await FIN();"),('Tanque',[['Tanque podrido']],""),('Rueda y Fogonero',[[RU,'Fogonero']],""),('hollín',[['El Tiro de hollín']],""),('vertida',[['El Fundidor']],"await FIN();C.mesa.forEach(u=>u.s.hp=12);")]:
            await t('el aviso coincide: '+nm,g,pre+"C.mesa.forEach(u=>{u.oculto=false;u.blind=0;u.fijo=0;u.pq=null});const m=CAMP.amenazasF2().m,a=C.mesa.map(u=>[u.s.id,u.s.hp,(m[u.s.id]||{d:0}).d]);await CAMP.finRonda();return a.every(([id,h,d])=>{const u=C.mesa.find(x=>x.s.id===id);return h-(u?u.s.hp:0)===d})",True)
        # --- la pantalla
        await pg.evaluate("CAMP.turbo=false;CAMP.C&&CAMP.arFin(0);document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.arena()");await pg.wait_for_timeout(400)
        await pg.click('[data-a=arTab][data-id2=mapa2]');await pg.wait_for_timeout(200)
        chk('la pestaña MAPA 2 enseña los 36',await pg.evaluate("document.querySelectorAll('[data-a=arZ]').length")==36)
        for k in await pg.evaluate("CAMP.F2_ESC.map(e=>e[0])"):
            await pg.click(f'[data-a=f2E][data-id2={k}]');await pg.wait_for_timeout(60)
            r=await pg.evaluate("(()=>{const x=document.querySelector('.f2X'),g=CAMP.ARN.cfg.zs;return [g.length,g.every(n=>CAMP.F2N[n]||n==='Adiestrador'||n==='Perro infectado'),x.scrollHeight<=x.clientHeight+2,document.querySelector('.f2B .on').textContent]})()");chk('escuadra '+k,r[0]>=4 and r[0]<=9 and r[1] and r[2],r)
        await pg.locator('[data-a=arZ]').first.click();await pg.wait_for_timeout(60);r=await pg.evaluate("[CAMP.ARN.cfg.zs.length,document.querySelector('.f2X').textContent.slice(0,16)]");chk('tocar a uno empieza una mezcla nueva y dice qué hace',r==[1,'Fogonero · ZOMBI'],r)
        await pg.click('[data-a=arAz]');chk('horda al azar: dos escuadras revueltas',await pg.evaluate("CAMP.ARN.cfg.zs.length")==6)
        chk('sin errores',not E,E[:4]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
