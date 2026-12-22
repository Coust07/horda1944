# t337 · v0.99.7 · FUSIÓN DE ACCESORIOS (etapa 85): mira, munición especial y cargador extra se fusionan con un arma de la mano.
# Compatibilidad, daño, alcance, doble tiro, a dónde van las cartas, guardar entre rondas, quemar, vista previa, tocar y arrastrar.
import asyncio,sys
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:500])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=3;C.muni=100;C.mano=[];C.desc=[];
 const z=CAMP.vivos();z.forEach(x=>{x.n='Caminante';x.hp=x.max=40;x.blin=0;x.fondo=0;x.alto=0;x.marca=0;x.supr=0;x.doble=0;x.ocu=0;x.tierra=0});return z.length})()"""
SUCIO="(()=>{const C=CAMP.C,f=k=>!!(CAMP.CARTAS[k]&&CAMP.CARTAS[k].fusDe);return {mano:C.mano.filter(f).length,desc:C.desc.filter(f).length,mazo:C.mazo.filter(f).length}})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
            return await ev(PREP)
        NV='http://localhost:8766/index.html?prueba&nueva'
        # --- sin la base nueva no existe
        await abre('http://localhost:8766/index.html?prueba')
        r=await ev("({T:CAMP.T.fusion,m:CAMP.mazoHe('fusilero').filter(k=>k.startsWith('ac_')).length,pr:CAMP.PREMIOS.some(k=>k.startsWith('ac_'))})")
        chk('sin ?nueva no hay fusión',not r['T'] and r['m']==0 and not r['pr'],r)
        # --- base nueva: baraja y premios
        await abre(NV)
        r=await ev("({T:CAMP.T.fusion,m:CAMP.mazoHe('fusilero'),pr:CAMP.FUS_INI.every(k=>CAMP.PREMIOS.includes(k)),tipo:CAMP.FUS_INI.map(k=>CAMP.CARTAS[k].t),mej:Object.keys(CAMP.CARTAS).filter(k=>k.startsWith('ac_')&&k.includes('+')).length})")
        chk('la baraja inicial trae los 3 accesorios (17 cartas)',r['T'] and len(r['m'])==17 and all(k in r['m'] for k in ['ac_mira','ac_espe','ac_carg']),r['m'])
        chk('salen de premio y no llevan mejoras',r['pr'] and r['tipo']==['acc']*3 and r['mej']==0,r)
        # --- compatibilidad
        r=await ev("""(()=>{const v=(a,w)=>CAMP.fusVale(a,w)===true;return {mg:v('ac_mira','garand'),mt:v('ac_mira','thompson'),ms:v('ac_mira','springfield'),msT:CAMP.fusVale('ac_mira','springfield'),cs:v('ac_carg','springfield'),cg:v('ac_carg','garand'),ct:v('ac_carg','thompson'),
          ec:v('ac_espe','cuchillo'),eb:v('ac_espe','bazuca'),et:v('ac_espe','thompson'),eo:v('ac_espe','cubierto'),mm:v('ac_mira','garand+cal')}})()""")
        chk('mira: rifles sí, Thompson no',r['mg'] and not r['mt'],r);chk('el Springfield ya trae mira',(not r['ms']) and 'ya trae mira' in r['msT'],r)
        chk('cargador: Garand y Thompson sí, Springfield no',r['cg'] and r['ct'] and not r['cs'],r)
        chk('munición especial: solo armas de bala',r['et'] and not r['ec'] and not r['eb'] and not r['eo'],r)
        chk('un arma mejorada también admite accesorios',r['mm'],r)
        # --- fusionar la mira: no cuesta nada y queda una sola carta
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['garand','ac_mira','cubierto'];const m0=C.mando,a0=C.muni;await CAMP.jugarCarta(1,{w:0});const k=C.mano[0],c=CAMP.CARTAS[k];return {mano:C.mano.slice(),m:C.mando-m0,a:C.muni-a0,base:c.base,d:c.d,I:c.fusI,fus:c.fus,x:c.x[0]}})()""")
        chk('fusionar deja el arma armada en la mano y no cuesta Mando ni munición',r['mano']==['garand+fus_ac_mira','cubierto'] and r['m']==0 and r['a']==0,r)
        chk('la variante sigue siendo un Garand y su texto dice Mira',r['base']=='garand' and r['I']['d']==1 and r['I']['mira']==1 and 'Mira:' in r['x'],r)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano.push('ac_mira');const n=C.mano.length;await CAMP.jugarCarta(n-1,{w:0});return {mano:C.mano.slice()}})()""")
        chk('no se le puede poner dos veces el mismo accesorio',r['mano']==['garand+fus_ac_mira','cubierto','ac_mira'],r)
        # --- disparar con mira: 4+1, y las dos cartas van al descarte por separado
        r=await ev("""(async()=>{const C=CAMP.C,z=CAMP.vivos()[0],a0=C.muni;C.mano=['garand+fus_ac_mira'];await CAMP.jugarCarta(0,{z});return {hp:z.hp,a:a0-C.muni,desc:C.desc.slice().sort(),mano:C.mano.slice()}})()""")
        chk('Garand con mira pega 5',r['hp']==35 and r['a']==10,r);chk('al disparar, arma y accesorio van al descarte por separado',r['desc']==['ac_mira','garand'] and r['mano']==[],r)
        s=await ev(SUCIO);chk('no queda ninguna variante en los montones',s=={'mano':0,'desc':0,'mazo':0},s)
        # --- munición especial: +3 e ignora blindaje
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,zs=CAMP.vivos(),z=zs[0];C.mano=['garand','ac_espe'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z});const h1=z.hp;
          const y=CAMP.vivos().find(x=>x!==z)||z;y.hp=y.max=40;y.alto=1;const tb=CAMP.T.alto,ab=CAMP.T.altoB;CAMP.T.alto=1;CAMP.T.altoB=2;C.mano=['garand'];await CAMP.jugarCarta(0,{z:y});const sin=40-y.hp;y.hp=40;C.mano=['garand','ac_espe'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z:y});const con=40-y.hp;
          y.hp=40;C.mano=['garand','ac_mira'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z:y});const mira=40-y.hp;CAMP.T.alto=tb;CAMP.T.altoB=ab;return {h1,sin,con,mira}})()""")
        chk('Garand con munición especial pega 7',r['h1']==33,r)
        chk('a uno de arriba: normal pierde 2, la especial perfora (7) y la mira llega completa (5)',r['sin']==2 and r['con']==7 and r['mira']==5,r)
        # --- cargador: dos tiros, uno de munición
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,z=CAMP.vivos()[0],a0=C.muni;C.mano=['garand','ac_carg'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z});return {hp:z.hp,a:a0-C.muni,desc:C.desc.slice().sort(),mano:C.mano.slice()}})()""")
        chk('cargador extra: dos tiros (8) y solo gasta 10 de munición',r['hp']==32 and r['a']==10,r);chk('tras el doble tiro todo queda en el descarte',r['desc']==['ac_carg','garand'] and r['mano']==[],r)
        # --- el combo completo: (4+1+3 +4 de fusión completa) x2 = 24 (v0.99.24)
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,z=CAMP.vivos()[0];C.mano=['garand','ac_mira','ac_espe','ac_carg'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(1,{w:0});const k=C.mano[0],c=CAMP.CARTAS[k],pv=CAMP.prevAtq({t:'c',i:0},z);
          await CAMP.jugarCarta(0,{z});return {n:c.fus.length,mano0:k,hp:z.hp,pv,desc:C.desc.slice().sort()}})()""")
        chk('los 3 accesorios caben en el Garand',r['n']==3,r);chk('la vista previa dice 24',r['pv'] and r['pv']['d']==24 and r['pv']['ver']==12,r['pv'])
        chk('combo completo: 24 de daño',r['hp']==16,r);chk('las 4 cartas vuelven al descarte',r['desc']==['ac_carg','ac_espe','ac_mira','garand'],r)
        # --- el segundo tiro busca otro blanco si el primero cae
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,g=C.grupos.find(g=>g.filter(z=>z.hp>0).length>=2)||null;if(!g)return {skip:1};const [a,b]=g.filter(z=>z.hp>0);a.hp=3;b.hp=40;C.mano=['garand','ac_carg'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z:a});return {a:a.hp,b:b.hp,fase:CAMP.fase}})()""")
        if not r.get('skip'): chk('si el primero cae, el segundo tiro va al siguiente de la agrupación',r['a']<=0 and r['b']==36,r)
        # --- alcance: el BAR no llega al fondo; con mira sí
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,g=C.grupos.find(g=>g.filter(z=>z.hp>0).length>=2)||null;if(!g)return {skip:1};const [a,b]=g.filter(z=>z.hp>0);const f0=CAMP.T.fondo;CAMP.T.fondo=1;b.fondo=1;const al=CAMP.alFondo(b);
          C.mano=['bar18'];await CAMP.jugarCarta(0,{z:b});const sin=40-b.hp;b.hp=40;b.supr=0;C.mano=['bar18','ac_mira'];await CAMP.jugarCarta(1,{w:0});await CAMP.jugarCarta(0,{z:b});const con=40-b.hp;CAMP.T.fondo=f0;return {al,sin,con}})()""")
        if not r.get('skip'): chk('el BAR no llega al del fondo; con mira le pega 4',r['al'] and r['sin']==0 and r['con']==4,r)
        # --- guardar entre rondas / descartar / quemar
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['garand','ac_mira','cubierto'];await CAMP.jugarCarta(1,{w:0});C.keepK=[C.mano[0]];await CAMP.nuevaRonda();return {mano:C.mano.slice()}})()""")
        chk('el arma armada que guardas sigue armada la otra ronda',r['mano'][0]=='garand+fus_ac_mira',r)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['garand+fus_ac_mira','cubierto','sacos'];C.desc=[];C.mazo=[];C.keepK=['cubierto','sacos'];await CAMP.nuevaRonda();const t=C.mano.concat(C.desc,C.mazo);return {g:t.filter(k=>k==='garand').length,m:t.filter(k=>k==='ac_mira').length}})()""")
        s=await ev(SUCIO);chk('si no la guardas, se separa al descartarse',r['g']==1 and r['m']==1 and s=={'mano':0,'desc':0,'mazo':0},(r,s))
        r=await ev("""(async()=>{const C=CAMP.C;C.turnoZ=false;C.mano=['garand','ac_carg'];C.desc=[];await CAMP.jugarCarta(1,{w:0});const a0=C.muni;CAMP.quemarCarta(0);return {desc:C.desc.slice().sort(),a:C.muni-a0,mano:C.mano.slice()}})()""")
        chk('quemar un arma armada la separa en el descarte',r['desc']==['ac_carg','garand'] and r['mano']==[] and r['a']>0,r)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['ac_mira','cubierto'];await CAMP.jugarCarta(0,{w:1});const m=C.mano.slice();await CAMP.jugarCarta(0);return {m,m2:C.mano.slice()}})()""")
        chk('un accesorio no se pone en una carta que no es arma, ni se juega solo',r['m']==['ac_mira','cubierto'] and r['m2']==['ac_mira','cubierto'],r)
        # --- el bot fusiona y dispara
        await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C;C.mano=['garand','ac_mira','ac_carg'];CAMP.fusBot();return {mano:C.mano.slice()}})()""")
        chk('el bot pone los dos accesorios en el Garand',len(r['mano'])==1 and 'ac_mira' in r['mano'][0] and 'ac_carg' in r['mano'][0],r)
        # --- partidas ya empezadas reciben los accesorios una sola vez
        r=await ev("""(()=>{const P=CAMP.P;delete P.fuIni;P.mazo=P.mazo.filter(k=>!k.startsWith('ac_'));const n0=P.mazo.length;CAMP.fusIniPon();const n1=P.mazo.length;CAMP.fusIniPon();return {n0,n1,n2:P.mazo.length}})()""")
        chk('una partida ya empezada recibe los 3 accesorios una sola vez',r['n1']==r['n0']+3 and r['n2']==r['n1'],r)
        # --- pantalla: casilleros, tocar y arrastrar
        await abre(NV)
        await ev("(()=>{const C=CAMP.C;CAMP.turbo=false;C.turnoZ=false;C.sel=null;C.mano=['garand','thompson','springfield','ac_mira','ac_carg','cuchillo'];CAMP.pintar()})()");await pg.wait_for_timeout(500)
        r=await ev("""(()=>{const q=i=>[...document.querySelectorAll('.cMano .ct[data-i="'+i+'"] .fsl b')].map(b=>b.className.trim());return {g:q(0),t:q(1),s:q(2),a:q(3),c:q(5)}})()""")
        chk('el Garand enseña 3 casilleros que sí le quedan',r['g']==['ok','ok','ok'],r);chk('Thompson: sin mira; Springfield: ya la trae y sin cargador',r['t']==['no','ok','ok'] and r['s']==['nat','ok','no'],r)
        chk('el accesorio no lleva casilleros y el cuchillo acepta los tres (filo, trapo, correa)',r['a']==[] and r['c']==['ok','ok','ok'],r)
        await pg.click('.cMano .ct[data-i="3"]',force=True);await pg.wait_for_timeout(350)
        r=await ev("""({ok:[...document.querySelectorAll('.cMano .ct.fusOk')].map(e=>+e.dataset.i),cual:[...document.querySelectorAll('.cMano .fsl b.cual')].map(b=>b.dataset.s)})""")
        chk('con la mira elegida, se marca el Garand (y solo él)',r['ok']==[0] and r['cual']==['mira'],r)
        await pg.click('.cMano .ct[data-i="0"]',force=True);await pg.wait_for_timeout(900)
        r=await ev("""({mano:CAMP.C.mano.slice(),on:[...document.querySelectorAll('.cMano .ct[data-i="0"] .fsl b.on')].map(b=>b.dataset.s),dm:(document.querySelector('.cMano .ct[data-i="0"] .fdm')||{}).textContent})""")
        chk('tocar accesorio y luego el arma los fusiona',r['mano'][0]=='garand+fus_ac_mira' and len(r['mano'])==5 and r['on']==['mira'] and r['dm']=='5',r)
        # arrastrar el cargador (ahora en el lugar 3) al Garand (v0.99.24: la animación de fusión dura ~2 s y tapa la mesa; se espera a que acabe)
        await pg.wait_for_timeout(1900)
        bx=await ev("""(()=>{const r=e=>{const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height*.3]};return {a:r(document.querySelector('.cMano .ct[data-i="3"]')),g:r(document.querySelector('.cMano .ct[data-i="0"]'))}})()""")
        await pg.mouse.move(bx['a'][0],bx['a'][1]);await pg.mouse.down();await pg.mouse.move(bx['a'][0]-20,bx['a'][1]-40,steps=4);await pg.wait_for_timeout(120)
        gx=await ev("""(()=>{const b=document.querySelector('.cMano .ct[data-i="0"]').getBoundingClientRect();return [b.left+b.width*.35,b.top+b.height*.35]})()""")
        await pg.mouse.move(gx[0],gx[1],steps=8);await pg.wait_for_timeout(150)
        mk=await ev("[...document.querySelectorAll('.cMano .ct.fusOk')].map(e=>+e.dataset.i)")
        await pg.mouse.up();await pg.wait_for_timeout(1100)
        r=await ev("""({mano:CAMP.C.mano.slice(),dm:(document.querySelector('.cMano .ct[data-i="0"] .fdm')||{}).textContent})""")
        chk('mientras arrastras el cargador se marcan las armas a las que les queda',0 in mk and 2 not in mk,mk)
        chk('arrastrar el accesorio al arma lo fusiona',len(r['mano'])==4 and 'ac_carg' in r['mano'][0] and 'ac_mira' in r['mano'][0] and r['dm']=='5 ×2',r)
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
