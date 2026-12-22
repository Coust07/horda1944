# t382 · v0.99.82 · BETA 2 = campo de pruebas (sin la baraja) + MAMMON NUEVO en 3 partes. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,str(x)[:700])
AB="""async(o)=>{CAMP.turbo=true;CAMP.arena();const A=CAMP.ARN.cfg;Object.assign(A,o);await CAMP.arVa();const C=CAMP.C;window.Z=C&&C.grupos.flat().find(z=>z.jefe);CAMP.P.plantel.forEach(s=>{s.hpMax=90;s.hp=90});CAMP.P.salud=CAMP.P.saludMax=99;window.LIMPIO=()=>{const C=CAMP.C;if(C){C.alam={};[...C.mesa,...C.cola].forEach(u=>{u.mina=0;u.bayo=0;u.s.pr=[];u.s.pas=null;u.s.car=null})}};LIMPIO();const F0=CAMP.alRonda;CAMP.alRonda=()=>{F0&&F0();LIMPIO()};return C?{fase:CAMP.fase,nv:!!C.mamNv,hp:Z&&Z.hp,parte:Z&&Z.fase,n:C.grupos.flat().length}:{fase:CAMP.fase}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2000)
        await ev("localStorage.setItem('nmd1944_b2','1');localStorage.setItem('nmd1944_campana_b2','x')");await pg.reload(wait_until='domcontentloaded');await pg.wait_for_timeout(2000)
        chk('la baraja vieja se borra del navegador',await ev("localStorage.getItem('nmd1944_b2')===null&&localStorage.getItem('nmd1944_campana_b2')===null"))
        await ev("CAMP.T.elige5=0;CAMP.abrir()");camp=await ev("localStorage.getItem(CAMP.CLAVE)")
        col=await ev("localStorage.getItem('nmd1944_coleccion')")
        r=await ev(AB,{'tab':'jefes','foe':{'t':'jefe','m':1,'nv':1,'n':'Mammon'},'desde':1});chk('Mammon nuevo entra con 90 en la parte 1',r['nv'] and r['hp']==90 and r['parte']==1 and r['fase']=='pelea',r)
        r=await ev("(async()=>{const C=CAMP.C,z=Z;C.mesa.forEach(u=>u.oculto=false);await CAMP.golpe(z,8,'bala');const a=z.hp;await CAMP.finRonda();const h=z.hp,ob=(z.objs||[]).length,n0=CAMP.vivos().length;await CAMP.finRonda();return {a,h,p:C.mesa.filter(u=>u.pancho).length,n0,n1:CAMP.vivos().length,r:C.ronda,ob}})()")
        chk('1/3: pega dos veces y se cura 4',r['a']==82 and r['h']==86 and r['ob']==2,r);chk('1/3: en la ronda 3 llama a 2 y trae un nombre robado (el de la ronda 2)',r['n1']>=r['n0']+2 and r['p']==1,r)
        r=await ev("(async()=>{const C=CAMP.C,z=Z;await CAMP.golpe(z,99,'bala');const a=z.hp;z.hp=88;await CAMP.mamCura();const t=z.hp;z.hp=60;const m0=C.mano.length;await CAMP.finRonda();return {a,t,h:z.hp,f:z.fase,orb:C.orb&&C.orb.L.length,mano:C.mano.length}})()")
        chk('1/3: no baja de 60 y no se cura arriba de 90',r['a']==60 and r['t']==90,r)
        chk('cruza a la parte 2 y roba 3 cartas',r['f']==2 and r['orb']==3,r)
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P,z=Z,h=z.hp,u=C.mesa.find(x=>x.s.hp>0),L=C.orb.L.map(o=>o.k),mz=P.mazo.length,ds=C.desc.length;C.quien=null;await CAMP.golpe(z,9,'expl');const sin=C.orb.L.length;C.quien=u;C.orb.obj=C.orb.L[1].id;const k1=C.orb.L[1].k;await CAMP.golpe(z,9,'bala');const a={n:C.orb.L.length,mz:P.mazo.length,ds:C.desc.length,perd:C.perd.slice()};await CAMP.golpe(z,9,'bala');const b={n:C.orb.L.length,mz:P.mazo.length,ds:C.desc.length};await CAMP.golpe(z,9,'bala');const h2=z.hp,nul=!C.orb;await CAMP.golpe(z,9,'bala');C.quien=null;return {h,sin,k1,a,b,mz,ds,h2,nul,h3:z.hp}})()")
        chk('2/3: lo que no es golpe tuyo no rompe cartas',r['sin']==3,r);chk('2/3: la primera que apuntas se pierde para siempre (sale del mazo)',r['a']['n']==2 and r['a']['mz']==r['mz']-1 and r['a']['perd']==[r['k1']] and r['a']['ds']==r['ds'],r)
        chk('2/3: las demás regresan a la baraja',r['b']['mz']==r['mz']-1 and r['b']['ds']==r['ds']+1,r);chk('2/3: con cartas no le entra daño; sin cartas sí',r['h2']==r['h'] and r['nul'] and r['h3']<r['h'],r)
        r=await ev("(async()=>{const C=CAMP.C,z=Z,h=z.hp;await CAMP.finRonda();const a=[z.hp,!!C.orb];await CAMP.finRonda();return {h,a,orb:C.orb&&C.orb.L.length,h2:z.hp}})()")
        chk('2/3: en la parte 2 no se cura; a las 2 rondas vuelve a robar',r['a']==[r['h'],False] and r['orb']==3 and r['h2']==r['h'],r)
        r=await ev("(async()=>{const C=CAMP.C,z=Z;C.quien=C.mesa[0];for(let i=0;i<3;i++)await CAMP.golpe(z,1,'bala');await CAMP.golpe(z,99,'bala');C.quien=null;const h=z.hp;await CAMP.finRonda();return {h,f:z.fase,atq:z.atq,orb:!!C.orb}})()");chk('baja a 30 y pasa a la parte 3 con golpes de 2',r['h']==30 and r['f']==3 and r['atq']==2 and not r['orb'],r)
        r=await ev("(async()=>{const C=CAMP.C,z=Z;C.grupos=[[z]];C.olas=C.olas.slice(0,C.ola);C.mesa.forEach(u=>{u.oculto=false;u.blind=0;u.fijo=0;u.pq={b:{},f:{}}});z.hp=15;const v=C.mesa.filter(u=>u.s.hp>0).length,am=CAMP.amenazas(),h0=CAMP.P.salud,s0=C.mesa.map(u=>u.s.hp);await CAMP.finRonda();const c={};z.objs.forEach(u=>c[u.s.id]=(c[u.s.id]||0)+1);const a=z.hp;await CAMP.finRonda();const t=z.hp;return {v,n:z.objs.length,c:Object.values(c),a,t,he:h0-CAMP.P.salud,am:Object.values(am.m).map(x=>x.n)}})()")
        chk('3/3: 8 golpes repartidos parejo, ninguno al líder',r['n']==8 and max(r['c'])-min(r['c'])<=1 and r['he']==0,r);chk('3/3: se cura 10 por ronda y nunca pasa de 30',r['a']==25 and r['t']==30,r);chk('la amenaza cuenta esos golpes',sum(r['am'])>=8//r['v']*r['v'],r)
        r=await ev("(async()=>{const C=CAMP.C;C.quien=C.mesa[0];await CAMP.golpe(Z,99,'bala');await CAMP.reviso();return {f:CAMP.fase,r:CAMP.ARN.r}})()");chk('al ganar regresa al campo con el resumen',r['f']=='arena' and r['r']['g']==1 and len(r['r']['p'])>=1,r)
        for d,h in ((2,60),(3,30)):
            r=await ev(AB,{'desde':d});chk(f'puedes empezar en {d}/3',r['parte']==d and r['hp']==h,r)
        r=await ev("(async()=>{const Q=[];for(const f of CAMP.arJefes()){CAMP.arena();CAMP.ARN.cfg.tab='jefes';CAMP.ARN.cfg.desde=1;CAMP.ARN.cfg.foe=f;await CAMP.arVa();const C=CAMP.C;let ok=C&&CAMP.fase==='pelea',i=0;for(;ok&&i<3&&CAMP.C;i++)await CAMP.finRonda();Q.push([f.n,ok,CAMP.fase])}return Q})()")
        chk('los 18 jefes arrancan y aguantan 3 rondas',len(r)==18 and all(x[1] for x in r),r)
        r=await ev("(async()=>{const mal=[];for(const c of CAMP.arClases()){CAMP.arena();const A=CAMP.ARN.cfg;A.sq=[[c,'E'],[c,'C'],[c,'A'],[c,'S'],[c,'D']];A.tab='zombis';A.zs=['Caminante','Corredor','Bruto'];try{await CAMP.arVa();if(CAMP.fase!=='pelea'||CAMP.C.mesa[0].cl!==c)mal.push(c)}catch(e){mal.push(c+e)}}return mal})()");chk('las 19 clases entran a pelear',r==[],r)
        r=await ev("(async()=>{const mal=[];for(const z of CAMP.arZs()){CAMP.arena();const A=CAMP.ARN.cfg;A.tab='zombis';A.zs=[z.n];try{await CAMP.arVa();if(CAMP.C)await CAMP.finRonda()}catch(e){mal.push(z.n+e)}}return mal})()");chk('los 60 zombis arrancan',r==[],r)
        await ev("CAMP.turbo=false");await ev("CAMP.arena()");await ev("document.querySelector('[data-a=arX]').click()");await ev("CAMP.T.elige5=1")
        chk('no tocó la campaña ni la colección guardadas',await ev("localStorage.getItem(CAMP.CLAVE)")==camp and await ev("localStorage.getItem('nmd1944_coleccion')")==col)
        # v0.99.85: sigue robando nombres cada 2 rondas, nunca en la ronda en que roba cartas
        await ev("CAMP.turbo=true")
        r=await ev("(async()=>{const Q=[];CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:1,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});await CAMP.arVa();for(let i=0;i<4&&CAMP.C;i++){CAMP.P.plantel.forEach(s=>{s.hp=s.hpMax=60;s.noPancho=0});CAMP.P.salud=60;Q.push([CAMP.C.ronda,CAMP.C.mesa.filter(u=>u.pancho).length]);await CAMP.finRonda()}return Q})()")
        chk('roba un nombre en las rondas 2 y 4',len(r)==4 and r[0][1]==0 and r[1][1]==1 and r[2][1]==1 and r[3][1]==2,r)
        await ev("CAMP.C&&CAMP.arFin(0,1)")
        # v0.99.86: el último golpe pega 4 y suelta una onda de 1 a los demás; el blindaje la para
        r=await ev("(async()=>{CAMP.T.entra1=4;CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:3,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});await CAMP.arVa();CAMP.T.entra1=2;const C=CAMP.C,z=CAMP.vivos().find(z=>z.jefe),o=()=>C.mesa.map(u=>u.s.hp);C.mesa.forEach((u,i)=>{u.s.hp=u.s.hpMax=40;u.s.car=null;u.oculto=false;u.pos=i;u.fijo=0;u.blind=i===2?1:0;u.acido=0});const a=o();await CAMP.mamOla(z,C.mesa[0]);const b=o();C.mesa.forEach(u=>{u.s.hp=40;u.blind=0});C.grupos.forEach(g=>g.filter(x=>!x.jefe).forEach(x=>x.hp=0));const f=[];await CAMP.finRonda();return {d:a.map((x,i)=>x-b[i]),n:z.golN,t:C.mesa.slice(0,4).reduce((t,u)=>t+40-u.s.hp,0)}})()")
        chk('la onda le da 1 a los demás y el blindaje la para',r['d'][0]==0 and r['d'][1]==1 and r['d'][2]==0,r);chk('da 8 golpes y el último es el más fuerte',r['n']==8 and r['t']>=16,r)
        await ev("CAMP.C&&CAMP.arFin(0,1)")
        # v0.99.87: el aro del último golpe. A tiempo = mitad y sin onda; antes de tiempo o apagado = normal
        await ev("CAMP.turbo=false")
        ARO="(async([esp,ref])=>{localStorage.setItem('horda1944_reflejos',ref);CAMP.T.entra1=3;CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:3,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});CAMP.turbo=true;await CAMP.arVa();CAMP.turbo=false;CAMP.T.entra1=2;const C=CAMP.C,z=CAMP.vivos().find(z=>z.jefe),u=C.mesa[0];CAMP.pintar();z.golN=8;let aro=0;if(esp!=null){const t0=performance.now();(async()=>{while(!document.querySelector('.aroC')&&performance.now()-t0<4000)await new Promise(r=>setTimeout(r,8));const x=document.querySelector('.aroC');if(!x)return;aro=1;const an=x.getAnimations()[0],w=an.effect.getTiming().duration-(an.currentTime||0)+esp;setTimeout(()=>dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true})),w)})()}await CAMP.mamPega(z,'u'+u.s.id);const r=CAMP.QT.r;await new Promise(r=>setTimeout(r,2600));return {r,aro,sobran:document.querySelectorAll('.aroB,.aroC,.aroT,#cFx .mBrz').length}})"
        r=await pg.evaluate(ARO,[-90,'1']);chk('tocar a tiempo para el golpe',r['r']==1 and r['aro']==1 and r['sobran']==0,r)
        r=await pg.evaluate(ARO,[-600,'1']);chk('tocar antes de tiempo no cuenta',r['r']==0 and r['aro']==1 and r['sobran']==0,r)
        r=await pg.evaluate(ARO,[-90,'0']);chk('con Reflejos apagado no sale el aro',r['r']==0 and r['aro']==0,r)
        await ev("localStorage.removeItem('horda1944_reflejos');CAMP.turbo=true;CAMP.C&&CAMP.arFin(0,1)")
        chk('el botón Reflejos está en Opciones y cambia',await ev("(()=>{const b=document.getElementById('mRef'),a=b.textContent;b.click();const c=b.textContent,g=localStorage.getItem('horda1944_reflejos');b.click();return a!==c&&g==='0'&&b.textContent===a})()"))
        await ev("localStorage.removeItem('horda1944_reflejos')")
        # v0.99.83: los brazos de piezas sostienen las cartas y no se quedan tirados; el aviso no tapa la mano
        await ev("CAMP.turbo=false");await ev("CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:2,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});CAMP.arVa()&&0")
        await pg.wait_for_function("CAMP.C&&!CAMP.C.turnoZ&&!CAMP.ocupado&&CAMP.C.orb&&!document.querySelector('.viene')",timeout=60000);await pg.wait_for_timeout(700)
        r=await ev("(()=>{const o=[...document.querySelectorAll('.orbC')],b=document.querySelector('.cBar .msg').getBoundingClientRect(),m=Math.min(...[...document.querySelectorAll('.cMano .ct')].map(e=>e.getBoundingClientRect().top)),d=o.map(e=>{const r=e.getBoundingClientRect(),f=document.querySelector(`.mBrzF[data-bi=\"${e.dataset.oi}\"] .mMa.va .mZ`).getBoundingClientRect();return f.right>r.left&&f.left<r.right&&f.bottom>r.top&&f.top<r.bottom});return {n:o.length,d,sobran:document.querySelectorAll('#cFx .mBrz').length,aviso:b.bottom<m}})()")
        chk('cada carta robada va agarrada por un brazo',r['n']==3 and all(r['d']) and r['sobran']==0,r);chk('el aviso no cae encima de tu mano',r['aviso'],r)
        await ev("CAMP.turbo=true");await ev("CAMP.arFin(0,1)");await ev("CAMP.turbo=false");await ev("CAMP.arena()");await ev("document.querySelector('[data-a=arX]').click()")
        await ev("CAMP.abrir()");chk('después la campaña abre normal',await ev("CAMP.fase") in ('bunker','inicio') and await ev("CAMP.ARN")is None,await ev("CAMP.fase"))
        chk('sin errores JS',not errs,errs[:4]);print(len(OK),'OK,',len(MAL),'MAL');await b.close()
asyncio.run(main())
