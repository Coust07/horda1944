# v0.99.165 (Raúl, 26-dic 14:56, con captura del celular): «Quita todo lo viejo y ya reemplazado con lo nuevo, ya no quiero betas ni nada, solo deja un lugar por si
# queremos testear enemigos… me sigue apareciendo eso en el cel, eso ya es de lo viejo». Y 15:11: 13 imágenes de los eventos que faltaban.
import asyncio,json,re,sys,os
from playwright.async_api import async_playwright
from PIL import Image
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:700])
M='/home/claude/mazo/';U='http://localhost:8766/'
INI="try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}"
MAPA="(()=>{CAMP.turbo=true;CAMP.T.elige5=0;CAMP.nueva();CAMP.P.fuera=true;CAMP.abrir();CAMP.turbo=false;CAMP.pintar()})();0"
async def main():
    s=open(M+'campana.js',encoding='utf8').read();ix=open(M+'index.html',encoding='utf8').read()
    chk('la versión es la 0.99.165 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=165)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        # ============ A. MENÚ, ETIQUETA, ÍCONO ============
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script(INI);await g.goto(U+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1900)
        ev=g.evaluate
        await ev("document.querySelector('#intro')?.remove();0")
        r=await ev("[...document.querySelectorAll('#menu .btns button')].filter(e=>e.offsetParent).map(e=>e.textContent.trim())")
        chk('el menú tiene JUGAR y OPCIONES, y nada más (PROBAR ENEMIGOS está escondido desde la v0.99.215)',r==['JUGAR','OPCIONES'],r)
        r=await ev("document.querySelector('#menu').innerText");chk('en el menú no aparece la palabra BETA',not re.search(r'beta',r,re.I),r[:200])
        r=await ev("document.querySelector('#nmdVer').textContent");chk('la etiqueta dice solo la versión (sin «base nueva»)',re.fullmatch(r'v0\.99\.\d+',r) is not None,r)
        r=await ev("[document.querySelector('link[rel=apple-touch-icon]').getAttribute('href'),document.querySelector('link[rel=icon]').getAttribute('href')]")
        chk('los íconos de la página son los de No Man\'s Door',[q.split('?')[0] for q in r]==['nmd-180.png','nmd-64.png'],r)
        mf=json.load(open(M+'manifest.json'));chk('el manifiesto lleva el nombre y los íconos de ahora',mf['name']=="No Man's Door 1944" and [i['src'].split('?')[0] for i in mf['icons']]==['nmd-192.png','nmd-512.png'],mf)
        r=await ev("Promise.all(['nmd-180.png','nmd-192.png','nmd-512.png','icono-180.png','icono-192.png','icono-512.png','beta.js'].map(u=>fetch(u,{cache:'no-store'}).then(q=>q.status).catch(()=>0)))")
        chk('están los íconos nuevos; ya no están los de Horda 1944 ni beta.js',r==[200,200,200,404,404,404,404],r)
        for n,t in (('nmd-180.png',180),('nmd-192.png',192),('nmd-512.png',512)):
            chk(f'{n} mide {t}×{t}',Image.open(M+n).size==(t,t))
        r=await ev("(()=>{const m=navigator.mediaSession&&navigator.mediaSession.metadata;return m?[m.title,m.artwork.map(a=>a.src.split('/').pop())]:null})()")
        chk('lo que enseña el teléfono mientras suena: «No Man\'s Door 1944» con el ícono nuevo',[r[0],[q.split('?')[0] for q in r[1]]]==["No Man's Door 1944",['nmd-192.png','nmd-512.png']],r)
        chk('los créditos ya no dicen HORDA 1944 (desde la v0.99.217 empiezan con el logo)','HORDA 1944' not in ix and 'const CREDITOS=[[\'<img class="lgT" src="logo-titulo.webp"' in ix)
        chk('en la página ya no queda «BETA 2» ni «BETA GAME»','BETA 2' not in ix and 'BETA GAME' not in ix and 'mBeta2' not in ix)
        # ============ B. EL ÚNICO LUGAR DE PRUEBAS ============
        chk('en la demo no sale PROBAR ENEMIGOS (v0.99.215)',await ev("document.querySelector('#mProbar').offsetParent===null"))
        await ev("document.body.classList.add('taller')");await g.click('#mProbar');await g.wait_for_timeout(900)
        r=await ev("[!!document.querySelector('#dd'),(document.querySelector('#dd h2')||{}).textContent,CAMP.fase,!!CAMP.arena,document.querySelectorAll('#dd .ddM [data-dd=ver],#dd .ddM .ca,#dd .ddM .zc').length]")
        chk('PROBAR ENEMIGOS abre el banco del combate del juego (no el campo de pruebas de antes)',r[0] and r[1]=='PROBAR ENEMIGOS' and not r[3],r)
        r=await ev("document.querySelector('#dd').innerText");chk('en el banco no se habla de BETA ni de «con dados»',not re.search(r'beta|con dados',r,re.I),r[:160])
        r=await ev("""(async()=>{const A=DADOS._;A.sim(true);await DADOS.empieza(['Caminante','Rezagado'],{});A.sim(false);const D=DADOS.D;return D?[D.z.length,D.u.length]:null})()""")
        chk('desde ahí se arma una pelea de prueba',bool(r) and r[0]==2 and r[1]>=1,r)
        await ev("DADOS.cierra();0");await g.wait_for_timeout(300)
        await g.click('#mProbar');await g.wait_for_timeout(600);await g.click('#dd [data-dd=sal]');await g.wait_for_timeout(500)
        r=await ev("[!!document.querySelector('#dd'),document.querySelector('#menu').classList.contains('on'),!!document.querySelector('#mJugar').offsetParent,document.querySelector('#camp').classList.contains('on')]")
        chk('VOLVER regresa al menú',r==[False,True,True,False],r)
        # la barra de arriba ya no dice BETA
        await ev(MAPA);await g.wait_for_timeout(1500)
        r=await ev("(document.querySelector('#camp .cTop')||{}).innerText||''");chk('la barra de arriba de la campaña ya no dice BETA',r and 'BETA' not in r,r[:120])
        chk('sin errores de página (menú y banco)',not E,E[:3]);await c.close()
        # ============ C. EL MAPA YA NO SE ASOMA CON EL DIBUJO DE ANTES ============
        VISTA="(()=>{const m=document.querySelector('#camp .cMapa');if(!m)return null;const k=m.querySelector('.cMapS');return {esp:m.classList.contains('esp'),tx:getComputedStyle(m,'::after').content,vis:k?getComputedStyle(k).visibility:'',cas:CAMP.casOn(),nb:!!CAMP.ARTE_N.nb,falta:CAMP.mapaFalta(),tinta:!!m.querySelector('.cMapW.tinta')}})()"
        async def con(retardo=0,falla=None,cel=False,esp=None):
            kw=dict(viewport=dict(width=874,height=402),device_scale_factor=2,is_mobile=True,has_touch=True,screen=dict(width=874,height=402)) if cel else dict(viewport=dict(width=1280,height=720))
            c=await b.new_context(**kw);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));n={'cas':0,'nb':0}
            async def pasa(route):
                u=route.request.url;k='nb' if 'niebla' in u else 'cas';n[k]+=1
                if falla and falla(u,n):return await route.abort()
                if retardo:await asyncio.sleep(retardo)
                try:await route.continue_()
                except Exception:pass
            await g.route(re.compile(r'(cas-[a-z0-9]+\.png|n-niebla-1\.png)'),pasa)
            await c.add_init_script(INI);await g.goto(U+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500)
            await g.evaluate("document.querySelector('#intro')?.remove();0")
            if esp:await g.evaluate(f"CAMP.T.mapaEspMs={esp};0")
            return c,g,E,n
        # 1) con el arte tardando 4 s: el mapa espera y luego sale ya con el arte nuevo
        c,g,E,n=await con(retardo=4);await g.evaluate(MAPA);await g.wait_for_timeout(700);r=await g.evaluate(VISTA)
        chk('mientras baja el arte, el mapa espera: «Desplegando el mapa…» y nada del dibujo de antes a la vista',bool(r) and r['esp'] and 'Desplegando el mapa' in r['tx'] and r['vis']=='hidden' and not r['cas'],r)
        await g.screenshot(path='/tmp/t443-espera.png')
        ok=False
        for _ in range(40):
            await g.wait_for_timeout(300);r=await g.evaluate(VISTA)
            if r and not r['esp']:ok=True;break
        chk('en cuanto llega, el mapa sale solo y ya con casillas a tinta y nubes del arte',ok and r['cas'] and r['nb'] and r['tinta'] and r['vis']=='visible' and r['falta']==0,r)
        await g.screenshot(path='/tmp/t443-listo.png');chk('sin errores (espera del mapa)',not E,E[:3]);await c.close()
        # 2) lo normal (arte en la compu). v0.99.170: el arte del mapa ya NO se pide al abrir el juego (eran 55 MB que estorbaban a la primera pantalla);
        #    se pide al llegar al mapa (o antes, en el búnker, por la cola lenta: ver t445) y el mapa sale en cuanto llega
        c,g,E,n=await con();await g.wait_for_timeout(2600);r0=await g.evaluate("[CAMP.casOn(),!!CAMP.ARTE_N.nb]")
        chk('el arte del mapa ya no se pide desde que abre el juego',r0==[False,False] and n['cas']==0 and n['nb']==0,[r0,n])
        await g.evaluate("CAMP.mapaPre()");await g.wait_for_timeout(1500);await g.evaluate(MAPA);await g.wait_for_timeout(500);r=await g.evaluate(VISTA);chk('con el arte ya en mano el mapa sale de una, sin espera',bool(r) and not r['esp'] and r['cas'] and r['tinta'],r);await c.close()
        # 3) una imagen falla la primera vez: se vuelve a pedir sola
        c,g,E,n=await con(falla=lambda u,n:('cas-ini' in u and n['cas']<=17) or ('niebla' in u and n['nb']<=1));await g.evaluate(MAPA);await g.wait_for_timeout(600);r=await g.evaluate(VISTA)
        chk('si una imagen falla, el mapa espera (no cae al dibujo de antes)',bool(r) and r['esp'] and r['falta']==3,r)
        ok=False
        for _ in range(45):
            await g.wait_for_timeout(300);r=await g.evaluate(VISTA)
            if r and not r['esp']:ok=True;break
        chk('y la vuelve a pedir sola hasta que llega',ok and r['cas'] and r['nb'] and n['cas']>17 and n['nb']>1,[r,n]);await c.close()
        # 4) sin señal de plano: a los 30 s (aquí 2.6 s) deja de esperar para no atorar a nadie
        c,g,E,n=await con(falla=lambda u,n:True,esp=2600);await g.evaluate(MAPA);await g.wait_for_timeout(300);r=await g.evaluate(VISTA);a=bool(r) and r['esp']
        await g.wait_for_timeout(2900);r=await g.evaluate(VISTA);chk('si de plano no hay señal, tras el tope deja de esperar y el mapa se puede usar',a and bool(r) and not r['esp'] and r['vis']=='visible',r);chk('sin errores (sin señal)',not E,E[:3]);await c.close()
        # 5) en celular (copias ligeras de movil/)
        c,g,E,n=await con(retardo=2,cel=True);await g.evaluate(MAPA);await g.wait_for_timeout(600);r=await g.evaluate(VISTA);a=bool(r) and r['esp']
        ok=False
        for _ in range(30):
            await g.wait_for_timeout(300);r=await g.evaluate(VISTA)
            if r and not r['esp']:ok=True;break
        q=await g.evaluate("(()=>{const e=document.querySelector('#camp .cMapW [style*=\"cas-ini\"],#camp .cMapW img[src*=\"cas-ini\"]');return e?(e.getAttribute('style')||e.getAttribute('src')):null})()")
        chk('en celular también espera y sale con el arte nuevo (La puerta dibujada)',a and ok and r['cas'] and bool(q) and 'movil/cas-ini.png' in q,[a,r,q]);await g.screenshot(path='/tmp/t443-cel.png');await c.close()
        # ============ D. LAS 13 IMÁGENES DE EVENTOS ============
        EVN='venda nodormir niebla frecuencia lanzamiento letra encargo cancion carta foto desertor botas apuesta moneda novato'.split()   # 18:34: llegaron La moneda y El novato
        mal=[k for k in EVN if not(os.path.exists(M+f'ev-{k}.png') and Image.open(M+f'ev-{k}.png').size==(1200,900) and os.path.exists(M+f'movil/ev-{k}.jpg') and Image.open(M+f'movil/ev-{k}.jpg').size==(1000,750))]
        chk('las 15 imágenes están en 1200×900 PNG y con su copia de celular 1000×750',not mal,mal)
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F=[];g.on('response',lambda r:F.append(r.url.split('/')[-1]) if r.status>=400 and 'ev-' in r.url else None)
        await c.add_init_script(INI);await g.goto(U+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2600);await g.evaluate("document.querySelector('#intro')?.remove();0")
        r=await g.evaluate("Object.keys(CAMP.EV2).filter(k=>CAMP.EV2[k].a).map(k=>[k,CAMP.EV2[k].a,CAMP.EV2[k].img])")
        con_arte=[x[0] for x in r if x[2]==x[1]+'.png'];sin=[x[0] for x in r if x[2]!=x[1]+'.png']
        chk('los 15 eventos ya usan su imagen propia',all(k in con_arte for k in EVN),[k for k in EVN if k not in con_arte]);chk('ya no falta la imagen de ningún evento de la campaña',not sin and not F,[sin,F])
        await g.evaluate(MAPA);await g.wait_for_timeout(900)
        for k,y in (('letra',31),('botas',68),('carta',None),('novato',60),('moneda',None)):
            r=await g.evaluate(f"(()=>{{const E=CAMP.EV2.{k};CAMP.modal={{t:'x',img:E.img,x:'y'}};CAMP.pintar();const e=document.querySelector('#camp .cModal .img');if(!e)return null;const q=e.getBoundingClientRect(),cs=getComputedStyle(e);return [cs.backgroundImage.split('/').pop(),cs.backgroundPositionY,Math.round(q.width/q.height*100)/100]}})()")
            chk(f'«{k}»: la tira enseña la parte del dibujo que importa ({y or 50}%)',bool(r) and f'ev-{k}.png' in r[0] and r[1]==f'{y or 50}%',r)
        await g.screenshot(path='/tmp/t443-evento.png');chk('sin errores (eventos)',not E,E[:3]);await c.close()
        # ============ E. PODA, ETAPA A (v0.99.167): ya no existen el campo de pruebas viejo, el combate tipo Pokémon ni las cartas de antes en pantalla ============
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script(INI);await g.goto(U+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1900);await g.evaluate("document.querySelector('#intro')?.remove();0")
        r=await g.evaluate("['arena','arVa','arFin','ARN','PK','pkEmpieza','pkTira','caTodas','guLista','GUIA'].filter(k=>k in CAMP)");chk('en el código ya no están el campo de pruebas viejo, el combate tipo Pokémon ni el catálogo viejo',r==[],r)
        sc=open(M+'campana.js',encoding='utf8').read();mal=[k for k in ('NUEVO ESTILO DE COMBATE (etapa 174','BETA 2 · CAMPO DE PRUEBAS','function pCartas','function pArena','arOn()','C.pk') if k in sc];chk('ni rastro de ellos en campana.js',not mal,mal)
        r=await g.evaluate("fetch('guia/infierno.mp4',{cache:'no-store'}).then(q=>q.status).catch(()=>0)");chk('los mini videos de los combos de antes ya no van en el juego',r==404 and not os.path.exists(M+'guia'),r)
        await g.evaluate("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await g.wait_for_timeout(1500)
        await g.wait_for_timeout(1200);await g.evaluate("(()=>{try{CAMP.P.toca=null;const b=document.querySelector('[data-a=parteOk]');if(b)b.click()}catch(e){}})();0");await g.wait_for_timeout(600)
        await g.evaluate("HORDA.irA('salaPel')&&0");await g.wait_for_timeout(1800)
        r=await g.evaluate("[document.querySelector('#camp').className,!!document.querySelector('#camp [data-a=guiaC]')]");chk('en la sala del pelotón sigue el botón CARTAS Y COMBOS',r[1] and 'pel' in r[0],r)
        await g.click('#camp [data-a=guiaC]');await g.wait_for_timeout(1300)
        r=await g.evaluate("(()=>{const d=document.querySelector('#dd');return {guia:d?d.innerText.slice(0,400):'',camp:document.querySelector('#camp').innerText.includes('TODAS LAS CARTAS'),cls:document.querySelector('#camp').className}})()")
        chk('y ahora abre la Guía de campo en Cartas (las cartas y combos de ahora), no las 102 cartas de antes','Guía de campo' in r['guia'] and '¿Quién puede jugar esta carta?' in r['guia'] and 'Ver los combos' in r['guia'] and not r['camp'] and 'guiaC' not in r['cls'],r)
        await g.screenshot(path='/tmp/t443-guia.png')
        await g.evaluate("DADOS.guiaCierra&&DADOS.guiaCierra();0");await g.wait_for_timeout(700)
        r=await g.evaluate("[!!document.querySelector('#dd'),document.querySelector('#camp').className,!!document.querySelector('#camp [data-a=guiaC]')]");chk('al cerrar la guía sigues en la sala del pelotón',r[0]==False and 'pel' in r[1] and r[2],r)
        chk('sin errores (poda A)',not E,E[:3]);await c.close()
        # ============ F. LOS AMULETOS CON SU IMAGEN (v0.99.168; Raúl mandó las 11 el 26-dic 19:00) ============
        AM='mira anilla cartuchos brazalete pala eslabon armonica foto rosario reloj baraja'.split()
        mal=[k for k in AM if not(os.path.exists(M+f'amu-{k}.jpg') and Image.open(M+f'amu-{k}.jpg').size==(512,512))];chk('las 11 imágenes de amuletos están a 512×512',not mal,mal)
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script(INI);await g.goto(U+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1900);await g.evaluate("document.querySelector('#intro')?.remove();0")
        r=await g.evaluate("Object.keys(CAMP.AMU)");sinI=[k for k in r if k not in AM+['oro','casquillo','mechero']];chk('solo la brújula y el perro siguen sin imagen',sorted(sinI)==['brujula','perro'],sinI)
        await g.evaluate(MAPA);await g.wait_for_timeout(900)
        r=await g.evaluate("(()=>{CAMP.P.amu=['reloj','mira','mechero','perro'];CAMP.pintar();const b=document.querySelector('#camp [data-a=amus]');if(!b)return 'sin botón';b.click();return 1})()");await g.wait_for_timeout(1100)
        r=await g.evaluate("[...document.querySelectorAll('#camp .amuF')].map(p=>{const i=p.querySelector('img');return [i?i.getAttribute('src'):null,i?i.naturalWidth:0,i?Math.round(i.getBoundingClientRect().width):0,p.querySelector('span').innerText.slice(0,18)]})")
        chk('en la lista de AMULETOS cada uno sale con su imagen (el mechero usa la del encendedor; el perro, sin imagen, no rompe nada)',len(r)==4 and [x[0] for x in r]==['amu-reloj.jpg','amu-mira.jpg','amu-encendedor.jpg',None] and r[0][1]==512 and r[1][1]==512 and r[2][1]>0 and r[0][2]>40,r)
        await g.screenshot(path='/tmp/t443-amuletos.png')
        r=await g.evaluate("(()=>{try{CAMP.zoom=null}catch(e){}const P=CAMP.P;P.fuera=false;P.amu=['reloj'];P.legado=[{k:'rosario',de:'Prueba',nom:'Prueba',cl:'camillero'}];CAMP.abrir();CAMP.pintar();const i=document.querySelector('#camp .amuL img.amuI.g');return i?[i.getAttribute('src'),document.querySelector('#camp .amuL').innerText.slice(0,40)]:[null,document.querySelector('#camp').innerText.slice(0,160)]})()");await g.wait_for_timeout(700)
        w=await g.evaluate("(()=>{const i=document.querySelector('#camp .amuL img.amuI.g');return i?[i.naturalWidth,Math.round(i.getBoundingClientRect().width)]:null})()")
        chk('y cuando te toca decidir si te lo quedas, sale su imagen grande',r[0]=='amu-rosario.jpg' and bool(w) and w[0]==512 and w[1]>80,[r,w]);await g.screenshot(path='/tmp/t443-legado.png')
        chk('sin errores (amuletos)',not E,E[:3]);await c.close()
        await b.close()
    print(f'\n{OK} bien, {MAL} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
