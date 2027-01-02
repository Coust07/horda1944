# t481 · v0.99.212 · EL PARRY ENTRA A LA CAMPAÑA (Raúl, 30-dic 13:14: «vamos con el 3 y 4»; las cinco decisiones son del 27-dic, documento «Parry en todos los combates»).
#   · el aro sale en todas las peleas de la campaña; con REFLEJOS: NO (Opciones) no hay aro ni aumento: todo queda como antes
#   · con aro, el golpe normal viene MAS % más fuerte (lo fijó el bot) y se ve en la cuenta de los dados
#   · los jefes pegan en dos tiempos: dos aros, la mitad del daño en cada uno, y solo devuelven el disparo si se paran los dos · los brazos de Mammon, un aro cada uno
#   · los 9 que emboscan, acechan o se esconden amagan: el aro se detiene un instante y luego cierra
#   · la primera vez: letrero, consejo («PARRY…») y la hoja «¿Y cuando me pegan?» de la guía · todo en español y en inglés · el bot sabe hacer parry (simPar) para medir
# Corre contra :8766 (o el puerto que se le pase). Correr sola: mide tiempos.
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
# una pelea de campaña de verdad (D.camp) con los cuatro del capítulo 1 contra Z
CAMPA="""async([Z,tab])=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['El Viejo','Thomas Miller','Eddie Russo'].map(q),U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s))];U[0].fila=0;U[1].fila=0;U[2].fila=1;U[3].fila=1;const bar=CAMP.ddBaraja(U);
 window.__fin=DADOS.campana({U,Z,bar,tab:tab||'trinchera',mus:0});return U.map(u=>[u.nom,u.n])}"""
# un golpe normal (ataque k, o el que se le pase) del enemigo zn al soldado un, con el d20 que conecta (19).
# A los soldados se les quita el carácter para la prueba (a cada campaña le toca uno al azar y algunos cambian el daño que entra).
# También se les da por usado el Túnel (31-dic): a El Viejo le toca al azar en unas campañas y le hace fallar el primer golpe cuerpo a cuerpo de la ronda.
# offs = cuándo toca el jugador en cada aro, en ms respecto al cierre (null = no toca · 'alto' = a la mitad del amago)
GOLPE="""async([zn,un,offs,k,pre])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn),u=D.u.find(q=>q.n===un||q.nom===un);D.u.forEach(q=>{q.est={};q.tmp=0;q.hp=q.max;q.ctrU=1;q.tunR=D.ronda;if(q.h)q.h.car=null});D.z.forEach(q=>{q.est={};q.dist=0;q.hp=q.max=Math.max(q.max,500)});D.barr=0;if(pre)(new Function('D','u','z','A',pre))(D,u,z,A);
 A.FRV.fin=0;A.FRV.i=0;A.FRV.t=-1e9;const F0=A.FRV.log.length;const I=[];window.__I=I;let j=0,suma=null;const d0=DTIRO.dados;DTIRO.dados=function(L,o){suma=o&&o.suma;return d0.apply(this,arguments)};
 A.parBot=(a,b,i)=>{const e=[...document.querySelectorAll('.ddPy')].pop(),bb=e&&e.querySelector('b'),inf={d:Math.round(i.d),n:i.n,tc:i.tc,sale:performance.now(),am:i.am?{en:i.am.en,ms:i.am.ms,fin:i.am.fin,dT:i.am.dT}:null,rot:bb?bb.textContent:'',pip:e?[...e.querySelectorAll('u s')].map(s=>s.className?1:0).join(''):'',amV:null,an:Math.round(i.an),ea:Math.round(i.ea)};I.push(inf);
  if(i.am){const tm=i.tc-i.am.dT+i.am.en*i.d+i.am.ms*.6;setTimeout(()=>{inf.amV=!!(e&&e.classList.contains('am'))},Math.max(0,tm-performance.now()))}
  const o=offs[j++];return o==null?null:o==='alto'?-(i.am.fin+i.am.ms/2):o};
 DADOS.forza([19]);const h0=u.hp,z0=z.hp,L0=D.log.length,t=performance.now();try{await A.pega(z,k&&typeof k==='object'?k:z.f.atq[k||0],{u})}finally{DADOS.forza([]);A.parBot=null;DTIRO.dados=d0}
 const log=D.log.slice(L0).map(x=>typeof x==='string'?x:(x.t||x.tx||x[0]||JSON.stringify(x))).join(' | ');return {ms:Math.round(performance.now()-t),u:h0-u.hp,z:z0-z.hp,I,r:I.length?A.parUlt.r:null,log,suma,est:Object.keys(u.est),dijo:A.FRV.log.slice(F0).map(x=>x[1]),max:u.max}}"""
