# 15-dic · beta 0.21 · ENEMIGOS DEL MAPA 1 («la horda que no se acaba»): Monaguillo, Enterrador, Centinela ciego, Cavador y Madre de ratas.
# Lo que hace cada uno, su contra, el aviso rojo, y que con ?prueba no entran al sorteo de las peleas (las pruebas viejas no cambian).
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
MAS="""window.pl=async(g,o)=>{await arma(g,"""+F+""",Object.assign({sinBeng:1},o||{}));CAMP.vivos().forEach(z=>{z.hp=z.max=60;z.atq=(o||{}).atq||0});return true};
window.mata=async z=>{if(!(z.hp>0))return;z.hp=1;await CAMP.golpe(z,5,'filo')};window.M1=['Monaguillo','Enterrador','Centinela ciego','Cavador','Madre de ratas'];
window.quietos=()=>CAMP.vivos().forEach(z=>{z.atq=0});0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(MAS)

        sec='[Registro]'
        r=await ev("""(()=>{const o=[CAMP.T.enem1,M1.every(n=>CAMP.Z_EXTRA[n]&&CAMP.Z_EXTRA[n].en&&/^(data:image\\/svg|z-|movil\\/z-)/.test(String(CAMP.Z_EXTRA[n].img))&&CAMP.ZC[n]&&CAMP.ZC[n].x.length===2)];
          const ve=()=>{const v={};for(let i=0;i<300;i++)for(const c of [1,3,6])CAMP.nombresOlas('combate',c).flat().forEach(n=>v[n]=1);return M1.filter(n=>v[n]).length};o.push(ve());CAMP.T.enem1=1;o.push(ve());CAMP.T.enem1=0;
          o.push(CAMP.POZO_M1.map(x=>x.length).join());return o})()""")
        chk(r==[0,True,0,5,'2,5,3'],'los cinco tienen ficha, regla y pictograma; con ?prueba no salen en las peleas y con la perilla encendida salen los cinco, repartidos por columnas '+str(r))

        sec='[Monaguillo]'
        r=await ev("""(async()=>{await pl([['Monaguillo','Caminante','Caminante']],{atq:2});const m=zn('Monaguillo'),c=zs().filter(z=>z.n==='Caminante');const a=[CAMP.atqZ(m),c.map(z=>CAMP.atqZ(z)).join()];await mata(m);a.push(c.map(z=>CAMP.atqZ(z)).join());return a})()""")
        chk(r==[2,'3,3','2,2'],'mientras vive, los demás de su agrupación pegan 1 más (él no); al morir se acaba '+str(r))

        sec='[Enterrador]'
        r=await ev("""(async()=>{await pl([['Enterrador','Caminante','Caminante'],['Caminante']]);const e=zn('Enterrador');e.hp=50;const g=CAMP.grupoDe(e).filter(z=>z.n==='Caminante'),otro=zs().find(z=>!CAMP.grupoDe(e).includes(z));await mata(otro);const a=[e.hp];await mata(g[0]);a.push(e.hp);e.hp=59;await mata(g[1]);a.push(e.hp);return a})()""")
        chk(r==[50,52,60],'se cura 2 cuando muere otro de SU agrupación (no de otra), sin pasar de su vida máxima '+str(r))

        sec='[Centinela ciego]'
        r=await ev("""(async()=>{await pl([['Centinela ciego']],{atq:6});const z=zs()[0],o={};const am=CAMP.amenazas();o.a=[Object.keys(am.m).length,am.heroe];const d1=await ronda(.5);o.d1=Object.keys(d1).length;
          await pega(5,z);o.filo=z.oyo===CAMP.C.ronda;const d2=await ronda(.5);o.d2=Object.keys(d2).length;
          await pega(3,z);o.bala=z.oyo===CAMP.C.ronda;const am2=CAMP.amenazas();o.b=Object.keys(am2.m).length+(am2.heroe>0?1:0);const d3=await ronda(.5);o.d3=Object.keys(d3).length;o.tag=CAMP.fichaZ?1:0;return o})()""")
        chk(r['a']==[0,0] and r['d1']==0,'si nadie le dispara no ataca, y el aviso rojo no marca nada '+str(r['a']))
        chk(r['filo'] is False and r['d2']==0,'un golpe de filo (la pala del Zapador) no lo despierta')
        chk(r['bala'] is True and r['b']>0 and r['d3']>0,'un disparo sí: esa ronda ataca, y el aviso rojo lo anuncia antes '+str([r['b'],r['d3']]))

        sec='[Cavador]'
        r=await ev("""(async()=>{await pl([['Cavador','Caminante']],{atq:3});const c=zn('Cavador'),w=zn('Caminante'),o={};o.t=c.tierra;CAMP.C.mando=3;un(3).usado=false;const r1=await CAMP.atacar(un(3),c);o.atq=[r1,60-c.hp,CAMP.C.mando,un(3).usado];
          await CAMP.golpe(c,9,'bala');o.golpe=60-c.hp;const k=await carta('garand',{z:c});o.carta=[k.queda,60-c.hp];
          w.atq=0;const d=await ronda(.5);o.sale=[c.tierra,Object.keys(d).join(),Object.keys(d).every(id=>id==='2'||id==='4')];const h=await pega(3,c);o.luego=h>0;return o})()""")
        chk(r['t']==1 and r['atq']==[False,0,3,False] and r['golpe']==0 and r['carta']==[1,0],'la ronda en que llega está bajo tierra: no se le puede pegar ni con soldados ni con cartas, y no gastas nada al intentarlo '+str([r['atq'],r['carta']]))
        chk(r['sale'][0]==0 and r['sale'][2] and len(r['sale'][1])>0 and r['luego'],'en el turno enemigo sale y le pega a uno de la retaguardia; después ya se le puede pegar '+str(r['sale']))
        r=await ev("""(async()=>{await pl([['Cavador']],{atq:3});const c=zs()[0];await carta('alambre',{u:un(2)});await carta('alambre',{u:un(4)});CAMP.C.mando=3;const h=c.hp;await ronda(.5);return h-c.hp})()""")
        chk(r==3,'su contra: el alambre de púas en el puesto de atrás lo recibe al salir (3 de daño) '+str(r))

        sec='[Madre de ratas]'
        r=await ev("""(async()=>{await pl([['Madre de ratas']]);const n=()=>zs().filter(z=>z.n==='Ratas de trinchera').length,a=[n()];for(let i=0;i<2;i++){await CAMP.finRonda();quietos();a.push(n())}
          CAMP.C.mando=3;CAMP.C.mano=['silencio'];await CAMP.jugarCarta(0);await CAMP.finRonda();quietos();a.push(n());for(let i=0;i<4;i++){await CAMP.finRonda();quietos()}a.push(n(),CAMP.grupoDe(zn('Madre de ratas')).length);return a})()""")
        chk(r==[0,1,2,2,4,5],'suelta unas Ratas cada ronda (la primera no), la carta Silencio la calla una ronda, y su agrupación no pasa de 5 '+str(r))

        sec='[Bot]'
        r=await ev("""(async()=>{const o={n:0,gana:0,err:0,vistos:{}};CAMP.T.enem1=1;CAMP.T.rangos=1;CAMP.T.caracter=1;for(let i=0;i<10;i++){CAMP.nueva();try{const x=await CAMP.auto(500);o.n++;if(x.fin==='mapa1')o.gana++;M1.forEach(n=>{if(CAMP.P.visto[n])o.vistos[n]=1})}catch(e){o.err++;o.e=String(e)}}CAMP.T.enem1=0;CAMP.T.rangos=0;CAMP.T.caracter=0;o.vistos=Object.keys(o.vistos).length;return o})()""")
        chk(r['n']==10 and r['err']==0 and r['vistos']>=4,'10 campañas del bot con los enemigos nuevos: ninguna truena y se topa con ellos '+json.dumps(r))

        await b.close()
        print('ERRORES JS:',errs[:4])
        chk(not errs,'sin errores de JavaScript')
        print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
