# 15-dic · beta 0.22 · LOS MAPAS EN LOOP: al caer el demonio vuelves al búnker «como si nada» y afuera hay otro mapa (30 días para todos).
# Mapa 2 «te quitan lo tuyo»: Carroñero, Pagador, Cortacables, Ladrón de botas, Usurero; jefe oculto el Trapero; demonio Abaddon, el Heraldo.
# Con ?prueba T.mapas=1 y nada de esto se enciende (las pruebas viejas no se mueven).
import asyncio,sys,re,io,os,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(os.path.join(AQ,'t272_campana_sinergias_elites_zombis_cartas.py'),encoding='utf-8').read(),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.pl=async(g,o)=>{await arma(g,"""+F+""",Object.assign({sinBeng:1},o||{}));CAMP.vivos().forEach(z=>{z.hp=z.max=60;z.atq=(o||{}).atq||0});return true};
window.mata=async z=>{if(!(z.hp>0))return;z.hp=1;await CAMP.golpe(z,5,'filo')};window.quietos=()=>CAMP.vivos().forEach(z=>{z.atq=0});
window.M2=['Carroñero','Pagador','Cortacables','Ladrón de botas','Usurero'];window.salir0=CAMP.salir;window.enMapa=n=>{CAMP.salir=()=>{CAMP.P.mapa.n=n;salir0()}};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(MAS)

        sec='[Perilla]'
        r=await ev("""(async()=>{const o=[CAMP.T.mapas,M2.every(n=>CAMP.Z_EXTRA[n]&&CAMP.ZC[n]&&CAMP.ZC[n].x.length===2&&/^(data:image\\/svg|z-|movil\\/z-)/.test(String(CAMP.Z_EXTRA[n].img)))];
          const v={};for(let i=0;i<300;i++)for(const c of [1,3,6])CAMP.nombresOlas('combate',c).flat().forEach(n=>v[n]=1);o.push(M2.filter(n=>v[n]).length);
          await arma(null,"""+F+""",{tipo:'jefe'});const z=zs().find(z=>z.jefe);o.push(z.n);z.hp=1;await pega(1,z);o.push(CAMP.P.fin,!!CAMP.P.loop);return o})()""")
        chk(r==[1,True,0,'Mammon, el Hurtador','mapa1',False],'con ?prueba hay un solo mapa: los 5 enemigos existen pero no salen, y al caer Mammon la prueba termina como siempre '+str(r))

        sec='[Loop]'
        r=await ev("""(async()=>{CAMP.T.mapas=2;CAMP.T.ocultos=1;await arma(null,"""+F+""",{tipo:'jefe'});const P=CAMP.P,z=zs().find(z=>z.jefe);P.plantel[0].rg='B';P.dia=4;z.hp=1;await pega(1,z);
          const o=[CAMP.fase,P.fin,P.loop&&P.loop.n,P.loop&&P.loop.dia,P.mapa.n];CAMP.turbo=false;CAMP.pintar();const t=document.querySelector('#camp').textContent;
          o.push(/MAMMON CAYÓ/.test(t),/MAPA 2\\/5 · La acería/.test(t),!!document.querySelector('[data-a="otroMapa"]'),!!document.querySelector('[data-a="carta"]'));CAMP.abrir();o.push(CAMP.fase);return o})()""")
        chk(r==['entre',None,1,4,1,True,True,True,True,'entre'],'al caer Mammon no termina: pantalla «MAMMON CAYÓ», lo que sigue, VER LA CARTA y SEGUIR; al reabrir sigue ahí '+str(r))
        await pg.click('[data-a="carta"]');await pg.wait_for_timeout(300)
        chk(await ev("!!document.querySelector('#camp .cMapa.carta')&&/mapa 1, completa/.test(document.querySelector('#camp').textContent)"),'VER LA CARTA enseña la carta del mapa 1')
        await pg.click('[data-a="cartaFin"]');await pg.wait_for_timeout(200);await pg.click('[data-a="otroMapa"]');await pg.wait_for_timeout(400)
        r=await ev("""(()=>{const P=CAMP.P,g=P.mapa.S.find(x=>x.n.t==='guarida'),t=document.querySelector('#camp').textContent;
          return [CAMP.fase,P.mapa.n,P.dia,P.pos,P.limpios.length,P.loop,P.plantel.length,P.plantel[0].rg,g&&g.n.jo,/MAPA 2 de 5 · La acería/.test(t),/MAPA\\s*2\\/5/.test(t),/Abaddon espera/.test(t),/A TIEMPO/.test(t)]})()""")
        chk(r==['bunker',2,5,'ini',0,None,5,'B','trapero',True,True,True,True],'SEGUIR: búnker, pasa un día, mapa 2 nuevo desde La Puerta, el pelotón y sus rangos siguen, jefe oculto el Trapero, y la meta ya es el día 12 '+str(r))
        r=await ev("""(()=>{CAMP.salir();CAMP.pintar();const t=document.querySelector('#camp').textContent;return [CAMP.P.mapa.N.some(n=>n.t==='jefe'),/ABADDON/.test(t),/MAMMON/.test(t)]})()""")
        chk(r==[True,True,False],'en el mapa 2 la casilla del demonio dice ABADDON '+str(r))

        sec='[Reparto]'
        r=await ev("""(()=>{const P=CAMP.P,cu=()=>{let a=0,b=0,t=0;const v={};for(let i=0;i<400;i++)for(const c of [1,3,6])CAMP.nombresOlas('combate',c).flat().forEach(n=>{t++;v[n]=1;if(CAMP.POZO_M[2].flat().includes(n))a++;if(M2.includes(n))b++});return [a/t,b/t,v]};
          const m2=cu();P.mapa.n=1;const m1=cu();P.mapa.n=2;const todos=Object.values(CAMP.POZO_M).flat(2);
          return [m2[0]>.6,!!m2[2]['Monaguillo']||!!m2[2]['Enterrador'],M2.every(n=>m2[2][n]),m1[1]>.01&&m1[1]<.15,todos.every(n=>CAMP.ZC[n]),CAMP.nombresOlas('combate',3).flat().length]})()""")
        chk(r==[True,True,True,True,True,10],'mapa 2: sobre todo sus enemigos, algo del mapa 1, salen los 5 nuevos; en el mapa 1 asoman poco; todos existen; y hay un zombi más por pelea '+str(r))
        r=await ev("""(()=>{const P=CAMP.P,a=CAMP.zom('Caminante',false),j=CAMP.zom(CAMP.DEMS[2],false);P.mapa.n=1;const b=CAMP.zom('Caminante',false);P.mapa.n=2;return [a.max===Math.round(b.max*1.25),a.atq===b.atq,j.max,j.atq]})()""")
        chk(r==[True,True,64,4],'en el mapa 2 los zombis tienen 25 % más de vida y pegan igual; el demonio trae sus propios números '+str(r))

        sec='[Carroñero]'
        r=await ev("""(async()=>{await pl([['Carroñero']],{atq:6});const C=CAMP.C;C.muni=20;const d=await ronda(.5);const a=[Object.values(d)[0]>0,C.muni];quietos();await ronda(.5);a.push(C.muni);C.muni=3;zs()[0].atq=6;await ronda(.5);a.push(C.muni);return a})()""")
        chk(r==[True,15,15,0],'si hace daño te quita 5 de munición; si no hace daño no roba; no baja de 0 '+str(r))
        sec='[Pagador]'
        r=await ev("""(async()=>{await pl([['Pagador','Caminante']]);const C=CAMP.C,k=Object.keys(CAMP.CARTAS).find(k=>CAMP.CARTAS[k].t==='mun'),v=CAMP.CARTAS[k].v;C.muni=0;await carta(k);const a=[C.muni===v-5];await mata(zn('Pagador'));a.push(C.muni===v-5+10);const m=C.muni;await carta(k);a.push(C.muni-m===v);return a})()""")
        chk(r==[True,True,True],'mientras vive, tu carta de munición da 5 menos; al morir suelta 10 y las cartas vuelven a dar completo '+str(r))
        sec='[Cortacables]'
        r=await ev("""(async()=>{await pl([['Cortacables']],{atq:6,cl:{1:'senalero'}});const C=CAMP.C;await CAMP.finRonda();const a=[C.mando];quietos();await CAMP.finRonda();a.push(C.mando);
          await pl([['Cortacables']],{atq:6,cl:{1:'zapador'}});await CAMP.finRonda();a.push(CAMP.C.mando);return a})()""")
        chk(r==[2,3,3],'si le hace daño a tu Señalero, la ronda siguiente tienes 1 de Mando menos (solo esa); a otro soldado no le quita nada '+str(r))
        sec='[Ladrón de botas]'
        r=await ev("""(async()=>{await pl([['Ladrón de botas']],{atq:6});const C=CAMP.C;C.mesa.forEach(u=>u.usado=u.s.id!==4);const d=await ronda(.5);
          await pl([['Ladrón de botas']],{atq:6});CAMP.C.mesa.forEach(u=>u.usado=true);const d2=await ronda(.5);return [Object.keys(d).join(),Object.keys(d2).length===1&&!Object.keys(d2).includes('4')&&!Object.keys(d2).includes('2')]})()""")
        chk(r==['4',True],'va por el que no hizo nada aunque esté atrás; si todos actuaron ataca al frente como cualquiera '+str(r))
        sec='[Usurero]'
        r=await ev("""(async()=>{await pl([['Usurero']]);const C=CAMP.C;C.mano=['silencio','cafe'];CAMP.usuraPon();const a=[C.usuK];C.mando=3;const q=await carta('silencio');a.push(q.mando);await CAMP.finRonda();a.push(CAMP.C.usuK);
          await pl([['Caminante']]);CAMP.C.mano=['silencio'];CAMP.usuraPon();CAMP.C.mando=3;a.push((await carta('silencio')).mando);return a})()""")
        chk(r==['silencio',2,None,1],'la orden más cara de tu mano cuesta 1 de Mando más; Silencio lo calla la ronda siguiente; sin Usurero cuesta lo normal '+str(r))

        sec='[Abaddon]'
        r=await ev("""(async()=>{CAMP.T.mapas=2;enMapa(2);await arma(null,"""+F+""",{tipo:'jefe',hp:30});const C=CAMP.C,P=CAMP.P,z=zs().find(z=>z.jefe);window.AB=z;
          const o=[z.n,z.max,zs().length,P.mapa.n,C.anun==null];quietos();await CAMP.finRonda();quietos();o.push(C.ronda,!!C.anun,C.mesa.some(u=>u.pancho));
          const v=C.mesa.find(u=>u.pos===C.anun.pos),am=CAMP.amenazas();o.push((am.m[v.s.id]||{}).d);CAMP.turbo=false;CAMP.pintar();o.push(!!document.querySelector('#camp .pto.ojo'));CAMP.turbo=true;
          const h=v.s.hp;await CAMP.finRonda();quietos();o.push(h-v.s.hp,C.anun==null);return o})()""")
        chk(r==['Abaddon, el Heraldo',64,3,2,True,2,True,False,6,True,6,True],'demonio del mapa 2 con 2 de escolta; no roba nombres; en la ronda 2 el ojo se abre sobre un puesto, el aviso rojo lo cuenta, el puesto se marca y al final caen 6 '+str(r))
        r=await ev("""(async()=>{const C=CAMP.C;await CAMP.finRonda();quietos();const v=C.mesa.find(u=>u.pos===C.anun.pos);v.casco=1;const h=v.s.hp;await CAMP.finRonda();quietos();const a=[C.ronda,h-v.s.hp];
          await CAMP.finRonda();quietos();const w=C.mesa.find(u=>u.pos===C.anun.pos),hw=w.s.hp,otros=C.mesa.filter(u=>u!==w).map(u=>u.s.hp).join();w.pos=9;await CAMP.finRonda();quietos();w.pos=C.mesa.map(u=>u.pos).includes(0)?[1,2,3,4].find(p=>!C.mesa.some(u=>u.pos===p)):0;
          a.push(hw-w.s.hp,otros===C.mesa.filter(u=>u!==w).map(u=>u.s.hp).join());return a})()""")
        chk(r==[5,2,0,True],'con Casco de acero se queda en 2; si el puesto queda vacío el golpe falla '+str(r))
        r=await ev("""(async()=>{const C=CAMP.C,z=AB,n0=zs().length;z.hp=Math.floor(z.max/2);await CAMP.finRonda();quietos();const a=[C.abismo,zs().length-n0];z.hp=1;await pega(1,z);
          CAMP.turbo=false;CAMP.pintar();const t=document.querySelector('#camp').textContent;a.push(CAMP.P.fin,/MAPA 2 COMPLETADO/.test(t),/Abaddon cayó/.test(t),/el mapa 3/.test(t));CAMP.salir=salir0;return a})()""")
        chk(r==[1,3,'mapa1',True,True,True],'a media vida abre el abismo (3 más); al caer termina la prueba en el mapa 2 y dice que el mapa 3 todavía no existe '+str(r))

        sec='[Bot]'
        r=await ev("""(async()=>{const o={n:0,m2:0,gana:0,err:0};CAMP.T.mapas=2;CAMP.T.rangos=1;CAMP.T.caracter=1;CAMP.T.ocultos=1;for(let i=0;i<6;i++){CAMP.turbo=true;CAMP.nueva();try{const x=await CAMP.auto(1400);o.n++;if(CAMP.P.mapa.n===2)o.m2++;if(x.fin==='mapa1'&&CAMP.P.mapa.n===2)o.gana++;if(!x.fin)o.err++}catch(e){o.err++;o.e=String(e).slice(0,200)}}return o})()""")
        chk(r['n']==6 and r['err']==0 and r['m2']>=2,'el bot juega 6 campañas de dos mapas sin tropezar y llega al mapa 2 '+str(r))
        chk(not errs,'sin errores de JS '+str(errs[:2]))
        print(f'{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
