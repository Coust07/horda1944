# 16-dic: FRENTE Y FONDO · EN ALTO. La horda se forma como tu pelotón: al fondo van los que pegan de lejos o mandan, y mientras viva
# su frente solo les llegan los Tiradores, el Mortero, el Bazuquero, la Ametralladora pesada y tus rifles. En alto: 2 menos de cada bala.
# Con ?prueba las perillas T.fondo y T.alto vienen apagadas; aquí se prenden a mano.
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
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);window.idx=id=>CAMP.C.mesa.indexOf(un(id));
window.prev=(id,z)=>CAMP.prevAtq({t:'u',i:idx(id)},z).d;window.quieta=z=>{z.atq=0};
window.llano=()=>{CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null})};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev('window.juega=window.carta;0');await ev(UT);await ev(MAS)
        t0=await ev("[CAMP.T.fondo,CAMP.T.alto]");await ev("Object.assign(CAMP.T,{caracter:0,rangos:0,gusto:0,contrato:0});0")
        A=lambda g,extra='':"(async()=>{await listo([],{g:%s,form:%s,sinBeng:1,turbo:1%s});llano();zs().forEach(quieta);return true})()"%(g,F,extra)
        G="[['Caminante','Caminante','Oficial infectado']]"
        # ---------------- apagado ----------------
        sec='[Apagado]';await ev(A(G,",cl:{1:'bar'}"))
        r=await ev("(async()=>{const o=zn('Oficial infectado');return [o.fondo||0,CAMP.alFondo(o),await pega(3,o)]})()")
        chk(t0==[0,0] and r==[0,False,6],'con ?prueba no hay fondo: el Escopetero le pega al Oficial como siempre '+str([t0,r]))
        await ev("Object.assign(CAMP.T,{fondo:1,alto:0});0")
        # ---------------- quién queda al fondo ----------------
        sec='[Fondo]';await ev(A(G,",cl:{1:'bar'}"))
        r=await ev("(()=>{const g=zs();return [g.map(z=>z.fondo||0),g.map(z=>CAMP.alFondo(z)),CAMP.C.fondoVisto]})()")
        chk(r[0]==[0,0,1] and r[1]==[False,False,True] and r[2]==1,'el Oficial infectado se forma al fondo y los Caminantes al frente; el juego lo avisa '+str(r))
        r=await ev("(async()=>{const o=zn('Oficial infectado');CAMP.C.mando=3;un(3).usado=false;const a=await CAMP.atacar(un(3),o),m=CAMP.C.mando,u=un(3).usado;return [a,m,u,prev(3,o),await pega(5,o),await pega(1,o),prev(2,o),await pega(2,o)]})()")
        chk(r[:3]==[False,3,False] and r[3]==0,'el Escopetero no le llega: no ataca, no gasta Mando y la vista previa marca 0 '+str(r[:4]))
        chk(r[4]==0 and r[5]==0,'ni el Zapador con la pala ni el BAR '+str(r[4:6]))
        chk(r[6]==7 and r[7]==7,'el Tirador sí: 7 completos '+str(r[6:]))
        await ev(A(G,",cl:{1:'bar',5:'granadero',2:'mortero',3:'bazuquero'}"))
        r=await ev("(async()=>{const g=zs(),h=()=>g.map(z=>z.hp);let a=h();await pega(5,g[2]);let b=h();const o=[a.map((x,i)=>x-b[i])];a=h();await pega(3,g[2]);b=h();o.push(a.map((x,i)=>x-b[i]));await pega(2,g[0]);a=h();await ronda();b=h();o.push(a.map((x,i)=>x-b[i]));return o})()")
        chk(r[0]==[4,4,0],'la granada del Granadero barre al frente y no toca al del fondo '+str(r[0]))
        chk(r[1]==[2,2,8],'el Bazuquero sí le apunta al del fondo: 8 a él y 2 a los demás '+str(r[1]))
        chk(r[2]==[3,3,3],'el Mortero le cae a toda la agrupación, fondo incluido '+str(r[2]))
        await ev(A(G,",cl:{1:'bar',2:'pesada'}"))
        r=await ev("(async()=>{const g=zs(),h=()=>g.map(z=>z.hp);await ronda();let a=h();await pega(2,g[0]);let b=h();return a.map((x,i)=>x-b[i])})()")
        chk(r==[4,4,4],'la Ametralladora pesada también barre hasta el fondo '+str(r))
        # ---------------- tus cartas ----------------
        sec='[Cartas]';await ev(A(G,",cl:{1:'bar'}"))
        r=await ev("(async()=>{const g=zs(),h=()=>g.map(z=>z.hp);CAMP.C.mando=3;let a=h();await juega('granada',{z:g[2]});let b=h();const o=[a.map((x,i)=>x-b[i])];a=h();await juega('garand',{z:g[2]});b=h();o.push(a.map((x,i)=>x-b[i]));a=h();await juega('springfield',{z:g[2]});b=h();o.push(a.map((x,i)=>x-b[i]));CAMP.turbo=false;const m=CAMP.C.muni;a=h();const q=await juega('cuchillo',{z:g[2]});b=h();CAMP.turbo=true;o.push(a.map((x,i)=>x-b[i]),q.queda);return o})()")
        chk(r[0][2]==0 and r[0][0]>0,'tu granada no llega al fondo '+str(r[0]))
        chk(r[1][2]>0 and r[2][2]>0,'tu Garand y tu Springfield sí '+str(r[1:3]))
        chk(r[3]==[0,0,0] and r[4]==1,'con el cuchillo no le llegas y la carta no se gasta '+str(r[3:]))
        # ---------------- expuesto ----------------
        sec='[Expuesto]';await ev(A(G,",cl:{1:'bar'}"))
        r=await ev("(async()=>{const g=zs(),o=g[2];g[0].hp=1;g[1].hp=1;await pega(1,g[0]);const a=CAMP.alFondo(o);await pega(2,g[1]);return [a,CAMP.alFondo(o),prev(3,o),await pega(3,o),await pega(5,o)]})()")
        chk(r[0] and r[1] is False,'mientras quede uno del frente sigue cubierto; al caer el último queda expuesto '+str(r[:2]))
        chk(r[2]==6 and r[3]==6 and r[4]==3,'expuesto, cualquiera le pega: la escopeta y la pala '+str(r[2:]))
        # ---------------- la bengala ----------------
        sec='[Bengala]';await ev(A("[['Caminante','Caminante','Caminante','Gaseado']]"))
        r=await ev("(async()=>{const C=CAMP.C,o=zn('Gaseado');C.grupos=[zs()];zs().forEach(z=>{z.prov=0;z.fondo=0});o.fondo=1;o.atq=9;const a=CAMP.alFondo(o),p0=await pega(3,o);un(1).cd=0;await juega('bengala');return [a,p0,o.prov>0,o.fondo,CAMP.alFondo(o),(await pega(3,o))>0]})()")
        chk(r==[True,0,True,0,False,True],'la bengala del Señalero lo jala al frente y ya le llega cualquiera '+str(r))
        # ---------------- todos al fondo ----------------
        sec='[Reparto]';await ev(A("[['Oficial infectado','Gaseado','Corneta'],['Caminante','El Sacristán']]",",cl:{1:'bar'}"))
        r=await ev("(()=>{const g=zs();return [g.slice(0,3).filter(z=>z.fondo).length,g.slice(0,3).filter(z=>!z.fondo).length,g[4].fondo||0]})()")
        chk(r==[1,2,0],'a lo más uno al fondo por agrupación chica, y los jefes ocultos no se forman al fondo '+str(r))
        await ev(A("[['Oficial infectado','Gaseado','Corneta','Caminante','Caminante']]",",cl:{1:'bar'}"))
        r=await ev("zs().filter(z=>z.fondo).length")
        chk(r==2,'en una agrupación de 5 o más pueden ir dos al fondo '+str(r))
        # ---------------- quién pega desde el fondo ----------------
        sec='[Pegan]';await ev(A(G,",cl:{1:'bar'}"))
        r=await ev("(async()=>{const g=zs(),o=g[2];o.atq=5;const a=await ronda(.5);g[0].hp=1;g[1].hp=1;await pega(2,g[0]);await pega(2,g[1]);const b=await ronda(.5);return [Math.max(0,...Object.values(a)),Math.max(0,...Object.values(b))]})()")
        chk(r[0]<=2 and r[1]>=3,'el Oficial del fondo manda (los suyos pegan 1 más) pero él no pega mientras tenga frente; expuesto, sí pega '+str(r))
        await ev(A("[['Caminante','Gaseado']]",",cl:{1:'bar'}"))
        r=await ev("(async()=>{const z=zn('Gaseado');z.atq=4;const a=await ronda(.5);return [z.fondo,Object.keys(a).length>0]})()")
        chk(r==[1,True],'el Gaseado dispara de lejos: pega aunque esté al fondo '+str(r))
        # ---------------- en alto ----------------
        sec='[En alto]';await ev("Object.assign(CAMP.T,{alto:1,altoP:1});0");await ev(A("[['Caminante','Gaseado']]",",cl:{1:'antitanque',3:'bazuquero',5:'rastreador'}"))
        r=await ev("(async()=>{const z=zn('Gaseado'),o=[z.fondo,z.alto,prev(2,z),await pega(2,z),await pega(1,z),await pega(5,z)];const h=z.hp;await pega(3,z);o.push(h-z.hp,z.alto,z.fondo,await pega(2,z));return o})()")
        chk(r[:2]==[1,1] and r[2]==5 and r[3]==5,'el Gaseado del fondo pelea desde lo alto: al Tirador le quita 2 de cada bala (7 → 5) '+str(r[:4]))
        chk(r[4]==5 and r[5]==1,'el Antitanque perfora y le entra completo; la carabina del Rastreador, de 3, se queda en 1 '+str(r[4:6]))
        chk(r[6]==8 and r[7]==0 and r[8]==0 and r[9]==7,'el Bazuquero lo tumba: cae al frente y pierde la altura '+str(r[6:]))
        await ev(A("[['Caminante','Gaseado']]",",cl:{1:'bar',2:'mortero'}"))
        r=await ev("(async()=>{const z=zn('Gaseado');await pega(2,z);const h=z.hp;await ronda();return h-z.hp})()")
        chk(r==3,'el Mortero cae desde arriba: la altura no lo protege '+str(r))
        # ---------------- en pantalla ----------------
        sec='[Pantalla]';await ev(A("[['Caminante','Gaseado']]",",cl:{1:'bar'}"))
        r=await ev("(()=>{CAMP.turbo=false;CAMP.pintar();const e=[...document.querySelectorAll('#camp .cZ .ft.z')],f=e.find(x=>x.classList.contains('fon'));CAMP.turbo=true;return [e.length,!!f,f?f.textContent:'']})()")
        chk(r[0]==2 and r[1] and 'AL FONDO' in r[2] and 'EN ALTO' in r[2],'el del fondo se ve atenuado, con su letrero AL FONDO y EN ALTO '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
