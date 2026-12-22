# 22-dic (v0.99.103) · TODO EN UNO. Raúl: «intégralo en el juego principal… que ya sea un juego jugable normal y no se vaya a un menú externo para salir al mapa».
# LA PUERTA sale directo al mapa; PELOTÓN es un lugar del búnker; al volver, la mesa y el parte del día; los enemigos del mapa 2 ya salen en la campaña.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
EST="[HORDA.enMesa(),CAMP.fase,document.getElementById('camp').classList.contains('on'),CAMP.PARTE,CAMP.SALA]"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[]
        g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(1000);await g.evaluate("CAMP.T.cm1=0");ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=9000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()");await w(1300);await g.click('[data-a=iniRec]')
        chk(await hasta("HORDA.enMesa()&&!document.getElementById('camp').classList.contains('on')"),'al escoger pelotón llegas a la mesa del búnker, sin pasar por otro menú')
        chk(await hasta("CAMP.PARTE===1&&!!document.querySelector('.pHoja')"),'encima de la mesa sale el parte del día 1')
        chk(await ev("getComputedStyle(document.getElementById('camp')).backgroundImage")=='none','detrás del parte se ve la mesa')
        await g.click('[data-a=parteOk]');await w(400);chk(not await ev("CAMP.parteHay()"),'leído una vez, no vuelve a salir ese día');await ev("(document.querySelector('.ya')||{click(){}}).click()")
        chk('PELOTÓN' in await ev("document.querySelector('#irPel').textContent") and '5/5' in await ev("document.querySelector('#irPel').textContent"),'el casco dice PELOTÓN y cuántos salen')
        await g.click('#irPel');await w(1200);r=await ev(EST);chk(r[4]=='pel' and not r[0],'el casco abre PELOTÓN como un lugar del búnker '+str(r))
        t=await ev("document.getElementById('camp').textContent");chk('BETA' not in t and 'INTENDENTE' not in t and 'CARTAS Y COMBOS' in t,'sin letrero de BETA ni botones repetidos')
        chk(await ev("document.querySelectorAll('#camp .cFl').length")==2,'trae las dos flechas')
        m=await ev("CAMP.P.mazo.length");await g.click('[data-a=guiaC]');await w(400);chk('TODAS LAS CARTAS' in await ev("document.getElementById('camp').textContent") and not await ev("[...document.querySelectorAll('[data-a=caP],[data-a=arVa],[data-a=caM]')].some(e=>e.offsetParent)"),'CARTAS Y COMBOS se consulta sin botones de prueba')
        await g.click('[data-a=caX]');await w(300);r=await ev(EST);chk(r[4]=='pel' and await ev("CAMP.ARN===null") and await ev("CAMP.P.mazo.length")==m,'al cerrarla vuelves a PELOTÓN y tu baraja no cambió')
        await g.click('.cFl.der');await w(1200);chk('fogata' in await ev("[...document.querySelectorAll('.pant.on')].map(e=>e.id)+''"),'la flecha sigue a la FOGATA');await ev("HORDA.irA('cuartel')");await w(1200)
        # salir y arrepentirse
        d0=await ev("CAMP.P.dia");await g.click('#irBatalla');chk(await hasta("CAMP.fase==='mapa'"),'LA PUERTA sale directo al mapa');await w(500)
        chk(await ev("CAMP.sinPaso()") and await ev("!!document.querySelector('[data-a=noSalir]')"),'sin haber dado un paso puedes volver gratis')
        await g.click('[data-a=noSalir]');await w(1300);r=await ev(EST);chk(r[0] and not r[2] and await ev("CAMP.P.dia")==d0 and not await ev("CAMP.P.fuera"),'vuelves a la mesa el mismo día '+str(r))
        # quien tocaba la puerta sigue ahí
        await ev("CAMP.P.toca={id:99,nom:'Baker',cl:'zapador',rg:'D',hp:9,hpMax:9,pr:[]};CAMP.guardar()");await g.click('#irBatalla');await hasta("CAMP.fase==='mapa'");await w(400);await g.click('[data-a=noSalir]');await w(1200)
        chk(await ev("!!CAMP.P.toca&&CAMP.P.toca.nom==='Baker'"),'el que tocaba la puerta no se va por arrepentirte');await ev("CAMP.P.toca=null")
        # faltan soldados
        await ev("CAMP.P.van.pop();CAMP.guardar()");await g.click('#irBatalla');await w(900);t=await ev("document.getElementById('camp').textContent");chk('SALEN 4 DE 5' in t,'si van menos de los que pueden, avisa')
        await g.click('[data-a=irPel]');await w(1200);chk(await ev("CAMP.SALA")=='pel','y te lleva a escoger');await ev("CAMP.P.van=CAMP.P.plantel.filter(s=>!['camillero'].includes(s.cl)).slice(0,5).map(s=>s.id)")
        await g.click('[data-a=salirSi]');chk(await hasta("CAMP.fase==='mapa'"),'SALIR desde PELOTÓN también va al mapa')
        # termina el día
        await ev("CAMP.P.hoy=1;CAMP.P.rac=9;CAMP.pintar()");chk(not await ev("CAMP.sinPaso()") and await ev("!!document.querySelector('.rojo[data-a=regresa]')"),'ya con un paso dado, REGRESAR gasta el día');await g.click('[data-a=regresa]');await w(1200)
        chk(await ev("CAMP.P.dia")==d0+1 and (await ev(EST))[0],'al regresar estás en la mesa, un día después');chk(await hasta("CAMP.PARTE===1"),'y después del calendario sale el parte del día 2')
        await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');await w(300)
        await g.click('#irTienda');await w(900);chk(await ev("!!document.querySelector('[data-a=tX]')"),'el Intendente abre sobre la mesa');await g.click('[data-a=tX]');await w(700);r=await ev(EST);chk(r[0] and not r[2],'y al cerrar vuelves a la mesa '+str(r))
        # continuar una partida en el mapa y una en el búnker
        await g.click('#irBatalla');await hasta("CAMP.fase==='mapa'");await ev("CAMP.P.hoy=1;CAMP.guardar()");await g.reload(wait_until='domcontentloaded');await w(2300);await g.mouse.click(640,360);await w(1500);await ev("document.getElementById('mSeguir').click()");await w(1500);chk((await ev(EST))[1:3]==['mapa',True],'CONTINUAR a media salida te regresa al mapa')
        await ev("CAMP.P.hoy=1");await g.click('[data-a=regresa]');await hasta("CAMP.PARTE===1");await g.reload(wait_until='domcontentloaded');await w(2300);await g.mouse.click(640,360);await w(1500);await ev("document.getElementById('mSeguir').click()");chk(await hasta("CAMP.PARTE===1") and await ev("HORDA.enMesa()"),'CONTINUAR en el búnker te deja en la mesa, con el parte que no leíste')
        # cae el jefe: mapa 2, otra vez a la mesa
        await ev("(()=>{const P=CAMP.P;P.fuera=true;P.loop={n:1,dia:P.dia,dem:'Mammon'};P.premio=null;CAMP.abrir()})()");await w(500);chk(await ev("CAMP.fase")=='entre','cae el jefe: la pantalla entre mapas');await ev("CAMP.sigMapa()");await w(1300)
        chk(await ev("CAMP.P.mapa.n")==2 and (await ev(EST))[0],'el mapa 2 empieza en la mesa');chk('mapa 2' in (await ev("document.querySelector('#irBatalla').textContent")).lower(),'LA PUERTA dice que sales al mapa 2 '+await ev("document.querySelector('#irBatalla').textContent+JSON.stringify(CAMP.mesaInfo())"))
        # enemigos del mapa 2
        r=await ev("""(()=>{const F=CAMP.F2N,T=CAMP.T,o={n:0,f:0,mal:0,dos:0,val:[0,0],eli:0,ef:0,mini:0,emb:0,may:0};const UNO=/Campanero|Cocinero|Fogonero|Pregonero|Mensajero en|Cura de|Mec|Colgado|Carretero|Ca.ón|Humo|Campana rota|Tiro/;
         for(let i=0;i<900;i++){const c=1+i%6,L=CAMP.nombresOlas('combate',c);o.n++;const a=L.flat(),k=a.filter(n=>F[n]);if(k.length){o.f++;for(const n of k)if(UNO.test(n)&&k.filter(x=>x===n).length>1)o.dos++;if(k.some(n=>CAMP.Z_EXTRA[n].elite))o.eli++;if(a.length>12)o.may++}if(!L[0].length||!L[1].length)o.mal++;if(CAMP.nombresOlas('emb',c).flat().some(n=>F[n]))o.emb++}
         let e=0,m=0;for(let i=0;i<600;i++){const q=CAMP.f2Elite(i%3,2,2);if(q){e++;if(!F[q[0]]||!CAMP.Z_EXTRA[q[0]].elite)o.mal++;if(q[1].concat(q[2]).some(n=>CAMP.Z_EXTRA[n]&&CAMP.Z_EXTRA[n].elite))o.mal++;if(/Fundidor|Trompeta|Fundición|Locomotora/.test(q[0])){m++;if(i%3<2)o.mal++}}}o.ef=e/600;o.mini=m/200;return o})()""")
        chk(.68<r['f']/r['n']<.82,'3 de cada 4 peleas del mapa 2 son de la acería '+str(round(r['f']/r['n'],2)));chk(r['mal']==0 and r['dos']==0 and r['eli']==0 and r['emb']==0,'ninguna oleada vacía, ningún ayudante repetido, los élites solo en sus peleas y las emboscadas igual que antes '+str(r))
        chk(.55<r['ef']<.75 and .15<r['mini']<.5,'los élites de la acería y, en lo hondo, sus 4 minijefes '+str([round(r['ef'],2),round(r['mini'],2)]))
        r=await ev("(()=>{const z=CAMP.zom('Bombero quemado',false),y=CAMP.zom('Caminante',false);return [z.max,CAMP.Z_EXTRA['Bombero quemado'].vida,y.max]})()");chk(r[0]==r[1],'traen la vida con la que se probaron en BETA 2 '+str(r))
        r=await ev("(()=>{CAMP.P.mapa.n=1;let k=0;for(let i=0;i<300;i++)k+=CAMP.nombresOlas('combate',4).flat().filter(n=>CAMP.F2N[n]).length;CAMP.P.mapa.n=2;return k})()");chk(r==0,'en el mapa 1 no salen')
        await ev("(()=>{const n=CAMP.P.mapa.N.find(x=>x.t==='combate');n.z=[['Campanero','Bombero quemado','Mecánico infectado'],['Ceniciento']];CAMP.P.fuera=true;CAMP.P.pos=n.id;CAMP.abrir();CAMP.prepararPelea(n,'combate',false)})()");await w(700);await ev("CAMP.empezar?CAMP.empezar():document.querySelector('[data-a=pelea]').click()");chk(await hasta("CAMP.fase==='pelea'&&document.querySelectorAll('.zFam').length>=3"),'en la pelea se ve el sello de su familia')
        await ev("localStorage.removeItem('nmd1944_campana_nv')");print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',E[:3]);await b.close();sys.exit(1 if mal or E else 0)
asyncio.run(main())
