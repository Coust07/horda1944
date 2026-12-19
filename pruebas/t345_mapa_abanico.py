# t345 · v0.99.16 · MAPA EN ABANICO: 4 caminos que salen de la puerta, desvíos, callejones, cruces y atajo; el demonio se abre con 2 remates limpios;
# al empezar el día se puede salir otra vez desde la puerta; el mundo se recorre en las dos direcciones y VER TODO lo encoge entero.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:800])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false")
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("({ab:CAMP.T.abanico,m:!!CAMP.P.mapa.ab,g:!!CAMP.P.mapa.g})");chk('con ?prueba el mapa sigue siendo el gordo de columnas',not r['ab'] and not r['m'] and r['g'],r)
        NV='http://localhost:8766/index.html?nueva'
        await abre(NV)
        r=await ev("({ab:CAMP.T.abanico,se:CAMP.T.sellos,m:!!CAMP.P.mapa.ab,g:!!CAMP.P.mapa.g})");chk('base nueva: abanico prendido, el demonio pide 2 caminos',r['ab'] and r['se']==2 and r['m'] and r['g'],r)
        # --- 80 mapas: la forma del grafo
        r=await ev("""(()=>{const out=[];for(let i=0;i<80;i++){const M=CAMP.genMapaAb(1+i%5),N=M.N,E=M.E,by={};N.forEach(n=>by[n.id]=n);const mal=[];
          E.forEach(e=>{const a=by[e[0]],b=by[e[1]];if(!a||!b)mal.push('arista rota');else if(e[1]!=='jefe'&&b.c!==a.c+(e[2]===1?2:1))mal.push('salto '+a.c+'>'+b.c)});
          N.forEach(n=>{if(n.id!=='ini'&&!E.some(e=>e[1]===n.id))mal.push('sin entrada');if(n.t!=='jefe'&&!n.cj&&!E.some(e=>e[0]===n.id))mal.push('sin salida')});
          const pos={};N.forEach(n=>{if(n.sl!=null){const k=n.sl+'|'+n.c;if(pos[k])mal.push('encimados');pos[k]=1}});
          const rem=N.filter(n=>n.rem),sal=E.filter(e=>e[0]==='ini').length,cru=E.filter(e=>e[2]!==1&&e[1]!=='jefe'&&e[0]!=='ini'&&by[e[0]].b!==by[e[1]].b).length;
          out.push({n:N.length,mal,rem:rem.length,remJ:rem.every(n=>E.some(e=>e[0]===n.id&&e[1]==='jefe')),remT:rem.every(n=>['guarida','rescate','elite'].includes(n.t)),remC:rem.map(n=>n.c),sal,cru,at:E.filter(e=>e[2]===1).length,cj:N.filter(n=>n.cj).length,
            lados:N.filter(n=>n.sl!=null&&![10,7,4,1].includes(n.sl)).length,ramasCon:new Set(N.filter(n=>n.sl!=null&&![10,7,4,1].includes(n.sl)).map(n=>n.b)).size,
            pel:N.filter(n=>['combate','elite','rescate','guarida'].includes(n.t)).length,noPel:N.filter(n=>['evento','sumin','socorro','alijo','refugio'].includes(n.t)).length,S:M.S.length,cjT:N.filter(n=>n.cj).every(n=>['alijo','refugio','sumin'].includes(n.t))})}
          return {mal:out.flatMap(o=>o.mal).slice(0,8),nmin:Math.min(...out.map(o=>o.n)),nmax:Math.max(...out.map(o=>o.n)),rem:out.every(o=>o.rem===4&&o.remJ&&o.remT),remC:out.every(o=>o.remC.slice().sort().join()==='5,5,6,6'),sal:out.every(o=>o.sal===4),
            cru:out.every(o=>o.cru===2),at:out.every(o=>o.at===1),cj:[Math.min(...out.map(o=>o.cj)),Math.max(...out.map(o=>o.cj))],lados:Math.min(...out.map(o=>o.lados)),ramas:out.every(o=>o.ramasCon===4),
            pel:out.reduce((t,o)=>t+o.pel,0)/out.length,noPel:out.reduce((t,o)=>t+o.noPel,0)/out.length,S:out.every(o=>o.S>=1&&o.S<=3),cjT:out.every(o=>o.cjT)}})()""")
        chk('80 mapas: ninguna arista rota, todo se alcanza, nadie encimado',not r['mal'],r)
        chk('de la puerta salen 4 caminos, de 5 o 6 casillas, y cada uno acaba en un remate (guarida, rescate o élite) pegado al demonio',r['sal'] and r['rem'] and r['remC'],r)
        chk('siempre hay 2 cruces entre caminos vecinos y 1 atajo peligroso',r['cru'] and r['at'],r)
        chk('todos los caminos tienen desvío o callejón; los callejones acaban en premio',r['ramas'] and r['lados']>=5 and r['cj'][0]>=1 and r['cjT'],r)
        chk('entre 28 y 36 casillas; más de la tercera parte no es pelea',28<=r['nmin'] and r['nmax']<=36 and r['noPel']>=11 and r['pel']<=18,r)
        chk('hay de 1 a 3 caminos ocultos',r['S'],r)
        # --- la forma dibujada: puerta abajo al centro, demonio arriba al centro, todo dentro del mundo y sin casillas pegadas
        r=await ev("""(()=>{let dmin=1e9,fuera=0,arr=0;const P=CAMP.P,g0=P.mapa;for(let i=0;i<60;i++){P.mapa=CAMP.genMapaAb(1);const N=P.mapa.N.concat(P.mapa.S.map(s=>s.n)),pt=N.map(n=>CAMP.mxy(n));
           pt.forEach(p=>{if(p[0]<4||p[0]>96||p[1]<5||p[1]>96)fuera++});for(let a=0;a<pt.length;a++)for(let b=a+1;b<pt.length;b++){const d=Math.hypot((pt[a][0]-pt[b][0])*1.5,(pt[a][1]-pt[b][1])*.72);if(d<dmin)dmin=d}
           const j=CAMP.mxy(N.find(n=>n.t==='jefe')),ini=CAMP.mxy(N.find(n=>n.t==='ini'));if(!(Math.abs(j[0]-50)<1&&j[1]<15&&Math.abs(ini[0]-50)<1&&ini[1]>88))arr++;
           const xs=pt.map(p=>p[0]),ys=pt.map(p=>p[1]);if(!(Math.min(...xs)<25&&Math.max(...xs)>75&&Math.min(...ys)<15))arr++}
          P.mapa=g0;return {dmin,fuera,arr}})()""")
        chk('la puerta queda abajo al centro, el demonio arriba al centro y los caminos se abren a los dos lados',r['arr']==0,r)
        chk('todo cabe dentro del mundo y ninguna casilla queda encima de otra (≥ 6 de separación)',r['fuera']==0 and r['dmin']>=6,r)
        # --- el demonio cerrado y la puerta
        r=await ev("""(()=>{const P=CAMP.P,M=P.mapa,E=M.E,rem=M.N.filter(n=>n.rem),ruta=id=>{const L=[];let x=id;while(x!=='ini'){L.unshift(x);x=E.find(e=>e[1]===x&&e[2]!==1)[0]}return L},o={};
          P.fuera=true;P.hoy=2;const r0=ruta(rem[0].id);P.limpios=r0.slice();P.pos=rem[0].id;o.uno={n:CAMP.remN(),cerr:CAMP.jefeCerrado(),al:CAMP.alcanzables().map(a=>a.n.t)};
          P.limpios=r0.concat(ruta(rem[1].id));P.pos=rem[1].id;o.dos={n:CAMP.remN(),cerr:CAMP.jefeCerrado(),al:CAMP.alcanzables().filter(a=>!a.atras).map(a=>a.n.t)};
          P.pos=rem[0].id;o.otro=CAMP.alcanzables().some(a=>a.n.t==='jefe');
          P.hoy=1;o.pu1=CAMP.alcanzables().some(a=>a.puerta);P.hoy=0;const al=CAMP.alcanzables();o.pu0=al.filter(a=>a.puerta).length;const rac=P.rac;return CAMP.irA('ini'),o.tras={pos:P.pos,hoy:P.hoy,rac:P.rac===rac,pu:CAMP.alcanzables().some(a=>a.puerta),sal:CAMP.alcanzables().length},o})()""")
        chk('con 1 camino limpio el demonio no es destino',r['uno']['n']==1 and r['uno']['cerr'] and 'jefe' not in r['uno']['al'],r)
        chk('con 2 se abre, desde cualquiera de los remates limpios',r['dos']['n']==2 and not r['dos']['cerr'] and r['dos']['al']==['jefe'] and r['otro'],r)
        chk('la puerta solo se ofrece al empezar el día',r['pu0']==1 and not r['pu1'],r)
        chk('salir desde la puerta no gasta parada ni ración y te deja en la puerta con los 4 caminos',r['tras']['pos']=='ini' and r['tras']['hoy']==0 and r['tras']['rac'] and not r['tras']['pu'] and r['tras']['sal']==4,r)
        # --- el aviso y la ficha de caminos limpios
        await abre(NV)
        r=await ev("""(async()=>{const P=CAMP.P,M=P.mapa,rem=M.N.filter(n=>n.rem),o={};CAMP.salir();await new Promise(r=>setTimeout(r,600));o.chip0=(document.querySelector('.cPie')||{}).textContent||'';o.cerr=!!document.querySelector('.nd.jf.cerr');
          CAMP.llegar(rem[0]);o.av1=CAMP.MAPA.remAv&&CAMP.MAPA.remAv.n;o.st=P.stats.remates;CAMP.llegar(rem[0]);o.st2=P.stats.remates;CAMP.pintar();await new Promise(r=>setTimeout(r,300));o.rot=(document.querySelector('.cRemD')||{}).textContent||'';o.chip1=document.querySelector('.cPie').textContent;
          CAMP.llegar(rem[1]);CAMP.pintar();await new Promise(r=>setTimeout(r,300));o.rot2=(document.querySelector('.cRemD')||{}).textContent||'';o.chip2=document.querySelector('.cPie').textContent;o.cerr2=!!document.querySelector('.nd.jf.cerr');o.marca=document.querySelectorAll('.nd.rem').length;return o})()""")
        chk('el pie dice CAMINOS LIMPIOS 0/2 y el demonio se ve cerrado','0/2' in r['chip0'] and 'CAMINOS' in r['chip0'] and r['cerr'],r)
        chk('al limpiar un remate sale el letrero 1/2 y cuenta una sola vez',r['av1']==1 and r['st']==1 and r['st2']==1 and '1/2' in r['rot'] and '1/2' in r['chip1'],r)
        chk('con el segundo: «el camino al demonio está abierto»','abierto' in r['rot2'] and 'DEMONIO ABIERTO' in r['chip2'] and not r['cerr2'],r)
        r=await ev("""(async()=>{const P=CAMP.P,M=P.mapa,rem=M.N.filter(n=>n.rem);P.pos=rem[0].id;P.hoy=0;CAMP.pintar();await new Promise(r=>setTimeout(r,300));const b=document.querySelector('.cPie [data-a=ir][data-id=ini]'),o={hay:!!b};
          if(b)b.click();await new Promise(r=>setTimeout(r,500));o.pos=P.pos;o.hoy=P.hoy;o.ya=!!document.querySelector('.cPie [data-a=ir][data-id=ini]');return o})()""")
        chk('amaneciendo lejos, el pie trae el botón SALIR DESDE LA PUERTA y funciona',r['hay'] and r['pos']=='ini' and r['hoy']==0 and not r['ya'],r)
        # --- el mundo en dos direcciones y VER TODO
        await abre(NV)
        r=await ev("""(async()=>{CAMP.T.niebla=0;CAMP.salir();await new Promise(r=>setTimeout(r,900));const S=document.querySelector('.cMapS'),W=document.querySelector('.cMapW'),o={ab:!!document.querySelector('.cMapa.ab'),ww:W.clientWidth,wh:W.clientHeight,vw:S.clientWidth,vh:S.clientHeight,sx:S.scrollLeft,sy:S.scrollTop};
          const ini=document.querySelector('.nd.aqui').getBoundingClientRect(),sr=S.getBoundingClientRect();o.puertaVisible=ini.top>sr.top&&ini.bottom<sr.bottom+4&&Math.abs((ini.left+ini.right)/2-(sr.left+sr.right)/2)<sr.width*.2;
          S.scrollTop=0;S.scrollLeft=0;await new Promise(r=>setTimeout(r,200));o.mueve=[S.scrollLeft,S.scrollTop];
          document.querySelector('[data-a=mapaLejos]').click();await new Promise(r=>setTimeout(r,700));const W2=document.querySelector('.cMapW'),S2=document.querySelector('.cMapS'),a=W2.getBoundingClientRect(),b2=S2.getBoundingClientRect();
          o.cabe=a.left>=b2.left-1&&a.right<=b2.right+1&&a.top>=b2.top-1&&a.bottom<=b2.bottom+1;o.lejos=CAMP.MAPA.lejos;
          S2.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true,clientX:a.left+a.width*.2,clientY:a.top+a.height*.25}));await new Promise(r=>setTimeout(r,700));const S3=document.querySelector('.cMapS');o.acerca={lejos:CAMP.MAPA.lejos,sx:S3.scrollLeft,sy:S3.scrollTop};return o})()""")
        chk('el mundo es más ancho y más alto que la pantalla',r['ab'] and r['ww']>r['vw']*1.5 and r['wh']>r['vh']*1.6,r)
        chk('al salir, la puerta queda a la vista abajo al centro',r['puertaVisible'] and r['sy']>100,r)
        chk('se puede recorrer hacia arriba y a los lados',r['mueve']==[0,0],r)
        chk('VER TODO encoge el mapa entero dentro de la pantalla',r['lejos'] and r['cabe'],r)
        chk('tocar un lugar acerca justo ahí (arriba a la izquierda)',not r['acerca']['lejos'] and r['acerca']['sx']<r['ww']*.15 and r['acerca']['sy']<r['wh']*.2,r)
        # --- un mapa de antes (de columnas) se sigue viendo igual
        r=await ev("""(()=>{const P=CAMP.P;P.mapa=CAMP.genMapaG(1);P.pos='ini';P.limpios=[];const N=P.mapa.N,xs=[1,3,6].map(c=>CAMP.mxy(N.find(n=>n.c===c))[0]);return {ab:!!P.mapa.ab,xs,cerr:CAMP.jefeCerrado(),pu:CAMP.alcanzables().some(a=>a.puerta)}})()""")
        chk('una partida guardada con el mapa anterior lo conserva: columnas, sin candado ni puerta',not r['ab'] and r['xs'][0]<r['xs'][1]<r['xs'][2] and not r['cerr'] and not r['pu'],r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
