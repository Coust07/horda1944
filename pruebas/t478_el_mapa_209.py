# t478 · v0.99.209 · EL MAPA DE LA CAMPAÑA. Raúl (30-dic 06:22): «Ahora el mapa de cuando salen»; vio las imágenes de HOY / QUEDARÍA y dijo «dale».
# 1 sus dibujos llenan la carta sin tapar casillas ni caminos · 2 la hoja se ve acostada y todo se puede tocar igual · 3 el pelotón camina de una casilla a otra y luego pasa lo de siempre
# 4 los letreros: AL BÚNKER / VOLVER AQUÍ y la barra en un renglón · 5 la carta terminada abre completa. No cambia ninguna regla.
# t478.py [puerto] [partes]   (partes: 1,2,3… ; sin nada, todas)
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;QUE=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
AQ=os.path.dirname(os.path.abspath(__file__));RZ=os.environ.get('RAIZ',AQ+'/..');OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
C1="document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;CAMP.T.rama=0;CAMP.abrir();0"
AZ="s=>{let q=s;Math.random=()=>(q=q*16807%2147483647)/2147483647}"
# limpia cam caminos completos y med casillas del que sigue
AV="""([cam,med])=>{const P=CAMP.P,M=P.mapa,L=['ini'];const N=id=>M.N.find(n=>n.id===id);const sig=(id,b)=>M.E.filter(e=>e[0]===id).map(e=>N(e[1])).filter(n=>n&&(b==null||n.b===b));
 const hasta=(b,k)=>{let q='ini',i=0;for(;i<k;i++){const s=sig(q,b).filter(n=>n.t!=='jefe'&&!L.includes(n.id));if(!s.length)break;q=s[0].id;L.push(q)}return q};
 let u='ini';for(let b=0;b<cam;b++)u=hasta(b,9);if(med)u=hasta(cam,med);P.limpios=[...new Set(L)];P.pos=u;P.hoy=1;P.dia=3+cam*2;P.fuera=true;try{CAMP.nieblaIni()}catch(e){}CAMP.pintar();return {L,u,t:L.map(i=>(N(i)||{}).t)}}"""
RU="(()=>{const P=CAMP.P,s=CAMP.sold('Eddie Russo','practicante','D');s.ini=1;s.sx='h';P.plantel.push(s);P.van.push(s.id);CAMP.pintar();return s.id})()"
async def abre(b,idioma='es',w_=1280,h_=720,dp=1,sal=True,sem=4711,**k):
    c=await b.new_context(viewport=dict(width=w_,height=h_),device_scale_factor=dp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s')}catch(e){}"%idioma);return c,g,E
async def entra(g,sem=4711,sal=True,esp=4200):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);await g.evaluate(AZ,sem);await g.evaluate(C1);await g.wait_for_timeout(700)
    if sal: await g.click('[data-a=salir]');await g.wait_for_timeout(esp)
async def quieto(g,t=9000):   # hasta que nadie camine
    for _ in range(int(t/100)):
        if await g.evaluate("!CAMP.MAPA.anda"):return True
        await g.wait_for_timeout(100)
    return False
PTO="id=>{const M=CAMP.MAPA,p=CAMP.mxy(CAMP.P.mapa.N.find(n=>n.id===id)),q=CAMP.aPantalla(p[0]/100*M.ww,p[1]/100*M.wh);return [q[0],q[1]]}"
async def p1(b):
    s=open(RZ+'/campana.js',encoding='utf8').read();ix=open(RZ+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.209 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=209)
    chk('están los dibujos del pelotón (compu y celular) y su archivo se carga antes que la campaña',all(os.path.exists(RZ+'/'+f) for f in ('peloton-mapa.js','fx/mapa/tropa.webp','fx/mapa/tropa-m.webp')) and 0<ix.index('src="peloton-mapa.js"')<ix.index('src="campana.js"'))
    from PIL import Image
    im=Image.open(RZ+'/fx/mapa/tropa.webp');J=json.loads(re.search(r'/\*PIEZAS\*/(\{.*?\})/\*FIN\*/',open(RZ+'/peloton-mapa.js',encoding='utf8').read()).group(1))
    chk('son los cuatro, de tres piezas cada uno, y ninguna se sale de su hoja',list(J)==['miller','sanchez','viejo','russo'] and all(p[n][0]+p[n][2]<=im.width and p[n][1]+p[n][3]<=im.height for p in J.values() for n in 'cid'),[im.size,J])
    chk('las hojas son sin pérdida (webp VP8L)',all(b'VP8L' in open(RZ+'/fx/mapa/'+f,'rb').read(64) for f in ('tropa.webp','tropa-m.webp')))
