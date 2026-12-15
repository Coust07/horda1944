# 15-dic · beta 0.20 · CARTAS NUEVAS, tanda 1: Silencio, Fuego de cobertura, ¡Firmes!, Blanco marcado, Café,
# Thompson, Bazuca, Cuchillo de trinchera y Ristra de petardos. Efecto de cada una, costo, variantes «+» y que salgan de premio.
import asyncio,sys,re,io,os,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.pl=async(g,o)=>{await arma(g||[['Caminante','Caminante','Caminante']],"""+F+""",Object.assign({sinBeng:1},o||{}));CAMP.vivos().forEach(z=>{z.hp=z.max=60;z.atq=(o||{}).atq||0});return true};
window.cuadraB=id=>CAMP.porqueB(un(id)).reduce((t,x)=>t+parseInt(x[0]),0)===CAMP.blindDe(un(id));
window.hz=()=>zs().map(z=>60-z.hp);0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(MAS)

        sec='[Registro]'
        r=await ev("(()=>{const T1=CAMP.CARTAS_T1,C=CAMP.CARTAS;return [T1.length,T1.every(k=>C[k]&&C[k].n&&C[k].x&&C[k].img),T1.every(k=>CAMP.PREMIOS.includes(k)),C['thompson+cal'].d,C['bazuca+lig'].mun,C['silencio+agil'].rob,Object.keys(C).filter(k=>!k.includes('+')).length]})()")
        chk(r==[9,True,True,4,0,1,25],'las 9 están dadas de alta con nombre, texto y arte, salen de premio y tienen sus variantes «+»; ya son 25 cartas '+str(r))
        r=await ev("Promise.all(CAMP.CARTAS_T1.map(k=>fetch(CAMP.CARTAS[k].img,{method:'HEAD'}).then(x=>x.ok)))")
        chk(all(r),'el arte de las 9 existe en la carpeta')
        r=await ev("(()=>{CAMP.T.ocultos=1;CAMP.turbo=true;CAMP.nueva();const v={};for(let i=0;i<200;i++){CAMP.SEC_FN.alijo();CAMP.modal.cartas.forEach(k=>v[k]=1)}CAMP.modal=null;CAMP.T.ocultos=0;return CAMP.CARTAS_T1.filter(k=>v[k]).length})()")
        chk(r==9,'y las nueve pueden salir en un alijo escondido')

        sec='[Órdenes]'
        r=await ev("""(async()=>{await pl();const o={},z=zs()[0];z.atq=3;const a=await carta('cobertura',{z});o.cob=[a.mando,a.queda,zs().every(x=>x.supr===1),CAMP.atqZ(z)];
          const b0=[1,3,5,2,4].map(id=>CAMP.blindDe(un(id)));CAMP.C.mando=3;const f=await carta('firmes');o.fir=[f.mando,[1,3,5,2,4].map((id,i)=>CAMP.blindDe(un(id))-b0[i]).join(),[1,3,5].every(cuadraB)];
          const w=zs()[1];zs().forEach(x=>{x.supr=0});CAMP.C.mando=3;const m=await carta('marcado',{z:w});const d0=await pega(3,zs()[2]);const d1=await pega(3,w);o.mar=[m.mando,d1-d0,w.marca||0];
          CAMP.C.mando=3;CAMP.C.mano=['cafe'];const n0=CAMP.C.mazo.length+CAMP.C.desc.length;await CAMP.jugarCarta(0);o.cafe=[CAMP.C.mano.length,CAMP.C.mando];return o})()""")
        chk(r['cob']==[1,0,True,2],'Fuego de cobertura: 1 de Mando, suprime a toda la agrupación (pegan 1 menos) '+str(r['cob']))
        chk(r['fir']==[1,'2,2,2,0,0',True],'¡Firmes!: 1 de Mando, +2 de blindaje a los tres del frente y nada a los de atrás (el porqué cuadra) '+str(r['fir']))
        chk(r['mar']==[1,3,0],'Blanco marcado: 1 de Mando, el siguiente ataque hace 3 más y la marca se gasta '+str(r['mar']))
        chk(r['cafe']==[2,3],'Café: no cuesta Mando y robas 2 cartas '+str(r['cafe']))
        r=await ev("""(async()=>{const o=[];for(const con of [1,0]){await pl([['Corneta','Caminante']]);const n=zs().length;if(con)await carta('silencio');un(1).cd=0;await CAMP.bengala(un(1));o.push(zs().length-n)}return o})()""")
        chk(r==[0,1],'Silencio: la Corneta atraída por la bengala no llama refuerzo (sin la carta, sí) '+str(r))
        r=await ev("""(async()=>{const o=[],P0=JSON.stringify(CAMP.POZO),b0=CAMP.T.bestia;CAMP.T.bestia=0;CAMP.POZO.forEach(a=>{a.length=0;a.push('Caminante')});for(const con of [1,0]){CAMP.T.ocultos=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,s=P.mapa.S.find(x=>x.n.t==='guarida');s.n.jo='sacristan';CAMP.salir();P.pos=s.a;CAMP.buscaOcultos(CAMP.nodo(s.a),1);await CAMP.irA(s.n.id);await CAMP.empezar();CAMP.vivos().forEach(z=>z.atq=0);const n=CAMP.vivos().length;
          if(con){CAMP.C.mando=3;CAMP.C.mano=['silencio'];await CAMP.jugarCarta(0)}await CAMP.finRonda();CAMP.vivos().forEach(z=>z.atq=0);const a=CAMP.vivos().length-n;await CAMP.finRonda();o.push(a,CAMP.vivos().length-n)}CAMP.T.ocultos=0;CAMP.T.bestia=b0;JSON.parse(P0).forEach((x,i)=>{CAMP.POZO[i].length=0;CAMP.POZO[i].push(...x)});return o})()""")
        chk(r==[0,1,1,2],'Silencio: esa ronda el Sacristán no logra llamar con la campana; a la siguiente vuelve a sonar '+str(r))

        sec='[Armas]'
        r=await ev("""(async()=>{const o={};await pl();let z=zs()[0],mu=CAMP.C.muni;let a=await carta('thompson',{z});o.th=[hz().join(),mu-CAMP.C.muni,a.mando,a.queda];
          await pl();z=zs()[0];await carta('thompson+cal',{z});o.thc=hz().join();
          await pl([['Caminante','Caminante','Caminante','Caminante']]);CAMP.C.grupos=[zs()];z=zs()[0];await carta('thompson',{z});o.th4=hz().sort().join();
          await pl();z=zs()[1];CAMP.P.mazo.push('bazuca');mu=CAMP.C.muni;await carta('bazuca',{z});o.bz=[hz().join(),mu-CAMP.C.muni,CAMP.P.mazo.includes('bazuca')];
          await pl();z=zs()[2];mu=CAMP.C.muni;a=await carta('cuchillo',{z});o.cu=[hz().join(),mu-CAMP.C.muni,a.mando];
          await pl([['Caminante','Caminante'],['Caminante'],['Caminante','Caminante']]);mu=CAMP.C.muni;a=await carta('petardos');o.pe=[hz().join(),mu-CAMP.C.muni,a.mando];
          await pl();CAMP.C.muni=5;z=zs()[0];a=await carta('thompson',{z});o.sin=[hz().join(),a.queda];return o})()""")
        chk(r['th']==['2,2,2',15,0,0],'Thompson: 2 de bala a tres zombis, gasta 15 de munición y nada de Mando '+str(r['th']))
        chk(r['thc']=='4,4,4' and r['th4']=='0,2,2,2','Thompson calibrada hace 4; con cuatro en la agrupación solo alcanza a tres '+str([r['thc'],r['th4']]))
        chk(r['bz']==['3,8,3',20,False],'Bazuca: 8 al blanco y 3 a los demás de su agrupación, gasta 20 y se va de la baraja para siempre '+str(r['bz']))
        chk(r['cu']==['0,0,3',0,0],'Cuchillo de trinchera: 3 de filo, sin munición ni Mando '+str(r['cu']))
        chk(r['pe']==['2,2,2,2,2',10,0],'Ristra de petardos: 2 a todos los enemigos de la mesa, gasta 10 '+str(r['pe']))
        chk(r['sin']==['0,0,0',1],'sin munición suficiente la carta no se juega y se queda en la mano '+str(r['sin']))
        r=await ev("""(async()=>{await pl([['Ratas de trinchera','Caminante']]);const t=zn('Ratas de trinchera');t.hp=t.max=10;await carta('thompson',{z:t});const a=10-t.hp;await pl([['Ratas de trinchera','Caminante']]);const q=zn('Ratas de trinchera');q.hp=q.max=10;await carta('cuchillo',{z:q});return [a,10-q.hp]})()""")
        chk(r==[2,1],'contra el enjambre: la ráfaga de la Thompson le hace completo; el cuchillo, a ellas solas, solo 1 '+str(r))

        sec='[Bot]'
        r=await ev("""(async()=>{const o={n:0,err:0};for(let i=0;i<8;i++){CAMP.nueva();CAMP.P.mazo.push(...CAMP.CARTAS_T1);try{await CAMP.auto(500);o.n++}catch(e){o.err++;o.e=String(e)}}return o})()""")
        chk(r['n']==8 and r['err']==0,'8 campañas del bot con las nueve cartas en la baraja: ninguna truena '+json.dumps(r))

        await b.close()
        print('ERRORES JS:',errs[:4])
        chk(not errs,'sin errores de JavaScript')
        print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
