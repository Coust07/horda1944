# v0.99.151 · LA TIENDA DEL INTENDENTE COMO LA MAQUETA (Raúl, 25-dic 17:21 «Quiero eso en la tienda») y EL INTENDENTE NUEVO EN TODO EL BÚNKER (17:28).
# Ventanilla 35 % a la izquierda con su dibujo, la frase y Cerrar; pizarra 65 % a la derecha con título, placa de raciones y las ofertas en filas
# miniatura → nombre y efecto → precio, en BARAJA y ARMERO DEL BÚNKER. Mismas ofertas, mismos precios.
import asyncio,json,os
from playwright.async_api import async_playwright
from PIL import Image
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:700])
M='/home/claude/mazo/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        g=await c.new_page();ev=g.evaluate;w=g.wait_for_timeout;E=[];g.on('pageerror',lambda e:E.append(str(e)))
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0;CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await w(300)
        # ============ 1. los archivos ============
        a=Image.open(M+'intendente.jpg');v=Image.open(M+'vendedor.jpg');n=Image.open(M+'intendente-ancho.jpg')
        chk('el dibujo del Intendente está en el juego, vertical (3:4), y su cara redonda y la foto del encargo salen del mismo dibujo',a.size[0]*4==a.size[1]*3 and a.size[1]>=1600 and v.size==(600,600) and n.size[0]>3*n.size[1],[a.size,v.size,n.size])
        chk('el Intendente de antes quedó guardado aparte, sin tocar',os.path.exists(M+'_originales/intendente-antes/vendedor.jpg') and os.path.exists(M+'_originales/intendente-antes/vendedor-completo.jpg') and os.path.exists(M+'_originales/combos25/ui-intendente.jpg'))
        r=await ev("['',getComputedStyle(document.querySelector('#vend i')).backgroundImage.includes('vendedor.jpg')]")
        chk('su cara en los avisos sigue saliendo de vendedor.jpg (ya con el dibujo nuevo)',r[1],r)
        s=open(M+'campana.js',encoding='utf8').read();chk('el evento «El encargo» usa la foto ancha del Intendente nuevo',"encargo:{t:['EL ENCARGO','THE PARCEL'],img:'intendente-ancho.jpg'" in s and s.count("'vendedor.jpg'")==0)
        # ============ 2. la pantalla ============
        await ev("(()=>{const P=CAMP.P;P.fuera=false;P.rac=30;P.tienda=null;CAMP.wpArm().length=0;CAMP.pintar()})()");await w(500);await g.click('[data-a="tienda"]');await w(900)
        r=await ev("""(()=>{const q=s=>document.querySelector(s),B=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]},c=q('.caja.intd'),V=q('.intV'),P=q('.intP');
 return {caja:B(c),v:B(V),p:B(P),img:getComputedStyle(V).backgroundImage,sin:V.classList.contains('sin'),fr:q('.intF').innerText,frB:B(q('.intF')),x:q('.intV [data-a=tX]').innerText,xB:B(q('.intV [data-a=tX]')),h2:q('.intC h2').innerText,rac:q('.intR').innerText.replace(/\\s+/g,' '),racB:B(q('.intR')),h2B:B(q('.intC h2')),
  H:[...document.querySelectorAll('.intH')].map(e=>e.innerText.trim()),sc:[P.scrollHeight,P.clientHeight],n:[document.querySelectorAll('.intL:not(.wpT) .opB').length,document.querySelectorAll('.wpT .opB').length],ff:[getComputedStyle(q('.intC h2')).fontFamily,getComputedStyle(q('.intL .opB>b')).fontFamily,getComputedStyle(q('.intC h2')).color,getComputedStyle(P).backgroundColor,getComputedStyle(q('.intH'),'::after').backgroundColor]}})()""")
        chk('la tienda llena la pantalla en dos partes: ventanilla a la izquierda (35 %) y pizarra a la derecha (65 %)',r['caja'][2]>1200 and r['caja'][3]>660 and abs(r['v'][2]/r['caja'][2]-.35)<.012 and r['p'][0]>=r['v'][0]+r['v'][2]-1 and abs(r['v'][3]-r['caja'][3])<8,[r['caja'],r['v'],r['p']])
        chk('en la ventanilla sale su dibujo, con la frase junto a la cabeza (arriba a la izquierda) y Cerrar en el borde de abajo','intendente.jpg' in r['img'] and not r['sin'] and r['fr']=='«Aquí nada se regala.»' and r['frB'][1]<r['v'][1]+r['v'][3]*.3 and r['frB'][0]+r['frB'][2]<r['v'][0]+r['v'][2]*.6 and r['x']=='Cerrar' and r['xB'][1]>r['v'][1]+r['v'][3]*.85 and abs(r['xB'][0]+r['xB'][2]/2-(r['v'][0]+r['v'][2]/2))<8,[r['img'][-40:],r['fr'],r['frB'],r['x'],r['xB']])
        chk('arriba de la pizarra: EL INTENDENTE a la izquierda y la placa «30 RACIONES» a la derecha',r['h2']=='EL INTENDENTE' and r['rac']=='30 RACIONES' and r['racB'][0]>r['h2B'][0]+r['h2B'][2]-2 and r['racB'][0]+r['racB'][2]>r['p'][0]+r['p'][2]-40,[r['h2'],r['rac'],r['h2B'],r['racB']])
        chk('dos encabezados con su línea roja: BARAJA y ARMERO DEL BÚNKER',[h.split('\n')[0].strip() for h in r['H']]==['BARAJA','ARMERO DEL BÚNKER'] and 'cada carta: 4 raciones' in r['H'][0] and r['ff'][4]=='rgb(179, 56, 42)',[r['H'],r['ff'][4]])
        chk('título de esténcil, nombres en serif gruesa, marfil sobre carbón',('Black Ops One' in r['ff'][0] or 'Allerta Stencil' in r['ff'][0]) and 'Libre Baskerville' in r['ff'][1] and r['ff'][2]=='rgb(234, 223, 199)' and r['ff'][3]=='rgb(23, 25, 26)',r['ff'])
        chk('caben las ofertas de un día normal sin tener que recorrer: 4 cartas (v0.99.155), dejar una carta y 2 armas',r['n']==[5,2] and r['sc'][0]<=r['sc'][1]+1,[r['n'],r['sc']])
        t=await ev("""[...document.querySelectorAll('.intL .opB')].map(e=>{const B=x=>{const b=x.getBoundingClientRect();return [Math.round(b.left),Math.round(b.left+b.width),Math.round(b.top),Math.round(b.height)]},q=s=>e.querySelector(s);return {i:B(q('i')),b:B(q('b')),s:q('small').innerText,sp:B(q('span')),pr:B(q('.intPr')),prT:q('.intPr').innerText.replace(/\\s+/g,' ').trim(),lata:!!q('.intPr svg'),img:getComputedStyle(q('i')).backgroundImage.length>12,nom:q('b').innerText,fila:B(e),dis:e.disabled,a:e.dataset.a,id:e.dataset.id2||e.dataset.i}})""")
        chk('cada oferta: miniatura a la izquierda, nombre y efecto a la derecha, y su precio con la lata (en cartas y armas va debajo de la miniatura, solo el número; en «Dejarle una carta», a la derecha con «raciones»)',all(x['i'][1]<=x['b'][0] and x['lata'] and x['img'] for x in t) and all(x['pr'][0]==x['i'][0] and x['pr'][2]>=x['i'][2]+x['i'][3]-1 and x['prT'].isdigit() for x in t[:4]+t[5:]) and t[4]['b'][1]<=t[4]['pr'][0]+2 and t[4]['prT'].endswith(' raciones'),t)
        chk('los precios de siempre: carta 4, dejar una carta 3, y cada arma el suyo',[x['prT'] for x in t[:5]]==['4','4','4','4','3 raciones'] and [x['id'] for x in t]==['carta','carta2','carta3','carta4','quitar','0','1'] and [x['a'] for x in t]==['tCompra']*5+['wpCompra']*2,[(x['id'],x['prT']) for x in t])
        chk('la carta dice su rareza y de quién es arriba, y abajo lo que hace; el arma, su rango, tipo, rareza y bono',('Poco común · ' in t[0]['s']) and ('Rápida' in t[0]['s'] or 'Acción' in t[0]['s']) and t[4]['s']=='' and all('Rango ' in x['s'] and 'Tipo ' in x['s'] and 'de daño' in x['s'] for x in t[5:]),[x['s'] for x in t])
        await g.screenshot(path='/tmp/t431-tienda.png')
        # ============ 3. comprar, vendido, sin raciones ============
        n0=await ev("CAMP.P.mazo.length");await g.click('.intL [data-id2="carta"]');await w(500)
        r=await ev("(()=>{const e=document.querySelector('.intL [data-id2=carta]');return [CAMP.P.mazo.length,CAMP.P.rac,e.disabled,e.querySelector('.intPr').innerText.trim(),document.querySelector('.intR').innerText.replace(/\\s+/g,' '),e.querySelector('b').innerText.length>2]})()")
        chk('comprar la carta: entra a la baraja, bajan las raciones de la placa y la fila queda «Vendido» sin perder su nombre',r==[n0+1,26,True,'Vendido','26 RACIONES',True],r)
        await ev("CAMP.P.rac=3;CAMP.pintar()");await w(300)
        r=await ev("[...document.querySelectorAll('.intL .opB')].map(e=>e.disabled)");chk('con 3 raciones solo se puede lo que cuesta 3: lo demás queda apagado',all(r[:4]) and not r[4] and all(r[5:]),r)
        await ev("CAMP.P.rac=1;CAMP.pintar()");await w(200);chk('con una sola dice «1 RACIÓN»',await ev("document.querySelector('.intR').innerText.replace(/\\s+/g,' ')")=='1 RACIÓN')
        await ev("CAMP.P.rac=30;CAMP.pintar()");await w(300);await g.click('.wpT [data-a="wpCompra"][data-i="0"]');await w(500)
        r=await ev("(()=>{const e=document.querySelector('.wpT [data-i=\"0\"]');return [CAMP.wpArm().length,e.disabled,e.querySelector('.intPr').innerText.trim()]})()");chk('comprar un arma: va al armero y su fila queda «Vendida»',r==[1,True,'Vendida'],r)
        # ============ 4. dejarle una carta, dentro de la misma pizarra ============
        n0=await ev("CAMP.P.mazo.length");await g.click('.intL [data-id2="quitar"]');await w(500)
        r=await ev("[!!document.querySelector('.intV'),document.querySelector('.intH').innerText.trim(),document.querySelectorAll('.intP [data-a=tQuita]').length,!!document.querySelector('.intP [data-a=tienda]'),document.querySelector('.intC h2').innerText]")
        chk('«Dejarle una carta» abre la lista en la misma pizarra, con el Intendente a la vista',r==[True,'¿QUÉ CARTA LE DEJAS?',n0,True,'EL INTENDENTE'],r);await g.screenshot(path='/tmp/t431-quitar.png')
        await g.click('.intP [data-a="tienda"]');await w(400);chk('VOLVER regresa a las ofertas',await ev("document.querySelectorAll('.intL .opB').length")==7)
        await g.click('.intL [data-id2="quitar"]');await w(400);await g.locator('.intP [data-a=tQuita]').nth(0).click();await w(500)
        r=await ev("[CAMP.P.mazo.length,document.querySelector('.intL [data-id2=quitar] .intPr').innerText.trim()]");chk('y al escoger una, sale de la baraja',r==[n0-1,'Vendido'],r)
        await g.click('.intV [data-a="tX"]');await w(400);chk('Cerrar cierra la tienda',await ev("!document.querySelector('.cModal')"))
        # ============ 5. en inglés y en pantalla parada ============
        await ev("try{localStorage.setItem('horda1944_idioma','en')}catch(e){};typeof ponerIdioma==='function'&&ponerIdioma('en');CAMP.P.tienda=null;CAMP.P.rac=30;CAMP.pintar()");await w(400);await g.click('[data-a="tienda"]');await w(700)
        r=await ev("(()=>{const q=s=>document.querySelector(s),h=q('.intC h2'),p=q('.intP');return [h.innerText,q('.intR').innerText.replace(/\\s+/g,' '),[...document.querySelectorAll('.intH')].map(e=>e.innerText.replace(/\\s+/g,' ').trim()),q('.intF').innerText,q('.intX').innerText,h.scrollWidth<=h.clientWidth+1,q('.intR').getBoundingClientRect().right<=p.getBoundingClientRect().right,q('.intL .opB .intPr').innerText.replace(/\\s+/g,' ').trim()]})()")
        chk('en inglés: THE QUARTERMASTER, RATIONS, DECK, BUNKER ARMORY, Close, y el título no se sale',r[0]=='THE QUARTERMASTER' and r[1]=='30 RATIONS' and r[2]==['DECK each card: 4 rations','BUNKER ARMORY'] and 'Nothing here is free' in r[3] and r[4]=='Close' and r[5] and r[6] and r[7]=='4',r);await g.screenshot(path='/tmp/t431-en.png')
        await ev("try{localStorage.setItem('horda1944_idioma','es')}catch(e){};typeof ponerIdioma==='function'&&ponerIdioma('es');CAMP.pintar()");await w(300)
        await g.set_viewport_size(dict(width=540,height=900));await w(700)
        r=await ev("(()=>{const B=s=>{const b=document.querySelector(s).getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]};return [B('.intV'),B('.intP'),B('.intX'),innerWidth]})()")
        chk('con la pantalla parada la ventanilla queda arriba y la pizarra abajo, con Cerrar a la mano',r[1][1]>=r[0][1]+r[0][3]-2 and abs(r[0][2]-r[1][2])<6 and r[2][0]+r[2][2]<=r[3] and r[2][1]>=r[0][1],r);await g.screenshot(path='/tmp/t431-parada.png')
        await g.set_viewport_size(dict(width=1280,height=720));await w(300)
        chk('sin errores de JavaScript',not E,E)
        await b.close()
    print('t431: %d OK %d MAL'%(OK,MAL))
asyncio.run(main())