async def p2(b):
    c,g,E=await abre(b);await entra(g);ev=g.evaluate
    # 60 mapas al azar (12 de cada uno): nada encima de casillas, caminos, nombres ni la rosa; y sí hay dibujos entre los caminos
    r=await ev("""()=>{const o={n:0,tapa:[],cam:[],rot:[],rosa:[],pies:[],sal:[],dentro:[],tot:[],igual:0,rotMal:[],rosaMal:[],sitMal:[]},P=CAMP.P,m0=P.mapa,SL={montes:[.9,.6,.28],lomas:[.88,.62,.2],pinos:[.78,.74,.4]};
      for(let i=0;i<60;i++){const nn=1+i%5;P.mapa=CAMP.genMapa(nn);P.mapa.n=nn;const Z=CAMP.relPiezas(),G=CAMP.relLugares(),Q=CAMP.relOcupa(),id=nn+'/'+P.mapa.sem;o.n++;o.tot.push(Z.L.length);
        const en=(p,x,y,f)=>{const S=SL[p.t]||[.86,.8,.48];if(y>p.by||y<p.by-p.h)return false;const j=Math.min(2,Math.floor((p.by-y)/p.h*3));return Math.abs(x-p.x)<p.w*S[j]/2*(f||1)};
        Z.L.forEach(p=>{Q.caj.forEach(c=>{const x=(c.x0+c.x1)/2,y=c.y0+3.7;for(const [dx,dy] of [[0,0],[-2.6,1],[2.6,1],[0,-2.4],[0,3.6],[-2,3.6],[2,3.6]])if(en(p,x+dx,y+dy))o.tapa.push([id,c.n.id,p.t])});
          Q.cam.forEach(q=>{if(en(p,q[0],q[1]))o.cam.push([id,p.t])});Object.values(G.rot).forEach(q=>{if(en(p,q.x,q.y)||en(p,q.x-1.2,q.y+.6)||en(p,q.x+1.2,q.y+.6))o.rot.push([id,p.t])});
          for(let a=0;a<6.28;a+=.4)if(en(p,G.rosa.x+Math.cos(a)*5.2,G.rosa.y+Math.sin(a)*5.2)){o.rosa.push([id,p.t]);break}
          if(p.x<-3||p.x>153||p.by<0||p.by>80)o.sal.push([id,p.t,p.x,p.by])});
        o.dentro.push(Z.L.filter(p=>Math.hypot((p.x-75)/69,(p.by-66.6)/57)<.95).length);
        Object.values(G.rot).forEach(q=>{if(q.x0<1||q.x1>149||q.y0<.5||q.y1>71.5)o.rotMal.push([id,'fuera']);Q.caj.forEach(c=>{const x=(c.x0+c.x1)/2,y=c.y0+3.7;if(x>q.x0&&x<q.x1&&y>q.y0&&y<q.y1)o.rotMal.push([id,c.n.id])})});
        Q.caj.forEach(c=>{const x=(c.x0+c.x1)/2,y=c.y0+3.7;if(Math.hypot(x-G.rosa.x,y-G.rosa.y)<7)o.rosaMal.push([id,c.n.id])});
        P.mapa.N.forEach(n=>[1,2,3,4].forEach(k=>{const s=CAMP.tropaSitio(n,k);if(s.x<4||s.x>146||s.y<4||s.y>72)o.sitMal.push([id,n.id,k,s.x,s.y])}));
        // al encontrar un camino oculto no se mueve nada
        const a=JSON.stringify(Z.L.map(p=>[p.t,Math.round(p.x*10),Math.round(p.by*10)]));(P.mapa.S||[]).forEach(s=>{s.v=1;P.mapa.N.push(s.n);P.mapa.E.push([s.a,s.n.id,2],[s.n.id,s.b,2])});P.mapa.sem+=0;CAMP.relPiezas.borra&&CAMP.relPiezas.borra();const m=P.mapa,sem=m.sem;m.sem=sem+1;CAMP.relPiezas();m.sem=sem;const b=JSON.stringify(CAMP.relPiezas().L.map(p=>[p.t,Math.round(p.x*10),Math.round(p.by*10)]));if(a===b)o.igual++}
      P.mapa=m0;return o}""")
    chk('60 mapas (12 de cada nivel): ningún dibujo tapa una casilla ni su nombre',r['n']==60 and not r['tapa'],r['tapa'][:6]);chk('ninguno se para encima de un camino',not r['cam'],[len(r['cam']),r['cam'][:6]]);chk('ni de los nombres de los que cayeron, ni de la rosa de los vientos',not r['rot'] and not r['rosa'],[r['rot'][:4],r['rosa'][:4]])
    d=r['dentro'];chk('hay dibujos entre los caminos: %d en promedio, el más vacío con %d (antes salían de 0 a 3)'%(sum(d)/len(d),min(d)),sum(d)/len(d)>=26 and min(d)>=14,d);chk('y la hoja completa trae %d en promedio'%(sum(r['tot'])/60),sum(r['tot'])/60>=90,r['tot'])
    chk('ninguno queda fuera del papel',not r['sal'],r['sal'][:5]);chk('los nombres caben en el papel y no caen sobre otra casilla',not r['rotMal'],r['rotMal'][:6]);chk('la rosa de los vientos nunca cae sobre una casilla',not r['rosaMal'],r['rosaMal'][:6])
    chk('al encontrar un camino oculto los dibujos no se mueven de lugar',r['igual']==60,r['igual']);chk('siempre hay dónde se pare el pelotón, sea de 1 o de 4',not r['sitMal'],r['sitMal'][:6]);chk('sin errores de página',not E,E);await c.close()
