# v0.99.147 · EL BÚNKER EN PAPEL (Raúl, 25-dic 09:05): la sala PELOTÓN («Los que esperan en la puerta») y el expediente de «Pelotón y armas», con las flechas de sala de siempre.
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:700])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(2300);await g.mouse.click(640,360);await w(900)
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1500)
        try:await g.click('[data-a=iniRec]',timeout=3000)
        except Exception:pass
        await w(800)
        for _ in range(40):
            if await ev("CAMP.PARTE===1"):
                await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');break
            await w(150)
        await w(500);await ev("(document.querySelector('.ya')||{click(){}}).click();0");await w(700)
        await ev("(()=>{const P=CAMP.P;P.dia=3;P.toca=null;const k=P.plantel.find(s=>s.nom==='Kaminski');k.inf=5;k.carV=0;const q=CAMP.sold('Reyes','escopetero','C');q.pel=4;q.xpT=900;q.arma=1;P.plantel.push(q);const z=CAMP.sold('Novak','granadero','D');z.caido=1;P.plantel.push(z)})()")
        await ev("HORDA.irA('salaPel')");await w(1700)
        SELLOS="[...document.querySelectorAll('.cPuerta .bkS')].map(e=>[e.dataset.i,e.className.replace('bkS ','').trim(),(e.querySelector('.bkSe')||{}).textContent||'',(e.querySelector('.bkSn')||{}).textContent,!!e.querySelector('.ft[data-i=\"'+e.dataset.i+'\"]')])"
        # ============ 1. la sala ============
        r=await ev("[document.querySelectorAll('#salaPel .flecha').length,[...document.querySelectorAll('#salaPel .flecha span')].map(e=>e.textContent),CAMP.fase,document.getElementById('camp').classList.contains('pel')]")
        chk('la sala PELOTÓN conserva sus dos flechas para ir a las otras salas',r[0]==2 and 'CUARTEL' in r[1] and 'FOGATA' in r[1] and r[2]=='bunker' and r[3],r)
        r=await ev(SELLOS);chk('cada soldado es una foto con su pie y su sello: los 5 que salen dicen SALE y el camillero CUARTEL',[x[2] for x in r[:6]]==['SALE']*5+['CUARTEL'] and all(x[4] for x in r) and r[0][3]=='Miller' and r[4][3]=='El Viejo',r)
        chk('el que no va en la salida dice SE QUEDA; al que tiene Mammon no se le pone ningún sello',r[6][1]=='no' and r[6][2]=='SE QUEDA' and r[7][1]=='fuera' and await ev("getComputedStyle(document.querySelector('.cPuerta .bkS.fuera .bkSe')||document.body).display")=='none' and 'Mammon tiene 1' in await ev("document.querySelector('.cPuerta .bkCab').innerText.replace(/\\s+/g,' ').replace('MAMMON TIENE','Mammon tiene')"),[r[6:],await ev("document.querySelector('.cPuerta .bkCab').innerText")])
        r=await ev("(()=>{const q=s=>getComputedStyle(document.querySelector(s));return [q('.cPuerta').backgroundColor,q('.cPuerta').color,q('.cHeroe').backgroundColor,q('.cPuerta .bkCab h3').fontFamily,q('.cPuerta .bkSe.va').backgroundColor,document.querySelector('.cPuerta .bkCab h3').innerText,!!document.querySelector('.cHeroe .bkClip'),document.querySelector('.cHeroe .ret b').textContent]})()")
        chk('va en papel marfil con tinta verde carbón, el sello SALE en oliva y el título en Baskerville (los colores de la Guía de campo)',r[0]=='rgb(234, 223, 199)' and r[1]=='rgb(32, 38, 34)' and r[2]=='rgb(234, 223, 199)' and 'Libre Baskerville' in r[3] and r[4]=='rgb(73, 81, 61)' and r[5].lower()=='los que esperan en la puerta' and r[6] and 'Sánchez' in r[7],r)
        r=await ev("[...document.querySelectorAll('.cPie .bkNav [data-a]')].map(e=>e.dataset.a).join()+'|'+document.querySelector('.cPie .bkSal').innerText.replace(/\\s+/g,' ')+'|'+!!document.querySelector('.cPie [data-a=descansa]')")
        chk('abajo siguen EXPEDIENTES, CÓMO SE JUEGA, CARTAS Y COMBOS, DESCANSAR y SALIR (sin botones de módulos: a las salas se va con las flechas)',r.split('|')[0]=='xpo,ayuda,guiaC' and 'SALIR' in r and 'al mapa' in r and r.endswith('true'),r)
        # ============ 2. tocar para escoger ============
        await g.click('.cPuerta .bkS[data-i="2"] .bkSn');await w(350);r=await ev(SELLOS);cn=await ev("document.querySelector('.cPuerta .bkCab').innerText.replace(/\\s+/g,' ')")
        chk('tocas a Kaminski (aunque sea en su nombre) y deja de salir: como trae infección, su sello dice DESCANSA',r[1][2]=='DESCANSA' and r[1][1]=='des' and '4/5' in cn,[r[1],cn])
        await g.click('.cPuerta .bkS[data-i="7"] .ft');await w(350);await g.click('.cPuerta .bkS[data-i="2"] .ft');await w(350);r=await ev(SELLOS);r2=await ev("[!!document.querySelector('.cPuerta .ft.res[data-i=\"2\"]'),document.querySelector('.cPuerta .ft.res[data-i=\"2\"] .cin').textContent,CAMP.P.res,CAMP.P.van.length]")
        chk('con 5 en la salida, el sexto que tocas va de RESERVA (y la ficha de antes sigue ahí debajo, con su letrero)',r[6][2]=='SALE' and r[1][2]=='RESERVA' and r2==[True,'RESERVA',2,5],[r,r2])
        await ev("(()=>{const P=CAMP.P,k=P.plantel.find(s=>s.nom==='Kaminski');k.inf=9;CAMP.pintar()})()");await w(300)
        r=await ev("(document.querySelector('.cPuerta .bkS[data-i=\"2\"] .bkSa')||{}).textContent");chk('al que le falta una pelea para transformarse le sale el aviso AL LÍMITE en rojo sobre la foto',r=='AL LÍMITE',r)
        await ev("(()=>{const P=CAMP.P,k=P.plantel.find(s=>s.nom==='Kaminski');k.inf=5;P.res=null;CAMP.pintar()})()");await w(300)
        bb=await (await g.query_selector('.cPuerta .bkS[data-i="1"] .bkSn')).bounding_box();await g.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2,button='right');await w(700)
        chk('clic derecho, también sobre el pie de la foto, abre su ficha de siempre',await ev("!!document.querySelector('.cModal.insM .insP')") and 'Miller' in await ev("document.querySelector('.cModal.insM').innerText"));await ev("document.querySelector('.cModal.insM').click()");await w(300)
        # ============ 3. el expediente ============
        await g.click('[data-a="pelo"]');await w(600)
        r=await ev("(()=>{const E=document.querySelector('.cModal.pxM .pxE');return E?[[...E.querySelectorAll('.pxL .pxI')].map(e=>e.querySelector('b').textContent),E.querySelector('.pxL .pxI.sel b').textContent,E.querySelector('.pxH h3').textContent.trim(),E.querySelector('.pxTop h2').textContent,E.querySelector('.pxV').innerText.trim(),getComputedStyle(E.querySelector('.pxH')).backgroundColor,!!E.querySelector('.pxH .pxF').style.backgroundImage]:null})()")
        chk('PELOTÓN Y ARMAS abre el expediente: la lista de los 7 a la izquierda (sin el que tiene Mammon) y la hoja de papel del primero que sale',r and r[0]==['Miller','Kaminski','Dupree','Brennan','El Viejo','Luján','Reyes'] and r[1]=='Miller' and 'Miller' in r[2] and r[3]=='Pelotón y armas' and r[4]=='VOLVER AL BÚNKER' and r[5]=='rgb(234, 223, 199)' and r[6],r)
        await g.click('.pxL [data-a="pxSel"][data-i="2"]');await w(450);t=await ev("document.querySelector('.pxH').innerText.replace(/\\s+/g,' ')")
        chk('tocas a Kaminski en la lista y cambia la hoja sin cerrarse: su clase, su sello, su rango y de dónde es','Kaminski' in t and 'TIRADOR' in t.upper() and 'SE QUEDA' not in t and 'DESCANSA' in t and 'Rango' in t and 'años' in t,t[:260])
        chk('cada número con su consecuencia al lado: salud, e infección 5/10 «−2 de daño. Baja 1 por cada día en el búnker»',await ev("[...document.querySelectorAll('.pxH .pxR')].some(e=>/Infecci/.test(e.querySelector('dt').textContent)&&e.querySelector('.pxN').textContent==='5/10'&&/−2 de daño\\. Baja 1 por cada día en el búnker/.test(e.querySelector('dd').textContent))") and await ev("/^\\d+\\/\\d+$/.test(document.querySelector('.pxH .pxR .pxN').textContent)"),t[:400])
        chk('su personalidad y su carácter salen como etiqueta con su explicación; el carácter que no se ha descubierto sigue en ???',await ev("document.querySelectorAll('.pxH .pxR.tg .pxT').length")>=2 and 'CARÁCTER ???' in t.upper() and 'Se descubre' in t,t[:500])
        r=await ev("(()=>{const f=document.querySelector('.pxH .pxA');return [f.querySelector('.pxAn').innerText.replace(/\\s+/g,' '),f.querySelector('.pxAd').innerText.replace(/\\s+/g,' '),f.querySelector('.pxAp').innerText.replace(/\\s+/g,' '),f.querySelector('.pxAf').innerText.replace(/\\s+/g,' '),f.querySelectorAll('.anv u').length]})()")
        chk('abajo, su arma (v0.99.149): modelo, rango y tipo, lo que suma, sus puntos y lo que le falta para subirla','SPRINGFIELD 1903' in r[0].upper() and 'Rango E · Tipo 1' in r[0] and 'Sin bono' in r[1] and 'punto' in r[2] and ('Le faltan' in r[3] or 'tiene que llegar' in r[3]),r)
        # subir el arma desde la hoja
        await g.click('.pxL [data-a="pxSel"][data-i="7"]');await w(450);r0=await ev("[CAMP.P.plantel.find(s=>s.id===7).arma,document.querySelector('.pxH .pxB').innerText.replace(/\\s+/g,' '),!!document.querySelector('.pxL .pxI[data-i=\"7\"] u'),document.querySelector('[data-a=pelo]')?1:0]")
        await g.click('.pxH [data-a="armasube"]');await w(500);r1=await ev("[CAMP.P.plantel.find(s=>s.id===7).wp.tp,document.querySelector('.pxH h3').textContent.trim(),document.querySelector('.pxH .pxAn').innerText.replace(/\\s+/g,' '),document.querySelector('.pxH .pxAd').innerText.replace(/\\s+/g,' '),document.querySelector('.pxH .pxAp').innerText.replace(/\\s+/g,' ')]")
        chk('al que le alcanzan los puntos le sale el botón SUBIR A TIPO 2 (y su ▲ en la lista); lo subes y la hoja se queda en él con su arma en tipo 2 y +1 de daño',r0[0]==1 and 'SUBIR A TIPO 2' in r0[1] and '200' in r0[1] and r0[2] and r1[0]==2 and r1[1]=='Reyes' and 'TIPO 2' in r1[2].upper() and '+1' in r1[3] and '700' in r1[4],[r0,r1])
        await ev("(()=>{const q=CAMP.P.plantel.find(s=>s.id===7);q.rg='E';q.nv=2;q.xpT=5000;CAMP.pintar()})()");await g.click('.pxL [data-a="pxSel"][data-i="7"]');await w(400)
        r=await ev("[document.querySelector('.pxH .pxAf').innerText.replace(/\\s+/g,' '),!!document.querySelector('.pxH .pxAf .cand svg'),!!document.querySelector('.pxH .pxB')]");chk('si su nivel todavía no le alcanza, lo dice con un candado: «Para el tipo 3 tiene que llegar a E3»',r[0]=='Para el tipo 3 tiene que llegar a E3.' and r[1] and not r[2],r)
        await g.click('.pxL [data-a="pxSel"][data-i="6"]');await w(400);t=await ev("document.querySelector('.pxH').innerText.replace(/\\s+/g,' ')")
        chk('el camillero de oficio: sin arma ni infección, y dice lo que hace en el búnker','Luján' in t and 'No pelea' in t and 'Infecci' not in t and 'ARMA NIVEL' not in t.upper() and 'CUARTEL' in t,t[:300])
        await g.click('.pxH .pxD');await w(250);a=await ev("!!document.querySelector('.cModal.pxM')");await g.click('.pxV');await w(350);b2=await ev("!!document.querySelector('.cModal.pxM')")
        chk('tocar la hoja no la cierra; VOLVER AL BÚNKER sí',a and not b2,[a,b2])
        await g.click('[data-a="pelo"]');await w(400);r=await ev("document.querySelector('.pxL .pxI.sel b').textContent");chk('al volver a abrir se acuerda de a quién estabas viendo',r=='Luján',r)
        await g.mouse.click(300,700);await w(300)
        # ============ 4. alguien toca la puerta ============
        await ev("(()=>{CAMP.P.toca={cl:'tirador'};CAMP.pintar()})()");await w(300)
        r=await ev("(()=>{const n=document.querySelector('.cPuerta .cNota.bkToca');return n?[getComputedStyle(n).position,[...n.querySelectorAll('button')].map(b=>b.dataset.a).join(),n.innerText.includes('toca la puerta')]:null})()")
        chk('«Alguien toca la puerta» queda pegado al pie de la hoja, con sus dos botones a la vista',r==['sticky','abre,noabre',True],r)
        chk('sin errores',not E,E)
        # ============ 5. el búnker suelto (BETA) ============
        g2=await c.new_page();E2=[];g2.on('pageerror',lambda e:E2.append(str(e)[:300]));await g2.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g2.wait_for_timeout(1800)
        r=await g2.evaluate("(()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;CAMP.pintar();return [document.querySelectorAll('.cPuerta .bkS').length,document.querySelector('.cPie .bkSal').innerText.replace(/\\s+/g,' '),[...document.querySelectorAll('.cPie .bkNav [data-a]')].map(e=>e.dataset.a).join(),typeof CAMP.pelExp()]})()")
        chk('el búnker suelto de la BETA pinta igual, y ahí SALIR sigue diciendo que cuesta 1 día',r[0]==6 and 'cuesta 1 día' in r[1] and 'tienda' in r[2] and r[3]=='object' and not E2,[r,E2])
        await b.close();print('t427:',OK,'OK',MAL,'MAL')
asyncio.run(main())
