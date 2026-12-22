# t388 · v0.99.94 · Parte 1 de la revisión de cartas: arreglos, pistolas con su papel, accesorios de pistola/filo/escopeta, la carta que combina brilla. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:600])
PON="""async(o)=>{CAMP.turbo=true;CAMP.arena();const A=CAMP.ARN.cfg;A.tab='zombis';A.zs=['Caminante'];A.noche=0;A.he=o.he||'fusilero';A.sq=(o.sq||['zapador','escopetero','zapador','tirador','capellan']).map(c=>[c,'C']);A.mz=null;A.pri=[];CAMP.T.azar=0;CAMP.T.gusto=0;CAMP.T.quim=0;await CAMP.arVa();const C=CAMP.C,P=CAMP.P;C.grupos=[];P.plantel.forEach(s=>{s.car=null;s.carV=0;s.pr=[];s.hp=s.hpMax=40});while(C.cola.length)await CAMP.entra(C.cola.shift());for(const k in CAMP.REGLA)CAMP.REGLA[k]=()=>false;P.ident={};
 const mk=n=>{const z=CAMP.zom(n);z.hp=z.max=60;z.atq=o.a||0;return z};window.X=mk('Caminante');window.G=(o.zs||['Soldado infectado','Soldado infectado','Soldado infectado']).map(mk);C.grupos=[[X],G.slice()];C.olas=[C.grupos,[]];C.ola=1;C.mando=9;C.mando0=9;C.muni=300;C.mano=[];C.tr=[];C.mazo=['cafe','cafe','cafe','cafe','cafe','cafe'];C.desc=[];
 window.J=async(k,z)=>{let i=C.mano.findIndex(x=>x===k||x.startsWith(k+'+fus'));if(i<0){C.mano.push(k);i=C.mano.length-1}C.mando=9;await CAMP.jugarCarta(i,z?{z}:undefined)};window.V=()=>G.map(z=>60-z.hp);
 window.ARMA=async(w,...ac)=>{C.mano.push(w);for(const a of ac){C.mano.push(a);await CAMP.jugarCarta(C.mano.length-1,{w:C.mano.findIndex(x=>x===w||x.startsWith(w+'+fus'))})}return C.mano.find(x=>x===w||x.startsWith(w+'+fus'))}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
        async def j(js,**o):
            await ev(PON,o);return await ev("(async()=>{const C=CAMP.C;"+js+"})()")
        # --- arreglos
        r=await j("const f=()=>C.mesa.filter(u=>u.pos<3).map(u=>u.blind);const a=f();await J('firmes');return f().map((x,i)=>x-a[i])");chk('¡Firmes! da 3 al frente',r==[3,3,3],r)
        r=await ev("[CAMP.CARTAS.discrecion.m,CAMP.CARTAS.todos.m,CAMP.CARTAS.crater.m]");chk('costos: Discreción 1, Todos a una 1, Cráter 0',r==[1,1,0],r)
        r=await j("await J('doblecarga');await J('crater');await J('granada',G[0]);return G.map(z=>z.supr)");chk('Cráter se suma a Doble carga: pegan 2 menos',r==[2,2,2],r)
        r=await j("await J('pedirfuego',G[0]);await CAMP.finRonda();return V()",zs=['Soldado infectado','La Barricada','Soldado infectado']);chk('Pedir fuego: 4 a cada uno, también a los que tapa la barricada',r==[4,4,4],r)
        r=await j("await J('barrera');await CAMP.finRonda();return V()",zs=['Soldado infectado','La Barricada','Soldado infectado']);chk('la Barrera rodante también los alcanza',r==[2,2,2],r)
        r=await j("await J('cuchillo',G[0]);const a=[V()[0],G[0].sang,G[0].sn];await J('cuchillo',G[0]);return [a,G[0].sn]");chk('Cuchillo: 3 y sangrando; otra vez se acumula',r==[[3,2,1],2],r)
        # --- pistolas
        r=await j("await J('colt',G[0]);const a=C.mano.length;G[0].hp=2;await J('colt',G[0]);return [a,C.mano.length]");chk('Colt: roba 1, y 2 si mata',r==[1,3],r)
        r=await j("C.mando0=9;const m=C.mano.length;C.mando=9;C.mano.push('luger');await CAMP.jugarCarta(0,{z:G[0]});const a=V()[0],h=C.mano.length;C.mando=8;C.mano=['luger'];await CAMP.jugarCarta(0,{z:G[1]});return [a,h,V()[1]]");chk('Luger: 3, el doble si gastaste Mando, y ya no roba',r==[3,0,6],r)
        r=await j("G[0].marca=1;G[1].marca=1;X.marca=1;await J('revolver',G[0]);return [V(),60-X.hp,G.map(z=>z.marca||0)]");chk('Revólver marcado: rebota a todos los marcados',r[0][0]==6 and r[0][1]==5 and r[0][2]==0 and r[1]==5,r)
        r=await j("await J('revolver',G[0]);return [V()[0],V()[1]+V()[2]+60-X.hp]");chk('Revólver sin marca: rebota a uno, como siempre',r==[3,2],r)
        # --- escopetas
        r=await j("await J('escopeta',X);const h=C.mesa.map(u=>u.s.hp).reduce((a,b)=>a+b)+CAMP.P.salud;G.forEach(z=>z.atq=0);const t=X.tumb===C.ronda;await CAMP.finRonda();return [60-X.hp,t,h-(C.mesa.map(u=>u.s.hp).reduce((a,b)=>a+b)+CAMP.P.salud)]",a=5);chk('M1897 a uno solo: 5 y no ataca',r==[5,True,0],r)
        r=await j("await J('escopeta',G[0]);return [V(),G.some(z=>z.tumb)]");chk('M1897 en grupo: 3 y 3, sin tumbar',sorted(r[0])==[0,3,3] and not r[1],r)
        r=await j("const k=await ARMA('escopeta','ac_rec','ac_drag','ac_correa');await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return [k,V(),G.map(z=>z.quema||0),C.mano.includes(k)]");chk('M1897 completa: le pega a los tres, todos arden y vuelve a tu mano',all(x>0 for x in r[1]) and r[1][0]==8 and all(x==2 for x in r[2]) and r[3],r)
        r=await j("const k=await ARMA('ithaca','ac_drag');await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});const a=C.mano.includes(k);await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return [a,V()[0],G[0].qn,C.mano.includes(k)]");chk('Ithaca con Aliento de dragón: vuelve armada y quema dos veces',r==[True,8,2,False],r)
        # --- pistolas armadas
        r=await j("const k=await ARMA('colt','ac_sil','ac_espe','ac_carg');C.mazo=['cafe','cafe','cafe','cafe','cafe','cafe'];await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return [V()[0],300-C.muni]");chk('Colt completa: 13 y otros 10, con 10 de munición',r==[23,10],r)
        r=await j("const k=await ARMA('luger','ac_sil');G[0].hp=40;await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});const a=60-G[0].hp-20;const q=await ARMA('luger','ac_sil');await CAMP.jugarCarta(C.mano.indexOf(q),{z:G[1]});return [a,V()[1]]");chk('Silenciador: +3 solo si el zombi está entero',r==[3,6],r)
        r=await j("await ARMA('coltm','ac_sil');const v=CAMP.fusVale;return [v('ac_sil','garand')===true,v('ac_mira','colt')===true,v('ac_carg','revolver')===true,v('ac_filo','motosierra')===true,v('ac_filo','katana')===true,v('ac_drag','thompson')===true,v('ac_sil','coltm+fus_ac_sil')===true]");chk('cada accesorio solo le queda a lo suyo',r==[False,False,True,False,True,False,False],r)
        r=await j("return [CAMP.fusVale('ac_drag','escopeta')===true,CAMP.fusVale('ac_drag',CAMP.fusGen('escopeta','ac_espe'))===true]");chk('Munición especial y Aliento de dragón comparten lugar',r==[True,False],r)
        # --- filo
        r=await j("const k=await ARMA('cuchillo','ac_filo','ac_trapo','ac_correa');await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});const a=[V()[0],G[0].sn,G[0].quema,C.mano.includes(k)];await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return [a,V()[0],C.mano.includes(k),C.muni]");chk('Cuchillo completo: 7, sangra doble, arde y vuelve una vez por ronda',r[0]==[7,2,2,True] and r[1]==14 and r[2] is False and r[3]==300,r)
        r=await j("const k=await ARMA('katana','ac_filo');await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return [V(),G.map(z=>z.sang||0)]");chk('Katana con Filo dentado: toda la agrupación sangra',r==[[4,4,4],[2,2,2]],r)
        # --- el arma de cada líder
        for he,top,otro in (('medico','ac_sil','ac_mira'),('demoliciones','ac_rec','ac_mira'),('fusilero','ac_mira','ac_sil'),('francotirador','ac_mira','ac_rec')):
            r=await j(f"return [CAMP.P.mazo.includes('{top}'),CAMP.fusVale('{top}','garand')===true,CAMP.fusVale('{otro}','garand')===true]",he=he);chk(f'{he}: empieza con el accesorio que le queda',r==[True,True,False],r)
        r=await j("const k=await ARMA('garand','ac_rec');await CAMP.jugarCarta(C.mano.indexOf(k),{z:G[0]});return V()",he='demoliciones');chk('la escopeta de Muro recortada le pega a tres',r[0]==4 and sorted(r[1:])==[2,2],r)
        r=await ev("(()=>{CAMP.ponHeroe;const P=CAMP.P;P.heroe='medico';P.fuTop=0;P.mazo=['garand','ac_mira'];CAMP.guardar&&0;return 1})()")
        # --- brilla
        r=await j("CAMP.P.mazo=['garand','molotov'];const q=k=>{const r=CAMP.caVa(k);return r&&[r.full,r.t]};return [q('fosforo'),q('soplar'),q('casco'),q('molotov'),q('humonegro')]");chk('avisa qué completa y qué se queda a una carta',r[0]==[1,'Con tu Bomba molotov: Doble quemadura'] and r[1][0]==0 and 'falta' in r[1][1] and r[2] is None and r[3] is None and r[4] is None,r)
        r=await j("CAMP.P.mazo=['garand','cafe','humo'];const a=CAMP.caVa('relevo');CAMP.P.heroe='medico';const b=CAMP.caVa('relevo');CAMP.P.heroe='fusilero';return [a&&a.full,b]");chk('los combos de un líder solo cuentan con él',r==[1,None],r)
        r=await j("CAMP.P.mazo=['garand'];return [CAMP.caVa('pedirfuego')]");r2=await j("CAMP.P.mazo=['garand'];return [CAMP.caVa('pedirfuego')&&CAMP.caVa('pedirfuego').full]",sq=['zapador','escopetero','zapador','senalero','capellan']);chk('los que piden un soldado solo si lo llevas',r==[None] and r2==[1],[r,r2])
        r=await j("CAMP.P.mazo=['garand','colt'];const q=CAMP.caVa('ac_sil');CAMP.P.mazo=['garand','colt','ac_sil'];return [q&&q.t,CAMP.caVa('ac_filo')]");chk('un accesorio dice a qué arma le queda',r==['Le queda a tu Colt M1911',None],r)
        r=await j("CAMP.P.mazo=['garand','molotov'];CAMP.P.sinCb=0;const f=L=>L.some(k=>(CAMP.caVa(k)||{}).full);const a=CAMP.caSegura(['casco','placas','botiquin']);const x=f(a),s=CAMP.P.sinCb;const b=CAMP.caSegura(['casco','placas','botiquin']);return [x,s,f(b),CAMP.P.sinCb,b.length]");chk('si una vez no salió, a la siguiente sale segura',r==[False,1,True,0,3],r)
        r=await j("return [CAMP.caPar('molotov','fosforo'),CAMP.caPar('ac_sil','colt'),CAMP.caPar('ac_sil','fosforo'),CAMP.caPar('casco','colt')]");chk('en la mano: quién va con quién',r==[True,True,False,False],r)
        await ev(PON,{});await ev("CAMP.C.mano=['molotov','casco','fosforo'];CAMP.turbo=false;CAMP.pintar()");await pg.wait_for_timeout(700)
        await pg.locator('.cMano .ct').nth(0).hover();await pg.wait_for_timeout(350);r=await ev("[...document.querySelectorAll('.cMano .ct')].map(e=>e.classList.contains('comb'))");chk('al levantar la Molotov brilla el Fósforo',r==[False,False,True],r);await pg.screenshot(path='/tmp/br_mano.png')
        # --- la pantalla de premio y el video encima
        await ev("CAMP.turbo=true;CAMP.arFin(0,1);CAMP.turbo=false;CAMP.T.elige5=0;CAMP.nueva();const P=CAMP.P;P.mazo.push('molotov');P.premio={rac:3,elige3:['colt','fosforo','soplar']};CAMP.fase='premio';")
        await ev("CAMP.pintar()");await pg.wait_for_timeout(500);r=await ev("(()=>{const k=[...document.querySelectorAll('.v3K')],q=k.map(e=>e.querySelector('.cvT')),b=document.querySelector('.v3Bot').getBoundingClientRect().top;return [k.map(e=>e.querySelector('.ct').classList.contains('comb')),q.map(e=>e&&e.textContent),q.every(e=>!e||e.getBoundingClientRect().bottom<=b)]})()");chk('en el premio brilla la que completa, y el letrero cabe',r[0]==[False,True,False] and 'Doble quemadura' in r[1][1] and r[2],r)
        await pg.locator('.cvT.full').click();await pg.wait_for_timeout(700);r=await ev("[!!document.querySelector('.guS .guF'),(document.querySelector('.guS h3')||{}).textContent,!!document.querySelector('.guS [data-a=caP]')]");chk('el letrero abre el video encima, sin PROBARLO',r==[True,'Doble quemadura',False],r)
        await pg.locator('.guS [data-a=guX]').last.click();await pg.wait_for_timeout(200);chk('y se cierra',await ev("!document.querySelector('.guS')"));r=''
        chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL',r)
asyncio.run(main())