async def p3(b):
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout
    # la cuenta de «dónde cae en la pantalla» contra lo que de verdad pinta el navegador
    MIDE="""()=>{const W=document.querySelector('.cMapW'),M=CAMP.MAPA,o=[];for(const [x,y] of [[10,20],[50,50],[88,30],[35,80],[62,92],[50,9.5],[5,85],[95,60]]){const e=document.createElement('i');e.style.cssText=`position:absolute;left:${x}%;top:${y}%;width:2px;height:2px;margin:-1px 0 0 -1px`;W.appendChild(e);const r=e.getBoundingClientRect();e.remove();const q=CAMP.aPantalla(x/100*M.ww,y/100*M.wh),v=CAMP.aMundo(q[0],q[1]);o.push([Math.hypot(r.left+r.width/2-q[0],r.top+r.height/2-q[1]),Math.hypot(v[0]-x/100*M.ww,v[1]-y/100*M.wh)])}return [Math.max(...o.map(q=>q[0])),Math.max(...o.map(q=>q[1]))]}"""
    r=await ev(MIDE);chk('acostada: la cuenta y el navegador coinciden (%.2f px) y de ida y vuelta no se pierde nada'%r[0],r[0]<1.5 and r[1]<.5,r)
    await ev("()=>{const S=document.querySelector('.cMapS');S.scrollLeft=300;S.scrollTop=200;0}");await w(300);r=await ev(MIDE);chk('también después de recorrerla',r[0]<1.5 and r[1]<.5,r)
    await g.click('[data-a=mapaLejos]');await w(900);r=await ev(MIDE);chk('y en VER TODO',r[0]<1.5 and r[1]<.5,r)
    # tocar un lugar en VER TODO acerca ahí
    MAL0=[]
    for id_ in await ev("CAMP.P.mapa.N.filter((n,i)=>i%6===2).map(n=>n.id)"):
        if not await ev("CAMP.MAPA.lejos"): await g.click('[data-a=mapaLejos]');await w(500)
        q=await ev(PTO,id_);await g.mouse.click(*q);await w(500);d=await ev("([id])=>{const c=document.querySelector('.cMapa').getBoundingClientRect(),q=(%s)(id);return {lejos:CAMP.MAPA.lejos,x:(q[0]-c.left)/c.width,y:(q[1]-c.top)/c.height}}"%PTO,[id_])
        if d['lejos'] or not(.25<d['x']<.75 and .1<d['y']<.95): MAL0.append([id_,d])
    chk('en VER TODO, al tocar una casilla se acerca a esa casilla',not MAL0,MAL0)
    # todas las casillas se pueden traer a la vista y tocar, en los cinco mapas
    for nn in (1,2,3,4,5):
        await ev("n=>{const P=CAMP.P;P.mapa=CAMP.genMapa(n);P.mapa.n=n;P.pos='ini';P.limpios=[];P.frente=n;CAMP.MAPA.lejos=false;CAMP.nieblaIni();CAMP.pintar();0}",nn);await w(500);await quieto(g)
        r=await ev("""()=>{const P=CAMP.P,M=CAMP.MAPA,S=document.querySelector('.cMapS'),c=S.parentNode.getBoundingClientRect(),u=M.u,o=[];P.mapa.N.forEach(n=>{const p=CAMP.mxy(n);S.scrollLeft=p[0]/100*M.ww+M.mg-S.clientWidth/2;S.scrollTop=p[1]/100*M.wh-S.clientHeight*.53;const q=CAMP.aPantalla(p[0]/100*M.ww,p[1]/100*M.wh);if(q[0]<c.left+4*u||q[0]>c.right-4*u||q[1]<c.top+2.2*u||q[1]>c.bottom-2.5*u)o.push([n.id,Math.round((q[0]-c.left)/u),Math.round((q[1]-c.top)/u),Math.round(c.width/u),Math.round(c.height/u)])});return o}""")
        chk('mapa %d: todas las casillas se pueden traer a la vista'%nn,not r,r)
    # lo que se toca es la casilla que se ve
    r=await ev("""async()=>{const P=CAMP.P,o=[];P.miradas=2;for(let k=0;k<6;k++){P.mapa=CAMP.genMapa(1);P.mapa.n=1;P.pos='ini';P.limpios=[];CAMP.nieblaIni();CAMP.pintar();await new Promise(q=>setTimeout(q,60));for(const e of document.querySelectorAll('.nd.alc')){const id=e.dataset.n,q=(%s)(id),h=document.elementFromPoint(q[0],q[1]),n=h&&h.closest('.nd');o.push([k,id,n&&n.dataset.n])}}return o}"""%PTO)
    chk('en 6 mapas, tocar cualquiera de las casillas a tu alcance le pega a esa casilla (%d)'%len(r),len(r)>=20 and all(a[1]==a[2] for a in r),[a for a in r if a[1]!=a[2]]);chk('sin errores de página',not E,E);await c.close()
