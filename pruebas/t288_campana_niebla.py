# 15-dic · beta 0.16 · EL CAMINO EN NIEBLA: casillas en «???», Explorador (rango = cuántas ve), binoculares (lente = cuánto detalle),
# MIRAR y OTEAR LEJOS, lentes en suministros, mapa largo que se desliza, nubes que se abren por donde caminas y huellas del pelotón.
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
# una campaña nueva cuya primera columna tenga k casillas, ya en el mapa
NUEVA="""window.nueva=(k,o)=>{o=o||{};let X=null;for(let i=0;i<400;i++){CAMP.nueva();const M=CAMP.P.mapa;if(!k)break;X=M.N.find(n=>n.c>=1&&n.c<=4&&M.E.filter(e=>e[0]===n.id).length===k&&M.E.filter(e=>e[0]===n.id).every(e=>CAMP.nodo(e[1]).t!=='jefe'));if(X)break}
 const P=CAMP.P;if(X){P.pos=X.id;P.limpios=[X.id]}if(o.rg)P.expl.rg=o.rg;if(o.binos)P.binos=o.binos;P.mapa.vis={};P.miradas=0;const R=Math.random;if(o.azar!=null)Math.random=()=>o.azar;CAMP.explorar();Math.random=R;CAMP.modal=null;CAMP.salir();return P};
window.sig=()=>CAMP.alcanzables().map(a=>a.n);window.osc=()=>CAMP.P.mapa.N.filter(n=>!CAMP.conoce(n)).length;
window.mas=()=>{const M=CAMP.P.mapa,s=sig(),L=[];s.forEach(x=>M.E.filter(e=>e[0]===x.id).forEach(e=>{const m=CAMP.nodo(e[1]);if(m.t!=='jefe'&&!L.includes(m))L.push(m)}));return L};
window.ve=(k,rg,azar)=>{const P=nueva(k,{rg,azar}),s=sig();return [s.length,P.miradas,s.filter(n=>CAMP.conoce(n)).length,mas().filter(n=>CAMP.conoce(n)&&!s.includes(n)).length,mas().filter(n=>!s.includes(n)).length]};
window.alfa=(sel,x,y)=>{const c=document.querySelector('#camp '+sel),q=c.width/c.clientWidth;return c.getContext('2d').getImageData(Math.round(x*q),Math.round(y*q),1,1).data[3]};
window.pxN=id=>{const e=document.querySelector('#camp .nd[data-n="'+id+'"]'),w=document.querySelector('#camp .cMapW');return [e.offsetLeft,e.offsetTop,w.clientWidth,w.clientHeight]};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(NUEVA)
        arte=await ev("""(async()=>{CAMP.nueva();CAMP.salir();for(let i=0;i<40&&!(CAMP.ARTE_N.nb&&CAMP.ARTE_N.oc.length===3);i++)await new Promise(r=>setTimeout(r,100));const A=CAMP.ARTE_N,S=CAMP.nbSprite();return [A.oc.join(),!!A.nb,A.nb?A.nb.naturalWidth/A.nb.naturalHeight:0,S.arte?S.arte.length:0,CAMP.MAPA.puffs?CAMP.MAPA.puffs.every(p=>p.i<6&&p.rx>0&&p.ry>0):null]})()""")
        # ---------------- datos de arranque ----------------
        sec='[Arranque]';r=await ev("(()=>{CAMP.nueva();const P=CAMP.P,M=P.mapa;return [CAMP.T.niebla,P.expl,P.lentes,P.otear,P.binos,!!M.vis,M.sem>=0,CAMP.conoce(CAMP.nodo('ini')),CAMP.conoce(M.N.find(n=>n.t==='jefe')),M.N.filter(n=>n.c>=2&&n.t!=='jefe').every(n=>!CAMP.conoce(n)),CAMP.VISTA]})()")
        chk(r[0]==1 and r[1]=={'nom':'Hollis','rg':'E','sx':'h'} and r[2]==0 and r[3]==1 and r[4]==2,'la niebla viene encendida; Hollis es tu Explorador de rango E, sin lentes, con 1 otear y binoculares deteriorados '+str(r[:5]))
        chk(r[5] and r[6] and r[7] and r[8] and r[9],'siempre se conocen la puerta y dónde está el demonio; todo lo demás, de la columna 2 en adelante, está oculto')
        chk(r[10]=={'E':1,'D':1.5,'C':2,'B':2.5,'A':3,'S':4},'el rango es cuántas casillas ve por parada: E 1 · D 1 o 2 · C 2 · B 2 o 3 · A 3 · S 4 '+json.dumps(r[10]))
        # ---------------- rango del Explorador ----------------  cada fila: [salidas, miradas, siguientes vistas, vistas más allá, cuántas hay más allá]
        sec='[Rango]';r=await ev("ve(2,'E')");chk(r[:4]==[2,1,0,0],'rango E con 2 caminos: no revela ninguno solo, te da 1 mirada para elegir '+str(r))
        r=await ev("[ve(2,'D',.9),ve(2,'D',.1)]");chk(r[0][:4]==[2,1,0,0] and r[1][:4]==[2,0,2,0],'rango D: 1 casilla, y la mitad de las veces 2 '+str(r))
        r=await ev("[ve(2,'C'),ve(3,'C')]");chk(r[0][:4]==[2,0,2,0] and r[1][:4]==[3,2,0,0],'rango C: ve los 2 caminos; si hay 3, te da 2 miradas '+str(r))
        r=await ev("[ve(2,'B',.9),ve(2,'B',.1),ve(3,'B',.1)]");chk(r[0][:4]==[2,0,2,0] and r[1][:4]==[2,0,2,1] and r[2][:4]==[3,0,3,0],'rango B: 2, y la mitad de las veces 3; lo que sobra se va a una casilla de más allá '+str(r))
        r=await ev("[ve(2,'A'),ve(3,'A')]");chk(r[0][:4]==[2,0,2,1] and r[1][:4]==[3,0,3,0],'rango A: 3 casillas (los 2 caminos y una de más allá, o los 3 caminos) '+str(r))
        r=await ev("[ve(3,'S'),ve(2,'S')]");chk(r[0][:4]==[3,0,3,1] and r[1][:3]==[2,0,2] and r[1][3]==min(2,r[1][4]),'rango S: las 3 primeras y una de atrás de esas 3 (con 2 caminos, los 2 y dos de más allá) '+str(r))
        r=await ev("(()=>{const P=nueva(2,{rg:'S'}),a=osc();CAMP.explorar();CAMP.explorar();return [a,osc()]})()");chk(r[0]==r[1],'quedarte parado no hace que vea más: el presupuesto es por parada '+str(r))
        # ---------------- MIRAR ----------------
        sec='[Mirar]';r=await ev("""(()=>{const P=nueva(0,{rg:'E'}),s=sig(),lej=P.mapa.N.find(n=>n.c===3),rac=P.rac,o0=osc();const a=CAMP.mirarNodo(lej.id,1),b=CAMP.mirarNodo(s[1].id,1),c=CAMP.mirarNodo(s[0].id,1);
          return [a,b,c,CAMP.conoce(s[1]),CAMP.conoce(s[0]),P.miradas,P.pos,P.rac===rac,o0-osc(),P.stats.vistas]})()""")
        chk(r[0]==False and r[1]==True and r[3] and r[5]==0,'MIRAR solo sirve en una casilla a tu alcance y gasta la mirada '+str(r[:6]))
        chk(r[2]==False and r[4]==False,'sin miradas ya no puedes ver otra')
        chk(r[6]=='ini' and r[7] and r[8]==1,'mirar no te mueve ni gasta raciones, y revela exactamente una casilla '+str(r[6:]))
        # ---------------- OTEAR LEJOS ----------------
        sec='[Otear]';r=await ev("""(()=>{const P=nueva(0,{rg:'E'}),N=P.mapa.N,c2=N.find(n=>n.c===2),c3=N.find(n=>n.c===3),c5=N.find(n=>n.c===5);CAMP.MAPA.otea=true;
          const lejos=CAMP.mirarNodo(c5.id,1),cerca=CAMP.mirarNodo(c3.id,1),modo=CAMP.MAPA.otea,otra=(CAMP.MAPA.otea=true,CAMP.mirarNodo(c2.id,1));CAMP.MAPA.otea=false;
          return [lejos,cerca,CAMP.conoce(c3),P.otear,modo,otra,CAMP.conoce(c2),P.miradas,CAMP.alOtear(c5)]})()""")
        chk(r[0]==False and r[8]==False,'otear no llega a más de 3 columnas')
        chk(r[1]==True and r[2] and r[3]==0 and r[4]==False,'OTEAR LEJOS revela una casilla hasta 3 columnas adelante, una vez por mapa, y se apaga solo '+str(r[1:5]))
        chk(r[5]==False and r[6]==False and r[7]==1,'gastado el otear no hay segundo, y no toca tus miradas normales '+str(r[5:8]))
        # ---------------- lente: cuánto detalle ----------------
        sec='[Lente]';r=await ev("""(()=>{const P=nueva(0,{rg:'C'}),N=P.mapa.N;let n=sig().find(x=>x.t==='combate');if(!n){n=sig()[0];n.t='combate';delete n.z}
          const d=b=>{P.binos=b;return CAMP.detNodo(n)};const o=[d(2),d(3),d(4),d(5)];P.visto={};const sinVer=d(5);n.z.flat().forEach(x=>P.visto[x]=1);const visto=d(5);
          const real=n.z.flat().reduce((t,x)=>t+(CAMP.ZC[x]&&CAMP.ZC[x].cad?2:1),0);return [o,sinVer,visto,real,n.z.map(z=>z.length),n.id,[...new Set(n.z.flat())].length]})()""")
        chk(r[0][0]=='' and r[0][1]=='%d zombis'%r[3],'binoculares deteriorados: solo el tipo de casilla; militares: cuántos zombis hay '+str(r[0][:2]))
        chk(r[0][2].startswith('%d zombis · '%r[3]) and r[0][2].count(',')==0,'de precisión: además, cuál es el peor '+r[0][2])
        chk(r[0][3].count(',')==(1 if r[6]>1 else 0),'de élite: los dos peores '+r[0][3])
        chk('algo nuevo' in r[1] and 'algo nuevo' not in r[2],'un zombi que nunca has visto sale como «algo nuevo»; ya visto, por su nombre | '+r[1]+' | '+r[2])
        r2=await ev("""(async()=>{const P=CAMP.P,n=CAMP.nodo('%s'),esp=JSON.stringify(n.z);CAMP.turbo=true;await CAMP.irA(n.id);const C=CAMP.C,nom=JSON.stringify(C.olas.map(o=>{const L=[];o.flat().forEach(z=>{if(!(z.cad&&L.length&&L[L.length-1]===z.n&&z.par))L.push(z.n)});return o.flat().map(z=>z.n)}));
          const tot=C.olas.flat(2).length;CAMP.turbo=false;return [esp,nom,tot]})()"""%r[5])
        esp=json.loads(r2[0]);nom=json.loads(r2[1])
        quita=lambda L:[x for i,x in enumerate(L) if not (x=='Encadenados' and i and L[i-1]=='Encadenados' and L[:i].count('Encadenados')%2==1)]
        chk([quita(o) for o in nom]==esp and r2[2]==r[3],'la pelea trae exactamente lo que viste con los binoculares: mismos zombis y misma cuenta (%d)'%r2[2])
        r=await ev("""(async()=>{const P=nueva(0,{rg:'E'}),n=sig().find(x=>x.t==='combate'||x.t==='rescate')||sig()[0];if(n.t!=='combate'&&n.t!=='rescate')n.t='combate';const antes=n.z;CAMP.turbo=true;await CAMP.irA(n.id);const t=CAMP.C.olas.flat(2).length;CAMP.turbo=false;return [antes===undefined,t>0,CAMP.fase]})()""")
        chk(r[0] and r[1],'una casilla que nunca viste se arma al llegar (entras a ciegas) '+str(r))
        # ---------------- lentes y explorador nuevo ----------------
        sec='[Piezas]';r=await ev("""(()=>{const P=nueva(0),R=Math.random;P.rac=10;Math.random=()=>.1;CAMP.suministros&&0;const l0=P.lentes;const n=sig()[0];n.t='sumin';return (async()=>{CAMP.turbo=true;await CAMP.irA(n.id);CAMP.turbo=false;Math.random=R;CAMP.modal=null;const l1=P.lentes,b0=P.binos,r0=P.rac;const m=CAMP.mejoraLente();const a=[l0,l1,b0,m,P.binos,r0-P.rac,P.lentes];P.rac=1;P.lentes=1;const m2=CAMP.mejoraLente();P.rac=10;P.lentes=0;const m3=CAMP.mejoraLente();return a.concat([m2,m3])})()})()""")
        chk(r[0]==0 and r[1]==1 and r[2]==2,'en SUMINISTROS sale un lente mejorado; los binoculares no suben solos '+str(r[:3]))
        chk(r[3]==True and r[4]==3 and r[5]==3 and r[6]==0,'en la puerta: 1 lente + 3 raciones suben los binoculares un nivel '+str(r[3:7]))
        chk(r[7]==False and r[8]==False,'sin raciones o sin lente no hay mejora')
        r=await ev("""(()=>{const P=nueva(0),R=Math.random;P.expl={nom:'Hollis',rg:'C'};Math.random=()=>.999;const sube=CAMP.llegaExpl([0,0,0,0,0,1]);const e1=Object.assign({},P.expl);Math.random=()=>0;const baja=CAMP.llegaExpl([1,0,0,0,0,0]);Math.random=R;return [!!sube,e1.rg,e1.nom!=='Hollis',baja,P.expl.rg,P.stats.expl]})()""")
        chk(r[0] and r[1]=='S' and r[2] and r[3] is None and r[4]=='S' and r[5]==1,'un explorador mejor toma los binoculares; uno peor no cambia nada '+str(r))
        r=await ev("""(()=>{const P=nueva(0);delete P.expl;delete P.lentes;delete P.otear;delete P.miradas;delete P.mapa.vis;delete P.mapa.sem;P.mapa.N.forEach(n=>delete n.z);localStorage.setItem('nmd1944_campana',JSON.stringify(P));const okc=CAMP.cargar?CAMP.cargar():null;CAMP.nieblaIni();const Q=CAMP.P;return [Q.expl&&Q.expl.rg,Q.lentes,Q.otear,!!Q.mapa.vis,Q.mapa.sem>=0]})()""")
        chk(r==['E',0,1,True,True],'una partida guardada de antes de la niebla se completa sola al cargar '+str(r))
        # ---------------- lo que se ve en pantalla ----------------
        sec='[Pantalla]';await ev("(()=>{nueva(0,{rg:'E'});CAMP.pintar()})()");await pg.wait_for_timeout(700)
        r=await ev("""(()=>{const q=s=>[...document.querySelectorAll('#camp '+s)],nv=q('.nd.nv'),S=document.querySelector('#camp .cMapS');return [nv.length,osc(),nv.every(e=>/^$|e-oculta-[123]\\.jpg/.test(e.style.backgroundImage)&&/^(ATAJO)?\\?\\?\\?(MIRAR)?$/.test(e.textContent.replace(/\\s/g,''))),q('.nd.alc[data-a="elige"]').length,q('.nd.alc').length,
          q('.cExB')[0].textContent,S.scrollWidth/S.clientWidth,q('.nd.aqui b')[0].textContent,q('[data-a="otear"]')[0].disabled,q('.cNiebla').length,q('.cHuella').length]})()""")
        chk(r[0]==r[1] and r[0]>10 and r[2],'las %d casillas ocultas salen como «???»: sin nombre y sin la imagen de lo que son'%r[0])
        r9=await ev("(()=>{const q=[...document.querySelectorAll('#camp .nd.nv')];return [q.every(e=>e.classList.contains('arte')),new Set(q.map(e=>e.style.backgroundImage)).size,getComputedStyle(q[0]).backgroundSize]})()")
        chk(arte[0]=='e-oculta-1.jpg,e-oculta-2.jpg,e-oculta-3.jpg' and r9[0] and r9[1]>=2 and r9[2]=='cover','las «???» traen el arte de Raúl y se alternan las 3 versiones '+str(arte[0])+' '+str(r9))
        chk(arte[1] and abs(arte[2]-1974/1034)<.01 and arte[3]==6 and arte[4],'la niebla usa la hoja de 6 nubes del arte (3×2), recortada')
        chk(r[3]==2 and r[4]==2,'con una mirada disponible, las 2 casillas a tu alcance se pueden elegir '+str(r[3:5]))
        chk('EXPLORADOR' in r[5] and 'Hollis' in r[5] and 'rango E' in r[5] and 've 1 casilla' in r[5] and 'deteriorados' in r[5] and 'MIRADAS 1' in r[5] and 'toca una casilla' in r[5] and 'OTEAR LEJOS · 1' in r[5],'la franja del Explorador dice quién es, cuánto ve y qué le queda | '+r[5])
        chk(r[6]>2.2 and r[7]=='LA PUERTA' and r[8]==False and r[9]==1 and r[10]==1,'el mapa es más de dos pantallas de largo y trae sus lienzos de nubes y huellas (%.2f pantallas)'%r[6])
        # MIRAR con clic: revela sin moverte; tocar la casilla sí te mueve
        pos0=await ev("[CAMP.P.pos,CAMP.P.rac]");await pg.click('#camp .nd.alc >> nth=1');await pg.wait_for_timeout(300)
        r=await ev("(()=>{const q=s=>[...document.querySelectorAll('#camp '+s)],b=q('.nd.sel .pop button');return [CAMP.P.pos,CAMP.P.rac,q('.nd.sel').length,b.map(x=>x.textContent),b.map(x=>Math.round(x.getBoundingClientRect().height))]})()")
        chk(r[:2]==pos0 and r[2]==1 and r[3]==['MIRAR · 1','IR A CIEGAS'],'tocar una «???» no te mueve: abre el globo con MIRAR e IR A CIEGAS '+str(r))
        await pg.click('#camp .nd.alc >> nth=0');await pg.wait_for_timeout(250);r=await ev("[...document.querySelectorAll('#camp .nd.sel')].map(e=>e.dataset.n).join()+'|'+document.querySelectorAll('#camp .pop').length+'|'+CAMP.P.pos");chk(r.endswith('|1|ini'),'tocar la otra casilla pasa el globo a esa, sin moverte '+r)
        await pg.click('#camp .nd.alc >> nth=1');await pg.wait_for_timeout(250);await pg.click('#camp .pop [data-a="mirar"]');await pg.wait_for_timeout(500)
        r=await ev("(()=>{const q=s=>[...document.querySelectorAll('#camp '+s)];return [CAMP.P.pos,CAMP.P.rac,CAMP.P.miradas,q('.pop').length+q('[data-a=\"elige\"]').length,q('.nd.alc:not(.nv)').length,q('.nd.nuevo').length,q('.cExB')[0].textContent.includes('MIRADAS')]})()")
        chk(r[:2]==pos0 and r[2]==0 and r[3]==0 and r[4]==1 and r[5]==1 and not r[6],'MIRAR: la casilla se revela con su destello, sigues en la puerta y ya no hay nada que elegir '+str(r))
        await pg.click('#camp [data-a="otear"]');await pg.wait_for_timeout(300);r=await ev("(()=>{const q=s=>[...document.querySelectorAll('#camp '+s)];return [q('.nd.ote').length,q('[data-a=\"otear\"]')[0].textContent,q('.nd.ote').every(e=>+CAMP.nodo(e.dataset.id).c<=3)]})()")
        chk(r[0]>=3 and 'ELIGE' in r[1] and r[2],'OTEAR LEJOS enciende las casillas ocultas hasta 3 columnas adelante (%d) y pide elegir una'%r[0])
        idf=await ev("[...document.querySelectorAll('#camp .nd.ote')].map(e=>e.dataset.id).find(id=>CAMP.nodo(id).c>=2)");await ev("document.querySelector('#camp .nd[data-n=\"%s\"]').scrollIntoView({inline:'center'})"%idf);await pg.wait_for_timeout(200);await pg.click('#camp .nd[data-n="%s"]'%idf);await pg.wait_for_timeout(400)
        r=await ev("(()=>{const n=CAMP.nodo('%s');return [CAMP.conoce(n),CAMP.P.otear,CAMP.P.pos,document.querySelector('#camp [data-a=\"otear\"]').disabled,document.querySelectorAll('#camp .nd.ote').length]})()"%idf)
        chk(r==[True,0,'ini',True,0],'eliges una casilla lejana: se revela, no te mueves y el botón queda gastado '+str(r))
        # ---------------- nubes y huellas ----------------
        sec='[Nubes]';await pg.mouse.move(4,4);await ev("(()=>{nueva(0,{rg:'E'});CAMP.pintar()})()");await pg.wait_for_timeout(900)
        await ev("""window.alfaEn=async(x,y)=>{const S=document.querySelector('#camp .cMapS');S.scrollLeft=x-S.clientWidth/2;await new Promise(r=>setTimeout(r,260));return alfa('.cNiebla',x,y)};
          window.caja=(x,y,l)=>{const c=document.querySelector('#camp .cNiebla'),q=c.width/c.clientWidth,d=c.getContext('2d').getImageData(Math.round((x-l)*q),Math.round((y-l)*q),Math.round(2*l*q),Math.round(2*l*q)).data;let t=0;for(let i=3;i<d.length;i+=4)t+=d[i];return Math.round(t/(d.length/4))};0""")
        r=await ev("""(async()=>{const a=pxN('ini'),P=CAMP.P,lej=P.mapa.N.find(n=>n.c===4),c=pxN(lej.id),j=pxN(P.mapa.N.find(n=>n.t==='jefe').id);const o=[alfa('.cNiebla',a[0]+40,a[1]+40),await alfaEn(c[0]+40,c[1]+40),await alfaEn(c[0],a[3]*.93),(await alfaEn(j[0]+50,j[1]+45),caja(j[0]+55,j[1]+45,45))];document.querySelector('#camp .cMapS').scrollLeft=0;await new Promise(r=>setTimeout(r,200));return o})()""")
        chk(r[0]<25,'donde estás no hay nubes (alfa %d)'%r[0]);chk(r[1]>215 and r[2]>215,'lo que no has visto está tapado por las nubes (alfa %d y %d)'%(r[1],r[2]))
        chk(25<r[3]<215,'al demonio se le adivina entre las nubes, medio tapado (alfa media %d)'%r[3])
        # 15-dic 10:38 (Raúl): las «???» a tu alcance van MÁS OCULTAS, debajo de las nubes, y se descubren al tocarlas
        r=await ev("""(()=>{const e=document.querySelector('#camp .nd.nv.alc'),c=document.querySelector('#camp .cNiebla'),p=pxN(e.dataset.n);window.__o=[e.dataset.n,p[0]+60,p[1]+48];return [+getComputedStyle(e).zIndex,+getComputedStyle(c).zIndex,caja(p[0]+60,p[1]+48,40),CAMP.T.asoma]})()""")
        chk(r[0]<r[1] and 50<r[2]<225,'una «???» a tu alcance queda debajo de las nubes, medio tapada: apenas asoma (capa %d bajo %d, nubes alfa media %d)'%(r[0],r[1],r[2]))
        await pg.click('#camp .nd.nv.alc');await pg.wait_for_timeout(1700);r2=await ev("(()=>{const e=document.querySelector('#camp .nd.sel');return [e&&e.dataset.n===window.__o[0],e?+getComputedStyle(e).zIndex:0,caja(window.__o[1],window.__o[2],40),CAMP.P.pos]})()")
        chk(r2[0] and r2[1]>3 and r2[2]<r[2]-40 and r2[3]=='ini','al tocarla las nubes se abren sobre ella y sale el globo, sin moverte (alfa media %d → %d)'%(r[2],r2[2]))
        mb=await ev("(()=>{const r=document.querySelector('#camp .cMapS').getBoundingClientRect();return [r.left+24,r.bottom-14]})()");await pg.mouse.click(mb[0],mb[1]);await pg.mouse.move(4,4);await pg.wait_for_timeout(1700);r3=await ev("[document.querySelectorAll('#camp .nd.sel').length,caja(window.__o[1],window.__o[2],40)]")
        chk(r3[0]==0 and r3[1]>r2[2]+25 and await ev("!CAMP.conoce(CAMP.nodo(window.__o[0]))&&CAMP.P.miradas===1"),'tocar el mapa vacío cierra el globo sin gastar la mirada, y las nubes la vuelven a tapar (alfa media %d → %d)'%(r2[2],r3[1]))
        bx=await ev("(()=>{const S=document.querySelector('#camp .cMapS').getBoundingClientRect(),c=document.querySelector('#camp .cNiebla').getBoundingClientRect();return [c.left+window.__o[1],c.top+window.__o[2]]})()");h0=await ev("caja(window.__o[1],window.__o[2],40)")
        await pg.mouse.move(bx[0]-150,bx[1]);await pg.mouse.move(bx[0],bx[1],steps=6);await pg.wait_for_timeout(1000);h1=await ev("caja(window.__o[1],window.__o[2],40)");await pg.mouse.move(4,4);await pg.wait_for_timeout(900)
        chk(h1<h0-20,'pasar el mouse por una «???» que asoma la descubre un poco más (alfa media %d → %d)'%(h0,h1))
        # caminar: llega a una casilla sin pelea y mira cómo se abre
        idn=await ev("(()=>{const n=sig()[0];n.t='evento';window.__n=n.id;return n.id})()");await ev("(async()=>{await CAMP.irA(window.__n);CAMP.modal=null;CAMP.pintar()})()");await pg.wait_for_timeout(250)
        g=lambda:ev("""(()=>{const a=pxN('ini'),b=pxN(window.__n),S=document.querySelector('#camp .cMapS'),hx=document.querySelector('#camp .cHuella'),q=hx.width/hx.clientWidth,x0=Math.min(a[0],b[0]),w=Math.abs(b[0]-a[0]),d=hx.getContext('2d').getImageData(Math.round(x0*q),0,Math.round(w*q),hx.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>60)n++;
          const hh=CAMP.MAPA.hue.find(h=>h.k==='ini>'+window.__n),md=hh.pasos[hh.pasos.length>>1];return [n,caja(b[0]+60,b[1]+48,42),caja(md.x,md.y,14),S.scrollLeft,CAMP.P.pos===window.__n,!!document.querySelector('#camp .cModal')]})()""")
        t1=await g();await pg.wait_for_timeout(700);t2=await g();await pg.wait_for_timeout(2600);t3=await g()
        chk(t1[4],'llegaste a la casilla');chk(t1[0]<t2[0]<t3[0] and t3[0]>300,'las huellas del pelotón van apareciendo paso a paso por el camino (%d → %d → %d puntos)'%(t1[0],t2[0],t3[0]))
        chk(t1[1]>110 and t3[1]<20,'las nubes sobre tu casilla se abren al llegar (alfa media %d → %d)'%(t1[1],t3[1]));chk(t3[2]<25,'el camino recorrido queda despejado (alfa media %d sobre las huellas)'%t3[2])
        chk(t3[3]>t1[3]+40 or t3[3]>0,'el mapa se recorre solo hacia donde vas (%d → %d)'%(t1[3],t3[3]))
        # el puntero aparta las nubes
        r=await ev("(()=>{const P=CAMP.P,l=P.mapa.N.filter(n=>n.c===3)[0],p=pxN(l.id),S=document.querySelector('#camp .cMapS'),rc=S.getBoundingClientRect();S.scrollLeft=p[0]-600;const x=p[0]+90,y=p[3]*.5;window.__p=[x,y];return [x-S.scrollLeft+rc.left,y+rc.top,alfa('.cNiebla',x,y)]})()");await pg.wait_for_timeout(300)
        await ev("window.corr=()=>{const M=CAMP.MAPA,[x,y]=window.__p,L=M.puffs.filter(p=>Math.hypot(p.bx-x,p.y-y)<M.u*4.5);return +(Math.max(0,...L.map(p=>Math.hypot(p.ox,p.oy)))/M.u).toFixed(2)};0");a0=await ev("caja(window.__p[0],window.__p[1],34)");d0=await ev("corr()");await pg.mouse.move(r[0]-200,r[1]);await pg.mouse.move(r[0],r[1],steps=5);await pg.wait_for_timeout(900);a1=await ev("caja(window.__p[0],window.__p[1],34)");d1=await ev("corr()")
        await pg.mouse.move(4,4,steps=4);await pg.wait_for_timeout(1500);a2=await ev("caja(window.__p[0],window.__p[1],34)");d2=await ev("corr()")
        chk(d0<.4 and d1>1.2 and d2<.4 and a0>225 and a1<a0 and a2>a1,'las nubes se apartan del puntero y vuelven cuando se va (se corren %.2f → %.2f → %.2f unidades; alfa media %d → %d → %d)'%(d0,d1,d2,a0,a1,a2))
        f1=await ev("document.querySelector('#camp .cNiebla').toDataURL().length");await pg.wait_for_timeout(600);f2=await ev("document.querySelector('#camp .cNiebla').toDataURL().length");chk(f1!=f2,'las nubes están vivas: derivan solas')
        # arrastrar el mapa con el mouse no dispara una casilla
        await ev("document.querySelector('#camp .cMapS').scrollLeft=0");await pg.wait_for_timeout(150);pos=await ev("CAMP.P.pos");bx=await ev("(()=>{const e=document.querySelector('#camp .nd.alc'),r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(bx[0],bx[1]);await pg.mouse.down();await pg.mouse.move(bx[0]-260,bx[1],steps=8);await pg.mouse.up();await pg.wait_for_timeout(300)
        r=await ev("[document.querySelector('#camp .cMapS').scrollLeft,CAMP.P.pos,CAMP.fase]");chk(r[0]>200 and r[1]==pos and r[2]=='mapa','arrastrar con el mouse recorre el mapa y no te manda a la casilla donde empezaste a arrastrar '+str(r))
        await pg.mouse.wheel(0,300);await pg.wait_for_timeout(250);r2=await ev("document.querySelector('#camp .cMapS').scrollLeft");chk(r2>r[0]+100,'la rueda del mouse también lo recorre (%d → %d)'%(r[0],r2))
        # tocar la casilla sí te mueve
        await ev("(()=>{nueva(0,{rg:'E'});const n=sig()[0];n.t='sumin';window.__n=n.id;CAMP.pintar()})()");await pg.wait_for_timeout(500);idn=await ev("window.__n");await pg.click('#camp .nd[data-n="%s"]'%idn);await pg.wait_for_timeout(300);await pg.click('#camp .pop [data-a="ir"]');await pg.wait_for_timeout(500)
        r=await ev("[CAMP.P.pos===window.__n,CAMP.P.hoy]");chk(r==[True,1],'IR A CIEGAS te lleva a la casilla sin haberla visto (cuenta como parada) '+str(r))
        await ev("(()=>{CAMP.modal=null;const P=nueva(0,{rg:'E'});P.miradas=0;const n=sig()[1];n.t='sumin';window.__n=n.id;CAMP.pintar()})()");await pg.wait_for_timeout(400);await pg.click('#camp .nd[data-n="%s"]'%(await ev("window.__n")));await pg.wait_for_timeout(400)
        r=await ev("[CAMP.P.pos===window.__n,document.querySelectorAll('#camp .pop').length]");chk(r==[True,0],'sin miradas no hay nada que elegir: tocar la casilla te lleva directo '+str(r));await ev("(()=>{CAMP.modal=null;CAMP.pintar()})()")
        # sin niebla: todo como antes
        sec='[Perilla]';r=await ev("""(async()=>{CAMP.T.niebla=0;const P=nueva(0,{rg:'E'});CAMP.pintar();await new Promise(r=>setTimeout(r,500));const q=s=>[...document.querySelectorAll('#camp '+s)],l=pxN(P.mapa.N.find(n=>n.c===4).id);
          const o=[osc(),q('.nd.nv').length,q('.cExB').length,q('.nd .mir').length,alfa('.cNiebla',l[0],l[1])];CAMP.T.niebla=1;return o})()""")
        chk(r==[0,0,0,0,0],'con la perilla T.niebla en 0 el mapa se ve entero, sin nubes ni Explorador '+str(r))
        r=await ev("""(async()=>{const A=CAMP.ARTE_N,g=[A.oc.slice(),A.nb];const lim=()=>{for(const k in CAMP.NB_SPR)delete CAMP.NB_SPR[k];CAMP.MAPA.puffs=null};A.oc.length=0;A.nb=null;lim();nueva(0,{rg:'E'});CAMP.pintar();await new Promise(r=>setTimeout(r,700));const q=[...document.querySelectorAll('#camp .nd.nv')],l=pxN(CAMP.P.mapa.N.find(n=>n.c===2).id);
          const o=[q.every(e=>!e.style.backgroundImage&&!e.classList.contains('arte')),!CAMP.nbSprite().arte,alfa('.cNiebla',l[0]+40,l[3]*.93)];g[0].forEach(x=>A.oc.push(x));A.nb=g[1];lim();CAMP.pintar();return o})()""")
        chk(r[0] and r[1] and r[2]>200,'si falta el arte (un sitio sin esos archivos), salen la ficha gris y las nubes hechas por código, y todo sigue tapado '+str(r))
        # ---------------- lo que dice el Explorador (15-dic 11:06) ----------------
        sec='[Explorador]';r=await ev("""(()=>{const E=CAMP.EX_DICE,k=Object.keys(E),tot=k.reduce((t,x)=>t+E[x].length,0),todas=k.flatMap(x=>E[x]);
          return [k.length,tot,todas.every(l=>l.length===2&&l[0]&&l[1]),todas.filter(l=>/muert|infierno|\\bdead\\b|\\bhell\\b|difunt|fantasma|ghost/i.test(l[0]+' '+l[1])).length,E.informe.every(l=>l[0].includes('{n}')&&l[1].includes('{n}')),new Set(todas.map(l=>l[0])).size===tot,k.filter(x=>E[x].length<5)]})()""")
        chk(r[0]==16 and r[1]>=100 and r[2] and r[5] and r[6]==[],'el Explorador tiene %d frases en %d momentos, todas distintas, en español y en inglés (5 o más por momento)'%(r[1],r[0]))
        chk(r[3]==0 and r[4],'ninguna frase revela dónde están ni que están muertos, y las del informe llevan su número')
        r=await ev("(()=>{const c=[0,0,0,0,0,0,0,0];let peor=0;for(let i=0;i<61;i++){c[CAMP.exLinea('sale').i]++;peor=Math.max(peor,Math.max(...c)-Math.min(...c))}return [peor,c]})()");chk(r[0]<=2 and min(r[1])>=6,'no repite una frase hasta haber dicho todas las de ese momento (61 veces: cada una salió %s)'%str(r[1]))
        r=await ev("""(async()=>{CAMP.modal=null;const P=nueva(0,{rg:'E'});await new Promise(r=>setTimeout(r,300));const e=document.querySelector('#camp .cExD'),d=CAMP.MAPA.dice;return [e?e.textContent:'',d&&d.k,e?getComputedStyle(e).pointerEvents:'',e?e.getBoundingClientRect().bottom<=document.querySelector('#camp .cMapa').getBoundingClientRect().bottom:false]})()""")
        chk(r[0].startswith('HOLLIS«') and r[1] in ('sale','elige') and r[2]=='none' and r[3],'al salir de la puerta habla: rótulo con su nombre dentro del mapa, sin estorbar los toques | '+r[0])
        r=await ev("""(async()=>{const n=sig()[0];n.t='sumin';CAMP.mirarNodo(n.id);await new Promise(r=>setTimeout(r,250));const d=CAMP.MAPA.dice,e=document.querySelector('#camp .cExD');return [d.k,CAMP.EX_DICE.ve_sumin.some(l=>e.textContent.includes(l[0]))]})()""");chk(r==['ve_sumin',True],'al MIRAR una casilla dice lo que ve, según lo que sea (suministros) '+str(r))
        await pg.click('#camp [data-a="otear"]');await pg.wait_for_timeout(250);r=await ev("[CAMP.MAPA.dice.k,document.querySelector('#camp .cExD').textContent.length>12]");chk(r==['otea',True],'al pedirle OTEAR LEJOS, avisa');await pg.click('#camp [data-a="otear"]');await pg.wait_for_timeout(150)
        r=await ev("""(async()=>{CAMP.modal=null;const P=nueva(0,{rg:'B'}),o=[];const n=sig().find(x=>!x.atajo);n.t='evento';await CAMP.irA(n.id);o.push(CAMP.MAPA.dice&&CAMP.MAPA.dice.k,CAMP.MAPA.dice&&CAMP.MAPA.dice.t0,!!document.querySelector('#camp .cExD'));CAMP.modal=null;CAMP.pintar();await new Promise(r=>setTimeout(r,200));o.push(!!document.querySelector('#camp .cExD'),CAMP.MAPA.dice.t0>0);return o})()""")
        chk(str(r[0]).startswith('ve_') or r[0] in ('demonio','nada','noche','elige'),'al llegar a una casilla tiene algo que decir (%s)'%r[0]);chk(r[1]==0 and r[2]==False and r[3] and r[4],'si hay una ventana encima, se espera: la frase sale cuando el mapa queda a la vista '+str(r[1:]))
        await pg.wait_for_timeout(5900);r=await ev("(()=>{CAMP.pintar();return [!!document.querySelector('#camp .cExD'),CAMP.MAPA.dice]})()");chk(r==[False,None],'el rótulo se va solo a los pocos segundos')
        r=await ev("""(async()=>{CAMP.modal=null;const P=nueva(0,{rg:'E'});const n=sig().find(x=>!CAMP.conoce(x));n.t='combate';await CAMP.irA(n.id);CAMP.pintar();await new Promise(r=>setTimeout(r,250));const C=CAMP.C,ps=[...document.querySelectorAll('#camp .cInf .iz p')].map(p=>p.textContent),det=C.grupos.flat().filter(z=>C.inf.includes(z.id)).length;
          return [ps.slice(0,2),det,!!C.ciegoTx,C.infTx&&C.infTx.k,CAMP.EX_DICE.ciegas.some(l=>ps[0].includes(l[0])),document.querySelector('#camp .cInf h3').textContent]})()""")
        chk(r[2] and r[4] and r[3]==('informe' if r[1] else 'informe_nada') and (str(r[1]) in r[0][1] if r[1] else True) and 'INFORME DE HOLLIS' in r[5],'entrar a ciegas a una pelea se nota en el informe, y el conteo va con una frase distinta cada vez | '+' | '.join(r[0]))
        r=await ev("""(()=>{CAMP.modal=null;const P=nueva(0,{rg:'E'});CAMP.regresar();P.lentes=1;P.rac=9;CAMP.mejoraLente();const n=[...document.querySelectorAll('#camp .cNota')].map(e=>e.textContent);return [n.some(x=>x.startsWith('Hollis prueba los binoculares')&&CAMP.EX_DICE.lente.some(l=>x.includes(l[0]))),P.binos]})()""");chk(r==[True,3],'al montarle un lente lo comenta en la puerta')
        r=await ev("(()=>{CAMP.T.exHabla=0;CAMP.MAPA.dice=null;const P=nueva(0,{rg:'E'});const o=[CAMP.MAPA.dice,document.querySelectorAll('#camp .cExD').length];CAMP.T.exHabla=1;return o})()");chk(r==[None,0],'con la perilla T.exHabla en 0 se queda callado')
        # exploradores hombre o mujer (15-dic 11:37)
        r=await ev("""(async()=>{CAMP.modal=null;const P=nueva(0,{rg:'E'}),R=Math.random,o=[P.expl.sx,document.querySelector('#camp .cExB').textContent.startsWith('EXPLORADOR Hollis')];
          CAMP.T.explMujer=1;Math.random=()=>.999;const m=CAMP.llegaExpl([0,0,0,0,0,1]);Math.random=R;CAMP.T.explMujer=.5;CAMP.pintar();await new Promise(r=>setTimeout(r,200));
          o.push(P.expl.sx,P.expl.rg,/exploradora de rango S/.test(m[0]),document.querySelector('#camp .cExB').textContent.startsWith('EXPLORADORA '+P.expl.nom),JSON.stringify(Object.keys(CAMP.EX_T)));
          CAMP.regresar();o.push([...document.querySelectorAll('#camp .cHeroe .bkDat dt')].some(d=>d.textContent==='Exploradora'&&d.nextElementSibling.textContent.startsWith(P.expl.nom)));
          delete P.expl.sx;CAMP.nieblaIni();o.push(P.expl.sx);return o})()""")
        chk(r[0]=='h' and r[1],'Hollis, el del inicio, es hombre');chk(r[2]=='m' and r[3]=='S' and r[4] and r[5] and r[7],'una exploradora que llega sale como «Exploradora» en el mapa, en la puerta y en el aviso '+str(r[2:8]))
        chk(r[6]=='["h","m"]' and r[8]=='h','hay un juego de voz por sexo (h y m), y una partida vieja sin ese dato queda como hombre')
        # inglés
        sec='[Inglés]';r=await ev("""(async()=>{localStorage.setItem('horda1944_idioma','en');return 1})()""");pg2=await ctx.new_page();pg2.on('pageerror',lambda e:errs.append(str(e)[:300]));await pg2.add_init_script("try{localStorage.setItem('horda1944_idioma','en')}catch(e){}")
        await pg2.goto('http://localhost:8766/index.html?prueba');await pg2.wait_for_timeout(800);await pg2.evaluate("localStorage.setItem('horda1944_idioma','en')");await pg2.reload();await pg2.wait_for_timeout(800);await pg2.click('#mBeta');await pg2.wait_for_timeout(400);await pg2.evaluate(NUEVA)
        r=await pg2.evaluate("(async()=>{nueva(0,{rg:'E',binos:4});CAMP.pintar();await new Promise(r=>setTimeout(r,400));const t=document.querySelector('#camp .cExB').textContent;document.querySelector('#camp .nd.alc').click();await new Promise(r=>setTimeout(r,250));const m=[...document.querySelectorAll('#camp .pop button')].map(b=>b.textContent).join('/');const n=sig()[0];n.t='combate';CAMP.mirarNodo(n.id,1);return [t,m,CAMP.detNodo(n)]})()")
        chk('SCOUT' in r[0] and 'rank E' in r[0] and 'LONG LOOK' in r[0] and 'LOOKS 1' in r[0] and r[1]=='LOOK · 1/GO IN BLIND' and 'zombies' in r[2],'en inglés: '+r[0]+' | '+r[1]+' | '+r[2])
        r=await pg2.evaluate("(async()=>{CAMP.modal=null;nueva(0,{rg:'E'});await new Promise(r=>setTimeout(r,250));const e=document.querySelector('#camp .cExD');return [e?e.textContent:'',[...CAMP.EX_DICE.sale,...CAMP.EX_DICE.elige].some(l=>e&&e.textContent.includes(l[1]))]})()");chk(r[0].startswith('HOLLIS“') and r[1],'el Explorador también habla en inglés | '+r[0]);await pg2.close()
        await ctx.close()
        # ---------------- celular: se desliza con el dedo ----------------
        sec='[Celular]';ctx=await b.new_context(viewport=dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True);await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(NUEVA);await ev("(()=>{nueva(0,{rg:'E'});CAMP.pintar()})()");await pg.wait_for_timeout(700)
        r=await ev("(()=>{const q=s=>document.querySelector('#camp '+s),S=q('.cMapS'),rel=S.scrollWidth/S.clientWidth,ta=getComputedStyle(S).touchAction,m=q('.cMapa').getBoundingClientRect(),e=q('.cExB').getBoundingClientRect(),p=q('.cPie').getBoundingClientRect(),mi=(q('.nd.alc').click(),q('.pop button').getBoundingClientRect()),nd=[...document.querySelectorAll('#camp .nd.alc')].map(x=>x.getBoundingClientRect());return [rel,m.height,e.right<=845&&e.bottom<=m.top+1,p.bottom<=391,mi.width,mi.height,nd.every((a,i)=>nd.every((b,j)=>i>=j||a.bottom<b.top||b.bottom<a.top||a.right<b.left||b.right<a.left)),ta,m.top,m.left,m.width]})()")
        chk(r[0]>2.2 and r[1]>200 and r[2] and r[3],'en el celular el mapa cabe con su franja arriba y su pie abajo (alto del mapa %d) '%r[1]+str(r));chk(r[4]>=80 and r[5]>=24 and r[6],'en el celular el botón MIRAR es grande para el dedo (%dx%d) y las casillas no se enciman'%(r[4],r[5]))
        cdp=await ctx.new_cdp_session(pg);x=int(r[9]+r[10]*.7);y=int(r[8]+r[1]*.9);await cdp.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        for i in range(1,13):
            await cdp.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x-i*25,y=y)]));await pg.wait_for_timeout(16)
        await cdp.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));await pg.wait_for_timeout(500)
        s=await ev("[document.querySelector('#camp .cMapS').scrollLeft,CAMP.P.pos,CAMP.fase]");chk(s[0]>150 and s[1]=='ini' and s[2]=='mapa' and r[7]=='pan-x','deslizar con el dedo recorre el mapa (%d px) sin mover al pelotón '%s[0]+str(s)+str(r[7]))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
