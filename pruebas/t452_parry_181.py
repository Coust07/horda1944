# t452 · v0.99.181 · PARRY, prototipo (etapa 1 del documento «Parry en todos los combates», aprobado por Raúl el 27-dic: «Sí con tus propuestas»).
# Cuando el golpe normal de un enemigo ya conectó, un aro se cierra sobre el soldado. Un toque:
#   exacto = no recibe nada y devuelve un disparo sin d20 · verde = la mitad · fallo o sin tocar = completo, como siempre.
# Etapa 1: solo en «Probar enemigos» (fuera de la campaña), sin cambiar el daño de nadie, y lo apaga el botón EVENTOS.
# v0.99.212: ya sale también en la campaña y, con aro, el golpe viene más fuerte (eso lo revisa t481); aquí se ajustaron las dos revisiones que decían que en campaña no salía.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:800])
# un golpe normal del zombi zi al soldado un, con el d20 que conecta (19); off = cuándo toca el jugador respecto al cierre del aro (ms), None = no toca
GOLPE="""async([zn,un,off,pre])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn),u=D.u.find(q=>q.n===un);D.u.forEach(q=>{q.est={};q.tmp=0;q.hp=q.max;q.ctrU=1});D.z.forEach(q=>{q.est={};q.dist=0;q.hp=q.max=200});D.barr=0;
 if(pre)(new Function('D','u','z','A',pre))(D,u,z,A);let inf=null;A.parBot=(a,b,i)=>{inf=i;return off};DADOS.forza([19]);const h0=u.hp,z0=z.hp,L0=D.log.length,t=performance.now();await A.pega(z,z.f.atq[0],{u});DADOS.forza([]);A.parBot=null;
 const log=D.log.slice(L0).map(x=>typeof x==='string'?x:(x.t||x.tx||x[0]||JSON.stringify(x))).join(' | ');return {ms:Math.round(performance.now()-t),u:h0-u.hp,z:z0-z.hp,aro:!!inf,inf:inf&&{d:Math.round(inf.d),an:Math.round(inf.an),ta:Math.round(inf.ta),ea:Math.round(inf.ea),ed:Math.round(inf.ed)},par:inf?A.parUlt:null,log,est:Object.keys(u.est)}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=1;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Soldado infectado','Perro infectado'];DADOS.pinta();0")
        await ev("DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        G=lambda zn,un,off,pre='':g.evaluate(GOLPE,[zn,un,off,pre])
        chk('la pelea de «Probar enemigos» no es de campaña y los eventos están encendidos',await ev("!DADOS.D.camp&&DREF.on()&&DADOS.refl==1"))

        # que sea el turno de un soldado y nadie se esté moviendo: si a un enemigo le tocó primero, su golpe ya sacó un aro por su cuenta
        for _ in range(400):
            if await ev("(()=>{const D=DADOS.D;return !DADOS.ocup&&!document.querySelector('.ddPy')&&D.u.some(u=>u.id===D.ord[D.i])})()"):break
            await w(100)
        await ev("localStorage.removeItem('nmd1944_parry_visto');0")
        # ============ 1. LAS DOS PRIMERAS VECES: más lento y con letrero ============
        r=await G('Rezagado','Sánchez',0)
        chk('la primera vez el aro va 25 % más lento (Rezagado: 1000 → 1250 ms)',r['aro'] and r['inf']['d']==1250,r)
        t=asyncio.ensure_future(G('Rezagado','Sánchez',None));await w(900);h=await ev("(()=>{const e=document.querySelector('.ddPy');return e?{b:(e.querySelector('b')||{}).textContent||'',n:document.querySelectorAll('.ddPy').length}:null})()");r=await t
        chk('y trae el letrero que dice qué hacer',bool(h) and 'TOCA CUANDO SE CIERRE' in h['b'] and h['n']==1,h)
        r=await G('Rezagado','Sánchez',None)
        chk('a la tercera ya va a su velocidad (1000 ms) y sin letrero',r['inf']['d']==1000 and await ev("JSON.parse(localStorage.getItem('nmd1944_parry_visto')).n")==2,r)

        # ============ 2. LOS TRES RESULTADOS ============
        r=await G('Rezagado','Sánchez',0)
        chk('EXACTO: no recibe daño, ni el efecto del golpe, y le devuelve un disparo al enemigo',r['par']['r']==2 and r['u']==0 and r['z']>0 and r['est']==[] and 'Parry exacto' in r['log'] and 'le devuelve el disparo' in r['log'],r)
        r=await G('Rezagado','Sánchez',-130)
        m=re.search(r'(\d+) de daño se quedan en (\d+)',r['log'])
        chk('VERDE: recibe la mitad (redondeada hacia abajo, mínimo 1) y el enemigo no recibe nada',r['par']['r']==1 and bool(m) and int(m.group(2))==max(1,int(m.group(1))//2) and r['u']==int(m.group(2)) and r['z']==0,r)
        r=await G('Rezagado','Sánchez',None)
        m=re.search(r'(\d+) de daño\.',r['log'])
        chk('SIN TOCAR: recibe el golpe completo, como siempre',r['par']['r']==0 and bool(m) and r['u']==int(m.group(1)) and r['z']==0,r)
        r=await G('Rezagado','Sánchez',-600)
        chk('tocar demasiado pronto cuenta como fallo',r['par']['r']==0 and r['par']['dt']==-600 and r['u']>0,r)
        r=await G('Rezagado','Sánchez',125)
        chk('un poco tarde todavía es verde',r['par']['r']==1,r)
        r=await G('Rezagado','El Viejo',0)
        chk('quien no trae arma de fuego a la mano devuelve el golpe con lo que tenga; siempre devuelve algo',r['par']['r']==2 and r['z']>0 and ('le devuelve' in r['log']),r)

        # ============ 3. SEGÚN EL ENEMIGO Y SEGÚN EL SOLDADO ============
        a=await G('Rezagado','El Viejo',None);b2=await G('Soldado infectado','El Viejo',None);c2=await G('Perro infectado','El Viejo',None)
        chk('el aro se cierra según la velocidad de la ficha: Rezagado 1000 ms, Soldado infectado 700, Perro infectado 400',[a['inf']['d'],b2['inf']['d'],c2['inf']['d']]==[1000,700,400],[a['inf'],b2['inf'],c2['inf']])
        chk('ventanas de arranque en normal: verde 165 antes y 120 después, exacta 65 antes y 55 después (El Viejo, Destreza 10)',a['inf']=={'d':1000,'an':165,'ta':120,'ea':65,'ed':55},a['inf'])
        s=await G('Rezagado','Sánchez',None)
        chk('la Destreza ensancha la ventana 5 % por punto (Sánchez, Destreza 14: +10 %)',s['inf']['an']==182 and s['inf']['ea']==72,s['inf'])
        await ev("DADOS.cfg.dif=2;0");d2=await G('Rezagado','El Viejo',None);await ev("DADOS.cfg.dif=0;0");d0=await G('Rezagado','El Viejo',None);await ev("DADOS.cfg.dif=1;0")
        chk('la dificultad cambia velocidad y ventana: difícil 750 ms y 125/95; fácil 1300 ms y 205/145',[d2['inf']['d'],d2['inf']['an'],d2['inf']['ta'],d0['inf']['d'],d0['inf']['an'],d0['inf']['ta']]==[750,125,95,1300,205,145],[d2['inf'],d0['inf']])
        chk('y el golpe con aro no tarda más que antes (menos de 3.6 s con el enemigo más lento)',a['ms']<3600 and c2['ms']<3600,[a['ms'],c2['ms']])

        # ============ 4. CUÁNDO NO HAY PARRY ============
        r=await G('Rezagado','Sánchez',0,"u.est.der=1")
        chk('derribado no puede hacer parry: no sale aro y le entra completo',not r['aro'] and r['u']>0 and r['z']==0,r)
        r=await G('Rezagado','Sánchez',0,"u.est.atu=1");r2=await G('Rezagado','Sánchez',0,"u.est.par=1")
        chk('aturdido o paralizado tampoco',not r['aro'] and not r2['aro'] and r['u']>0,[r,r2])
        await ev("DREF.cambia();0");r=await G('Rezagado','Sánchez',0);on=await ev("DREF.on()");await ev("DREF.cambia();0")
        chk('con EVENTOS apagado no sale aro y el golpe es el de siempre',not on and not r['aro'] and r['u']>0 and r['z']==0,r)
        # v0.99.212: el parry ya entró a la campaña (t481); antes de eso aquí se revisaba que NO saliera
        r=await G('Rezagado','Sánchez',0,"D.camp={zDan:1}");await ev("DADOS.D.camp=null;0")
        chk('en una pelea de campaña ya sale también (desde la v0.99.212)',r['aro'] and r['par']['r']==2,r)
        r=await G('Rezagado','Sánchez',0,"D.camp={zDan:1};A.parCamp=0");await ev("DADOS.D.camp=null;DADOS._.parCamp=1;0")
        chk('y el interruptor de campaña (parCamp) lo puede quitar',not r['aro'] and r['u']>0,r)
        await ev("DADOS.forza([4]);0");r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(q=>q.n==='Sánchez');u.est={};u.hp=u.max;let n=0;A.parBot=()=>{n++;return 0};const h=u.hp;await A.pega(z,z.f.atq[0],{u});A.parBot=null;DADOS.forza([]);return {n,u:h-u.hp}}""")
        chk('si el d20 del enemigo falla contra la CA no hay aro: el dado sigue mandando',r=={'n':0,'u':0},r)

        # ============ 5. EL TOQUE DE VERDAD ============
        fin=await ev("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/TERMINAR/.test(x.textContent));const r=b.getBoundingClientRect();return [Math.round(r.left+r.width/2),Math.round(r.top+r.height/2)]})()")
        i0=await ev("DADOS.D.i+':'+DADOS.D.ronda")
        t=asyncio.ensure_future(G('Rezagado','Sánchez',None))
        await g.wait_for_function("!!document.querySelector('.ddPy.ya')",timeout=8000,polling=10);await g.mouse.click(fin[0],fin[1]);r=await t
        chk('un clic de verdad cuando el aro ya se puso verde cuenta (verde o exacto)',r['par']['r'] in (1,2),r)
        chk('y ese clic es del parry: aunque caiga sobre TERMINAR TURNO, el turno no se acaba',await ev("DADOS.D.i+':'+DADOS.D.ronda")==i0,[i0,await ev("DADOS.D.i+':'+DADOS.D.ronda")])
        t=asyncio.ensure_future(G('Rezagado','Sánchez',None))
        await g.wait_for_function("!!document.querySelector('.ddPy.ya')",timeout=8000,polling=10);await g.keyboard.press(' ');r=await t
        chk('ESPACIO también',r['par']['r'] in (1,2),r)
        await w(700)
        chk('al terminar no queda ningún aro en pantalla',await ev("document.querySelectorAll('.ddPy').length")==0)
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
asyncio.run(main())