async def p4(b):
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
    r=await ev("({q:CAMP.tropaQuien(),van:CAMP.P.van.length,cv:!!document.querySelector('.cTropa')})");chk('al salir van Miller, Sánchez y El Viejo',r=={'q':['miller','sanchez','viejo'],'van':2,'cv':True},r)
    s=await ev("(()=>{const M=CAMP.MAPA,s=CAMP.tropaSitio(CAMP.P.mapa.N.find(n=>n.id===CAMP.P.pos),3);return [Math.abs(M.tr.x-s.x*M.ww/150),Math.abs(M.tr.y-s.y*M.wh/72),M.tr.t]})()");chk('se quedan parados junto a la puerta',s[0]<1 and s[1]<1 and s[2] is None,s)
    n=await ev("(()=>{const c=document.querySelector('.cTropa'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let k=0;for(let i=3;i<d.length;i+=4)if(d[i]>200)k++;return k/(c.width*c.height)})()");chk('y sí se ven dibujados',.12<n<.6,n)
    # a una pelea
    id_=await ev("CAMP.P.mapa.E.filter(e=>e[0]==='ini').map(e=>e[1]).find(i=>CAMP.P.mapa.N.find(n=>n.id===i).t==='combate')");a=await ev("({rac:CAMP.P.rac,hoy:CAMP.P.hoy,pos:CAMP.P.pos})")
    await g.mouse.click(*await ev(PTO,id_));await w(350);pop=await ev("""()=>{const e=document.querySelector('.cMapa>.pop');if(!e)return null;const r=e.getBoundingClientRect(),c=e.parentNode.getBoundingClientRect();let q=e,t=0;while((q=q.parentElement)&&q.id!=='camp')if(getComputedStyle(q).transform!=='none')t++;return {dentro:r.left>=c.left&&r.right<=c.right&&r.top>=c.top&&r.bottom<=c.bottom,t,txt:e.innerText}}""")
    chk('el globo MIRAR / IR A CIEGAS sale derecho y completo',pop and pop['dentro'] and pop['t']==0 and 'MIRAR' in pop['txt'] and 'IR A CIEGAS' in pop['txt'],pop)
    await g.click('.cMapa>.pop [data-a=ir]');await w(260);m=await ev("({f:CAMP.fase,anda:!!CAMP.MAPA.anda,rac:CAMP.P.rac,hoy:CAMP.P.hoy,pos:CAMP.P.pos,pop:getComputedStyle(document.querySelector('.cMapa>.pop')||document.body).display,cl:document.querySelector('.cMapa').className})")
    chk('al escoger, caminan: siguen en el mapa, todavía no se gasta nada y el globo se quita',m['f']=='mapa' and m['anda'] and m['rac']==a['rac'] and m['hoy']==a['hoy'] and m['pos']=='ini' and m['pop']=='none' and 'anda' in m['cl'],m)
    bt=await ev("(()=>{const a=!!CAMP.MAPA.anda,b=document.querySelector('[data-a=regresa]');b.click();return [a,CAMP.fase,CAMP.P.fuera]})()")   # AL BÚNKER a media caminata
    x0=await ev("[CAMP.MAPA.tr.x,CAMP.MAPA.tr.y,CAMP.MAPA.tr.t]");await w(320);x1=await ev("CAMP.MAPA.anda?[CAMP.MAPA.tr.x,CAMP.MAPA.tr.y,CAMP.MAPA.tr.t,CAMP.MAPA.anda.fr,CAMP.MAPA.anda.pasos]:null");chk('avanzan y dan pasos',x1 and abs(x1[0]-x0[0])+abs(x1[1]-x0[1])>20 and x1[2]>x0[2]+.6 and x1[4]%2==0,[x0,x1])
    chk('mientras caminan los botones no hacen nada',bt[0] and bt[1]=='mapa' and bt[2],bt)
    for _ in range(60):
        if await ev("CAMP.fase")=='informe':break
        await w(100)
    m=await ev("({f:CAMP.fase,rac:CAMP.P.rac,hoy:CAMP.P.hoy,pos:CAMP.P.pos,c:CAMP.C&&CAMP.C.nodo})");chk('al llegar pasa lo de siempre: el informe de esa pelea, con una ración y una parada menos',m['f']=='informe' and m['rac']==a['rac']-1 and m['hoy']==a['hoy']+1 and m['c']==id_ and m['pos']=='ini',m)
    paso=await ev("DSON.log.filter(l=>l[0]==='paso').length");chk('se oyeron sus botas (%d pisadas)'%paso,paso>=8,paso)
    # retirada: regresan a donde estaban
    await g.click('[data-a=retirar]');await w(250);await g.click('[data-a=retirar]');await w(700);m=await ev("({f:CAMP.fase,pos:CAMP.P.pos,en:CAMP.MAPA.en,mp:CAMP.MAPA.pos,tr:(()=>{const M=CAMP.MAPA,s=CAMP.tropaSitio(CAMP.P.mapa.N.find(n=>n.id==='ini'),3);return Math.abs(M.tr.x-s.x*M.ww/150)+Math.abs(M.tr.y-s.y*M.wh/72)})()})")
    chk('si se retiran, vuelven a quedar donde estaban',m['f']=='mapa' and m['pos']=='ini' and not m['en'] and m['mp']=='ini' and m['tr']<1,m)
    chk('sin errores de página',not E,E);await c.close()
    # ganar y seguir: ya están ahí, no vuelven a caminar el mismo tramo
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
    await ev("id=>{CAMP.P.miradas=0;const n=CAMP.P.mapa.N.find(n=>n.id===id);n.t='sumin';CAMP.pintar();0}",id_);await w(300);await g.mouse.click(*await ev(PTO,id_));await w(150);k=await ev("!!CAMP.MAPA.anda");await quieto(g);await w(500)
    m=await ev("({f:CAMP.fase,pos:CAMP.P.pos,mod:!!CAMP.modal,lim:CAMP.P.limpios.includes(CAMP.P.pos),anim:!!CAMP.MAPA.anim,paso:!!CAMP.MAPA.paso,en:CAMP.MAPA.en,hue:CAMP.MAPA.hue.length})");chk('a unos suministros: caminan, llegan y ahí se abre lo de siempre, sin caminar dos veces',k and m['pos']==id_ and m['mod'] and m['lim'] and not m['anim'] and not m['paso'] and not m['en'] and m['hue']==1,[k,m])
    # apurarlos con un toque
    await ev("(()=>{CAMP.modal=null;CAMP.pintar()})()");await w(400);r=await ev("({i:CAMP.P.mapa.E.filter(e=>e[0]===CAMP.P.pos).map(e=>e[1])[0]})")
    await ev("id=>{const n=CAMP.P.mapa.N.find(n=>n.id===id);window._t=performance.now();CAMP.tropaAnda(n).then(v=>window._u=[v,performance.now()-window._t]);0}",r['i']);await w(150);d=await ev("CAMP.MAPA.anda.dur");bx=await ev("(()=>{const r=document.querySelector('.cMapa').getBoundingClientRect();return [r.left+r.width*.3,r.top+r.height*.4]})()");await g.mouse.click(*bx);await w(60);pr=await ev("(CAMP.MAPA.anda||{}).pr");await quieto(g);u=await ev("window._u")
    chk('un toque mientras caminan los apura',pr==4 and u and u[0] is True and u[1]<d*.9+400,[pr,d,u]);chk('sin errores de página',not E,E);await c.close()
