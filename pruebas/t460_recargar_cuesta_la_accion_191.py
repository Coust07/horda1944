# t460 · v0.99.191 · RECARGAR CUESTA LA ACCIÓN. Raúl, 28-dic 03:48: «la opción de recargar no le veo, como es acción rápida solo es darle siempre, no se pierde nada»;
# 03:55, a «¿hago que recargar cueste la acción?»: «sí, pues de que la escopeta tenga 3 escopetazos, después es cargar o hacer algo más, y ahí puede haber cartas como cargador rápido».
#   1) recargar gasta la acción del turno (ya no la rápida): después no dispara ni juega carta de acción, pero las rápidas sí;
#   2) lo de la v188 sigue: al frente y con un enemigo CERCA con reacción, además le pegan (desde la v0.99.213 ya no hay frente ni atrás: le pegan a cualquiera, ver t482);
#   3) las cartas que llenan el arma con la rápida siguen igual («Caja de munición», «Munición para todos», «Cinta nueva»);
#   4) el botón, las reglas, el tutorial y el búnker dicen lo nuevo; el robot recarga con la acción.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
AYU=re.search(r'AYU=r"""(.*?)"""',open(AQUI+'/t439_cartas_pactos_159.py',encoding='utf8').read(),re.S).group(1)
SEIS="['Sánchez','Kaminski','Dupree','Miller','El Viejo','Luján']"
async def abre(b,vp):
    c=await b.new_context(viewport=vp);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800);return c,g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c,g,E=await abre(b,dict(width=1280,height=720));ev=g.evaluate;w=g.wait_for_timeout
        await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0")
        s=open(AQUI+'/../campana.js',encoding='utf8').read();d=limpio(open(AQUI+'/../dados.js',encoding='utf8').read())
        chk('la versión es la 0.99.191 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=191)
        await ev(AYU);await ev("pelea(%s)"%SEIS)

        # ============ 1. LA REGLA ============
        r=await ev("""(async()=>{const o={},D=DADOS.D,Ka=U('Kaminski'),Du=U('Dupree'),N=n=>Object.values(DD_CARTAS).find(c=>c.n===n);
          const pon=u=>{lab0();D.i=D.ord.indexOf(u.id);Object.keys(u.cg).forEach(k=>u.cg[k]=0);D.z.forEach(z=>{z.dist=2;z.f=Object.assign({},z.f,{hab:[]})})};
          pon(Ka);let h=Ka.hp;await A.recargaU(Ka);o.atras=[Ka.cg.spring,Ka.acc,Ka.rap,h-Ka.hp];
          o.tiro=DADOS.noPuede(Ka,A.acDe(Ka,A.copia('cabeza')));o.base=DADOS.noPuede(Ka,Ka.h.ac[0]);o.rapida=DADOS.noPuede(Ka,A.acDe(Ka,A.copia('cafe')));
          pon(Ka);Ka.acc=1;await A.recargaU(Ka);o.sinAcc=[Ka.cg.spring,Ka.rap];
          pon(Ka);Ka.rap=1;await A.recargaU(Ka);o.sinRap=[Ka.cg.spring,Ka.acc];
          pon(Ka);Ka.cg.spring=3;await A.recargaU(Ka);o.medio=[Ka.cg.spring,Ka.acc];
          pon(Ka);Ka.cg.spring=5;await A.recargaU(Ka);o.lleno=[Ka.cg.spring,Ka.acc];
          pon(Ka);Ka.vacio=1;await A.recargaU(Ka);o.vacio=[Ka.cg.spring,Ka.acc];
          pon(Ka);Ka.base=1;D.sel={a:Ka.h.ac[0]};await A.recargaU(Ka);o.extra=[Ka.base,D.sel];
          pon(Du);D.z[2].dist=0;DADOS.forza([19]);h=Du.hp;await A.recargaU(Du);DADOS.forza([]);o.frente=[Du.cg.m97,Du.acc,Du.rap,h-Du.hp>0,D.z[2].rea];
          return o})()""")
        chk('recargar llena el cargador y gasta la ACCIÓN; la rápida queda libre',r['atras']==[5,1,0,0],r['atras'])
        chk('después de recargar ya no dispara una carta ni su ataque base en ese turno: «Ya usó su acción.»',r['tiro']=='Ya usó su acción.' and r['base']=='Ya usó su acción.',[r['tiro'],r['base']])
        chk('pero una carta rápida sí la puede jugar',r['rapida']=='',r['rapida'])
        chk('con la acción ya gastada no puede recargar',r['sinAcc']==[0,0],r['sinAcc'])
        chk('con la rápida gastada sí recarga: ya no depende de ella',r['sinRap']==[5,1],r['sinRap'])
        chk('con el cargador a medias también se puede (y cuesta lo mismo); lleno, no hace nada',r['medio']==[5,1] and r['lleno']==[5,0],[r['medio'],r['lleno']])
        chk('el que acaba de «Vaciar el cargador» sigue sin poder recargar en ese turno',r['vacio']==[0,0],r['vacio'])
        chk('recargar también se lleva el tiro extra pendiente y suelta el ataque que tenía elegido',r['extra']==[0,None],r['extra'])
        chk('lo de antes sigue: con un enemigo CERCA que tiene su reacción, además le pegan',r['frente']==[5,1,0,True,1],r['frente'])

        # ============ 2. EL «CARGADOR RÁPIDO» QUE YA EXISTÍA ============
        r=await ev("""(async()=>{const o={},D=DADOS.D,Ka=U('Kaminski'),Du=U('Dupree');
          lab0();Ka.cg.spring=0;const a=await play('Kaminski','muni',null,[]);o.muni=[a.no,Ka.cg.spring,Ka.acc,Ka.rap];o.luego=DADOS.noPuede(Ka,A.acDe(Ka,A.copia('cabeza')));
          lab0();Ka.cg.spring=0;Du.cg.m97=0;const m=await play('Sánchez','munit',null,[]);o.munit=[m.no,Ka.cg.spring,Du.cg.m97,U('Sánchez').acc,U('Sánchez').rap];
          o.cinta=(DD_CARTAS.cinta||{}).r?1:0;o.R=['muni','munit','cinta'].map(k=>DD_CARTAS[k]&&DD_CARTAS[k].r?1:0);return o})()""")
        chk('«Caja de munición» llena el arma con la rápida: el soldado conserva su acción y dispara en ese mismo turno',r['muni']==['',5,0,1] and r['luego']=='',[r['muni'],r['luego']])
        chk('«Munición para todos» llena a todo el pelotón con la rápida del sargento',r['munit']==['',5,5,0,1],r['munit'])
        chk('las tres cartas que llenan el arma siguen siendo rápidas (Caja de munición, Munición para todos, Cinta nueva)',r['R']==[1,1,1],r['R'])

        # ============ 3. LOS TEXTOS Y EL ROBOT ============
        chk('las reglas dicen que recargar cuesta la acción y nombran las cartas que llenan el arma con la rápida',d.count('<b>Recargar</b> cuesta la ACCIÓN del turno')==1 and d.count('«Caja de munición», «Munición para todos» y «Cinta nueva» llenan el arma con la rápida')==1 and d.count('<b>Recargar</b> cuesta la rápida')==0)
        chk('el turno, bien explicado: la acción es atacar, jugar carta de acción o recargar; la rápida ya no incluye recargar',d.count("o recargar. La rápida es una carta RÁPIDA o una orden de Sánchez")==1 and d.count("'Jugar una carta de acción, usar su ataque base o recargar.'")==1 and d.count("'Jugar una carta rápida o dar una orden.'")==1 and d.count('ambiar de fila')==0)
        chk('el aviso del tutorial, el letrero de las balas y el «cómo se juega» del búnker dicen lo nuevo, en español y en inglés',d.count('RECARGAR te cuesta la acción del turno.')==1 and d.count('RELOAD costs your action for the turn.')==1 and d.count('En 0 tiene que recargar, y eso le cuesta la acción del turno')==1 and s.count('RECARGAR te cuesta la acción del turno.')==1 and s.count('RELOAD costs your action for the turn.')==1 and (d+s).count('cuesta la rápida.</p>')==0 and d.count('eso le cuesta su rápida')==0)
        chk('el robot recarga con la acción: si trae carta de munición la juega antes, y si le sobra la acción rellena',d.count("if(!u.acc&&!u.vacio&&k&&u.cg[k]===0&&!O.some(o=>o.a.r&&['muni','munit','cinta'].includes(o.a.k))")==1 and d.count("if(D&&!D.fin&&!u.acc&&!u.vacio&&u.hp>0&&turno()===u&&recarga(u)&&!recOp(u))await recargaU(u)")==1)
        chk('sin errores de página (regla)',not E,E);await c.close()

        # ============ 4. EN LA PELEA DE VERDAD: EL BOTÓN ============
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c,g,E=await abre(b,vp);ev=g.evaluate;w=g.wait_for_timeout
            await ev("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Rezagado'];DADOS.pinta();0")
            await ev("DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
            for _ in range(400):
                await w(50)
                if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')"):break
            await w(500)
            # el que tiene el turno, con el cargador vacío, lejos de todos y con una rápida en la mano para que el turno no se cierre solo
            r=await ev("""(()=>{const D=DADOS.D,u=D.u.find(q=>q.id===D.ord[D.i]),k=Object.keys(u.cg)[0];if(!k)return {sin:u.n};D.z.forEach(z=>z.dist=2);u.cg[k]=0;u.acc=u.rap=0;D.mano=[DADOS._.copia('cafe')];DADOS.pinta();
              const b=document.querySelector('[data-dd=rec]'),B=b.getBoundingClientRect(),S=b.querySelector('small').getBoundingClientRect();return {n:u.n,k,max:u.h.ac.find(a=>a.id===k).cg,tx:b.innerText.replace(/\\s+/g,' ').trim(),dis:b.disabled,cabe:S.left>=B.left-1&&S.right<=B.right+1&&b.scrollWidth<=b.clientWidth+1,otros:[...document.querySelectorAll('.ba button')].map(e=>e.getBoundingClientRect()).every((R,i,L)=>L.every((Q,j)=>i===j||R.right<=Q.left+1||Q.right<=R.left+1||R.bottom<=Q.top+1||Q.bottom<=R.top+1))}})()""")
            if r.get('sin'):
                chk('(%s) el primero en turno no trae cargador: se salta este caso'%nom,True);await c.close();continue
            chk('(%s) el botón dice lo que cuesta: «RECARGAR · gasta la acción», y el letrero cabe en el botón sin encimarse con los otros'%nom,(not r['dis']) and r['tx'].upper().startswith('RECARGAR') and 'gasta la acción' in r['tx'] and r['cabe'] and r['otros'],r)
            await g.screenshot(path='/tmp/t460-%s-antes.png'%nom)
            await g.click('[data-dd=rec]');await w(900)
            q=await ev("""(()=>{const D=DADOS.D,u=D.u.find(q=>q.n===%s),k=Object.keys(u.cg)[0],b=document.querySelector('[data-dd=rec]'),t=D.u.find(q=>q.id===D.ord[D.i]);return {cg:u.cg[k],acc:u.acc,rap:u.rap,sigue:t===u,dis:b?b.disabled:null,log:D.log.slice(-2).map(l=>l[0]).join(' | ')}})()"""%json.dumps(r['n']))
            chk('(%s) al tocarlo: cargador lleno, acción gastada, rápida libre y el turno sigue abierto porque trae una carta rápida'%nom,q['cg']==r['max'] and q['acc']==1 and q['rap']==0 and q['sigue'] and q['dis'] is True and 'recarga' in q['log'],q)
            await g.screenshot(path='/tmp/t460-%s-despues.png'%nom)
            # con un enemigo CERCA y el soldado al frente, el botón avisa las dos cosas
            t=await ev("""(()=>{const D=DADOS.D,u=D.u.find(q=>q.n===%s),k=Object.keys(u.cg)[0];u.acc=0;u.cg[k]=0;u.fila=0;D.z[0].dist=0;D.z[0].rea=0;D.z[0].sre=0;DADOS.pinta();const b=document.querySelector('[data-dd=rec]'),B=b.getBoundingClientRect(),S=b.querySelector('small').getBoundingClientRect();
              return {op:!!DADOS._.recOp(u),tx:b.innerText.replace(/\\s+/g,' ').trim(),cabe:S.left>=B.left-1&&S.right<=B.right+1&&b.scrollWidth<=b.clientWidth+1}})()"""%json.dumps(r['n']))
            if t['op']:chk('(%s) con uno CERCA avisa «acción · te pegan», y también cabe'%nom,'acción · te pegan' in t['tx'] and t['cabe'],t)
            else:chk('(%s) ese enemigo no pega de cerca: no hay aviso que revisar'%nom,True)
            await g.screenshot(path='/tmp/t460-%s-tepegan.png'%nom)
            # sin rápida que usar, el turno se cierra solo después de recargar
            await ev("""(()=>{const D=DADOS.D,u=D.u.find(q=>q.n===%s),k=Object.keys(u.cg)[0];D.z.forEach(z=>z.dist=2);u.fila=u.h.fila;u.acc=0;u.rap=1;u.cg[k]=0;D.mano=[];DADOS.pinta()})()"""%json.dumps(r['n']))
            await g.click('[data-dd=rec]')
            for _ in range(80):
                await w(100)
                if await ev("(()=>{const D=DADOS.D;return !D||D.fin||(D.u.find(q=>q.id===D.ord[D.i])||{}).n!==%s})()"%json.dumps(r['n'])):break
            z=await ev("""(()=>{const D=DADOS.D;if(!D)return {fin:1};const u=D.u.find(q=>q.n===%s),k=Object.keys(u.cg)[0],t=D.u.find(q=>q.id===D.ord[D.i]);return {cg:u.cg[k],paso:t!==u}})()"""%json.dumps(r['n']))
            chk('(%s) si ya no le queda nada que hacer, después de recargar el turno pasa solo'%nom,z.get('fin') or (z['cg']==r['max'] and z['paso']),z)
            chk('(%s) sin errores de página'%nom,not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
