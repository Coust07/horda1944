# t386 · v0.99.93 · Los estados se acumulan (fuego y sangre, zombis y soldados) y las ráfagas, granadas y botellas pasan La Barricada y llegan al fondo. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:600])
PON="""async(o)=>{CAMP.turbo=true;CAMP.arena();const A=CAMP.ARN.cfg;A.tab='zombis';A.zs=['Caminante'];A.noche=0;A.he='medico';A.sq=(o.sq||['lanzallamas','escopetero','zapador','ametrallador','granadero']).map(c=>[c,'C']);A.mz=null;A.pri=[];CAMP.T.azar=0;CAMP.T.gusto=0;CAMP.T.quim=0;await CAMP.arVa();const C=CAMP.C,P=CAMP.P;C.grupos=[];P.plantel.forEach(s=>{s.car=null;s.pr=[];s.hp=s.hpMax=40});while(C.cola.length)await CAMP.entra(C.cola.shift());for(const k in CAMP.REGLA)CAMP.REGLA[k]=()=>false;
 const mk=n=>{const z=CAMP.zom(n);z.hp=z.max=60;z.atq=0;return z};window.G=(o.zs||['Soldado infectado','Soldado infectado','Soldado infectado']).map(mk);window.X=mk('Caminante');C.grupos=[[X],G.slice()];C.olas=[C.grupos,[]];C.ola=1;if(o.fondo){G[2].fondo=1}C.mando=9;C.muni=300;C.mano=[];C.tr=[];
 window.J=async(k,z)=>{C.mano.push(k);C.mando=9;await CAMP.jugarCarta(C.mano.length-1,z?{z}:undefined)};window.V=()=>G.map(z=>60-z.hp);window.U=c=>C.mesa.find(u=>u.cl===c);window.AT=async(c,z)=>{U(c).usado=false;return CAMP.atacar(U(c),z)}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
        async def j(js,**o):
            await ev(PON,o);return await ev("(async()=>{const C=CAMP.C;"+js+"})()")
        # --- fuego
        r=await j("const o=[];for(let i=0;i<4;i++){await J('molotov',G[0]);o.push([G[0].qn,CAMP.quemaD(G[0])])}return o");chk('quemar otra vez: 2, 4, 6 y de ahí no pasa',r==[[1,2],[2,4],[3,6],[3,6]],r)
        r=await j("await J('molotov',G[0]);await AT('lanzallamas',G[0]);const a=V();await CAMP.finRonda();return [a,V(),G[0].quema]");chk('molotov + Lanzallamas: al turno enemigo cada uno pierde 4',[y-x for x,y in zip(*r[:2])]==[4,4,4],r)
        r=await j("await J('molotov',G[0]);await J('molotov',G[0]);const a=V();await J('soplar');return [a,V()]");chk('Soplar cobra el fuego acumulado',[y-x for x,y in zip(*r)]==[4,4,4],r)
        r=await j("await J('molotov',G[0]);await J('molotov',G[0]);for(let i=0;i<3;i++)await CAMP.finRonda();const a=[G[0].quema,G[0].qn];await J('molotov',G[0]);return [a,G[0].qn]");chk('si se apaga, empieza otra vez en 2',r[0][0]==0 and r[1]==1,r)
        r=await j("await J('molotov',G[0]);await J('combustible',G[0]);return [G[0].quema,G[0].qn]");chk('Combustible alarga, no acumula',r==[4,1],r)
        r=await j("await J('molotov',G[0]);await J('molotov',G[0]);CAMP.turbo=false;CAMP.pintar();CAMP.turbo=true;const e=document.querySelector(`.cZ [data-id=\"${G[0].id}\"] .zTip`);return [e&&e.dataset.t,e&&e.textContent]");chk('el ícono dice ×2',r[0] and '×2' in r[0] and '×2' in r[1],r)
        # --- sangre en los soldados
        r=await j("const u=U('escopetero');CAMP.sangrar(u);const a=[u.sgn,CAMP.sangraD(u)];CAMP.sangrar(u);const b=[u.sgn,CAMP.sangraD(u)];CAMP.sangrar(u);CAMP.sangrar(u);const h=CAMP.P.stats.sangre||0;const d=CAMP.sangraD(u);await CAMP.finRonda();return [a,b,d,(CAMP.P.stats.sangre||0)-h]");chk('tus soldados: 1, 2, 3 por ronda',r[0]==[1,1] and r[1]==[2,2] and r[2]==3 and r[3]==3,r)
        r=await j("const u=U('escopetero');CAMP.sangrar(u);CAMP.sangrar(u);CAMP.limpiaEst(u);const s=u.sangra;CAMP.sangrar(u);return [s,u.sgn]");chk('curarlo borra todo lo acumulado',r==[0,1],r)
        # --- la barrera
        Z=['Soldado infectado','La Barricada','Soldado infectado']
        r=await j("await AT('ametrallador',G[1]);return V()",zs=Z);chk('Ametrallador: le da a la barricada y a los que tapa',r[0]>=2 and r[2]>=2 and r[1]==1,r)
        r=await j("const o=[];for(const k of ['browning','thompson','granada','molotov','fosforo']){await J(k,G[1]);o.push([k].concat(V()));G.forEach(z=>{z.hp=60;z.quema=0;z.supr=0})}return o",zs=Z);chk('Browning, Thompson, granada, molotov y fósforo también',all(x[1]>0 and x[2]>0 and x[3]>0 for x in r),r)
        r=await j("await AT('granadero',G[1]);return V()",zs=Z);chk('la granada del Granadero también',all(x>0 for x in r),r)
        r=await j("await AT('ametrallador',G[0]);return V()",zs=Z);chk('y puede apuntarle directo a uno de atrás',r[0]>=2,r)
        r=await j("const o=[];await AT('escopetero',G[0]);o.push(V()[0]);await J('garand',G[0]);o.push(V()[0]);await AT('lanzallamas',G[1]);o.push(V());return o",zs=Z);chk('un tiro suelto y el lanzallamas siguen sin pasar',r[0]==0 and r[1]==0 and r[2][0]==0 and r[2][1]>0,r)
        # --- el fondo
        r=await j("const f=CAMP.alFondo(G[2]);await AT('ametrallador',G[0]);const a=V();await J('granada',G[0]);return [f,a,V()]",fondo=1);chk('ráfaga y granada llegan al del fondo',r[0] and r[1][2]>=2 and r[2][2]>r[1][2],r)
        r=await j("await AT('lanzallamas',G[0]);const a=V()[2];await AT('escopetero',G[2]);return [a,V()[2]]",fondo=1);chk('los de corto alcance siguen sin llegar al fondo',r==[0,0],r)
        r=await j("U('granadero').gran=0;const ok=CAMP.pasaU(U('granadero'));return ok",fondo=1);chk('sin granadas, su pistola no pasa',r is False,r)
        # --- perilla
        r=await j("CAMP.T.estTope=1;await J('molotov',G[0]);await J('molotov',G[0]);const q=CAMP.quemaD(G[0]);CAMP.T.estTope=3;return q");chk('con T.estTope=1 queda como antes',r==2,r)
        # --- arrastrar a un soldado con 0 de Mando
        await ev(PON,{});await ev("CAMP.C.mando=0;CAMP.turbo=false;CAMP.pintar()");await pg.wait_for_timeout(900)
        q=await ev("(()=>{const m=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};const i=CAMP.C.mesa.findIndex(u=>u.cl==='zapador');return [m([...document.querySelectorAll('.cS [data-a=u]')].find(e=>+e.dataset.i===i)),m(document.querySelector(`.cZ [data-a=z][data-id=\"${G[1].id}\"]`))]})()")
        await pg.mouse.move(*q[0]);await pg.mouse.down();await pg.mouse.move(q[0][0],q[0][1]-40,steps=4);await pg.mouse.move(*q[1],steps=8);await pg.wait_for_timeout(200);await pg.mouse.up();await pg.wait_for_timeout(2500);r=await ev("V()");chk('con 0 de Mando se puede arrastrar a un soldado para atacar',r[1]>0,r)
        chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