async def p5(b):
    # con Russo son cuatro; el que se queda en el búnker no sale en el mapa
    c,g,E=await abre(b);await entra(g,sal=False);ev=g.evaluate;w=g.wait_for_timeout;id_=await ev(RU);q=await ev("CAMP.tropaQuien()");await ev("id=>{CAMP.P.van=CAMP.P.van.filter(i=>i!==id);0}",id_);q2=await ev("CAMP.tropaQuien()");await ev("id=>{CAMP.P.van=[id];0}",id_);q3=await ev("CAMP.tropaQuien()")
    chk('con Russo van los cuatro; el que no sale no aparece',q==['miller','sanchez','russo','viejo'] and q2==['miller','sanchez','viejo'] and q3==['sanchez','russo'],[q,q2,q3]);await c.close()
    # sin caminar: por código (los bots), con «menos movimiento», apagado, o si no bajaron los dibujos
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g);r=await ev("(async()=>{const id=CAMP.P.mapa.E.find(e=>e[0]==='ini')[1];const t=performance.now();await CAMP.irA(id);return [CAMP.fase,performance.now()-t,!!CAMP.MAPA.anda]})()");chk('los que mueven la campaña por código (irA) no esperan a nadie',r[0]=='informe' and not r[2],r);await c.close()
    for nom,kw,pre in (('con «menos movimiento»',dict(reduced_motion='reduce'),''),('con T.tropaMapa en 0',{},'CAMP.T.tropaMapa=0'),('si no bajan sus dibujos',{},'NO')):
        c,g,E=await abre(b,**kw)
        if pre=='NO': await c.route('**/fx/mapa/**',lambda r:r.abort())
        await entra(g,sal=False);ev=g.evaluate;w=g.wait_for_timeout
        if pre and pre!='NO': await ev(pre+';0')
        await g.click('[data-a=salir]');await w(3200);await ev("CAMP.P.miradas=0;CAMP.pintar();0");await w(300);id_=await ev("CAMP.P.mapa.E.filter(e=>e[0]==='ini').map(e=>e[1]).find(i=>CAMP.P.mapa.N.find(n=>n.id===i).t==='combate')");await g.mouse.click(*await ev(PTO,id_));await w(350);f=await ev("[CAMP.fase,!!CAMP.MAPA.anda]");chk(nom+' todo pasa al momento, como antes',f==['informe',False] and not E,[f,E]);await c.close()
