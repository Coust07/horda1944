# t389 · v0.99.96 · Parte 2 de la revisión de cartas: cartas para soldados, las que cobran la sangre, Rearmar, y Señuelo y Relevo con lo de sus gemelas. Corre contra /tmp/sitio en :8766
import asyncio,importlib.util,os
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:600])
sp=importlib.util.spec_from_file_location('t388',os.path.join(os.path.dirname(os.path.abspath(__file__)),'t388_armas_combina.py'));SRC=open(sp.origin).read();PON=SRC.split('PON="""')[1].split('"""')[0]
LIB="window.U=(cl,p)=>CAMP.C.mesa.find(u=>u.cl===cl&&(p==null||u.pos===p));window.JU=async(k,u)=>{const C=CAMP.C;C.mano.push(k);C.mando=9;await CAMP.jugarCarta(C.mano.length-1,u?{u}:undefined)};window.D=u=>CAMP.danoVer(u).d;1"
SQ=['zapador','escopetero','zapador','tirador','capellan']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");await ev(LIB)
        async def j(js,**o):
            o.setdefault('he','medico');await ev(PON,o);return await ev("(async()=>{const C=CAMP.C,P=CAMP.P;C.mesa.forEach(u=>{u.blind=0});"+js+"})()")
        # --- con un precio
        r=await j("const u=U('tirador'),a=D(u),h=u.s.hp;await JU('bencedrina',u);const b=D(u);await JU('bencedrina',u);return [b-a,h-u.s.hp,D(u)-b,C.mano.length]");chk('Bencedrina: +3 de daño, −2 de vida, una por soldado',r==[3,2,0,1],r)
        r=await j("const u=U('ametrallador'),a=D(u);await JU('bencedrina',u);const b=D(u);await CAMP.atacar(u,G[0]);return [b-a,V()]",sq=['zapador','escopetero','zapador','tirador','ametrallador']);chk('Bencedrina al Ametrallador: la mitad, y pega lo que dice',r[0]==2 and r[1]==[4,4,4],r)
        r=await j("const u=U('tirador');u.s.hp=2;await JU('bencedrina',u);return [u.s.hp,!!u.benz,C.mano.length,C.msg]");chk('Bencedrina: con 2 de vida no se puede',r[:3]==[2,False,1] and '3 o más' in r[3],r)
        r=await j("const u=U('tirador');await JU('bencedrina',u);return CAMP.porqueD(u).map(x=>parseInt(String(x[0]).replace('−','-').replace('+',''))).reduce((a,b)=>a+b,0)-D(u)");chk('el porqué de la ficha cuadra con su número',r==0,r)
        r=await j("const u=U('escopetero');await JU('suero',u);const s=u.sangra>0;await CAMP.atacar(u,G[0]);const a=u.usado;await CAMP.atacar(u,G[0]);const m=u.usado,c=await CAMP.atacar(u,G[0]);return [s,a,m,c,V()[0]]");chk('Suero de furia: dos veces y ya, y queda sangrando',r==[True,False,True,False,12],r)
        r=await j("const u=U('escopetero');await CAMP.atacar(u,G[0]);await JU('suero',u);const a=u.usado;await CAMP.atacar(u,G[0]);return [a,u.usado,V()[0]]");chk('Suero al que ya actuó: actúa una vez más',r==[False,True,12],r)
        r=await j("const u=U('escopetero');await JU('torniquete',u);await JU('suero',u);return [u.sangra||0,u.sueroR===C.ronda]");chk('Sin precio: con Torniquete no sangra',r==[0,True],r)
        r=await j("const u=U('capellan'),v=U('zapador',0),w=U('zapador',2);v.s.hp=20;w.s.hp=20;await JU('suero',u);CAMP.curar(u,v);const a=u.usado;CAMP.curar(u,w);return [a,u.usado,v.s.hp,w.s.hp]");chk('Suero al Capellán: cura dos veces',r==[False,True,22,22],r)
        r=await j("const u=U('zapador',0);await JU('suero',u);CAMP.resguardar(u);return [u.usado,u.blind>0]");chk('Suero: también cuenta resguardarse',r==[False,True],r)
        # --- de clase
        AM=['zapador','escopetero','zapador','tirador','ametrallador']
        r=await j("const u=U('ametrallador'),m=C.muni;await JU('cinta',u);await CAMP.atacar(u,G[0]);const a=[u.usado,m-C.muni];await CAMP.atacar(u,G[0]);return [a,u.usado,m-C.muni,V()]",sq=AM);chk('Cinta de repuesto: dos ráfagas, la segunda sin munición',r==[[False,20],True,20,[4,4,4]],r)
        r=await j("const u=U('ametrallador');await JU('zonabatida');await JU('cinta',u);await CAMP.atacar(u,G[1]);await CAMP.atacar(u,G[1]);return V()",sq=AM,zs=['Soldado infectado','La Barricada','Soldado infectado']);chk('Lluvia de plomo: 3 y 3 a cada uno, también tras la barricada',r[0]==6 and r[2]==6,r)
        r=await j("const u=U('tirador');await JU('cinta',u);return [C.mano.length,C.msg]");chk('una carta de clase no se deja poner en otro',r[0]==1 and 'Ametralladores' in r[1],r)
        LZ=['zapador','lanzallamas','zapador','tirador','capellan']
        r=await j("const u=U('lanzallamas');await CAMP.atacar(u,G[0]);const a=G.map(z=>z.qn);return a",sq=LZ);r2=await j("const u=U('lanzallamas');await JU('tanque',u);await CAMP.atacar(u,G[0]);const a=V(),q=G.map(z=>z.qn);await J('soplar');return [q,V().map((x,i)=>x-a[i])]",sq=LZ);chk('Tanque lleno y Horno: 2 cargas, y Soplar cobra 4',r==[1,1,1] and r2==[[2,2,2],[4,4,4]],[r,r2])
        r=await j("const u=U('zapador',0),a=D(u);await JU('pala',u);await CAMP.atacar(u,G[0]);return [D(u)-a,G[0].sang,G[0].sn,V()[0]]");chk('Pala afilada: +2 y sangrando',r==[2,2,1,5],r)
        r=await j("const u=U('trinchero');await JU('pala',u);await CAMP.atacar(u,G[0]);return [V()[0],G[0].sn]",sq=['trinchero','escopetero','zapador','tirador','capellan']);chk('Pala en el Trinchero: su herida cuenta doble',r==[6,2],r)
        r=await j("const u=U('escopetero');await JU('postas',u);await CAMP.atacar(u,G[0],{otro:G[1]});const a=V();u.usado=false;await CAMP.atacar(u,G[2]);return [a,V()[2]]");chk('Postas: 5 y 5 al repartir; a uno solo, igual que siempre',r==[[5,5,0],6],r)
        r=await j("const u=U('escopetero');await JU('postas',u);await JU('carguen');await CAMP.atacar(u,G[0],{otro:G[1]});return V()");chk('Doble puerta: 6 y 6',r==[6,6,0],r)
        r=await j("const u=U('capellan'),v=U('escopetero'),w=U('zapador',0);v.s.hp=20;w.s.hp=30;await JU('estola',u);CAMP.curar(u,v);return [v.s.hp,w.s.hp]");chk('Estola: la cura le llega a un vecino',r==[22,32],r)
        # --- la sangre
        r=await j("await J('cuchillo',G[0]);const u=U('zapador',0);await JU('pala',u);await CAMP.atacar(u,G[0]);const a=V()[0],s=G[0].sang;await JU('sal');return [a,V()[0]-a,G[0].sang===s,V()[1]]");chk('Herida abierta: 8, y Sal cobra 4 sin gastar rondas',r==[8,4,True,0],r)
        r=await j("await JU('sal');return [C.mano.length,C.msg]");chk('Sal en la herida pide que alguien sangre',r[0]==1 and 'sangrando' in r[1],r)
        r=await j("const u=U('escopetero'),t=U('tirador'),a=[D(u),D(t)];u.s.hp-=1;await JU('sangrexsangre');const b=[D(u)-a[0],D(t)-a[1]];C.grupos.flat().forEach(z=>z.atq=0);await CAMP.finRonda();return [b,D(u)-a[0]]");chk('Sangre por sangre: +2 a los heridos, solo esa ronda',r==[[2,0],0],r)
        r=await j("const u=U('escopetero'),a=D(u);await JU('bencedrina',u);await JU('sangrexsangre');return D(u)-a");chk('Ojo por ojo: +5',r==5,r)
        r=await j("const u=U('tirador');await JU('bencedrina',u);const d=D(u);await JU('paciencia',u);await CAMP.finRonda();return [d,D(u)]");chk('Todo o nada: el doble',r[1]>=2*r[0]-1 and r[0]>=9,r)
        # --- trampas
        LL="const n=CAMP.zom('Caminante');n.hp=n.max=60;n.atq=0;C.grupos.push([n]);C.ronda++;await CAMP.trNuevos();"
        r=await j("await JU('tr_minado');await CAMP.trNuevos();const L=[];{"+LL+"L.push(60-n.hp)}await JU('rearmar');const t=C.tr.map(o=>o.k),q=C.desc.concat(C.mazo,C.mano).filter(k=>k==='tr_minado').length;{"+LL+"L.push(60-n.hp)}await JU('rearmar');return [L,t,q,C.tr.length]");chk('Rearmar: la mina recibe dos llegadas, sin duplicar la carta',r==[[3,3],['tr_minado'],0,1],r)
        r=await j("await JU('rearmar');return [C.mano.length,C.msg]");chk('Rearmar sin trampa disparada: no se gasta',r[0]==1 and 'Todavía' in r[1],r)
        r=await j("await JU('tr_senuelo');const n=CAMP.zom('Aullador');n.hp=n.max=60;const g=[n];C.grupos.push(g);CAMP.llegan([g]);return [g.length,n.marca,C.tr.length]");chk('Señuelo: el llamado no llega y el que llamó queda marcado',r==[1,1,0],r)
        r=await j("const f=async s=>{const n=CAMP.zom('Madre de ratas');n.hp=n.max=60;n.atq=0;C.grupos=[[X],G,[n]];if(s)await JU('tr_senuelo');await CAMP.finRonda();await CAMP.finRonda();return [n.marca||0,C.grupos.flat().filter(z=>z.n==='Ratas de trinchera').length]};return [await f(0),await f(1)]");chk('Señuelo: también calla a la Madre de ratas',r[0][0]==0 and r[0][1]>=1 and r[1][0]==1 and r[1][1]<r[0][1]*2,r)
        # --- relevo
        r=await j("const u=U('zapador',0);C.mesa.forEach(x=>x.blind=0);u.blind=3;await JU('relevo');const q=C.mando,v=C.mesa.find(x=>x.pos===3);CAMP.mover(u,3);return [u.pos,v.pos,u.blind,v.blind,q-C.mando]");chk('Relevo: gratis, y el que sale le deja su Blindaje al que entra',r==[3,0,0,3,0],r)
        # --- premios, partidas de antes
        r=await j("P.plantel.forEach(s=>{if(s.cl==='capellan')s.cl='camillero'});const L=CAMP.premV();return ['pala','postas','bencedrina','sal','cinta','tanque','estola','silencio','relevoguardia'].map(k=>L.includes(k))");chk('las de clase solo salen si llevas a ese soldado; las repetidas ya no salen',r==[True,True,True,True,False,False,False,False,False],r)
        r=await j("P.mazo=['garand','silencio','relevoguardia','cafe'];CAMP.juntaPon();return P.mazo");chk('en tu partida, Silencio pasa a Señuelo y Relevo de guardia a Relevo',r==['garand','tr_senuelo','relevo','cafe'],r)
        r=await j("P.heroe='medico';P.fuTop=0;P.mazo=['garand','ac_mira'];CAMP.fusTopPon();const a=P.mazo.slice();P.fuTop=0;P.mazo=['garand','ac_sil','ac_mira'];CAMP.fusTopPon();return [a,P.mazo]");chk('la Mira de Russo se cambia una vez, y la que ganó después se respeta',r==[['garand','ac_sil'],['garand','ac_sil','ac_mira']],r)
        r=await j("await JU('tanque',U('lanzallamas'));await JU('suero',U('lanzallamas'));return CAMP.porque(U('lanzallamas'),1)",sq=LZ);chk('la ficha dice qué cartas trae','Tanque lleno' in r and 'Suero de furia' in r,r)
        chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
