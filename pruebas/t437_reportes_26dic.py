# v0.99.155 · TRES REPORTES DE RAÚL (26-dic 00:38 y 00:39, con capturas).
# 1) «esto sale mal»: el pacto de Legión. La foto le cortaba la cabeza y la frase del demonio no se leía sobre el papel.
# 2) «también la placa se puede acomodar mejor»: en el muro del homenaje la placa no colgaba de ningún clavo y el letrero se encimaba en los clavos.
# 3) «aquí hay un bug, no puedo regresarme más»: en el mapa, si llegabas por el atajo no había por dónde regresar.
import asyncio,json,sys
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8766/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        # para oír la radio sin oídos: cada fuente de sonido larga (una canción, o el anuncio de 15 s que a veces va antes) que arranca o se detiene queda apuntada
        await c.add_init_script("window.__R=[];try{localStorage.setItem('horda1944_radio','1')}catch(e){};{const P=AudioBufferSourceNode.prototype,a=P.start,b=P.stop;P.start=function(){if(this.buffer&&this.buffer.duration>8){this.__id=__R.length;__R.push(['empieza',this.__id,performance.now()|0,Math.round(this.buffer.duration)])}return a.apply(this,arguments)};P.stop=function(){if(this.__id!=null)__R.push(['para',this.__id,performance.now()|0]);return b.apply(this,arguments)}}")
        await g.goto(URL,wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]')
        if await hasta("CAMP.PARTE===1",7000):await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]')
        await w(350);await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.P.cm=CAMP.P.cm||{};CAMP.P.cm.h1=1;CAMP.P.cm.nueva=0;0")
        # ---------- 5. «si la radio del búnker está prendida y sale un cómic, la radio sigue sonando» (02:03) ----------
        async def comic():
            for _ in range(90):
                f=[x for x in g.frames if 'comic-mapa1' in x.url]
                if f:
                    try:
                        if await f[0].evaluate("!!document.getElementById('saltar')&&document.getElementById('toca').style.display==='none'"):
                            await w(1500);r0=await ev("__R.slice()");await f[0].evaluate("document.getElementById('saltar').click()");await hasta("!document.getElementById('comicF')");return r0
                    except Exception:pass
                await w(150)
            return None
        await ev("HORDA.irA('cuartel')");suena=await hasta("__R.some(x=>x[0]==='empieza'&&x[3]>40)",20000);await w(800)
        n0=await ev("__R.length");chk('la radio del búnker está sonando (arrancó una canción)',suena and n0>=1,await ev("__R"))
        await ev("window.__c=HORDA.comic('comic-mapa1/index.html?juego=1&hoja=1&l=es',1,1);0");r0=await comic()
        chk('al salir el cómic, la radio se calla',bool(r0) and any(x[0]=='para' for x in r0[n0-1:]) and not any(x[0]=='empieza' for x in r0[n0:]),r0)
        n1=len(r0 or []);vuelve=await hasta(f"__R.slice({n1}).some(x=>x[0]==='empieza')",15000)
        chk('al cerrarse el cómic, la radio vuelve sola (con una canción o con su anuncio)',vuelve,await ev("__R"))
        # ---------- 2. el muro del homenaje ----------
        CAI="(n=>{const P=CAMP.P;P.plantel=P.plantel.filter(s=>s.ini);P.plantel.forEach(s=>{s.caido=0});const K=CAMP.cmS('kaminski');K.caido=1;K.hp=0;K.cayoDia=3;K.cayoPor='Caminante';for(let i=1;i<n;i++){const q=CAMP.sold('Soldado '+i,'granadero','E');q.caido=1;q.hp=0;q.cayoDia=3+i;q.pel=2;P.plantel.push(q)}CAMP.guardar()})"
        # dónde quedó la punta de la cadena de cada placa y dónde está el clavo más cercano del dibujo (medidos en fondo-homenaje.png, 2720x1530; el fondo va en cover)
        MIDE="(()=>{const S=document.querySelector('#camp .cSala').getBoundingClientRect(),W=Math.max(S.width,S.height*16/9),H=W*9/16,x0=S.left+(S.width-W)/2,y0=S.top+(S.height-H)/2,X=[421.3,509,596.7,686.3,777,867,955.7,1044.7,1134,1224,1312.7,1409.7,1499,1589.3,1679,1769,1858.3,1948.7,2039.3,2128.3,2216,2302].map(x=>x0+x/2720*W),Y=[288,518,746,978].map(y=>y0+y/1530*H);const T=[...document.querySelectorAll('#camp .cHomW .cPl')].map(t=>{t.style.animation='none';const r=t.getBoundingClientRect(),px=r.left+r.width*.8,py=r.top+r.height*.038;let m=1e9,q=null;X.forEach((x,i)=>Y.forEach((y,j)=>{const d=Math.hypot(x-px,y-py);if(d<m){m=d;q=[i,j]}}));return {d:+(m/r.height).toFixed(3),q,r:[r.left,r.top,r.right,r.bottom].map(Math.round),nom:t.textContent}});const c=document.querySelector('#camp .cHomC'),cr=c&&c.getBoundingClientRect();return {T,rows:Y.map(Math.round),cap:cr&&[Math.round(cr.top),Math.round(cr.bottom),c.textContent],alto:S.height}})()"
        async def muro(n,W,H):
            await g.set_viewport_size(dict(width=W,height=H));await w(250);await ev(CAI+f"({n})");await ev("HORDA.irA('cuartel')");await w(600);await ev("HORDA.irLugar(-1)&&0");await w(1500);r=await ev(MIDE);return r
        r=await muro(1,1280,720);T=r['T']
        chk('el muro: la placa del único caído cuelga de un clavo (la punta de su cadena queda sobre la cabeza del clavo) y dice su nombre',len(T)==1 and T[0]['d']<.05 and T[0]['nom']=='Kaminski',T)
        chk('…es un clavo de en medio de la primera fila',T[0]['q']==[11,0],T[0]['q'])
        chk('el letrero ya no se encima en los clavos: va abajo, debajo de la repisa',r['cap'] and r['cap'][0]>r['rows'][3]+60 and r['cap'][1]<r['alto'] and 'Toca una para leerla' in r['cap'][2],[r['cap'],r['rows']])
        await ev("document.querySelector('#camp .cHomW .cPl').click()");await w(1100)
        t=await ev("[(document.querySelector('.cPlF b')||{}).textContent,!!document.querySelector('.cHomV')]");chk('al tocarla se sigue acercando para leerla',t==['KAMINSKI',True],t)
        await ev("(document.querySelector('.cHomV')||{click(){}}).click()");await w(500);await ev("CAMP.salaCerrar()");await w(300)
        r=await muro(36,1280,720);T=r['T'];Q=[tuple(t['q']) for t in T]
        chk('con 36 caídos: cada placa en su propio clavo, ninguna repetida',len(T)==36 and all(t['d']<.05 for t in T) and len(set(Q))==36,[t for t in T if t['d']>=.05][:3])
        chk('…un clavo sí y uno no, y se llenan primero las tres filas de arriba',all(q[0]%2==1 for q in Q) and [sum(1 for q in Q if q[1]==j) for j in range(4)]==[11,11,11,3],[sum(1 for q in Q if q[1]==j) for j in range(4)])
        fila=sorted([t['r'] for t in T if t['q'][1]==0]);chk('…las de una misma fila no se enciman y ninguna tapa los clavos de la fila de abajo',all(fila[i][2]<=fila[i+1][0] for i in range(len(fila)-1)) and all(t['r'][3]<=r['rows'][t['q'][1]+1]-2 for t in T if t['q'][1]<3),[fila[:3],r['rows']])
        chk('…y la primera sigue en el mismo clavo: las que ya estaban no se mueven',T[0]['q']==[11,0] and T[0]['nom']=='Kaminski',T[0])
        await ev("CAMP.salaCerrar()");await w(300)
        for W,H in ((1024,768),(1700,720),(1527,860)):
            r=await muro(7,W,H);T=r['T'];chk(f'en una pantalla de {W}x{H} las placas siguen cayendo en sus clavos',len(T)==7 and all(t['d']<.05 for t in T),[t['d'] for t in T]);await ev("CAMP.salaCerrar()");await w(300)
        await g.set_viewport_size(dict(width=1280,height=720));await ev("CAMP.P.plantel=CAMP.P.plantel.filter(s=>s.ini);CAMP.P.plantel.forEach(s=>{s.caido=0;s.hp=s.hpMax||s.hp||5});CAMP.guardar()")
        await ev("HORDA.irA('cuartel')");await w(600);await ev("HORDA.irLugar(-1)&&0");await w(1200)
        t=await ev("[(document.querySelector('#camp .cHomN')||{}).textContent,document.querySelectorAll('#camp .cPl').length]");chk('con el muro vacío sigue el aviso de siempre',t==['El muro está vacío. Que siga así.',0],t)
        await ev("CAMP.salaCerrar()");await w(300)
        # ---------- 3. el mapa: regresar por el atajo ----------
        await ev("CAMP.salirMapa()");await w(1200)
        r=await ev("""(()=>{const P=CAMP.P,M=P.mapa,E=M.E,at=E.find(e=>e[2]===1);if(!at)return {sin:1};const a=at[0],b=at[1];
          // el camino limpio de la puerta al inicio del atajo
          const pre={},cola=['ini'];while(cola.length){const x=cola.shift();E.forEach(e=>{if(e[0]===x&&e[2]!==1&&!(e[1] in pre)&&e[1]!=='ini'){pre[e[1]]=x;cola.push(e[1])}})}
          const ruta=[];for(let x=a;x&&x!=='ini';x=pre[x])ruta.unshift(x);P.limpios=ruta.concat([b]);P.pos=b;P.hoy=2;P.rac=9;const otros=E.filter(e=>e[1]===b&&e[2]!==1).map(e=>e[0]);
          const al=CAMP.alcanzables().map(x=>[x.n.id,!!x.atras,!!x.atajo]);return {a,b,al,otros,ab:!!M.ab,g:!!M.g,rac:P.rac}})()""")
        chk('el mapa de la campaña trae su atajo',not r.get('sin') and r['g'],r)
        chk('parado en la casilla a la que llegaste por el atajo, ahora sí se puede regresar por él',[r['a'],True,False] in r['al'],r)
        chk('…y a la casilla de junto que no has pisado no se entra por atrás (sigue igual)',not any(x[0] in r['otros'] and x[1] for x in r['al']),r)
        await ev("CAMP.pintar()");await w(500)
        t=await ev(f"(()=>{{const n=document.querySelector('#camp .nd[data-n=\"{r['a']}\"]');return n&&[n.dataset.a,(n.querySelector('i.atr')||{{}}).textContent]}})()");chk('en el mapa esa casilla dice VOLVER AQUÍ y se puede tocar',t==['ir','VOLVER AQUÍ'],t)   # hasta la v0.99.208 decía REGRESAR, igual que el botón rojo
        t=await ev(f"(async()=>{{await CAMP.irA('{r['a']}');const P=CAMP.P;return [P.pos,P.rac,!!CAMP.C,CAMP.fase,CAMP.alcanzables().filter(x=>x.n.id==='{r['b']}').map(x=>[!!x.atajo,!!x.atras])]}})()")
        chk('regresar por el atajo cuesta su parada (1 ración), sin pelea, y desde ahí el atajo sigue abierto',t[0]==r['a'] and t[1]==r['rac']-1 and t[2] is False and t[3]=='mapa' and t[4]==[[True,False]],t)
        t=await ev(f"(async()=>{{await CAMP.irA('{r['b']}');return [CAMP.P.pos,!!CAMP.C,CAMP.fase]}})()");chk('volver a tomarlo ya no trae emboscada: la casilla está limpia y se cruza',t==[r['b'],False,'mapa'],t)
        # ---------- 1. el pacto ----------
        await ev("CAMP.T.pactos=1;CAMP.pacOfrece('eco','legion');CAMP.pintar()");await w(600)
        t=await ev("""(()=>{const q=document.querySelector('#camp .cModal .pacFr'),i=document.querySelector('#camp .cModal .img'),p=document.querySelector('#camp .cModal .caja>p'),c=document.querySelector('#camp .cModal .caja').getBoundingClientRect(),r=i.getBoundingClientRect();
          const rgb=s=>s.match(/\\d+/g).slice(0,3).map(Number),lum=c=>{const [r,g,b]=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*r+.7152*g+.0722*b},A=lum(rgb(getComputedStyle(q).color)),B=lum([224,211,180]);
          return {tx:q.textContent,con:+((Math.max(A,B)+.05)/(Math.min(A,B)+.05)).toFixed(2),cls:i.className,rel:+(r.width/r.height).toFixed(2),img:i.style.backgroundImage,cabe:c.top>=0&&c.bottom<=innerHeight,tit:document.querySelector('#camp .cModal h2').textContent}})()""")
        chk('el pacto de Legión: la frase del demonio se lee sobre el papel (contraste de 4.5 o más)',t['tx']=='«Esto ya lo hicimos, tú y yo. Antes eras más valiente.»' and t['con']>=4.5 and t['tit']=='LEGIÓN',t)
        chk('…y su retrato sale entero, como foto de 4:3, no en la tira ancha que le cortaba la cabeza',' ret' in t['cls'] and 1.28<=t['rel']<=1.38 and 'z-espejo' in t['img'] and t['cabe'],t)
        await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(300)
        for dem,pac in (('mammon','hambrienta'),('notario','sinnombre'),('abaddon','ceniza'),('azazel','susurro')):
            await ev(f"CAMP.pacOfrece('{pac}','{dem}');CAMP.pintar()");await w(350)
            t=await ev("(()=>{const i=document.querySelector('#camp .cModal .img'),r=i.getBoundingClientRect(),c=document.querySelector('#camp .cModal .caja').getBoundingClientRect();return [i.className.includes(' ret'),+(r.width/r.height).toFixed(2),c.top>=0&&c.bottom<=innerHeight]})()")
            chk(f'los otros demonios igual: {dem}',t[0] and 1.28<=t[1]<=1.38 and t[2],t);await ev("(document.querySelector('#camp .cModal [data-a=okm]')||document.querySelector('#camp .cModal [data-i=\"-1\"]')||{click(){}}).click()");await w(250);await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(150)
        # ---------- 4. «esto se sale» (01:57): el pie del mapa de noche, con el demonio abierto y sin raciones ----------
        for W,H in ((1280,720),(1050,700),(1920,1080)):
            await g.set_viewport_size(dict(width=W,height=H));await w(250)
            await ev("(()=>{const P=CAMP.P;P.hoy=9;P.rac=0;P.mapa.N.filter(n=>n.rem).slice(0,2).forEach(n=>{if(!P.limpios.includes(n.id))P.limpios.push(n.id)});CAMP.pintar()})()");await w(400)
            t=await ev("(()=>{const p=document.querySelector('#camp .cPie'),L=[...p.children].filter(e=>e.getBoundingClientRect().width>2).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.trim().slice(0,18),Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom),e.scrollWidth>e.clientWidth+1]});return {tx:L.map(x=>x[0]),fuera:L.filter(x=>x[2]>innerWidth+1||x[4]>innerHeight+1).length,corta:L.filter(x=>x[5]).length,enc:L.filter((x,i)=>L.some((y,j)=>j<i&&x[1]<y[2]-1&&x[2]>y[1]+1&&x[3]<y[4]-1&&x[4]>y[3]+1)).length}})()")
            chk(f'el pie del mapa a {W}x{H}, de noche, con el demonio abierto y sin raciones: ningún letrero se corta, se encima ni se sale',t['fuera']==0 and t['corta']==0 and t['enc']==0 and any('NOCHE' in x for x in t['tx']) and any('DEMONIO ABIERTO' in x for x in t['tx']) and any('Sin raciones' in x for x in t['tx']),t)
        await g.set_viewport_size(dict(width=1280,height=720));await ev("CAMP.P.hoy=2;CAMP.P.rac=9;CAMP.pintar()");await w(300)
        # los eventos con dibujo ancho siguen en su tira
        t=await ev("(()=>{CAMP.modal={t:'PRUEBA',img:'e-lanzamiento.jpg',x:'x'};CAMP.pintar();const i=document.querySelector('#camp .cModal .img'),r=i.getBoundingClientRect();const o=[i.className.includes(' ret'),r.width/r.height>2.5];CAMP.modal=null;CAMP.pintar();return o})()")
        chk('los eventos de dibujo ancho siguen con su tira de siempre',t==[False,True],t)
        chk('sin errores de la página',E==[],E[:3])
        await b.close()
    print('TOTAL',OK,'bien,',MAL,'mal')
asyncio.run(main())