# lo que dice la cuenta de los dados: «7 +4 +50 % = 17» → (11, 50, 17) · sin aumento: «7 +4 = 11» → (11, 0, 11) · red() redondea como el juego (la mitad, hacia arriba)
red=lambda x:int(x+.5)
def cuenta(s):
    m=re.match(r'^(\d+)(?: ([+−-]) ?(\d+))?(?: \+(\d+) %)? = (\d+)$',s or '')
    if not m:
        x=re.match(r'^(\d+) × (\d+) = (\d+)$',s or '')   # 20 natural: «12 × 2 = 24». Al derribado, aturdido o paralizado le pegan con ventaja: el segundo d20 va libre y 1 de cada 20 veces sale crítico (la prueba fallaba 1 de cada 7 corridas por esto)
        if x:return (int(x.group(3)),0,int(x.group(3)))
        return (int(s),0,int(s)) if (s or '').isdigit() else None
    b=int(m.group(1))+(0 if m.group(3) is None else int(m.group(3))*(1 if m.group(2)=='+' else -1));return (b,int(m.group(4) or 0),int(m.group(5)))
AMAGAN=['Emboscador','Paracaidista infectado','Comando infectado','Cavador','Ladrón de botas','El Trapero','Los Gemelos','El Payaso','El Sastre']
JEFES=['El Sacristán','El Trapero','Los Gemelos','El Zancudo','El Payaso','El Impenitente','El Notario','La Comadrona','El Coro','El Sastre','El Tamborilero','El Huésped','Mammon','Abaddon','Azazel','Legión','La Entidad']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);E=[]
        async def abre(Z,idi='es',tuto='{"todo":1}',visto='{"n":9,"d":9}',vp=None,**k):
            c=await b.new_context(viewport=vp or dict(width=1280,height=720),**k);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s');if(!sessionStorage.getItem('__ya')){sessionStorage.setItem('__ya','1');localStorage.setItem('nmd_tuto','%s');%s}}catch(e){}"%(idi,tuto,"localStorage.setItem('nmd1944_parry_visto','%s')"%visto if visto else "localStorage.removeItem('nmd1944_parry_visto')"))
            await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);await g.evaluate(CAMPA,[Z,None])
            for _ in range(900):
                await g.wait_for_timeout(50)
                if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
            return c,g
        async def quieto(g):
            # que sea el turno de un soldado y nadie se esté moviendo
            for _ in range(500):
                if await g.evaluate("(()=>{const D=DADOS.D;return !DADOS.ocup&&!document.querySelector('.ddPy')&&D.u.some(u=>u.id===D.ord[D.i])})()"):break
                await g.wait_for_timeout(100)
            await g.wait_for_timeout(300)
        MAS=None

        # ============ 1. EN LA CAMPAÑA YA SALE EL ARO, Y EL GOLPE VIENE MÁS FUERTE ============
        c,g=await abre(['Soldado infectado','Emboscador','Caminante']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        MAS=round(100*await ev("DADOS._.parMas"))
        chk('es una pelea de campaña, con los reflejos encendidos y el parry de campaña puesto',await ev("!!DADOS.D.camp&&DREF.on()&&DADOS.refl==1&&DADOS._.parCamp===1"))
        chk('el aumento es un número entero de 30 a 65 %% (quedó en %s %%)'%MAS,30<=MAS<=65 and MAS==int(MAS),MAS)
        r=await G('Soldado infectado','Sánchez',[None]);q=cuenta(r['suma'])
        chk('en la campaña sale el aro en el golpe normal de un enemigo',len(r['I'])==1 and r['I'][0]['n']==0 and r['I'][0]['am'] is None and r['I'][0]['d']==700,r)
        chk('con aro el golpe viene %d %% más fuerte y la cuenta de los dados lo dice («7 +4 +%d %% = …»)'%(MAS,MAS),bool(q) and q[1]==MAS and q[2]==q[0]+red(q[0]*MAS/100) and ('+%d %%'%MAS) in r['suma'],r['suma'])
        chk('sin tocar le entra eso mismo, completo',r['r']==0 and r['u']==q[2] and r['z']==0 and ('%d de daño.'%q[2]) in r['log'],r)
        r=await G('Soldado infectado','Sánchez',[0]);q=cuenta(r['suma'])
        chk('EXACTO: no recibe nada y le devuelve el disparo',r['r']==2 and r['u']==0 and r['z']>0 and 'Parry exacto' in r['log'] and 'le devuelve el disparo' in r['log'] and r['est']==[],r)
        r=await G('Soldado infectado','Sánchez',[-110]);q=cuenta(r['suma']);m=re.search(r'(\d+) de daño se quedan en (\d+)',r['log'])
        chk('CERCA: recibe la mitad de lo que venía (ya con el aumento)',r['r']==1 and bool(m) and bool(q) and int(m.group(1))==q[2] and int(m.group(2))==max(1,q[2]//2) and r['u']==int(m.group(2)) and r['z']==0 and 'lo bloquea a medias' in r['log'],[r,q])
        r=await G('Soldado infectado','Eddie Russo',[None],1);q=cuenta(r['suma'])
        chk('también en los disparos («Tiro perdido»)',len(r['I'])==1 and bool(q) and q[1]==MAS and r['u']==q[2],r)

        # a medias sigue diciendo su frase de bloqueo: «le dolió» (la quinta parte de su vida) se mide sin el aumento del aro
        mx=await ev("DADOS.D.u.find(q=>q.nom==='Eddie Russo').max");B=next(x for x in range(4,60) if (x+red(x*MAS/100))//2>=.2*mx>x//2);B2=next(x for x in range(4,80) if x//2>=.2*mx)
        await ev("window.__frp=Object.assign({},DADOS._.FRP);DADOS._.FRP.b=1;DADOS._.FRP.h=1;0")
        r=await G('Soldado infectado','Eddie Russo',[-110],{'n':'Culatazo de prueba','b':30,'d':'0d6+%d'%B,'t':'golpe','al':0,'ef':[]})
        r2=await G('Soldado infectado','Eddie Russo',[-110],{'n':'Culatazo de prueba','b':30,'d':'0d6+%d'%B2,'t':'golpe','al':0,'ef':[]})
        r3=await G('Soldado infectado','Eddie Russo',[None],{'n':'Culatazo de prueba','b':30,'d':'0d6+%d'%B,'t':'golpe','al':0,'ef':[]})
        await ev("Object.assign(DADOS._.FRP,window.__frp);0")
        chk('bloquear a medias sigue sacando su frase de bloqueo aunque el golpe venga más fuerte (golpe de %d que con aro es de %d: le entran %d de %d de vida)'%(B,B+red(B*MAS/100),(B+red(B*MAS/100))//2,mx),r['r']==1 and r['u']==(B+red(B*MAS/100))//2 and r['dijo'][:1]==['b'],r)
        chk('si aun sin el aumento le hubiera quitado la quinta parte de la vida, se duele (golpe de %d)'%B2,r2['r']==1 and r2['dijo'][:1]==['h'],r2)
        chk('y el golpe completo que no paró le duele como siempre',r3['r']==0 and r3['dijo'][:1]==['h'],r3)

        # ============ 2. CUÁNDO NO HAY ARO NI AUMENTO ============
        await ev("DREF.cambia();0");r=await G('Soldado infectado','Sánchez',[0]);on=await ev("DREF.on()");await ev("DREF.cambia();0");q=cuenta(r['suma'])
        chk('con REFLEJOS: NO no hay aro ni aumento: el golpe es el de siempre',not on and r['I']==[] and bool(q) and q[1]==0 and r['u']==q[2] and '%' not in r['suma'],r)
        chk('y al volver a encenderlos regresa',await ev("DREF.on()"))
        V=[]
        for e in ('der','atu','par'):
            r=await G('Soldado infectado','Sánchez',[0],0,"u.est.%s=1"%e);q=cuenta(r['suma']);V.append(r['I']==[] and bool(q) and q[1]==0 and r['u']==q[2] or r)
        chk('derribado, aturdido o paralizado no puede hacer parry: tampoco le suben el golpe',all(v is True for v in V),V)
        await ev("DADOS.forza([4]);0");r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(q=>q.n==='Sánchez');u.est={};u.hp=u.max;let n=0;A.parBot=()=>{n++;return 0};const h=u.hp;await A.pega(z,z.f.atq[0],{u});A.parBot=null;DADOS.forza([]);return {n,u:h-u.hp}}""")
        chk('si el d20 del enemigo falla no hay aro: el dado sigue mandando',r=={'n':0,'u':0},r)
        await ev("DADOS._.parCamp=0;0");r=await G('Soldado infectado','Sánchez',[0]);await ev("DADOS._.parCamp=1;0");q=cuenta(r['suma'])
        chk('el interruptor de campaña (parCamp) lo quita de golpe, por si hiciera falta',r['I']==[] and bool(q) and q[1]==0,r)

        # ============ 3. LOS QUE EMBOSCAN AMAGAN ============
        r=await ev("""(()=>{const A=DADOS._;const mk=f=>({f,est:{},hp:1,max:1,dist:0,id:'z0'});let am=[],je=[];try{am=DD_Z.filter(f=>A.parAmaga(mk(f))).map(f=>f.n);je=DD_Z.filter(f=>A.parDos(mk(f),{})).map(f=>f.n)}catch(e){return String(e)}return {am,je,u1:A.parDos(mk(DD_Z.find(f=>f.n==='Mammon')),{u1:1})}})()""")
        chk('amagan los 9 que emboscan, acechan o se esconden, y nadie más',isinstance(r,dict) and sorted(r['am'])==sorted(AMAGAN),r)
        chk('pegan en dos tiempos los 17 jefes, y nadie más; los brazos de Mammon no',isinstance(r,dict) and sorted(r['je'])==sorted(JEFES) and r['u1'] is False,r)
        r=await ev("""(()=>{const A=DADOS._,L=[];for(let i=0;i<400;i++)L.push(A.parAm(580));const mn=k=>Math.min(...L.map(q=>q[k])),mx=k=>Math.max(...L.map(q=>q[k]));return {en:[mn('en'),mx('en')],ms:[mn('ms'),mx('ms')],fin:[mn('fin'),mx('fin')],ok:L.every(q=>Math.abs(q.dT-(q.en*580+q.ms+q.fin))<.01),dis:new Set(L.map(q=>Math.round(q.ms))).size}})()""")
        chk('el amago: se detiene entre el 42 y el 68 % del camino, de 230 a 490 ms, y el último tramo nunca dura menos de 300 ms; nunca es igual',r['en'][0]>=.42 and r['en'][1]<=.68 and r['ms'][0]>=230 and r['ms'][1]<=490 and r['fin'][0]>=300 and r['ok'] and r['dis']>60,r)
        r=await G('Emboscador','El Viejo',[None]);i=r['I'][0] if r['I'] else {}
        chk('el Emboscador amaga: su aro trae el alto y tarda más que uno parejo (580 ms)',len(r['I'])==1 and bool(i.get('am')) and i['d']==580 and i['am']['dT']>580+200,r)
        chk('el aro sale con tiempo para verlo entero (lo que dura con su alto, más 110 ms)',bool(i.get('am')) and abs((i['tc']-i['sale'])-(i['am']['dT']+110))<90,i and [i['tc']-i['sale'],i.get('am')])
        chk('mientras está detenido cambia de color (clase «am»)',i.get('amV') is True,i)
        r=await G('Emboscador','El Viejo',[0])
        chk('tocar justo cuando por fin cierra es exacto',r['r']==2 and r['u']==0 and r['z']>0,r)
        r=await G('Emboscador','El Viejo',['alto'])
        chk('tocar durante el alto es fallar: te la creíste',r['r']==0 and r['u']>0 and r['z']==0,r)
        r=await G('Caminante','El Viejo',[None])
        chk('los demás no amagan (Caminante: 850 ms parejos)',len(r['I'])==1 and r['I'][0]['am'] is None and r['I'][0]['d']==850,r)
        await c.close()

        # ============ 4. LOS JEFES PEGAN EN DOS TIEMPOS ============
        c,g=await abre(['La Comadrona']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        r=await ev("""(()=>{const E=DADOS._.parEntra;return [E(17,[2,2]),E(17,[2,0]),E(17,[0,2]),E(17,[1,1]),E(17,[2,1]),E(17,[1,2]),E(17,[1,0]),E(17,[0,1]),E(17,[0,0]),E(9,[2]),E(9,[1]),E(9,[0]),E(1,[1]),E(1,[2,1]),E(2,[1,1])]})()""")
        chk('lo que entra: cada aro cuida su mitad (17 = 9 + 8): exacto nada, cerca la mitad de su mitad, fallo su mitad entera; nunca menos de 1 si algo entró',r==[0,8,9,8,4,4,12,13,17,0,4,9,1,1,1],r)
        r=await G('La Comadrona','Sánchez',[None,None]);q=cuenta(r['suma']);I=r['I']
        chk('el golpe normal de un jefe trae dos aros, el primero y el segundo',len(I)==2 and [I[0]['n'],I[1]['n']]==[1,2] and I[0]['am'] is None and I[1]['am'] is None,r)
        chk('debajo del aro se ve cuál va: ●○ y luego ●●',len(I)==2 and [I[0]['pip'],I[1]['pip']]==['10','11'],I)
        chk('el segundo va un poco más rápido (82 % de lo que tarda el primero)',len(I)==2 and I[0]['d']==700 and I[1]['d']==round(700*.82),I)
        chk('el segundo sale cuando ya se resolvió el primero y cierra a su tiempo',len(I)==2 and I[1]['sale']>=I[0]['tc']-5 and abs((I[1]['tc']-I[1]['sale'])-(130+I[1]['d']))<90,I and [I[1]['sale']-I[0]['tc'],I[1]['tc']-I[1]['sale']])
        chk('sin tocar ninguno entra completo, con su aumento',bool(q) and q[1]==MAS and r['u']==q[2] and r['z']==0 and ('%d de daño.'%q[2]) in r['log'],r)
        async def dos(offs,R,txt):
            r=await G('La Comadrona','Sánchez',offs);q=cuenta(r['suma']);m=re.search(r'(\d+) de daño se quedan en (\d+)',r['log']);esp=await ev("([t,R])=>DADOS._.parEntra(t,R)",[q[2],R]) if q else None
            return (bool(q) and bool(m) and int(m.group(1))==q[2] and int(m.group(2))==esp and r['u']==esp and r['z']==0 and txt in r['log'] and len(r['I'])==2),r
        o,r=await dos([0,None],[2,0],'para uno y el otro le entra');chk('parar solo el primero: entra la mitad del segundo, y no hay disparo de regreso',o,r)
        o,r=await dos([None,0],[0,2],'para uno y el otro le entra');chk('parar solo el segundo: entra la mitad del primero',o,r)
        o,r=await dos([-110,-110],[1,1],'bloquea a medias los dos');chk('los dos cerca: la mitad de cada mitad',o,r)
        o,r=await dos([0,-110],[2,1],'para uno y bloquea a medias el otro');chk('uno exacto y el otro cerca',o,r)
        o,r=await dos([-110,None],[1,0],'bloquea a medias uno y el otro le entra');chk('uno cerca y el otro fallado',o,r)
        r=await G('La Comadrona','Sánchez',[0,0])
        chk('LOS DOS EXACTOS: no recibe nada y entonces sí le devuelve el disparo',r['r']==2 and r['u']==0 and r['z']>0 and 'las dos veces' in r['log'] and 'le devuelve el disparo' in r['log'] and r['est']==[],r)
        r=await G('La Comadrona','Sánchez',[None,None],1);I=r['I']
        chk('su otro ataque («Cordón») también va en dos tiempos',len(I)==2 and [I[0]['n'],I[1]['n']]==[1,2],r)
        chk('y un golpe de jefe con sus dos aros no se eterniza (menos de 4.5 s)',r['ms']<4500,r['ms'])
        # si todavía no bajan las piezas de su figura (conexión lenta), los aros van primero, mientras ruedan los dados, y cuentan igual
        await ev("window.__li=DSALTO.listo;DSALTO.listo=()=>false;0")
        r=await G('La Comadrona','Sánchez',[0,0]);r2=await G('La Comadrona','Sánchez',[None,-110]);q=cuenta(r2['suma']);await ev("DSALTO.listo=window.__li;0")
        esp=await ev("([t,R])=>DADOS._.parEntra(t,R)",[q[2],[0,1]]) if q else None
        chk('sin su figura también son dos aros y dan lo mismo: los dos exactos, nada y contesta; fallo y cerca, lo que toca',len(r['I'])==2 and [r['I'][0]['n'],r['I'][1]['n']]==[1,2] and r['r']==2 and r['u']==0 and r['z']>0 and len(r2['I'])==2 and r2['u']==esp and 'bloquea a medias uno y el otro le entra' in r2['log'],[r,r2])
        await w(700);chk('al terminar no queda ningún aro en pantalla',await ev("document.querySelectorAll('.ddPy').length")==0)
        await c.close()

        # ============ 5. MAMMON: SUS GOLPES EN DOS TIEMPOS, SUS BRAZOS DE UNO ============
        c,g=await abre(['Mammon']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        r=await G('Mammon','El Viejo',[None,0]);I=r['I'];q=cuenta(r['suma'])
        chk('Garra de deuda: dos aros, y sus números de siempre (2d6+6) más el aumento',len(I)==2 and bool(q) and q[1]==MAS and 8<=q[0]<=18,r)
        r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z[0];D.u.forEach(q=>{q.est={};q.hp=q.max=400});const I=[];A.parBot=(a,b,i)=>{I.push(i.n);return null};DADOS.forza([19,19,19]);const L0=D.log.length;await A.mamBrazos(z,3);DADOS.forza([]);A.parBot=null;return {I,log:D.log.slice(L0).map(x=>typeof x==='string'?x:(x.t||x.tx||x[0]||'')).join(' | ')}}""")
        chk('sus brazos (parte 3) traen un aro cada uno, no dos: ya son muchos golpes seguidos',r['I']==[0,0,0] and 'Mammon pega con 3 brazos' in r['log'],r)
        await c.close()

        # ============ 6. UN JEFE QUE ADEMÁS AMAGA ============
        c,g=await abre(['El Trapero']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        r=await G('El Trapero','Sánchez',[0,0]);I=r['I']
        chk('El Trapero: amaga en el primero y el segundo va derecho; parando los dos, contesta',len(I)==2 and bool(I[0]['am']) and I[1]['am'] is None and r['r']==2 and r['u']==0 and r['z']>0,r)
        await c.close()

        # ============ 7. LA PRIMERA VEZ ============
        c,g=await abre(['La Comadrona','Caminante'],visto=None);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        await ev("localStorage.removeItem('nmd1944_parry_visto');0")   # si a un enemigo le tocó antes que a los nuestros, su golpe ya sacó aros de verdad: se empieza de cero
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        a=await G('Caminante','Sánchez',[None]);b2=await G('Caminante','Sánchez',[None]);c3=await G('Caminante','Sánchez',[None])
        chk('los dos primeros aros de tu vida traen letrero y van 25 % más lentos; el tercero ya no',[a['I'][0]['rot'],b2['I'][0]['rot'],c3['I'][0]['rot']]==['¡TOCA CUANDO SE CIERRE!','¡TOCA CUANDO SE CIERRE!',''] and [a['I'][0]['d'],b2['I'][0]['d'],c3['I'][0]['d']]==[1063,1063,850],[a['I'],b2['I'],c3['I']])
        a=await G('La Comadrona','Sánchez',[None,None]);b2=await G('La Comadrona','Sánchez',[None,None]);c3=await G('La Comadrona','Sánchez',[None,None])
        chk('las dos primeras veces que te pega un jefe avisa «¡SON DOS! TOCA CADA UNO» (aunque ya conozcas el aro), solo en el primero; la tercera ya no',[a['I'][0]['rot'],a['I'][1]['rot'],b2['I'][0]['rot'],b2['I'][1]['rot'],c3['I'][0]['rot']]==['¡SON DOS! TOCA CADA UNO','','¡SON DOS! TOCA CADA UNO','',''],[a['I'],b2['I'],c3['I']])
        chk('y queda apuntado para no repetirlo',await ev("JSON.parse(localStorage.getItem('nmd1944_parry_visto'))")=={'n':2,'d':2},await ev("localStorage.getItem('nmd1944_parry_visto')"))
        # el consejo: sale en el primer turno de un enemigo, y el aro espera a que lo cierres
        T=await ev("DADOS._.TUT.parry");chk('el consejo del parry existe en los dos idiomas, dice cuánto más pega y dónde se apaga, y se alcanza a leer antes de que se cierre solo (14 s)',bool(T) and ('%d %%'%MAS) in T[0] and ('%d %%'%MAS) in T[1] and 'Opciones: REFLEJOS' in T[0] and 'Options: REFLEXES' in T[1] and len(T[0].split())<=42 and len(T[1].split())<=44 and 'ESPACIO' in T[0] and 'SPACE' in T[1],T)
        await ev("(()=>{localStorage.setItem('nmd_tuto','{}');DADOS._.tut('retira')})()");await w(500)
        chk('(hay un consejo abierto)',await ev("!!DADOS._.tuOn&&!!document.querySelector('.ddTu.on')"))
        t=asyncio.ensure_future(G('Caminante','Sánchez',[0]));await w(1900);n1=await ev("document.querySelectorAll('.ddPy').length")
        await ev("document.querySelector('.ddTu').click()");await g.wait_for_function("!!document.querySelector('.ddPy')",timeout=6000,polling=20);r=await t
        chk('con un consejo abierto el aro no cae: espera a que lo cierres, y entonces sale',n1==0 and r['r']==2 and len(r['I'])==1,[n1,r])
        await ev("localStorage.setItem('nmd_tuto','{\"todo\":1}');0")
        await c.close()
        # de verdad, con una partida nueva: el consejo queda pedido en cuanto le toca al primer enemigo
        c,g=await abre(['Caminante','Caminante'],tuto='{}');ev=g.evaluate;w=g.wait_for_timeout
        antes=await ev("(JSON.parse(localStorage.getItem('nmd_tuto')||'{}')['dd-parry']||0)&&DADOS.D.u.some(u=>u.id===DADOS.D.ord[0])?1:0");ya=0   # si la iniciativa la ganó un enemigo, el consejo ya está pedido al llegar aquí y eso está bien: «antes» solo cuenta cuando abrió la ronda un soldado
        for _ in range(140):
            ya=await ev("JSON.parse(localStorage.getItem('nmd_tuto')||'{}')['dd-parry']||0")
            if ya:break
            await ev("""(()=>{const p=document.querySelector('.ddTu.on');if(p){p.click();return}const D=DADOS.D;if(!D||DADOS.ocup||document.querySelector('.ddPy'))return;const u=D.u.find(u=>u.id===D.ord[D.i]);if(u){const b=[...document.querySelectorAll('#dd button')].find(x=>/TERMINAR/.test(x.textContent));if(b)b.click()}})()""");await w(250)
        z=await ev("JSON.parse(localStorage.getItem('nmd_tuto')||'{}')")
        chk('en una partida nueva el consejo del parry sale cuando le toca al primer enemigo, después del de las zonas',not antes and bool(ya) and bool(z.get('dd-zonas')),z)
        await c.close()

        # ============ 8. LA GUÍA DE CAMPO Y «TODAS LAS REGLAS» ============
        c,g=await abre(['Caminante']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        await ev("DADOS.guia('turnos')");await w(400)
        r=await ev("(()=>{const e=document.querySelector('.ddGC');if(!e)return null;const a=e.querySelector('h3 span').getBoundingClientRect(),l=e.querySelector('.glk').getBoundingClientRect(),h=e.querySelector('h3').getBoundingClientRect();return {q:e.querySelector('h3 span').textContent,lk:e.querySelector('.glk').textContent,hueco:Math.round(l.left-a.right),cabe:l.right<=h.right+1}})()")
        chk('en la guía, la hoja de Turnos trae la liga «El parry ▸»',bool(r) and 'El parry' in r['lk'] and 'Quién actúa' in r['q'],r)
        chk('y la liga no se encima con el título (que casi llena el renglón)',bool(r) and r['hueco']>=6 and r['cabe'],r)
        await g.click('.ddGC [data-g=py]');await w(500)
        r=await ev("""(()=>{const e=document.querySelector('.ddGC'),R=e.querySelector('.gpn').getBoundingClientRect(),cab=k=>{const q=e.querySelector(k);if(!q)return null;const r=q.getBoundingClientRect();return r.width>0&&r.left>=R.left-1&&r.right<=R.right+1&&r.top>=R.top-1&&r.bottom<=R.bottom+1&&(k==='.gmc'||q.scrollWidth<=q.clientWidth+1)};return {q:e.querySelector('h3 span').textContent,tx:e.querySelector('.gtx').textContent,cj:[...e.querySelectorAll('.gpar span b')].map(b=>b.textContent),em:[...e.querySelectorAll('.gpar span em')].map(b=>b.textContent),b1:e.querySelector('.gb1').textContent,b2:e.querySelector('.gb2').textContent,aro:!!e.querySelector('.gmc .garo'),lk:e.querySelector('.glk').textContent,cabe:['h3','.gtx','.gcj','.gmc','.gb1','.gb2','.gvo'].map(cab)}})()""")
        chk('la hoja del parry: los tres resultados, cuánto más pega, los jefes y cómo se apaga',r['q']=='¿Y cuando me pegan?' and r['cj']==['EXACTO','CERCA','FALLAS'] and ('%d %% más fuerte'%MAS) in r['tx'] and 'ESPACIO' in r['tx'] and 'Jefes: dos golpes' in r['b1'] and 'REFLEJOS: NO, en Opciones' in r['b2'] and r['aro'],r)
        chk('todo cabe en la hoja',all(r['cabe']),r['cabe'])
        await g.click('.ddGC [data-g=py]');await w(300);v=await ev("document.querySelector('.ddGC h3 span').textContent")
        await g.click('.ddGC [data-g=py]');await w(200);await g.click('.ddGC [data-g=t][data-k=cartas]');await w(200);await g.click('.ddGC [data-g=t][data-k=turnos]');await w(200);v2=await ev("document.querySelector('.ddGC h3 span').textContent")
        chk('la liga regresa a los turnos, y al cambiar de pestaña la hoja no se queda pegada','Quién actúa' in v and 'Quién actúa' in v2,[v,v2])
        await ev("DADOS.guiaCierra()")
        R=await ev("CAMP.ddAyuda()")
        chk('«Todas las reglas» de la campaña ya trae el parry, con el mismo número',('<b>El parry.</b>' in R) and ('Con aro, los golpes pegan %d %% más fuerte'%MAS) in R and 'dos tiempos' in R and 'REFLEJOS: NO, en Opciones' in R and R.index('<b>El parry.</b>')<R.index('<b>Las órdenes del sargento.</b>'),R[:200])
        await c.close()

        # ============ 9. EN INGLÉS ============
        c,g=await abre(['La Comadrona','Caminante'],idi='en',visto=None);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        await ev("localStorage.removeItem('nmd1944_parry_visto');0")
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        a=await G('Caminante','Sánchez',[None]);b2=await G('La Comadrona','Sánchez',[None,None])
        chk('los letreros del aro salen en inglés',a['I'][0]['rot']=='TAP WHEN IT CLOSES!' and b2['I'][0]['rot']=='TWO HITS! TAP EACH ONE',[a['I'],b2['I']])
        r=await G('Caminante','Sánchez',[0]);r2=await G('Caminante','Sánchez',[-140]);r3=await G('La Comadrona','Sánchez',[0,None]);r4=await G('La Comadrona','Sánchez',[0,0])
        chk('y lo que queda escrito en el registro también',('stops it cold. Perfect parry.' in r['log']) and ('back at Caminante' in r['log'] or 'back at' in r['log']) and ('half blocks it' in r2['log'] and 'damage down to' in r2['log']) and ('parries one hit and takes the other' in r3['log']) and ('stops it cold, both hits' in r4['log']),[r['log'],r2['log'],r3['log'],r4['log']])
        await ev("DADOS.guia('turnos')");await w(300)
        r=await ev("(()=>{const e=document.querySelector('.ddGC'),a=e.querySelector('h3 span').getBoundingClientRect(),l=e.querySelector('.glk').getBoundingClientRect(),h=e.querySelector('h3').getBoundingClientRect();return {lk:e.querySelector('.glk').textContent,hueco:Math.round(l.left-a.right),cabe:l.right<=h.right+1}})()")
        chk('la liga en inglés («The parry ▸») tampoco se encima','The parry' in r['lk'] and r['hueco']>=6 and r['cabe'],r)
        await g.click('.ddGC [data-g=py]');await w(400)
        r=await ev("(()=>{const e=document.querySelector('.ddGC');return {q:e.querySelector('h3 span').textContent,cj:[...e.querySelectorAll('.gpar span b')].map(b=>b.textContent),tx:e.querySelector('.gtx').textContent,b2:e.querySelector('.gb2').textContent}})()")
        chk('la hoja de la guía, en inglés',r['q']=='And when they hit me?' and r['cj']==['PERFECT','CLOSE','MISS'] and ('%d %% harder'%MAS) in r['tx'] and 'REFLEXES: OFF, in Options' in r['b2'],r)
        await ev("DADOS.guiaCierra()");R=await ev("CAMP.ddAyuda()")
        chk('y «All the rules» trae «The parry.»',('<b>The parry.</b>' in R) and ('With rings, hits land %d %% harder'%MAS) in R,R[:120])
        await c.close()

        # ============ 10. EL TOQUE DE VERDAD, EN EL CEL ============
        c,g=await abre(['La Comadrona'],vp=dict(width=844,height=390),device_scale_factor=2,has_touch=True,is_mobile=True);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        G=lambda zn,un,offs,k=0,pre='':g.evaluate(GOLPE,[zn,un,offs,k,pre])
        await ev("window.__I=null;0");t=asyncio.ensure_future(G('La Comadrona','Sánchez',[None,None]));V=[]
        for n in (1,2):
            # se espera a que salga su aro y se toca un poco antes de que cierre (el toque de verdad tarda en llegar a la página)
            await g.wait_for_function("(n)=>!!window.__I&&window.__I.length>=n",arg=n,timeout=9000,polling=10);await ev("(n)=>new Promise(r=>setTimeout(r,Math.max(0,window.__I[n-1].tc-70-performance.now())))",n);await g.touchscreen.tap(420,200)
            await g.wait_for_function("(n)=>!!DADOS._.parUlt&&DADOS._.parUlt.n===n",arg=n,timeout=3000,polling=10);V.append(await ev("DADOS._.parUlt.r"))
        r=await t
        chk('en el cel, dos toques de verdad (uno por aro, en cualquier parte de la pantalla) cuentan los dos',len(r['I'])==2 and all(v in (1,2) for v in V) and r['u']<cuenta(r['suma'])[2],[V,r])
        await ev("DADOS.guia('turnos')");await w(400)
        r=await ev("(()=>{const e=document.querySelector('.ddGC'),a=e.querySelector('h3 span').getBoundingClientRect(),l=e.querySelector('.glk').getBoundingClientRect(),h=e.querySelector('h3').getBoundingClientRect();return {hueco:Math.round(l.left-a.right),cabe:l.right<=h.right+1}})()")
        await g.evaluate("document.querySelector('.ddGC [data-g=py]').click()");await w(400)
        r2=await ev("(()=>{const e=document.querySelector('.ddGC'),R=e.querySelector('.gpn').getBoundingClientRect();return ['h3','.gtx','.gcj','.gmc','.gb1','.gb2','.gvo'].map(k=>{const q=e.querySelector(k),r=q.getBoundingClientRect();return r.width>0&&r.left>=R.left-1&&r.right<=R.right+1&&r.top>=R.top-1&&r.bottom<=R.bottom+1&&R.bottom<=innerHeight+1&&(k==='.gmc'||q.scrollWidth<=q.clientWidth+1)})})()")
        chk('en el cel la liga tampoco se encima y la hoja del parry cabe entera en la pantalla',r['hueco']>=4 and r['cabe'] and all(r2),[r,r2])
        await ev("DADOS.guiaCierra()")
        await c.close()

        # ============ 11. EL BOT SABE HACER PARRY (para medir) ============
        c,g=await abre(['Soldado infectado','La Comadrona']);ev=g.evaluate;w=g.wait_for_timeout;await quieto(g)
        r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,S=D.z.find(q=>q.n==='Soldado infectado'),C=D.z.find(q=>q.n==='La Comadrona'),u=D.u.find(q=>q.n==='Sánchez'),o={};A.sim(true);
          const una=async(z,sp)=>{DADOS.simPar=sp;D.barr=0;/* si a El Viejo le tocó «Buen terreno», su barricada se comía 10 del primer golpe y movía la cuenta */let du=0,dz=0,n=0;for(let i=0;i<100;i++){D.u.forEach(q=>{q.est={};q.hp=q.max=400;q.ctrU=1});D.z.forEach(q=>{q.est={};q.dist=0;q.hp=q.max=900});DADOS.forza([19]);const h=u.hp,zh=z.hp;await A.pega(z,z.f.atq[0],{u});du+=h-u.hp;dz+=zh-z.hp;n+=document.querySelectorAll('.ddPy').length}DADOS.forza([]);return [du,dz,n]};
          try{o.nada=await una(S,null);o.falla=await una(S,[0,0]);o.cerca=await una(S,[0,1]);o.exacto=await una(S,[1,0]);o.jefe=await una(C,[1,0]);o.jefeC=await una(C,[0,1])}finally{DADOS.simPar=null;A.sim(false)}return o}""")
        k=1+MAS/100
        chk('en las cuentas del bot no se dibuja ningún aro',all(v[2]==0 for v in r.values()),r)
        chk('sin perfil (simPar vacío) el bot juega como siempre: sin aro ni aumento (unos 9.5 por golpe)',8.6<=r['nada'][0]/100<=10.4 and r['nada'][1]==0,r['nada'])
        chk('si nunca atina, le entra todo con el aumento',abs(r['falla'][0]/r['nada'][0]-k)<.22 and r['falla'][1]==0,[r['falla'],r['nada'],k])
        chk('si siempre queda cerca, la mitad',abs(r['cerca'][0]/r['nada'][0]-k/2)<.16 and r['cerca'][1]==0,[r['cerca'],r['nada']])
        chk('si siempre es exacto, nada, y contesta cada vez',r['exacto'][0]==0 and r['exacto'][1]>0 and r['jefe'][0]==0 and r['jefe'][1]>0,[r['exacto'],r['jefe']])
        chk('contra un jefe, cerca en los dos tiempos también es la mitad y no hay disparo de regreso',r['jefeC'][1]==0 and r['jefeC'][0]>0,r['jefeC'])
        await c.close()
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
asyncio.run(main())
