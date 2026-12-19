# t344 · v0.99.15 · EL PERSONAL DEL BÚNKER SUBE DE RANGO POR TRABAJO HECHO (oficio): Camillero por heridos atendidos, Cirujano por operaciones,
# Mensajero por viajes, Radioperador por mañanas con señal. No es XP ni nivel: solo mueve el rango.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:700])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false")
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({o:CAMP.T.oficio})");chk('con ?prueba el oficio va apagado',not r['o'],r)
        NV='http://localhost:8766/index.html?nueva'
        await abre(NV)
        r=await ev("({o:CAMP.T.oficio,s:CAMP.T.ofSube})");chk('base nueva: oficio prendido; barra 3/5/8/12/18',r['o'] and r['s']=={'E':3,'D':5,'C':8,'B':12,'A':18},r)
        # --- la barra y el ascenso
        r=await ev("""(()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero'),pe=P.plantel.find(s=>!CAMP.esStaff(s)),o={};P.nota=[];
          o.nec=CAMP.ofiNec(lu);o.pe=CAMP.ofiNec(pe);CAMP.ofiDa(pe,9);o.peOfi=pe.ofi||0;CAMP.ofiDa(lu,4);o.a=[lu.rg,lu.ofi];CAMP.ofiDa(lu,1);o.b=[lu.rg,lu.ofi];o.nota=P.nota.join('|');o.xp=lu.xp||0;o.arma=lu.arma;
          P.nota=[];CAMP.ofiDa(lu,8+12+3);o.c=[lu.rg,lu.ofi];o.n2=P.nota.length;o.nota2=P.nota.join('|');CAMP.ofiDa(lu,15);o.d=[lu.rg,lu.ofi];CAMP.ofiDa(lu,50);o.e=[lu.rg,lu.ofi,CAMP.ofiNec(lu)];return o})()""")
        chk('Luján (D) pide 5 de oficio; un soldado que pelea no tiene oficio',r['nec']==5 and r['pe']==0 and r['peOfi']==0,r)
        chk('con 4 sigue en D; con 5 sube a C y la barra vuelve a 0',r['a']==['D',4] and r['b']==['C',0],r)
        chk('el aviso dice quién subió y qué gana con el rango C','Luján' in r['nota'] and 'rango C' in r['nota'] and 'sanan 2 más cada noche' in r['nota'],r)
        chk('el oficio no da XP ni nivel de arma',r['xp']==0 and r['arma'] is None,r)
        chk('puede subir dos rangos de un jalón y guarda lo que sobra',r['c']==['A',3] and r['n2']==2 and 'vida completa' in r['nota2'],r)
        chk('de A a S pide 18; en S ya no hay barra',r['d']==['S',0] and r['e']==['S',0,0],r)
        # --- Camillero: puntos por noche según a cuántos atendió, máximo 2
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero'),L=P.plantel.filter(s=>!CAMP.esStaff(s)),o={};
          const noche=(f)=>{L.forEach(s=>{s.hp=s.hpMax;delete s.hdia});P.van=L.map(s=>s.id);P.dia=6;P.nota=[];lu.ofi=0;lu.rg='D';f();const n=CAMP.camCuenta();CAMP.cuartelDia();return [n,lu.ofi,lu.rg]};
          o.nadie=noche(()=>{});o.unHerido=noche(()=>{L[0].hdia=5});o.viejo=noche(()=>{L[0].hdia=3});
          o.quedado=noche(()=>{P.van=L.slice(1).map(s=>s.id);L[0].hp=1});o.sale=noche(()=>{L[0].hp=1});
          o.tres=noche(()=>{L[0].hdia=6;L[1].hdia=5;P.van=L.slice(0,4).map(s=>s.id);L[4].hp=1});
          o.sin=noche(()=>{L[0].hdia=6;lu.caido=1});lu.caido=0;return o})()""")
        chk('noche sin heridos ni lastimados: 0',r['nadie'][1]==0,r)
        chk('un herido por días: +1 (uno de hace 3 días ya no cuenta)',r['unHerido'][:2]==[1,1] and r['viejo'][1]==0,r)
        chk('uno lastimado que se quedó en el búnker: +1; si sale con el pelotón, no',r['quedado'][1]==1 and r['sale'][1]==0,r)
        chk('tres atendidos en una noche: el tope es 2',r['tres'][0]==3 and r['tres'][1]==2,r)
        chk('sin Camillero no hay cuenta',r['sin'][0]==0,r)
        r=await ev("""(()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero'),L=P.plantel.filter(s=>!CAMP.esStaff(s));lu.rg='D';lu.ofi=4;L.forEach(s=>{s.hpMax=12;s.hp=12;delete s.hdia});P.van=L.slice(1).map(s=>s.id);L[0].hp=4;P.dia=7;P.nota=[];CAMP.cuartelDia();
          const a={rg:lu.rg,hp:L[0].hp,nota:P.nota.join('|')};L[0].hp=4;P.dia=8;P.nota=[];CAMP.cuartelDia();return {a,b:{hp:L[0].hp,ofi:lu.ofi}}})()""")
        chk('la noche que sube a C todavía no cura de más; desde la siguiente, +2',r['a']['rg']=='C' and r['a']['hp']==4 and r['b']['hp']==6 and r['b']['ofi']==1,r)
        # --- Cirujano, Mensajero y Radioperador
        r=await ev("""(()=>{const P=CAMP.P,rd=Math.random,o={};const mk=(id,cl)=>{const s={id,nom:'P'+id,cl,rg:'D',hp:5,hpMax:5,pel:0,caido:0,pr:[],car:'oficio',carV:1};P.plantel.push(s);return s};const ci=mk(801,'cirujano'),ms=mk(802,'mensajero'),ra=mk(803,'radioperador');
          const pa=P.plantel.find(s=>!CAMP.esStaff(s));P.van=P.plantel.filter(s=>!CAMP.esStaff(s)).map(s=>s.id);P.plantel.forEach(s=>{s.hp=s.hpMax;delete s.hdia});
          P.dia=10;P.nota=[];pa.graves=1;P.cir={id:pa.id,k:'cruz',fin:11};CAMP.cuartelDia();o.cirAntes=ci.ofi||0;P.dia=11;P.nota=[];CAMP.cuartelDia();o.cir=[ci.ofi,P.cir,pa.graves];
          P.sen=[];P.mis=[];P.dia=12;P.nota=[];P.msj={t:'lanz',falsa:0,vuelve:12,id:ms.id};ra.ofi=0;Math.random=()=>.99;CAMP.cuartelDia();o.msj=[ms.ofi,ms.caido,P.msj];o.radNada=ra.ofi||0;
          P.dia=13;P.nota=[];P.msj={t:'lanz',falsa:1,vuelve:13,id:ms.id};CAMP.cuartelDia();o.msjFalsa=[ms.ofi,!!ms.caido];
          P.dia=14;P.nota=[];P.sen=[];Math.random=()=>.5;CAMP.cuartelDia();o.rad=[ra.ofi,(P.sen||[]).length+(P.mis||[]).length];Math.random=rd;return o})()""")
        chk('Cirujano: +3 cuando termina la operación, no antes',r['cirAntes']==0 and r['cir'][0]==3 and r['cir'][1] is None and r['cir'][2]==0,r)
        chk('Mensajero: +2 cuando vuelve del viaje',r['msj'][0]==2 and not r['msj'][1] and r['msj'][2] is None,r)
        chk('Mensajero que no vuelve: no suma',r['msjFalsa'][0]==2 and r['msjFalsa'][1],r)
        chk('Radioperador: +1 la mañana que capta algo; si no capta, nada',r['radNada']==0 and r['rad'][0]==1 and r['rad'][1]>=1,r)
        r=await ev("(()=>{const P=CAMP.P,ra={id:811,nom:'Radio',cl:'radioperador',rg:'D',hp:5,hpMax:5,caido:0};P.plantel.push(ra);const o=[];P.nota=[];CAMP.ofiDa(ra,5);o.push(P.nota.pop());CAMP.ofiDa(ra,8);o.push(P.nota.pop());CAMP.ofiDa(ra,12);o.push(P.nota.pop());P.plantel=P.plantel.filter(s=>s.id!==811);return o})()")
        chk('Radioperador: el aviso dice lo que de verdad cambia en cada rango','sabe qué es cada señal' in r[0] and 'hasta 2' in r[1] and 'señales falsas' in r[2],r)
        # --- se ve en la enfermería y en la ficha
        await abre(NV)
        r=await ev("""(async()=>{const P=CAMP.P,lu=P.plantel.find(s=>s.cl==='camillero');lu.ofi=3;CAMP.abrirEscena('enf');await new Promise(r=>setTimeout(r,250));const e=document.querySelector('.camF');return {t:e?e.textContent:''}})()""")
        chk('la enfermería enseña el avance: 3 / 5 para rango C','3 / 5' in r['t'] and 'rango C' in r['t'],r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