async def p6(b):
    for idi,TX in (('es',('AL BÚNKER','VOLVER AQUÍ','REGRESAR')),('en',('TO THE BUNKER','BACK HERE','GO BACK'))):
        for W,H in ((1280,720),(1024,768),(844,390)):
            c,g,E=await abre(b,idi,W,H);await entra(g,esp=2500);ev=g.evaluate;w=g.wait_for_timeout;await ev(AV,[1,2]);await w(500);t=await ev("document.querySelector('#camp').innerText");ok1=TX[0] in t and TX[1] in t and TX[2] not in t
            r=await ev("""()=>{const P=CAMP.P;P.dia=29;P.rac=24;P.inf=10;P.amu=['a','b','c'];P.frente=3;P.hoy=6;CAMP.pintar();const t=document.querySelector('#camp .cTop'),k=[...t.children].filter(x=>x.offsetWidth).map(x=>x.getBoundingClientRect());return {der:Math.max(...k.map(q=>q.right)),w:innerWidth,fila:Math.max(...k.map(q=>q.top+q.height/2))-Math.min(...k.map(q=>q.top+q.height/2)),em:t.getBoundingClientRect().height}}""")
            chk('%s %d×%d: «%s» y «%s» ya no se llaman igual, y arriba todo cabe en un renglón aunque vayan muy atrasados'%(idi,W,H,TX[0],TX[1]),ok1 and r['der']<=r['w']+.5 and r['fila']<8 and not E,[ok1,r,E]);await c.close()
