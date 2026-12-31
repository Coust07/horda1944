# t455 · v0.99.186 · Dos cosas que Raúl vio jugando (27-dic 23:42):
#   1) «cuando le hago clic para lo de quick event se pone la info del enemigo… sería quitárselo durante quick event y unos 5 segundos después
#      para que no se abra por accidente la info de nadie».
#   2) «hay varios nombres de armas que se salen» (foto: «Springfield 1903» fuera de su botón en ATAQUE BASE).
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
NOM=['Springfield 1903','Granada de mano','Escopeta M1897','Lanzallamas M2','Carabina M1','BAR M1918','Colt 1911','Garand M1','Culatazo','Puñetazo','Bayoneta','Cuchillo','Pala','Kar 98k capturado','Springfield de francotirador','Ithaca 37','Escopeta de trinchera con bayoneta','Pala de trinchera','Hacha de trinchera','Marro de demolición','Thompson','Luger capturada','Colt de mando','Lanzagranadas M7','Bazuca','Lanzallamas M2-2 de boquilla larga','Lanzallamas de asalto','Browning M1919','Browning M2 calibre .50']
# pone cada nombre en el arma del soldado en turno, repinta como el juego y mide su botón
MIDE="""(N=>{const R=e=>e.getBoundingClientRect(),D=DADOS.D,i0=D.i,u0=D.u.find(x=>x.id===D.ord[D.i]),u=u0&&u0.h.ac.length===2?u0:D.u.find(x=>x.hp>0&&x.h.ac.length===2);D.i=D.ord.indexOf(u.id);const a0=u.h.ac[0],o=[];
 for(const n of N){u.h.ac[0]=Object.assign({},a0,{n});DADOS.pinta();const B=document.querySelector('.ba .bs .ddB'),b=B.querySelector('b'),sp=B.querySelector('span'),rB=R(B),rb=R(b),bw=parseFloat(getComputedStyle(B).borderTopWidth),lh=parseFloat(getComputedStyle(b).lineHeight),g=document.createRange();g.selectNodeContents(b);const rr=g.getBoundingClientRect();
  o.push({n,tx:b.textContent,cl:B.className.replace(/\\s+/g,' ').trim(),lin:Math.round(rb.height/lh),cortado:b.scrollHeight>b.clientHeight+lh/2,sale:Math.max(rr.right-(rB.right-bw),(rB.left+bw)-rr.left,0),arriba:rb.top-(rB.top+bw),abajo:(rB.bottom-bw)-R(sp).bottom,px:parseFloat(getComputedStyle(b).fontSize),ocu:getComputedStyle(B).overflow})}
 u.h.ac[0]=a0;DADOS.pinta();const bs=document.querySelector('.ba .bs'),mc=document.querySelector('.mn .mc'),em=bs.querySelector('em'),S=[...document.querySelectorAll('[data-dd="carta"]')].map(e=>R(e)).filter(r=>r.top>innerHeight*.5),I=bs.querySelector('.ddB i');
 const SAL={o,bs:[R(bs).left,R(bs).right,R(bs).top],mano:mc?R(mc).left:null,cartasMano:[...document.querySelectorAll('.mn .ddA')].map(e=>R(e).left),et:R(em).top,sold:S.length?Math.max(...S.map(r=>r.bottom)):0,img:[R(I).width,R(I).height],emPx:parseFloat(getComputedStyle(document.querySelector('#dd')).fontSize)};D.i=i0;DADOS.pinta();return SAL})"""
