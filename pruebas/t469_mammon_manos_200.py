# t469 · v0.99.200 · MAMMON PEGA CON SUS PROPIAS MANOS. Raúl, 29-dic 01:43: «a mammon si tocalo ve que mas le puedes agregar en el comabate».
#   1) en las partes 1 y 2 va vivo adentro de su carta; 2) sus seis ataques traen su coreografía y no dejan nada; 3) con los mismos dados todo queda igual que antes: es solo dibujo;
#   4) te arranca las cartas de la mano con sus manos; 5) saca del suelo a los que llama; 6) se cura y le cobra al pelotón; 7) la bala que falla la atrapa y se la guarda; 8) la carta de su escudo se parte;
#   9) en la parte 3 pega con sus ocho brazos y los regresa a su lugar; 10) al caer se le cae lo robado; 11) con menos movimiento va como antes.
#   12) Miller y El Viejo con su cara (29-dic 02:48: «ese es miller y ese es el old man, miller es señalero y el zapador es el papá de grimaldo»), también en partidas guardadas.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:700],flush=True)
PON="""([F,di,t])=>{const D=DADOS.D;D.z.forEach((z,i)=>{z.dist=di[i];z.hp=z.max;z.est={};z.oc=0});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0;u.pifT=0;u.pierde=0;u.vacio=0;Object.keys(u.cg).forEach(k=>u.cg[k]=8)});D.sel=null;D.fin=null;if(t)D.i=D.ord.indexOf(D.u.find(q=>q.n===t).id);DADOS.pinta()}"""
async def abre(b,vp=dict(width=1280,height=720),**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append('C '+m.text[:200]) if m.type=='error' and '404' not in m.text else None)
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}");return c,g,E
async def pelea(g,rap=0):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1600)
    await g.evaluate("(r)=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=['Mammon'];DADOS.cfg.lug='mammon';DADOS.pinta();DADOS.modo(r);DADOS.cfg.mano=0}",rap)
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.evaluate(PON,[['Sánchez','Dupree','Luján'],[0],'Kaminski']);await g.evaluate("DADOS._.FRV&&(DADOS._.FRV.t=1e12);0");await g.wait_for_timeout(700)
PIX="(s)=>{const c=document.querySelector(s);if(!c||!c.width)return [0,0];const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0,h=0;for(let i=3;i<d.length;i+=4)if(d[i]>60){n++;h=(h*31+i+d[i-2])%1000003}return [n,h]}"
QUEDA="(()=>{const s=[...document.querySelectorAll('.salC,.mvMini,.salL')].length,e=document.querySelector('.ddC.z');return {s,op:e?+getComputedStyle(e).opacity:null,u:[...document.querySelectorAll('.ddC.u')].map(e=>getComputedStyle(e).opacity).join()}})()"
# una acción con azar fijo; apunta qué coreografías se pidieron y cómo quedó todo
ACC="""async([js,sem,sin])=>{const D=DADOS.D,A=DADOS._,z=D.z[0],G=[],an=DSALTO.golpe,li=MAMV&&MAMV.listo;D.u.forEach(u=>{u.m0=u.m0||u.max;u.max=u.m0;u.hp=u.max;u.est={};u.oculto=0;u.pifT=0;u.pierde=0;Object.keys(u.cg).forEach(k=>u.cg[k]=8)});z.hp=z.et===3?Math.ceil(z.max/3):z.et===2?Math.ceil(z.max*2/3):z.max;z.est={};z.cg=z.cg.map(()=>1);z.rea=0;DADOS.pinta();
 DSALTO.golpe=o=>{const g=an(o);G.push(o.nom);return g};const r=Math.random,M={};Math.random=()=>{const k=new Error().stack.split('\\n').slice(2,4).join('|');let s=M[k];if(!s){s=sem;for(let i=0;i<k.length;i++)s=(s*31+k.charCodeAt(i))%2147483647;s=s||7}s=(s*48271)%2147483647;M[k]=s;return s/2147483647};   // cada lugar del código lleva su propia fila de azar: los dibujos no le gastan números a los dados
 let er='';try{await eval(js)(D,A,z)}catch(e){er=String(e)}Math.random=r;DSALTO.golpe=an;for(let i=0;i<50&&document.querySelector('.salC');i++)await new Promise(r=>setTimeout(r,50));await new Promise(r=>setTimeout(r,150));
 return {er,G,q:JSON.stringify([D.u.map(u=>[u.n,u.hp,u.est,u.cg]),z.hp,z.est,z.et,(z.trae||[]).length,D.mano.length])}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c,g,E=await abre(b);ev=g.evaluate;w=g.wait_for_timeout
        await pelea(g)
        for _ in range(100):
            if await ev("!!(window.MAMV||typeof MAMV!=='undefined')&&MAMV.listo()"):break
            await w(100)
        chk('sus piezas ya bajaron al empezar la pelea',await ev("typeof MAMV!=='undefined'&&!!MAMV&&MAMV.listo()"));await ev("DADOS.pinta()");await w(500)
        # ============ vivo adentro de su carta ============
        r=await ev("(()=>{const e=document.querySelector('.ddC.z');return {fo:getComputedStyle(e.querySelector('.im .fo')).backgroundImage,ja:!!e.querySelector('.im .mvJau'),ma:!!e.querySelector('.cu .mvMan')}})()")
        chk('parte 1: su carta lleva el fondo sin él, y encima su jaula y sus manos vivas','mammon-fondo' in r['fo'] and r['ja'] and r['ma'],r)
        a=await ev(PIX,'.mvJau');m1=await ev(PIX,'.mvMan');await w(400);a2=await ev(PIX,'.mvJau');chk('la jaula y las manos se dibujan y se mueven',a[0]>3000 and m1[0]>400 and a[1]!=a2[1],[a,a2,m1])
        # ============ sus ataques: con su coreografía, sin dejar nada, y con los mismos dados lo mismo de antes ============
        U="D.u.find(u=>u.n==='%s')"
        L=[('Garra de deuda',"(D,A,z)=>{DADOS.forza([15]);return A.pega(z,z.f.atq[0],{u:%s})}"%(U%'Dupree')),('Puño de monedas',"(D,A,z)=>{DADOS.forza([15]);return A.pega(z,z.f.atq[1],{u:%s})}"%(U%'Luján')),('Garra de deuda',"(D,A,z)=>{DADOS.forza([2]);return A.pega(z,z.f.atq[0],{u:%s})}"%(U%'Dupree'))]
        L+=[(n,"(D,A,z)=>A.areaZ(z,z.f.hab.concat(z.f.gua||[],z.f.leg||[]).find(h=>h.n==='%s'),1)"%n) for n in ('Onda del cobro','Se cobra solo','Lo que más quieres')]
        for i,(n,js) in enumerate(L):
            x=await ev(ACC,[js,918273+i,0]);k=await ev(QUEDA)
            await ev("window.__li=MAMV.listo;MAMV.listo=()=>false;window.__s=DSALTO.listo;DSALTO.listo=(i,t,n)=>/hurtador/.test(i)?false:__s(i,t,n);DADOS.pinta()");y=await ev(ACC,[js,918273+i,1]);await ev("MAMV.listo=__li;DSALTO.listo=__s;DADOS.pinta()")
            t=n+(' (falla)' if 'forza([2])' in js else '')
            chk(f'{t}: sale su coreografía y no deja nada en el campo',not x['er'] and x['G']==[n] and k['s']==0 and k['op']==1,[x['er'],x['G'],k])
            chk(f'{t}: con los mismos dados queda igual que sin animación',not y['er'] and y['G']==[] and x['q']==y['q'],[x['q'][:260],y['q'][:260],y['G']])
        x=await ev("MAMV.BO.map(b=>b.k)");chk('lo que quita se queda dando vueltas en su jaula (balas de la garra, moneda del puño)','mam-cartucho' in x and 'mam-moneda' in x,x)
        # ============ se cura: le cobra al pelotón ============
        print('    (al empezar a curarse, ¿Mammon ya se dibujó en su carta?',await ev("!!(MAMV.VI&&MAMV.VI.C)"),')')
        await g.wait_for_function("!!MAMV.VI&&!!MAMV.VI.C",timeout=5000)   # la prueba acaba de quitarle y ponerle las piezas: su dibujo vuelve hasta el siguiente cuadro (en el juego nunca se le quitan)
        r=await ev("async()=>{const D=DADOS.D,z=D.z[0];z.hp=60;DADOS.pinta();const r=D.ronda;D.ronda=1;let n=0;const iv=setInterval(()=>{n=Math.max(n,document.querySelectorAll('.mvMini').length)},20);await DADOS._.mamTurno(z);D.ronda=r;await new Promise(r=>setTimeout(r,900));clearInterval(iv);return {hp:z.hp,n,q:document.querySelectorAll('.mvMini').length}}")
        chk('al curarse vuelan monedas de los tuyos a su jaula y recupera los 5 de siempre',r['hp']==65 and r['n']==1 and r['q']==0,r)
        # ============ la bala que falla ============
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>u.n==='Kaminski');u.hp=u.max;u.est={};u.acc=0;MAMV.vacia();DADOS.forza([3,3]);const h=z.hp;await A.ataca(u,u.h.ac[0],z);await new Promise(r=>setTimeout(r,1300));return {h,hp:z.hp,bo:MAMV.BO.map(b=>b.k),q:document.querySelectorAll('.mvMini').length,no:MAMV.VI?Object.keys(MAMV.VI.no).length:-1}}")
        chk('la bala que falla la atrapa y se la guarda; no cambia su vida y el brazo regresa',r['h']==r['hp'] and r['bo']==['mam-cartucho'] and r['q']==0 and r['no']==0,r)
        # ============ llama a los suyos ============
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],G=[],an=DSALTO.golpe;DSALTO.golpe=o=>{const g=an(o);G.push(o.nom);return g};await A.mamLlama(z);DSALTO.golpe=an;await new Promise(r=>setTimeout(r,900));return {G,n:D.z.length,v:[...document.querySelectorAll('.ddC.z')].map(e=>{const s=getComputedStyle(e);return [s.opacity,s.clipPath,s.transform==='none'||/matrix\\(1, 0, 0, 1/.test(s.transform)]}),q:document.querySelectorAll('.salC').length}}")
        chk('llama a los suyos: los saca del suelo, quedan los dos bien puestos y enteros',r['G']==['Llama a los suyos'] and r['n']==3 and len(r['v'])==3 and all(x[0]=='1' and x[1]=='none' for x in r['v']) and r['q']==0,r)
        await ev("()=>{const D=DADOS.D;D.z.splice(1);D.ord=D.ord.filter(i=>D.u.some(u=>u.id===i)||D.z.some(z=>z.id===i));DADOS.pinta()}")
        # ============ parte 2: se cuartea y te arranca las cartas ============
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],G=[],an=DSALTO.golpe;D.mano.forEach(c=>{c.mk=0;c.emb=0});if(D.mano.length<5)await A.roba(5-D.mano.length);await new Promise(r=>setTimeout(r,600));const n0=D.mano.length,d0=document.querySelectorAll('.mn .ddA').length;DSALTO.golpe=o=>{const g=an(o);G.push([o.nom,o.blancos.length]);return g};z.hp=Math.ceil(z.max*2/3);z.mud=1;DADOS.pinta();await A.mamParte(z);DSALTO.golpe=an;await new Promise(r=>setTimeout(r,900));return {G,n0,d0,n:D.mano.length,d:document.querySelectorAll('.mn .ddA').length,tr:z.trae.length,orb:document.querySelectorAll('.ddC.z .mOrb b').length,et:z.et,q:document.querySelectorAll('.salC').length}}")
        chk('parte 2: sus manos se llevan 3 cartas de tu mano y quedan girando de escudo',r['G']==[['Lo tuyo es mío',3]] and r['n']==r['n0']-3 and r['d']==r['d0']-3 and r['tr']==3 and r['orb']==3 and r['et']==2 and r['q']==0,r)
        # ============ su escudo ============
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>u.n==='Kaminski'),O=[];D.perd=[];for(let i=0;i<2;i++){let m=0;const iv=setInterval(()=>{m=Math.max(m,document.querySelectorAll('.mvMini').length)},15);u.est={};u.acc=0;u.cg[Object.keys(u.cg)[0]]=8;const d0=D.desc.length,h=z.hp;DADOS.forza([15,15,15]);await A.ataca(u,u.h.ac[0],z);await new Promise(r=>setTimeout(r,1000));clearInterval(iv);O.push([m,(z.trae||[]).length,D.perd.length,D.desc.length-d0,z.hp-h])}return {O,q:document.querySelectorAll('.mvMini').length}}")
        chk('la primera carta que le rompes se parte y se pierde; la segunda sale volando a tu descarte; no le baja la vida',r['O']==[[1,2,1,0,0],[1,1,1,1,0]] and r['q']==0,r)
        # ============ parte 3 ============
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],G=[],an=DSALTO.golpe;z.mud=1;z.hp=Math.ceil(z.max/3);DADOS.pinta();let re=0;const ab=MAMS.abre;MAMS.abre=o=>{re=o.retrato?1:0;return ab(o)};await A.mamParte(z);MAMS.abre=ab;await new Promise(r=>setTimeout(r,1600));const v=!!document.querySelector('.mvJau'),fu=!!(A.MSD&&A.MSD.fuera);D.u.forEach(u=>{u.hp=u.max=400});DSALTO.golpe=o=>{const g=an(o);G.push(o.nom);return g};z.cg=z.cg.map(()=>0);DADOS.forza(Array(40).fill(11));await A.mamBrazos(z,8);DADOS.forza([]);DSALTO.golpe=an;await new Promise(r=>setTimeout(r,1300));let ok=0;for(let i=0;i<8;i++){const p=A.MSD.presta(i,[0,0]);if(p){ok++;A.MSD.regresa(i)}}return {re,v,fu,G,ok,q:document.querySelectorAll('.salC').length,hp:z.hp}}")
        chk('parte 3: se rompe su carta tal como estaba (con él adentro) y ya no queda el de adentro',r['re']==1 and r['fu'] and not r['v'],r)
        n=len(r['G']);chk('parte 3: sus ocho brazos pegan de uno en uno, el último es El último brazo, y todos regresan a su lugar',r['G']==['Brazo']*7+['El último brazo'] and r['ok']==8 and r['q']==0,r)
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>u.n==='Kaminski');u.est={};u.acc=0;u.cg[Object.keys(u.cg)[0]]=8;z.est={};z.hp=39;MAMV.vacia();DADOS.pinta();DADOS.forza([3,3]);await A.ataca(u,u.h.ac[0],z);await new Promise(r=>setTimeout(r,1300));const bo=MAMV.BO.length;let ok=0;for(let i=0;i<8;i++){const p=A.MSD.presta(i,[0,0]);if(p){ok++;A.MSD.regresa(i)}}return {bo,ok,hp:z.hp}}")
        chk('parte 3: también atrapa la bala que falla y su brazo regresa',r['bo']==1 and r['ok']==8 and r['hp']==39,r)
        r=await ev("async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>u.n==='Kaminski');u.est={};u.acc=0;u.cg[Object.keys(u.cg)[0]]=8;z.hp=1;z.est={};DADOS.pinta();let ca=0;const c0=MAMV.cae;MAMV.cae=(...a)=>{ca++;return c0(...a)};DADOS.forza([18,18,18]);A.ataca(u,u.h.ac[0],z);for(let i=0;i<160&&(!ca||A.MSD);i++)await new Promise(r=>setTimeout(r,50));MAMV.cae=c0;return {ca,msd:!!A.MSD,bo:MAMV.BO.length,hp:z.hp}}")
        chk('al caer se le cae lo robado y no queda nada suyo',r['ca']>5 and not r['msd'] and r['bo']==0 and r['hp']==0,r)
        chk('sin errores de página',not E,E[:4]);await c.close()
        # ============ con menos movimiento va como antes ============
        c,g,E=await abre(b,reduced_motion='reduce');ev=g.evaluate;w=g.wait_for_timeout;await pelea(g);await w(900)
        r=await ev("(()=>{const e=document.querySelector('.ddC.z');return {fo:getComputedStyle(e.querySelector('.im .fo')).backgroundImage,ja:!!document.querySelector('.mvJau')}})()")
        x=await ev(ACC,["(D,A,z)=>A.pega(z,z.f.atq[0],{u:D.u[0],f:15})",5,0]);chk('con menos movimiento su carta es el dibujo de siempre y ataca como antes','z-hurtador' in r['fo'] and not r['ja'] and x['G']==[] and not x['er'],[r,x['G'],x['er']]);chk('sin errores de página (menos movimiento)',not E,E[:4]);await c.close()
        # ============ Miller y El Viejo ============
        c,g,E=await abre(b);ev=g.evaluate;w=g.wait_for_timeout;await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;CAMP.abrir();0");await w(900)
        r=await ev("(()=>{const f=n=>CAMP.fotoS(CAMP.P.plantel.find(s=>s.nom===n)),a=[f('Thomas Miller'),f('El Viejo')];CAMP.P.plantel.forEach(s=>{if(s.nom==='Thomas Miller')s.rt='ret/s-senalero-h3.jpg';if(s.nom==='El Viejo')s.rt='ret/s-zapador-h2.jpg'});return a.concat([f('Thomas Miller'),f('El Viejo')])})()")
        chk('Miller es el joven de la radio y El Viejo el señor de la pala; una partida guardada con la foto cambiada también se corrige',r==['s-radio.jpg','ret/s-zapador-h3.jpg']*2,r)
        r=await ev("DD_H.filter(h=>h.n==='Miller'||h.n==='El Viejo').map(h=>[h.n,h.img])");chk('en el lugar de pruebas llevan la misma cara',sorted(r)==[['El Viejo','ret/s-zapador-h3.jpg'],['Miller','s-radio.jpg']],r)
        chk('sin errores de página (campaña)',not E,E[:4]);await c.close();await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL)
asyncio.run(main())