async def p7(b):
    # arrastrar: el papel se queda pegado al puntero
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g);bx=await ev("(()=>{const r=document.querySelector('.cMapa').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()");x,y=bx[0]+bx[2]*.35,bx[1]+bx[3]*.35
    a=await ev("p=>CAMP.aMundo(p[0],p[1])",[x,y]);await g.mouse.move(x,y);await g.mouse.down()
    for k in range(1,9): await g.mouse.move(x+18*k,y+12*k)
    d=await ev("p=>CAMP.aMundo(p[0],p[1])",[x+144,y+96]);await g.mouse.up();await w(200);chk('al arrastrar, el papel se queda pegado al puntero (se fue %.1f px)'%((a[0]-d[0])**2+(a[1]-d[1])**2)**.5,((a[0]-d[0])**2+(a[1]-d[1])**2)**.5<4,[a,d]);chk('y no se toma como un toque',await ev("CAMP.fase==='mapa'&&!CAMP.MAPA.sel&&!CAMP.MAPA.anda"));chk('sin errores de página',not E,E);await c.close()
    # la carta terminada
    c,g,E=await abre(b);await entra(g);ev=g.evaluate;w=g.wait_for_timeout
    await ev("(()=>{const P=CAMP.P;P.limpios=P.mapa.N.map(n=>n.id);P.pos='jefe';const b=document.createElement('button');b.dataset.a='carta';document.querySelector('#camp').appendChild(b);b.click();b.remove();0})()");await w(1500);r=await ev("""()=>{const W=document.querySelector('.cMapW').getBoundingClientRect(),c=document.querySelector('.cMapa').getBoundingClientRect(),v=e=>e&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().width>0;return {todo:W.left>=c.left-2&&W.right<=c.right+2&&W.top>=c.top-2&&W.bottom<=c.bottom+2,let:[...document.querySelectorAll('.cMapa .nd>i:not(.ob)')].filter(v).length,tr:!!document.querySelector('.cTropa'),b:[...document.querySelectorAll('.cPie button')].map(b=>b.textContent),mk:!!(CAMP.MAPA.rel&&CAMP.MAPA.rel.ab&&CAMP.MAPA.relMarcas)}}""")
    chk('la carta terminada abre completa, sin letreros de VOLVER AQUÍ, con ACERCAR y VOLVER',r['todo'] and r['let']==0 and not r['tr'] and r['b']==['ACERCAR','VOLVER'] and r['mk'],r)
    await g.click('[data-a=mapaLejos]');await w(700);l=await ev("[CAMP.MAPA.lejos,[...document.querySelectorAll('.cPie button')].map(b=>b.textContent)]");await g.click('[data-a=mapaLejos]');await w(500);l2=await ev("CAMP.MAPA.lejos");await g.click('[data-a=cartaFin]');await w(500);f=await ev("[CAMP.MAPA.carta,CAMP.MAPA.lejos]")
    chk('se acerca, se vuelve a alejar y VOLVER la cierra',l==[False,['VER TODO','VOLVER']] and l2 is True and f==[False,False],[l,l2,f]);chk('sin errores de página',not E,E);await c.close()
    # partidas viejas sin abanico, y con las perillas en cero
    c,g,E=await abre(b);await entra(g,sal=False);ev=g.evaluate;w=g.wait_for_timeout;await ev("(()=>{const P=CAMP.P,a=CAMP.T.abanico;CAMP.T.abanico=0;P.mapa=CAMP.genMapa(1);CAMP.T.abanico=a;CAMP.nieblaIni();CAMP.pintar();0})()");await g.click('[data-a=salir]');await w(2500);r=await ev("({ab:!!CAMP.P.mapa.ab,cl:document.querySelector('.cMapa').className,tr:!!document.querySelector('.cTropa'),nd:document.querySelectorAll('.nd').length})")
    chk('una partida guardada con el mapa viejo (a lo largo) sigue saliendo como antes',not r['ab'] and 'inc' not in r['cl'].split() and not r['tr'] and r['nd']>10 and not E,[r,E]);await c.close()
    c,g,E=await abre(b);await entra(g,sal=False);ev=g.evaluate;w=g.wait_for_timeout;await ev("Object.assign(CAMP.T,{mapaInc:0,mapaLleno:0,tropaMapa:0});0");await g.click('[data-a=salir]');await w(2500);r=await ev("({cl:document.querySelector('.cMapa').className.split(' '),tr:!!document.querySelector('.cTropa'),ab:!!(CAMP.MAPA.rel||{}).ab})");chk('con las tres perillas en 0 el mapa queda plano, como en la 208','inc' not in r['cl'] and not r['tr'] and not r['ab'] and not E,[r,E]);await c.close()