async def pelea(b,w_,h_):
    c=await b.new_context(viewport=dict(width=w_,height=h_));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800)
    await g.evaluate("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=1;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Soldado infectado','Perro infectado'];DADOS.pinta();0")
    await g.evaluate("DADOS.modo(1);0");await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(400):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
    for _ in range(400):
        if await g.evaluate("(()=>{const D=DADOS.D;return !DADOS.ocup&&!document.querySelector('.ddPy')&&D.u.some(u=>u.id===D.ord[D.i])&&!!document.querySelector('.ba .bs .ddB')})()"):break
        await g.wait_for_timeout(100)
    await g.wait_for_timeout(300);return c,g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        s=open(os.path.dirname(os.path.abspath(__file__))+'/../campana.js',encoding='utf8').read();d=limpio(open(os.path.dirname(os.path.abspath(__file__))+'/../dados.js',encoding='utf8').read())
        chk('la versión es la 0.99.186 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=186)
        c,g,E=await pelea(b,1280,720);ev=g.evaluate;w=g.wait_for_timeout

        # ============ 2. LOS NOMBRES DE LAS ARMAS ============
        r=await ev(MIDE,NOM);o=r['o'];em=r['emPx']
        chk('se prueban los 29 nombres: los 13 de base y los 16 de la armería',len(o)==29 and all(x['tx']==x['n'] for x in o),[x['n'] for x in o if x['tx']!=x['n']])
        mal=[(x['n'],round(x['sale'],1)) for x in o if x['sale']>.5];chk('ningún nombre se sale de su botón por los lados',not mal,mal)
        mal=[(x['n'],round(x['arriba'],1),round(x['abajo'],1)) for x in o if x['arriba']<.5 or x['abajo']<.5];chk('ni por arriba ni por abajo: el nombre y el daño caben completos',not mal,mal)
        mal=[x['n'] for x in o if x['cortado']];chk('ninguno queda cortado con puntos suspensivos',not mal,mal)
        chk('y aunque un nombre nuevo no cupiera, el botón ya no deja pintar nada afuera',all(x['ocu']=='hidden' for x in o),o[0]['ocu'])
        L={x['n']:x['lin'] for x in o}
        chk('los cortos van en un renglón; los largos bajan a dos, y solo el más largo a tres',L['Springfield 1903']==1 and L['Cuchillo']==1 and L['Marro de demolición']==2 and L['Springfield de francotirador']==2 and L['Escopeta de trinchera con bayoneta']==3 and max(L.values())==3 and sum(1 for v in L.values() if v==3)==1,L)
        chk('la letra más chica (los de 20 letras o más) sigue legible: 11 px en 1280×720',min(x['px'] for x in o)>=10.9 and max(x['px'] for x in o)<=13.6,sorted({x['px'] for x in o}))
        chk('los botones no se enciman con la mano de cartas',r['mano'] is not None and r['bs'][1]<=r['mano']+.5 and all(x>=r['bs'][1] for x in r['cartasMano']),(r['bs'],r['mano'],r['cartasMano']))
        chk('ni suben a tapar las cartas de los soldados (el letrero ATAQUE BASE queda donde estaba)',r['et']>=r['sold']-.5,(r['et'],r['sold']))
        chk('el dibujo del arma sigue viéndose (2.4 de ancho)',abs(r['img'][0]/em-2.4)<.05 and r['img'][1]>2.6*em,(r['img'],em))

        # ============ 1. EVENTOS RÁPIDOS SIN FICHAS POR ACCIDENTE ============
        chk('el código avisa del evento en el parry, en los juegos de los jefes y en «Aguanten la línea»',d.count('raiz.append(e);qeIni();')==1 and d.count('fue=1;qeFin();')==1 and d.count('}).finally(qeFin);')==1 and d.count('else{qeIni();try{await guerra(x,R,PE,S)}finally{qeFin()}}')==1)
        # si a ellos les tocó primero, el aro de un parry pudo salir hace menos de 5 s: se espera a que pase su bloqueo antes de medir el arranque
        for _ in range(80):
            if not await ev("DADOS._.qeNo()"):break
            await w(100)
        r=await ev("({ms:DADOS._.QE_MS,no:DADOS._.qeNo(),en:DADOS._.qeEn()})");chk('son 5 segundos, y al empezar la pelea no hay bloqueo',r=={'ms':5000,'no':False,'en':False},r)
        # que les toque a ellos (no es mi turno): ahí el clic en una carta abre su ficha
        IDS=await ev("(()=>{const D=DADOS.D;window.__i0=D.i;D.i=D.ord.indexOf(D.z[0].id);DADOS.pinta();return {z:D.z.map(z=>z.id),u:D.u.map(u=>u.id),zn:D.z[0].n,un:D.u[0].n}})()")
        zc=f'[data-dd="carta"][data-id="{IDS["z"][0]}"]';uc=f'[data-dd="carta"][data-id="{IDS["u"][0]}"]'
        hay=lambda:ev("!!document.querySelector('#dd .ddS')")
        async def cierra():
            if await hay():await ev("document.querySelector('#dd .ddS .x').click()");await w(150)
        await g.click(zc);await w(200);chk('sin evento: en el turno de ellos, tocar a un enemigo abre su ficha (como siempre)',await hay());await cierra()
        # durante el aro del parry
        GOLPE="""([off])=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u[0];D.u.forEach(q=>{q.est={};q.hp=q.max});D.z.forEach(q=>{q.est={};q.dist=0;q.hp=q.max=200});A.parBot=off===null?null:()=>off;DADOS.forza([19]);window.__fin=0;A.pega(z,z.f.atq[0],{u}).then(()=>{window.__fin=1;DADOS.forza([]);A.parBot=null});return 1}"""
        async def aro():
            for _ in range(200):
                if await ev("!!document.querySelector('.ddPy')"):return True
                await w(20)
            return False
        async def fin():
            for _ in range(300):
                if await ev("window.__fin===1"):return True
                await w(30)
            return False
        await ev(GOLPE,[None]);sale=await aro();bx=await g.locator(zc).bounding_box();en=await ev("DADOS._.qeEn()")
        await g.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2);await w(250)
        r=await ev("({s:!!document.querySelector('#dd .ddS'),u:DADOS._.parUlt&&DADOS._.parUlt.dt<9000,no:DADOS._.qeNo()})")
        chk('sale el aro del parry y el juego sabe que hay un evento corriendo',sale and en,(sale,en))
        chk('el clic sobre un enemigo cuenta para el parry y NO abre su ficha',r['u'] and not r['s'],r);await cierra()
        await fin();await w(200);en=await ev("({en:DADOS._.qeEn(),no:DADOS._.qeNo()})");chk('al acabar el aro ya no hay evento, pero el bloqueo sigue',en=={'en':False,'no':True},en)
        await ev("(()=>{const D=DADOS.D;D.i=D.ord.indexOf(D.z[0].id);DADOS.pinta()})()")
        await g.click(zc);await w(200);a=await hay();await cierra();await g.click(uc);await w(200);b2=await hay();await cierra()
        chk('en los 5 segundos siguientes, tocar a un enemigo o a un soldado no abre la ficha de nadie',not a and not b2,(a,b2))
        r=[]
        for sel in ('.ba .yo','.tn','[data-dd="ficha"]'):
            n=await g.locator(sel).count()
            if n:await g.locator(sel).first.click(force=True);await w(150);r.append((sel,await hay()));await cierra()
        chk('tampoco el retrato, la fila de turnos ni el botón «?»',len(r)>=2 and not any(x[1] for x in r),r)
        await g.click('[data-dd="log"]');await w(200);a=await ev("(document.querySelector('#dd .ddS h3')||{}).textContent||''");await cierra()
        chk('lo que no es la ficha de alguien sigue abriendo (el registro)',a=='REGISTRO',a)
        await g.click(zc,button='right');await w(200);a=await hay();await cierra()
        chk('el clic derecho, que no es el del evento, sí abre la ficha ya que acabó el aro',a)
        await ev("DADOS._.qeT=performance.now()+400;0");await w(600);await g.click(zc);await w(200);a=await hay();await cierra()
        chk('pasado el bloqueo, tocar a un enemigo vuelve a abrir su ficha',a)
        # el bloqueo dura 5 s de verdad
        await ev(GOLPE,[None]);await aro();await g.keyboard.press('Space');await w(60);q=await ev("DADOS._.qeT-performance.now()");await fin();t0=await ev("performance.now()")      # se mide al tocar: desde la v0.99.197 el que pega tarda más en regresar a su carta
        chk('tocar con ESPACIO también deja el bloqueo de 5 s',4300<q<=5000,q)
        await ev("(()=>{const D=DADOS.D;D.i=D.ord.indexOf(D.z[0].id);DADOS.pinta()})()")
        # v0.99.212: se mide con lo que le queda al bloqueo (antes eran 3.6 s fijos desde que acababa el golpe; como el toque de ESPACIO cae antes del cierre, el golpe tarda más de 1 s en acabar y el bloqueo ya había vencido: fallaba igual en la v0.99.211)
        q2=await ev("DADOS._.qeT-performance.now()");await w(max(0,q2-1100));await g.click(zc);await w(150);a=await hay();await cierra();await w(1600);await g.click(zc);await w(200);b2=await hay();await cierra()
        chk('a los 4 s todavía no abre y a los 5 y pico ya abre',not a and b2,(a,b2))
        # si no toca (falla) y da un clic tarde
        await ev(GOLPE,[None]);await aro();await fin();await ev("(()=>{const D=DADOS.D;D.i=D.ord.indexOf(D.z[0].id);DADOS.pinta()})()");await g.click(zc);await w(200);a=await hay();await cierra()
        r=await ev("DADOS._.parUlt.r");chk('si falla el parry y da el clic tarde, tampoco abre la ficha',r==0 and not a,(r,a))
        # durante cualquier evento (los juegos de los jefes, los aros de la línea): ni clic ni clic derecho
        await ev("DADOS._.qeT=0;DADOS._.qeIni();0");await g.click(zc);await w(150);a=await hay();await cierra();await g.click(zc,button='right');await w(150);b2=await hay();await cierra()
        chk('mientras corre un evento rápido, ni el clic ni el clic derecho abren fichas',not a and not b2,(a,b2))
        r=await ev("(()=>{const A=DADOS._,p=performance.now.bind(performance),o={};performance.now=()=>p()+46000;o.viejo=[A.qeEn(),A.qeNo()];performance.now=p;A.qeFin();o.fin=[A.qeEn(),A.qeNo()];return o})()")
        chk('si un evento no avisara que acabó, el bloqueo se quita solo a los 45 s',r['viejo']==[False,False] and r['fin']==[False,True],r)
        await ev("DADOS._.qeT=0;0")
        # la carta de la mano tampoco se alza por accidente
        n=await g.locator('.mn .ddA').count()
        if n:
            await ev("DADOS._.qeIni();DADOS._.qeFin();0");await g.locator('.mn .ddA').first.click(force=True);await w(250);a=await ev("!!document.querySelector('.ba .dx')");await ev("DADOS._.qeT=0;0");await g.locator('.mn .ddA').first.click(force=True);await w(250);b2=await ev("!!document.querySelector('.ba .dx')")
            chk('en el bloqueo tampoco se alza una carta de la mano; después sí',not a and b2,(a,b2))
        chk('sin errores de JavaScript (1280×720)',not E,E[:3]);await c.close()

        # ============ EN TELÉFONO (844×390) ============
        c,g,E=await pelea(b,844,390);r=await g.evaluate(MIDE,NOM);o=r['o']
        mal=[(x['n'],round(x['sale'],1),round(x['arriba'],1),round(x['abajo'],1)) for x in o if x['sale']>.5 or x['arriba']<.3 or x['abajo']<.3 or x['cortado']]
        chk('teléfono: los 29 nombres caben igual',len(o)==29 and not mal,mal)
        chk('teléfono: sin encimarse con la mano ni con los soldados',r['bs'][1]<=r['mano']+.5 and r['et']>=r['sold']-.5,(r['bs'],r['mano'],r['et'],r['sold']))
        chk('sin errores de JavaScript (teléfono)',not E,E[:3]);await c.close()
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal')
    if MAL:print('MAL:',MAL)
asyncio.run(main())
