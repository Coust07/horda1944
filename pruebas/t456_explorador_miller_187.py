# t456 · v0.99.187 · El explorador es Miller. Raúl (28-dic 00:37): «lo que no se ha quitado es el explorador Hollis, sigue igual;
# lo podemos cambiar para que sea Miller».
# En la campaña del capítulo 1 el Explorador deja de ser Hollis (un personaje aparte) y pasa a ser Miller, que va en el pelotón:
# su nombre y su rango, sin relevos, y las partidas guardadas con Hollis se pasan solas.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
C1="document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;CAMP.abrir();0"
async def abre(b,idioma='es',w_=1280,h_=720):
    c=await b.new_context(viewport=dict(width=w_,height=h_));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{if(!sessionStorage.getItem('t456')){sessionStorage.setItem('t456','1');localStorage.setItem('horda1944_idioma','%s')}}catch(e){}"%idioma)
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800);return c,g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(os.path.dirname(os.path.abspath(__file__))+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.187 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=187)
        chk('el texto de los binoculares ya no dice «Hollis» fijo (en el código solo queda como nombre del arranque viejo y de respaldo)',s.count('Hollis ahora detecta')==0 and s.count('Hollis now spots')==0 and s.count('Hollis')==4,s.count('Hollis'))
        c,g,E=await abre(b);ev=g.evaluate;w=g.wait_for_timeout
        await ev(C1);await w(900)

        # ============ 1. PARTIDA NUEVA DEL CAPÍTULO 1 ============
        r=await ev("(()=>{const P=CAMP.P,m=P.plantel.find(q=>q.nom==='Thomas Miller');return {c1:!!P.c1,ex:P.expl,mr:m&&m.rg,fase:CAMP.fase,txt:document.querySelector('#camp').innerText}})()")
        chk('partida nueva: el explorador se llama Miller y es hombre',r['c1'] and r['ex']['nom']=='Miller' and r['ex']['sx']=='h',r['ex'])
        chk('su rango de explorador es el rango de Miller (D al empezar)',r['ex']['rg']==r['mr']=='D',[r['ex'],r['mr']])
        t=re.sub(r'\s+',' ',r['txt'])
        chk('el búnker lo dice: «EXPLORADOR Miller · rango D · ve 1 o 2 casillas por parada» y «Miller detecta 2»',r['fase']=='bunker' and 'EXPLORADOR' in t and 'Miller · rango D · ve 1 o 2 casillas por parada' in t and 'Miller detecta 2' in t,t[:500])
        chk('en el búnker ya no sale «Hollis»','Hollis' not in r['txt'],t[:300])

        # ============ 2. EL MAPA Y EL INFORME ============
        await g.click('[data-a=salir]');await w(2500)
        r=await ev("({fase:CAMP.fase,ex:(document.querySelector('.cExB')||{}).innerText||'',dice:(document.querySelector('.cExD b')||{}).textContent||'',txt:document.querySelector('#camp').innerText})")
        chk('en el mapa, la franja de arriba dice «EXPLORADOR Miller · rango D» y que ve 1 o 2 casillas',r['fase']=='mapa' and re.search(r'EXPLORADOR\s+Miller · rango D',r['ex']) and 've 1 o 2 casillas' in r['ex'],r['ex'])
        chk('lo que dice el explorador en el mapa sale a nombre de MILLER',r['dice']=='MILLER',r['dice'])
        chk('en el mapa ya no sale «Hollis»','Hollis' not in r['txt'] and 'HOLLIS' not in r['txt'].upper())
        nd=await ev("(()=>{const M=CAMP.P.mapa,d=M.E.filter(e=>e[0]===CAMP.P.pos).map(e=>e[1]);return (M.N.find(n=>d.includes(n.id)&&n.t==='combate')||{}).id||null})()")
        await ev("id=>{CAMP.irA(id);0}",nd);await w(3200)
        r=await ev("({fase:CAMP.fase,h3:[...document.querySelectorAll('#camp h3')].map(e=>e.textContent),txt:document.querySelector('#camp').innerText})")
        chk('antes de pelear, el informe es el «INFORME DE MILLER»',r['fase']=='informe' and r['h3'] and r['h3'][0].startswith('INFORME DE MILLER'),r['h3'])
        chk('en el informe ya no sale «Hollis»','HOLLIS' not in r['txt'].upper())

        # ============ 3. YA NO LLEGA OTRO A RELEVARLO ============
        r=await ev("(()=>{const P=CAMP.P,o=[];for(let i=0;i<60;i++)o.push(CAMP.llegaExpl([0,0,0,0,0,1]));return {n:o.filter(x=>x).length,ex:P.expl,st:P.stats.expl||0}})()")
        chk('aunque toque la puerta uno de rango S, nadie le quita los binoculares a Miller',r['n']==0 and r['ex']['nom']=='Miller' and r['ex']['rg']=='D' and r['st']==0,r)

        # ============ 4. SUBE CON MILLER ============
        r=await ev("(()=>{const P=CAMP.P,m=P.plantel.find(q=>q.nom==='Thomas Miller'),a=m.rg,nv=[];m.xp=99999;CAMP.ascenso(m,nv);const o={a,b:m.rg,ex:P.expl.rg};CAMP.fase;return o})()")
        chk('cuando Miller sube de rango, el explorador sube con él',r['a']=='D' and r['b']!='D' and r['ex']==r['b'],r)
        r2=await ev("(()=>{const P=CAMP.P,m=P.plantel.find(q=>q.nom==='Thomas Miller');m.rg='B';CAMP.nieblaIni();CAMP.pintar();return {ex:P.expl.rg,t:(document.querySelector('#camp').innerText.match(/INFORME DE [A-ZÁÉÍÓÚÑ]+/)||[''])[0]}})()")
        chk('y siempre queda igual al de su ficha (se le pone B y el explorador queda en B)',r2['ex']=='B',r2)
        r=await ev("(()=>{const P=CAMP.P,m=P.plantel.find(q=>q.nom==='Thomas Miller');m.caido=P.dia;m.rg='A';CAMP.nieblaIni();const o={nom:P.expl.nom,rg:P.expl.rg};m.caido=0;m.rg='D';CAMP.nieblaIni();o.luego=P.expl.rg;return o})()")
        chk('si Miller cayera (mapa 2 en adelante), el explorador se queda como estaba: no truena ni cambia de nombre',r=={'nom':'Miller','rg':'B','luego':'D'},r)

        # ============ 5. PARTIDAS GUARDADAS CON HOLLIS ============
        await ev("(()=>{const P=CAMP.P;P.expl={nom:'Hollis',rg:'E',sx:'h'};CAMP.guardar();0})()")
        g1=await ev("JSON.parse(localStorage.getItem(CAMP.CLAVE)).expl")
        chk('(preparación) la partida guardada trae a Hollis, rango E',g1=={'nom':'Hollis','rg':'E','sx':'h'},g1)
        await g.reload(wait_until='domcontentloaded');await w(1800)
        await ev("document.querySelector('#intro').style.display='none';CAMP.abrir();0");await w(900)
        r=await ev("({ex:CAMP.P.expl,c1:!!CAMP.P.c1,txt:document.querySelector('#camp').innerText})")
        chk('al cargarla, el explorador pasa a ser Miller con el rango de Miller',r['c1'] and r['ex']['nom']=='Miller' and r['ex']['rg']=='D' and 'Hollis' not in r['txt'],r['ex'])
        await ev("(()=>{const P=CAMP.P;P.expl={nom:'Novak',rg:'B',sx:'m'};CAMP.guardar();0})()")
        await g.reload(wait_until='domcontentloaded');await w(1800)
        await ev("document.querySelector('#intro').style.display='none';CAMP.abrir();0");await w(900)
        r=await ev("({ex:CAMP.P.expl,txt:document.querySelector('#camp').innerText})")
        chk('y si había llegado otra exploradora de mejor rango, también: queda Miller, «Explorador», con su rango',r['ex']['nom']=='Miller' and r['ex']['rg']=='D' and r['ex']['sx']=='h' and 'EXPLORADORA' not in r['txt'].upper().replace('EXPLORADOR ','') and 'Novak' not in r['txt'],r['ex'])
        chk('sin errores de página',not E,E);await c.close()

        # ============ 6. EN INGLÉS ============
        c,g,E=await abre(b,'en');ev=g.evaluate;w=g.wait_for_timeout
        await ev(C1);await w(900)
        t=re.sub(r'\s+',' ',await ev("document.querySelector('#camp').innerText"))
        chk('en inglés: «SCOUT Miller · rank D»','SCOUT' in t and 'Miller · rank D' in t and 'Hollis' not in t,t[:400])
        await g.click('[data-a=salir]');await w(2500)
        nd=await ev("(()=>{const M=CAMP.P.mapa,d=M.E.filter(e=>e[0]===CAMP.P.pos).map(e=>e[1]);return (M.N.find(n=>d.includes(n.id)&&n.t==='combate')||{}).id||null})()")
        await ev("id=>{CAMP.irA(id);0}",nd);await w(3200)
        h=await ev("[...document.querySelectorAll('#camp h3')].map(e=>e.textContent)")
        chk("y el informe es «MILLER'S REPORT»",h and h[0].startswith("MILLER'S REPORT"),h)
        chk('sin errores de página (inglés)',not E,E);await c.close()

        # ============ 7. EL ARRANQUE VIEJO (el que usan las pruebas) NO CAMBIA ============
        c,g,E=await abre(b);ev=g.evaluate;w=g.wait_for_timeout
        r=await ev("(()=>{document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P,a=Object.assign({},P.expl);let m=null;for(let i=0;i<40&&!m;i++)m=CAMP.llegaExpl([0,0,0,0,0,1]);return {c1:!!P.c1,a,m:!!m,b:P.expl.rg,mil:!!CAMP.exMil(),s:CAMP.exSinc()}})()")
        chk('fuera del capítulo 1 sigue Hollis, rango E, y ahí sí lo puede relevar otro',not r['c1'] and r['a']['nom']=='Hollis' and r['a']['rg']=='E' and r['m'] and r['b']=='S' and not r['mil'] and r['s'] is False,r)
        chk('sin errores de página (arranque viejo)',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