async def p8(b):
    # celular acostado, con el dedo
    c,g,E=await abre(b,'es',844,390,2,has_touch=True,is_mobile=True);R=[];g.on('request',lambda r:R.append(r.url));await entra(g,esp=5000);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
    r=await ev("({lig:document.querySelector('#camp').classList.contains('lig'),q:CAMP.tropaQuien().length,l:MTROPA.listo})");chk('celular: mismo mapa, con las piezas chicas del pelotón',r['lig'] and r['q']==3 and r['l'] and any('tropa-m.webp' in u for u in R) and not any('fx/mapa/tropa.webp' in u for u in R),r)
    await ev("CAMP.P.miradas=0;CAMP.pintar();0");await w(300);id_=await ev("CAMP.P.mapa.E.filter(e=>e[0]==='ini').map(e=>e[1]).find(i=>CAMP.P.mapa.N.find(n=>n.id===i).t==='combate')");await g.touchscreen.tap(*await ev(PTO,id_));await w(300);k=await ev("!!CAMP.MAPA.anda")
    for _ in range(80):
        if await ev("CAMP.fase")=='informe':break
        await w(100)
    chk('celular: con un toque caminan y llegan al informe',k and await ev("CAMP.fase")=='informe' and not E,[k,await ev("CAMP.fase"),E]);await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for i,f in enumerate((p1,p2,p3,p4,p5,p6,p7,p8),1):
            if QUE and i not in QUE:continue
            print('— parte',i,flush=True);await f(b)
        await b.close()
    print('\n%d ok · %d mal'%(len(OK),len(MAL)));[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
