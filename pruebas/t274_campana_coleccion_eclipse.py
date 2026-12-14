# 14-dic: campaña beta v0.8. Colección guardada aparte, expedientes que pagan (+1 de daño y Hollis siempre lo detecta) y los 5 niveles de Eclipse.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t274_campana_coleccion_eclipse','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate
        sec='[Colección]'
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();let P=CAMP.P;P.ident={'Caminante':1};P.muertos={'Caminante':7};P.sin={avivar:1};P.amu=['reloj'];P.plantel[0].pas='humo';const k=CAMP.colSync(),o=[k.ident.Caminante,k.muertos.Caminante,k.sin.avivar,k.amu.reloj,k.pas.humo];CAMP.nueva();P=CAMP.P;o.push(Object.keys(P.ident).length);CAMP.colCarga();o.push(P.ident.Caminante,P.muertos.Caminante,P.sin.avivar);return o})()")
        chk(r==[1,7,1,1,1,0,1,7,1],'lo identificado, las bajas, las sinergias, los amuletos y las pasivas vistas se guardan aparte y vuelven en la campaña siguiente '+str(r))
        sec='[Expedientes que pagan]'
        await ev("arma([['Caminante'],['Soldado infectado']],{2:0},{sinBeng:1})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,P=CAMP.P,c=zn('Caminante'),s=zn('Soldado infectado'),o=[];P.ident={'Caminante':1};o.push(await pega(2,c),await pega(2,s));C.muni=50;let h=c.hp;await carta('garand',{z:c});o.push(h-c.hp);c.quema=1;h=c.hp;await CAMP.finRonda();o.push(h-c.hp);return o})()")
        chk(r==[8,7,5,2],'a un zombi identificado le haces +1 (Tirador 8, Garand 5); a los demás no, y arder no cuenta '+str(r))
        r=await ev("(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P,n=P.mapa.N.find(n=>n.c===1),o=[];await CAMP.prepararPelea(n,'combate',false);o.push(CAMP.C.inf.length);Object.keys(CAMP.ZC).concat(['Caminante','Soldado infectado']).forEach(x=>P.ident[x]=1);await CAMP.prepararPelea(n,'combate',false);const t=CAMP.C.grupos.flat();o.push(t.every(z=>CAMP.C.inf.includes(z.id)),t.length>2);return o})()")
        chk(r==[2,True,True],'Hollis detecta 2 con los binoculares, pero a los identificados los detecta siempre '+str(r))
        sec='[Eclipse]'
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,K=CAMP.colLee(),o=[];K.eclMax=0;o.push(CAMP.ponEclipse(1),P.ecl||0);CAMP.colGana();o.push(K.eclMax);o.push(CAMP.ponEclipse(3),P.ecl);K.eclMax=5;CAMP.ponEclipse(0);return o})()")
        chk(r==[True,0,1,True,1],'ganar el mapa abre el siguiente nivel; no puedes elegir uno que no has abierto '+str(r))
        r=await ev("(()=>{const P=CAMP.P,o=[];const n=()=>CAMP.genOlas('combate',1,false).flat(2).length;o.push(n());CAMP.ponEclipse(1);o.push(n());const r0=P.rac;CAMP.ponEclipse(2);o.push(r0-P.rac);o.push(CAMP.diaMax());CAMP.ponEclipse(3);o.push(CAMP.diaMax());CAMP.ponEclipse(1);o.push(r0-P.rac,CAMP.diaMax());return o})()")
        chk(r==[7,8,4,3,2,0,3],'1 Penumbra: un zombi más · 2 Hambre: 4 raciones menos · 3 Noche larga: la noche llega una parada antes; al bajarlo se deshace '+str(r))
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();CAMP.colLee().eclMax=5;const P=CAMP.P,h=()=>P.plantel.map(q=>q.hp+'/'+q.hpMax).join(' '),o=[h()];CAMP.ponEclipse(2);o.push(h());const q=CAMP.sold('Nuevo','tirador','C');o.push(q.hp+'/'+q.hpMax);CAMP.ponEclipse(1);o.push(h());CAMP.ponEclipse(3);CAMP.ponEclipse(5);o.push(h());return o})()")
        chk(r==['7/7 7/7 6/6 7/7 8/8','6/6 6/6 5/5 6/6 7/7','7/7','7/7 7/7 6/6 7/7 8/8','6/6 6/6 5/5 6/6 7/7'],'2 Hambre: cada soldado con 1 menos de vida, también los que reclutes; al bajar de nivel se deshace y no se aplica dos veces '+str(r))
        r=await ev("(async()=>{const o=[];for(const e of [4,5]){let c=null;for(let i=0;i<30&&c==null;i++){CAMP.turbo=true;CAMP.nueva();CAMP.colLee().eclMax=5;CAMP.ponEclipse(e);CAMP.salir();const n=CAMP.alcanzables().map(a=>a.n).find(n=>n.t==='combate');if(!n)continue;const inf=CAMP.P.inf;await CAMP.irA(n.id);c=[!!CAMP.C.noche,CAMP.P.inf-inf]}o.push(c)}return o})()")
        chk(r==[[False,0],[True,0]],'5 Eclipse total: todas las peleas son de noche desde la primera parada, sin subir la infección por eso '+str(r))
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();CAMP.colLee().eclMax=5;CAMP.ponEclipse(4);let dos=0,rem=0;for(let i=0;i<60;i++){const z=CAMP.elElite(1,false);if(z.n==='El Remendado')rem=z.max;else if(Object.keys(z.af).length===2)dos++;else dos=-999}CAMP.ponEclipse(5);const j=CAMP.jefeZ(false);return [dos>0,rem,j.max]})()")
        chk(r==[True,32,44],'4 Élites dobles: dos afijos y El Remendado con 32 · 5 Eclipse total: Mammon con 44 '+str(r))
        await ev("(async()=>{await arma(null,{1:0,3:1,5:2,2:3,4:4},{tipo:'jefe'})})()");a=await ev("CAMP.C.mesa.filter(u=>u.pancho).length")
        await ev("(async()=>{CAMP.turbo=true;CAMP.T.frena=2;CAMP.T.puesto=0;CAMP.T.pasiva=0;CAMP.nueva();CAMP.colLee().eclMax=5;CAMP.ponEclipse(5);CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'jefe',false);await CAMP.empezar()})()");b2=await ev("[CAMP.C.mesa.filter(u=>u.pancho).length,CAMP.vivos().find(z=>z.jefe).max]")
        chk(a==0 and b2==[1,44],'en Eclipse total Mammon roba un nombre desde la ronda 1 '+str([a,b2]))
        r=await ev("(()=>{const P=CAMP.P;const a=CAMP.ponEclipse(2);CAMP.nueva();CAMP.salir();return [a,CAMP.ponEclipse(1)]})()")
        chk(r==[False,False],'el nivel solo se cambia en el búnker antes de la primera salida '+str(r))
        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(const e of [0,3,5]){for(let i=0;i<4;i++){CAMP.turbo=true;CAMP.T.puesto=1;CAMP.T.pasiva=1;CAMP.T.frena=2;CAMP.nueva();CAMP.colLee().eclMax=5;CAMP.ponEclipse(e);const x=await CAMP.auto(1600);o.push(e+':'+x.fin)}}return o})()")
        chk(len(r)==12,'12 campañas del bot en Eclipse 0, 3 y 5 sin errores '+str(r))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
