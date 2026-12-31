# t482 · v0.99.213 · SE QUITAN EL FRENTE Y ATRÁS. Raúl, 30-dic 18:19: «Si a todo», sobre el documento «Quitar frente y atrás (propuesta)».
#   1) una sola línea: nadie está atrás, no hay botón ni flecha para cambiar de fila, y caben todos sin encimarse (compu y cel);
#   2) a quién le pegan: los tontos al azar entre todos, los listos al más herido; «Va por el herido» casi siempre al más herido;
#   3) el zapador se pone enfrente: una vez por ronda recibe el golpe cuerpo a cuerpo que iba para un compañero (dos con la pasiva de clase «Muro»; «Tapón», una);
#   4) a bocajarro (arma larga contra un blanco CERCA), recargar con uno CERCA (a cualquiera) y «¡Alto ahí!» (al primero que recargue);
#   5) los ataques «a tu frente» y «a los de atrás», el gas, la carga explosiva y el pacto Ceniza: a la mitad del pelotón; Hedor y Presencia: al que empieza su turno con él CERCA;
#   6) las siete cartas del mapa 1 y las seis de familias que llegan después; «Cambio de frente» se retira y las guardadas se vuelven «Relevo»;
#   7) su distancia (antes su fila preferida), las pasivas, los caracteres y los amuletos que hablaban de filas; «lo saca de su puesto» le quita la rápida;
#   8) el informe ya no acomoda la formación; «Todas las reglas», la guía y los consejos, en español y en inglés; el jugador sencillo (el bot) juega completo sin tronar.
# Corre contra :8766 (o el puerto que se le pase). t482 … <puerto> <partes>: 1 el campo · 2 a quién le pegan · 3 reglas · 4 cartas · 5 soldados · 6 campaña y textos · 7 el bot; sin partes, todas.
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '1234567'
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1100],flush=True)
# deja la pelea quieta y pareja: todos de pie y con la vida llena, sin estados, sin nada puesto en el campo; los enemigos, con mucha vida y donde se pida
LIMPIA="""([di])=>{const D=DADOS.D;D.u.forEach(u=>{u.hp=u.max;u.tmp=0;u.est={};u.oculto=0;u.tun=0;u.acc=u.rap=0;u.enfR=-1;u.enfN=0;u.tunR=-1;u.empl=0;u.tumb=0;u.sinRap=0;u.vacio=0;u.casco=0;u.regalo=null;u.muerto=0;u.ex=u.fa=0;Object.keys(u.cg).forEach(k=>u.cg[k]=99)});
 D.z.forEach((z,i)=>{z.hp=z.max=Math.max(z.max,900);z.est={};z.rea=0;z.sre=0;z.oc=0;z.plan=null;z.dist=di?di[i%di.length]:0;z.alto=-1});
 Object.assign(D,{barr:0,sacos:0,trin:null,verde:null,rel:null,cub:null,cbr:null,puerta:null,pecho:null,agach:0,aqui:0,prov:0,vig:0,gua:0,esl:0,htl:null,ojo:null,minas:[],alam:0,humo:0,luz:null,medio:null,nie:0});D.sel=null;try{DADOS._.FRV.t=1e12}catch(e){}DADOS.pinta();return 1}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);E=[]
        async def abre(vp=None,idi='es',**k):
            c=await b.new_context(viewport=vp or dict(width=1280,height=720),**k);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:9,d:9}))}catch(e){}"%idi)
            await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);return c,g
        async def listo(g):
            for _ in range(700):
                await g.wait_for_timeout(50)
                if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):return True
            return False
        # la pelea de «Probar enemigos» con los seis de siempre; refl=0: sin aro, para que el golpe no espere a nadie
        async def arena(g,L,tab=None):
            await g.evaluate("([L,tab])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;if(tab)DADOS.cfg.tab=tab;DADOS.pinta();DADOS.modo(1)}",[L,tab])
            await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]');ok=await listo(g);await g.wait_for_timeout(300);return ok
        CAJAS="""()=>{const R=[...document.querySelectorAll('.ddP .ddC.u')].map(e=>{const r=e.getBoundingClientRect();return {id:e.dataset.id,x:Math.round(r.left),y:Math.round(r.top),w:Math.round(r.width),h:Math.round(r.height),atr:e.classList.contains('atr')}});
          const D=DADOS.D,A=DADOS._,ni=A.enNido();return {R,ni:ni?ni.id:null,W:innerWidth,H:innerHeight,fila:D.u.filter(u=>'fila' in u).length,bt:[...document.querySelectorAll('.ba .bt button')].map(b=>b.dataset.dd),fm:[...document.querySelectorAll('.fms .fm')].map(e=>[e.classList.contains('no')?0:1,e.textContent]),alta:!!A.alta(),tab:D.tab}}"""
        def enLinea(r):
            Q=[q for q in r['R'] if q['id']!=r['ni']];ys={q['y'] for q in Q};Q.sort(key=lambda q:q['x'])
            enc=[(a['id'],c['id']) for a,c in zip(Q,Q[1:]) if a['x']+a['w']>c['x']+1];fuera=[q['id'] for q in r['R'] if q['x']<0 or q['x']+q['w']>r['W'] or q['y']<0 or q['y']+q['h']>r['H']]
            return len(ys)==1 and not enc and not fuera,(sorted(ys),enc,fuera)

        # el enemigo zn va por «un» y suelta el ataque k del enemigo zn con el d20 que se pida; regresa quién perdió vida y lo que salió escrito
        ATACA="""async([zn,un,k,d20,o,pre])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn);D.u.forEach(u=>{if(u.h)u.h=Object.assign({},u.h,{car:null})});D.ojo=1;z.plan={h:null,a:0,u:D.u.find(u=>u.n===un).id};/* con «El Ojo» abierto el enemigo va por el que traía planeado: así se escoge el blanco sin esconder a nadie */if(pre)(new Function('D','A','z',pre))(D,A,z);DADOS.pinta();const h0=D.u.map(u=>u.hp),z0=z.hp,L0=D.log.length;DADOS.forza([d20||19]);
          const a=typeof k==='object'?k:z.f.atq[k||0];try{await A.pega(z,a,o&&o.u?{u:D.u.find(u=>u.n===o.u),re:o.re}:{})}finally{DADOS.forza([])}D.ojo=null;z.plan=null;return {q:D.u.map((u,i)=>[u.n,h0[i]-u.hp]).filter(x=>x[1]>0).map(x=>x[0]),z:z0-z.hp,log:D.log.slice(L0).map(x=>x[0]).join(' | '),enf:D.u.map(u=>[u.n,u.enfR===D.ronda?u.enfN:0]).filter(x=>x[1])}}"""
        # ============ 1. UNA SOLA LÍNEA ============
        if '1' in PARTE:
            for vp,nom in ((dict(width=1280,height=720),'compu'),(dict(width=844,height=390),'cel')):
                c,g=await abre(vp,has_touch=vp['width']<900);ok=await arena(g,['Bruto','Caminante','Corredor']);r=await g.evaluate(CAJAS)
                bien,det=enLinea(r)
                chk('%s: la pelea empieza y los seis soldados van en una sola línea, sin encimarse y dentro de la pantalla (el tirador, en su puesto alto si es la Trinchera)'%nom,ok and len(r['R'])==6 and bien,(r,det))
                chk('%s: nadie está «atrás» ni trae fila, y abajo solo quedan RECARGAR y TERMINAR TURNO'%nom,not any(q['atr'] for q in r['R']) and r['fila']==0 and r['bt']==['rec','pasa'],r)
                chk('%s: ya no hay recuadros de ATRÁS: el de la línea y, en la Trinchera, los dos de EN ALTO'%nom,len(r['fm'])==3 and all('ATR' not in t for v,t in r['fm']) and r['fm'][0][0]==1,r['fm'])
                if nom=='compu':
                    # jalar a un soldado ya no saca la flecha azul ni lo cambia de lugar
                    q=[q for q in r['R'] if q['id']!=r['ni']][1];x0=q['x']+q['w']/2;y0=q['y']+q['h']/2
                    await g.mouse.move(x0,y0);await g.mouse.down();await g.mouse.move(x0+60,y0-20,steps=4);await g.mouse.move(x0+260,y0-40,steps=6);fl=await g.evaluate("!!document.querySelector('.ddMvL')||!!document.querySelector('#ddFl.azul')");await g.mouse.up();await g.wait_for_timeout(400)
                    r2=await g.evaluate(CAJAS);chk('jalar a un soldado ya no saca la flecha azul ni lo mueve',not fl and [(q['id'],q['x']) for q in r2['R']]==[(q['id'],q['x']) for q in r['R']],(fl,r2['R']))
                    # en un campo sin puesto alto van los seis juntos
                    await g.evaluate("()=>{const D=DADOS.D;D.tab='ruinas';DADOS.pinta()}");await g.wait_for_timeout(700);r3=await g.evaluate(CAJAS);bien3,det3=enLinea(r3)
                    chk('en un campo sin puesto alto los seis van en la misma línea',(not r3['alta']) and r3['ni'] is None and bien3 and len(r3['R'])==6,(r3,det3))
                    # cuando cae uno, los demás no se mueven de su lugar y sigue sin haber fila
                    await g.evaluate("()=>{const D=DADOS.D;D.u[2].hp=0;DADOS.pinta()}");await g.wait_for_timeout(500);r4=await g.evaluate(CAJAS)
                    cae=await g.evaluate('DADOS.D.u[2].id');pie=lambda r:[(q['id'],q['x']) for q in r['R'] if q['id'] and q['id']!=cae]
                    chk('si cae uno, los demás se quedan donde estaban',pie(r4)==pie(r3) and len(pie(r4))==5,r4['R'])
                await c.close()

        # ============ 2. A QUIÉN LE PEGAN ============
        if '2' in PARTE:
            c,g=await abre();await arena(g,['Caminante','Sargento infectado','Emboscador','Corredor','Oficial infectado']);ev=g.evaluate;await ev(LIMPIA,[None])
            INT=await ev("DADOS.D.z.map(z=>[z.n,z.f.at[3],z.f.ras])")
            # reparto de 900 golpes de cada uno (el Caminante es tonto, el Sargento es listo, el Emboscador «va por el herido»)
            REP="""([zn,al,her])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn),C={};D.u.forEach(u=>{u.hp=u.max});if(her)D.u.find(u=>u.n===her).hp=3;for(let i=0;i<900;i++){const u=A.blanco(z,{al});C[u.n]=(C[u.n]||0)+1}return C}"""
            r=await ev(REP,['Caminante',0,None]);chk('un enemigo tonto le pega a cualquiera de los seis, parejo (también a los que antes iban atrás)',len(r)==6 and all(90<=v<=220 for v in r.values()),(r,INT))
            r=await ev(REP,['Caminante',0,'Miller']);chk('el tonto no busca al herido',r.get('Miller',0)<260,r)
            r=await ev(REP,['Oficial infectado',0,'Miller']);chk('un enemigo listo va casi siempre por el más herido',r.get('Miller',0)>=600 and len(r)==6,(r,INT))
            r=await ev(REP,['Sargento infectado',0,'Miller']);chk('uno a medias (el Sargento) lo busca la mitad de las veces',380<=r.get('Miller',0)<=620,(r,INT))
            r=await ev(REP,['Emboscador',0,'Luján']);chk('«Va por el herido» (antes «Va por los de atrás»): de cerca, casi siempre al más herido',r.get('Luján',0)>=600,(r,INT))
            r=await ev("()=>DD_RAS.salto.concat(DD_RAS.cuela)");chk('los dos rasgos dicen lo nuevo',r[0]=='Va por el herido' and 'más herido' in r[1] and 'cubriendo' in r[3] and not re.search('atrás|frente',' '.join(r)),r)
            # ¡Por aquí!, ¡De frente!, el escondido y el refugio se respetan igual que antes
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],U=D.u,R={};D.aqui=U[4].id;R.aqui=[...new Set(Array.from({length:60},()=>A.blanco(z,{al:0}).n))];D.aqui=0;D.prov=U[1].id;z.dist=0;R.prov=[...new Set(Array.from({length:60},()=>A.blanco(z,{al:0}).n))];D.prov=0;
              U.forEach(u=>u.oculto=1);U[3].oculto=0;R.oc=[...new Set(Array.from({length:60},()=>A.blanco(z,{al:0}).n))];U.forEach(u=>u.oculto=0);U[5].est.ref=U[0].id;R.ref=Array.from({length:300},()=>A.blanco(z,{al:2}).n).includes(U[5].n);delete U[5].est.ref;return R}""")
            chk('¡Por aquí!, ¡De frente!, el que está oculto y el que está en su refugio se respetan como antes',r['aqui']==['Miller'] and r['prov']==['El Viejo'] and r['oc']==['Kaminski'] and r['ref'] is False,r)
            # ---- el zapador se pone enfrente
            await ev(LIMPIA,[None])
            A=lambda zn,un,k=0,d20=19,o=None,pre='':g.evaluate(ATACA,[zn,un,k,d20,o,pre])
            r1=await A('Caminante','Miller');r2=await A('Caminante','Miller');r3=await A('Caminante','Luján')
            chk('El Viejo se pone enfrente: el golpe cuerpo a cuerpo que iba para Miller lo recibe él, y sale escrito',r1['q']==['El Viejo'] and 'se pone enfrente' in r1['log'] and 'Miller' in r1['log'],r1)
            chk('solo una vez por ronda: el segundo y el tercero ya les entran a quien iban',r2['q']==['Miller'] and r3['q']==['Luján'],(r2,r3))
            await ev("DADOS.D.ronda++");r=await A('Caminante','Luján');chk('a la siguiente ronda se vuelve a poner enfrente',r['q']==['El Viejo'],r)
            await ev("DADOS.D.ronda++");r=await A('Soldado infectado' if False else 'Sargento infectado','Miller',{'n':'Tiro','b':9,'d':'1d6+2','t':'bala','al':2,'ef':[]});chk('de un disparo no lo cubre: solo de los golpes cuerpo a cuerpo',r['q']==['Miller'] and not r['enf'],r)
            await ev(LIMPIA,[None]);r=await A('Caminante','Miller',0,19,{'u':'Miller','re':1});chk('tampoco del golpe que alguien se ganó (el que le pega por recargar o la represalia)',r['q']==['Miller'] and not r['enf'],r)
            await ev(LIMPIA,[None]);r=await A('Corredor','Miller');chk('«Se cuela» no lo respeta: le pega al que escogió',r['q']==['Miller'] and not r['enf'],r)
            await ev(LIMPIA,[None]);r=await A('Caminante','Miller',0,19,None,"const v=D.u.find(u=>u.n==='El Viejo');v.hp=Math.floor(v.max*.25)");chk('con un cuarto de su vida o menos ya no se pone enfrente, y sale escrito por qué',r['q']==['Miller'] and 'ya no alcanza a ponerse enfrente' in r['log'],r)
            await ev(LIMPIA,[None]);r=await A('Caminante','El Viejo');chk('si el golpe era para él, lo recibe y no gasta su vez',r['q']==['El Viejo'] and not r['enf'],r)
            # con la pasiva de clase «Muro», dos veces · «Tapón», una, y entre los dos cubren tres
            await ev("""()=>{const D=DADOS.D,v=D.u.find(u=>u.n==='El Viejo'),d=D.u.find(u=>u.n==='Dupree');D.ronda++;v.h=Object.assign({},v.h,{pr:[{k:'muro',n:'Muro',x:'',nv:1,t:'c'}]});d.h=Object.assign({},d.h,{pr:[{k:'tapon',n:'Tapón',x:'',nv:1}]})}""")
            R=[await A('Caminante','Miller') for _ in range(4)]
            chk('con la pasiva de clase «Muro» el zapador se pone enfrente dos veces por ronda; «Tapón» lo hace una vez; el cuarto golpe ya entra',[x['q'] for x in R]==[['El Viejo'],['El Viejo'],['Dupree'],['Miller']],[(x['q'],x['enf']) for x in R])
            # ---- el aro del parry sale sobre el que recibe (El Viejo), no sobre el que iba a recibir (Miller)
            await ev(LIMPIA,[None])
            r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n==='Caminante'),m=D.u.find(u=>u.n==='Miller'),v=D.u.find(u=>u.n==='El Viejo');D.u.forEach(u=>{if(u.h)u.h=Object.assign({},u.h,{car:null})});D.ojo=1;z.plan={h:null,a:0,u:m.id};DADOS.refl=1;A.parBot=()=>0;DADOS.forza([19]);const h0=[m.hp,v.hp],L=[];let f=0;
              const C=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]},it=()=>{const a=document.querySelector('.ddPy .pA');if(a&&!document.querySelector('.ddPy.no,.ddPy.ex,.ddPy.ve')){const c=C(a),kv=C(document.querySelector(`.ddC[data-id="${v.id}"]`)),km=C(document.querySelector(`.ddC[data-id="${m.id}"]`));L.push([Math.hypot(c[0]-kv[0],c[1]-kv[1]),Math.hypot(c[0]-km[0],c[1]-km[1])])}if(!f)requestAnimationFrame(it)};it();
              try{await A.pega(z,z.f.atq[0],{})}finally{f=1;DADOS.forza([]);A.parBot=null;DADOS.refl=0;D.ojo=null;z.plan=null}await new Promise(r=>setTimeout(r,1300));return {n:L.length,v:L.length?Math.round(Math.max(...L.map(x=>x[0]))):null,m:L.length?Math.round(Math.min(...L.map(x=>x[1]))):null,dano:[h0[0]-m.hp,h0[1]-v.hp],par:A.parUlt&&A.parUlt.r,queda:document.querySelectorAll('.ddPy,.salC').length,log:D.log.slice(-4).map(x=>x[0]).join(' | ')}}""")
            chk('con Reflejos: el aro del parry sale sobre El Viejo, que es quien recibe, y no sobre Miller; si lo para exacto no le entra nada a ninguno',r['n']>2 and r['v']<3 and r['m']>40 and r['dano']==[0,0] and r['par']==2 and r['queda']==0,r)
            chk('sin errores de página en a quién le pegan',not E,E[:3]);await c.close()

        # el azar a mano: v = lo que sale siempre (0 = los dados más bajos, .999 = los más altos). Si algo lo pide 300 veces seguidas en el mismo instante, entra el de verdad (para no ciclar)
        AZAR="""([v])=>{const R0=window.__R0||(window.__R0=Math.random);if(v==null){Math.random=R0;return 0}let nn=0,tn=0;Math.random=()=>{const t=performance.now();if(t-tn>3){tn=t;nn=0}return ++nn>300?(nn=0,R0()):v};return 1}"""
        # ============ 3. LAS REGLAS QUE DEPENDÍAN DE LA FILA ============
        if '3' in PARTE:
            c,g=await abre();await arena(g,['Caminante','Centinela','Portador','Zapador infectado','Mammon']);ev=g.evaluate;await ev(LIMPIA,[None])
            # ---- a bocajarro
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,U=n=>D.u.find(u=>u.n===n),z=D.z[0],o=D.z[1],bj=(u,a)=>A.ventajas(u,a,z).d.includes('A BOCAJARRO'),R={},S=U('Sánchez'),M=U('Miller'),K=U('Kaminski');
              const gar=S.h.ac.find(a=>a.t==='bala'),bay=S.h.ac.find(a=>a.al===0),colt=M.h.ac.find(a=>a.t==='bala'),spr=K.h.ac.find(a=>a.t==='bala');R.al=[gar.al,colt.al,spr.al];
              z.dist=0;o.dist=0;R.rifleCerca=bj(S,gar);R.tiradorCerca=bj(K,spr);R.pistola=bj(M,colt);R.bayoneta=bj(S,bay);R.carta=bj(K,A.acDe(K,A.copia('cabeza')));
              z.dist=1;R.enMedioConOtroCerca=bj(S,gar);z.dist=2;R.lejos=bj(K,spr);z.dist=0;
              const h0=K.h;K.h=Object.assign({},K.h,{pr:[{k:'bocajarro',n:'x',x:'',nv:1}]});R.conPasiva=bj(K,spr);K.h=h0;return R}""")
            chk('a bocajarro: el rifle y la carabina contra uno que está CERCA tiran con desventaja, sea quien sea el que dispara',r['al']==[2,1,2] and r['rifleCerca'] and r['tiradorCerca'] and r['carta'],r)
            chk('la pistola, la bayoneta y los tiros a los de EN MEDIO o LEJOS no (aunque haya otro enemigo CERCA); la pasiva «Tiro a bocajarro» la quita',not(r['pistola'] or r['bayoneta'] or r['enMedioConOtroCerca'] or r['lejos'] or r['conPasiva']),r)
            # ---- recargar con uno cerca le cuesta un golpe a cualquiera
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,R={};D.z.forEach(z=>{z.dist=2;z.rea=0});D.z[0].dist=0;R.todos=D.u.map(u=>!!A.recOp(u));D.z[0].rea=1;R.sinReaccion=D.u.some(u=>!!A.recOp(u));D.z[0].rea=0;D.z[0].dist=1;R.enMedio=D.u.some(u=>!!A.recOp(u));return R}""")
            chk('recargar con un enemigo CERCA que tenga su reacción: le pega a cualquiera de los seis; si ya la gastó o no está cerca, a nadie',r['todos']==[True]*6 and not r['sinReaccion'] and not r['enMedio'],r)
            await ev(LIMPIA,[[2]]);r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,k=D.u.find(u=>u.n==='Kaminski'),z=D.z[0];z.dist=0;D.i=D.ord.indexOf(k.id);k.cg.spring=0;DADOS.pinta();const b=document.querySelector('[data-dd=rec] small').textContent,h0=k.hp,L0=D.log.length;DADOS.forza([19]);await A.recargaU(k);DADOS.forza([]);return {b,d:h0-k.hp,cg:k.cg.spring,log:D.log.slice(L0).map(x=>x[0]).join(' | '),rea:z.rea}}""")
            chk('el tirador, que antes iba atrás, recarga con uno CERCA: el botón avisa «te pegan», le pegan y el arma queda llena',('te pegan' in r['b']) and r['d']>0 and r['cg']>0 and 'mientras recargas' in r['log'] and r['rea']==1,r)
            # ---- ¡Alto ahí!: el Centinela le tira al primero que recargue, una vez por ronda
            await ev(LIMPIA,[[2]]);r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,R=[];for(const n of ['Miller','Luján']){const u=D.u.find(u=>u.n===n),k=Object.keys(u.cg)[0];u.cg[k]=0;u.acc=0;D.i=D.ord.indexOf(u.id);const h0=u.hp,L0=D.log.length;DADOS.forza([19]);await A.recargaU(u);DADOS.forza([]);R.push([h0-u.hp>0,D.log.slice(L0).map(x=>x[0]).join(' | ')])}return {R,tx:DD_RAS.alto[1]}}""")
            chk('«¡Alto ahí!»: el Centinela le dispara al primero que recargue en la ronda, y solo a ese',r['R'][0][0] and 'alto ahí' in r['R'][0][1] and 'por recargar' in r['R'][0][1] and not r['R'][1][0] and 'alto' not in r['R'][1][1] and 'recargue' in r['tx'],r)
            # ---- los ataques a varios: «a tu frente» y «a los de atrás» le pegan a la mitad del pelotón, al azar y hacia arriba
            AREA="""async([q,vivos])=>{const D=DADOS.D,A=DADOS._,z=D.z[0];D.u.forEach((u,i)=>{u.hp=i<vivos?u.max:0});const h0=D.u.map(u=>u.hp),L0=D.log.length;await A.areaZ(z,{n:'Prueba',k:'S',cd:40,at:'CON',d:'1d4+6',t:'golpe',q,al:2,ef:[]});const n=D.u.filter((u,i)=>u.hp<h0[i]).map(u=>u.n);D.u.forEach(u=>{u.hp=u.max});return {n,log:D.log.slice(L0).map(x=>x[0]).join(' | ')}}"""
            R={}
            for q,v in (('f',6),('a',6),('f',5),('a',4),('f',1),('t',6),('a',3)):
                await ev(LIMPIA,[[2]]);R[(q,v)]=await ev(AREA,[q,v])
            chk('a «tu frente» o a «los de atrás»: a la mitad del pelotón hacia arriba (3 de 6, 3 de 5, 2 de 4, 2 de 3, 1 de 1); «a todos» sigue siendo a todos',[len(R[k]['n']) for k in (('f',6),('a',6),('f',5),('a',4),('a',3),('f',1),('t',6))]==[3,3,3,2,2,1,6],{k:len(v['n']) for k,v in R.items()})
            chk('y así sale escrito: «a la mitad de tu pelotón»',all('a la mitad de tu pelotón' in R[k]['log'] for k in (('f',6),('a',6))) and 'a todo tu pelotón' in R[('t',6)]['log'],R[('f',6)]['log'])
            V=set()
            for _ in range(8):
                await ev(LIMPIA,[[2]]);V.add(tuple(sorted((await ev(AREA,['f',6]))['n'])))
            chk('la mitad sale al azar: en 8 veces no les toca siempre a los mismos tres',len(V)>=3,V)
            r=await ev("()=>({ql:DADOS._.planTx&&1,f:DD_Z?1:0})") if False else None
            # ---- al morir: la panza de gas y la carga explosiva, igual: a la mitad
            await ev(LIMPIA,[[0]]);await ev(AZAR,[0]);r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,R={};for(const n of ['Portador','Zapador infectado']){D.u.forEach(u=>{u.hp=u.max;u.est={}});const z=D.z.find(q=>q.n===n);D.z.forEach(q=>{q.dist=q===z?0:2});z.hp=1;const h0=D.u.map(u=>u.hp);await A.hiereZ(z,50,'bala',{});R[n]=D.u.filter((u,i)=>u.hp<h0[i]||u.est.env).length}return R}""");await ev(AZAR,[None])
            chk('la panza de gas del Portador y la carga explosiva del Zapador infectado, al morir CERCA: a 3 de los 6',r=={'Portador':3,'Zapador infectado':3},r)
            r=await ev("()=>[DD_RAS.gas[1],DD_RAS.explota[1],DD_RAS.hedor[1],DD_RAS.pavor[1]]");chk('sus textos dicen «la mitad de tu pelotón» y «con él CERCA», y ya no hablan del frente',('la mitad de tu pelotón' in r[0]) and ('la mitad de tu pelotón' in r[1]) and ('con él CERCA' in r[2]) and ('con él CERCA' in r[3]) and not re.search('frente|atrás',' '.join(r)),r)
            # ---- Hedor y Presencia: al que empieza su turno con ese enemigo CERCA, cualquiera
            await c.close();c,g=await abre();await arena(g,['Caminante','Portador','Mammon']);ev=g.evaluate;await ev(LIMPIA,[[2]])
            HP="""async([zn,di])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn),R=[];D.z.forEach(q=>{q.dist=2});z.dist=di;for(const u of D.u){u.est={};u.cal={};await A.abreTurno(u);R.push([u.n,!!u.est.env,!!u.est.mie])}D.u.forEach(u=>{u.est={}});return R}"""
            await ev(AZAR,[0]);r1=await ev(HP,['Portador',0]);r2=await ev(HP,['Portador',1]);r3=await ev(HP,['Mammon',0]);r4=await ev(HP,['Mammon',2]);await ev(AZAR,[None])
            chk('el Hedor envenena a cualquiera que empiece su turno con el Portador CERCA (los seis, si fallan); con él EN MEDIO, a nadie',all(x[1] for x in r1) and len(r1)==6 and not any(x[1] for x in r2),(r1,r2))
            chk('la Presencia de Mammon aterra igual: a cualquiera que empiece su turno con él CERCA; de lejos, a nadie',all(x[2] for x in r3) and not any(x[2] for x in r4),(r3,r4))
            # ---- «lo saca de su puesto» ya no cambia de fila: le quita la rápida de su siguiente turno
            await ev(LIMPIA,[[2]]);r=await ev("""async()=>{const D=DADOS.D,A=DADOS._,u=D.u[4],v=D.u[1];A.pon(u,'sac',14,D.z[0]);const a=u.sinRap;await A.abreTurno(u);const b=[u.rap,u.sinRap];await A.abreTurno(u);const c2=u.rap;
              const h0=v.h;v.h=Object.assign({},v.h,{pr:[{k:'pies',n:'x',x:'',nv:1}]});A.pon(v,'sac',14,D.z[0]);A.pon(v,'der',14,D.z[0]);A.pon(v,'mie',14,D.z[0]);const p=[v.sinRap||0,!!v.est.der,!!v.est.mie];v.h=h0;return {a,b,c2,p,tx:DD_EFE.sac[1]}}""")
            chk('«lo saca de su puesto»: en su siguiente turno no tiene acción rápida, y al otro ya sí',r['a']==1 and r['b']==[1,0] and r['c2']==0 and 'acción rápida' in r['tx'] and 'fila' not in r['tx'],r)
            chk('«Nervios de acero»: no lo sacan de su puesto, no lo derriban ni lo aterran',r['p']==[0,False,False],r)
            chk('sin errores de página en las reglas',not E,E[:3]);await c.close()

        # juega la carta «ca» con el soldado «un» sobre «ob» (un nombre, dos nombres o nada); con «directo» se salta a quién le toca jugarla (para las de familias que no van en este pelotón)
        JUEGA="""async([ca,un,ob,directo])=>{const D=DADOS.D,A=DADOS._,U=n=>D.u.find(u=>u.n===n),u=U(un),c=A.copia(ca),a=A.acDe(u,c);D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;const no=directo?'':A.noPuede(u,a);if(no)return {no};
          const O=Array.isArray(ob)?ob.map(U):ob?U(ob):u,L0=D.log.length;if(directo)await A.apoyo(u,a,O);else await A.usa(u,{c},()=>A.apoyo(u,a,O));return {no:'',log:D.log.slice(L0).map(x=>x[0]).join(' | '),x:DD_CARTAS[ca].x,k:a.k}}"""
        CA="""()=>{const D=DADOS.D,A=DADOS._,z=D.z[0];return D.u.map(u=>A.caDe(u,z))}"""
        # que le toque a «un»: pasan los turnos (en la fila de turnos solo quedan los soldados, para que nadie pegue entre uno y otro)
        TURNO="""async([un])=>{const D=DADOS.D,A=DADOS._;if(!D.ord0)D.ord0=D.ord.slice();const act=D.ord[D.i];D.ord=D.ord0.filter(id=>D.u.some(u=>u.id===id));D.i=Math.max(0,D.ord.indexOf(act));
          for(let i=0;i<14;i++){const t=D.u.find(u=>u.id===D.ord[D.i]);if(t&&t.n===un&&i>0)break;await A.pasa();for(let k=0;k<200&&DADOS.ocup;k++)await new Promise(r=>setTimeout(r,50))}return D.u.find(u=>u.id===D.ord[D.i]).n}"""
        # ============ 4. LAS CARTAS ============
        if '4' in PARTE:
            c,g=await abre();await arena(g,['Caminante','Comando infectado','Corredor']);ev=g.evaluate;await ev(LIMPIA,[None])
            J=lambda ca,un,ob=None,directo=0:g.evaluate(JUEGA,[ca,un,ob,directo])
            A=lambda zn,un,k=0,d20=19,o=None,pre='':g.evaluate(ATACA,[zn,un,k,d20,o,pre])
            # ---- Barricada: aguanta 25 antes que cualquiera de tus soldados
            r=await J('barri','El Viejo');r2=await ev("""async()=>{const D=DADOS.D,A=DADOS._,k=D.u.find(u=>u.n==='Kaminski'),h0=k.hp;const d=await A.hiereU(k,10,'golpe',D.z[0]);return {d,hp:h0-k.hp,barr:D.barr}}""")
            chk('Barricada: aguanta 25 de daño antes que tus soldados, también por el que antes iba atrás',r['no']=='' and r2=={'d':0,'hp':0,'barr':15} and 'antes que tus soldados' in r['x'],(r,r2))
            # ---- Sacos de arena: +2 de CA a todos hasta el siguiente turno de El Viejo (menos contra el que perfora)
            await ev(LIMPIA,[None]);c0=await ev(CA);r=await J('sacos','El Viejo');c1=await ev(CA);pf=await ev("()=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n==='Comando infectado');return D.u.map(u=>A.caDe(u,z))}")
            chk('Sacos de arena: todos tienen +2 de CA (y contra el Comando, que perfora, no cuentan)',[b-a for a,b in zip(c0,c1)]==[2]*6 and pf==c0 and '+2 de CA' in r['x'] and 'Todos' in r['x'],(c0,c1,pf,r))
            t=await ev(TURNO,['El Viejo']);c2=await ev(CA);chk('y se quitan cuando le vuelve a tocar a El Viejo',t=='El Viejo' and c2==c0,(t,c2,c0))
            # ---- Trinchera doble: 2 rondas, todos +1 de CA y a nadie lo derriban
            await ev(LIMPIA,[None]);c0=await ev(CA);r=await J('trindob','El Viejo',None,1);c1=await ev(CA);r2=await ev("""()=>{const D=DADOS.D,A=DADOS._,u=D.u[3];A.pon(u,'der',14,D.z[0]);return {der:!!u.est.der,n:D.trin&&D.trin.n}}""")
            chk('Trinchera doble: 2 rondas, todos +1 de CA y a nadie lo derriban',[b-a for a,b in zip(c0,c1)]==[1]*6 and r2=={'der':False,'n':2} and 'a nadie lo derriban' in r['x'],(c0,c1,r2,r))
            # ---- Por el túnel: un compañero; no le pegan cuerpo a cuerpo hasta su siguiente turno y su siguiente ataque va con ventaja
            await ev(LIMPIA,[None]);r0=await ev("""()=>{const D=DADOS.D,A=DADOS._,v=D.u.find(u=>u.n==='El Viejo'),m=D.u.find(u=>u.n==='Miller'),a=A.acDe(v,A.copia('portunel'));D.i=D.ord.indexOf(v.id);return {el:A.leCae(a,v),otro:A.leCae(a,m),dos:!!a.dos,k:a.k}}""")
            r=await J('portunel','El Viejo','Miller');r2=await ev("""()=>{const D=DADOS.D,A=DADOS._,m=D.u.find(u=>u.n==='Miller'),z=D.z[0],C=[0,0];for(let i=0;i<400;i++){if(A.blanco(z,{al:0})===m)C[0]++;if(A.blanco(z,{al:2})===m)C[1]++}const e=document.querySelector(`.ddP .ddC[data-id="${m.id}"]`);return {tun:m.tun,ven:!!m.est.ven,C,cls:e.classList.contains('tun'),ic:e.textContent.includes('EN EL TÚNEL')||!!e.querySelector('[data-t*="TÚNEL"],[title*="TÚNEL"]')}}""")
            chk('Por el túnel: se escoge a un compañero (no a él mismo, y ya no a dos)',r0=={'el':False,'otro':True,'dos':False,'k':'tunel'} and r['no']=='',(r0,r))
            chk('al que se mete no le pegan cuerpo a cuerpo (de lejos sí le pueden tirar), trae ventaja y se le ve en su ficha',r2['tun']==1 and r2['ven'] and r2['C'][0]==0 and r2['C'][1]>20 and r2['cls'],r2)
            r3=await ev("""async()=>{const D=DADOS.D,A=DADOS._,m=D.u.find(u=>u.n==='Miller');await A.abreTurno(m);return {tun:m.tun}}""");chk('sale del túnel al empezar su siguiente turno',r3=={'tun':0},r3)
            # ---- Bengala verde: escoges a dos; nadie los puede atacar hasta el siguiente turno de Miller
            await ev(LIMPIA,[None]);r=await J('verde','Miller',['Kaminski','Luján'])
            r2=await ev("""()=>{const D=DADOS.D,A=DADOS._,z=D.z[0],N=new Set;for(let i=0;i<500;i++){N.add(A.blanco(z,{al:0}).n);N.add(A.blanco(z,{al:2}).n)}const ic=n=>document.querySelector(`.ddP .ddC[data-id="${D.u.find(u=>u.n===n).id}"]`).innerHTML.includes('CUBIERTO');
              const v=D.verde&&D.verde.a.length;D.u.forEach(u=>{if(!['Kaminski','Luján'].includes(u.n))u.hp=0});const solo=A.blanco(z,{al:0});D.u.forEach(u=>{u.hp=u.max});return {N:[...N].sort(),v,ic:[ic('Kaminski'),ic('Luján'),ic('Sánchez')],solo:solo&&solo.n}}""")
            chk('Bengala verde: a los dos que escogiste nadie los ataca, ni de cerca ni de lejos, y se les ve CUBIERTO',r['no']=='' and r2['v']==2 and r2['N']==['Dupree','El Viejo','Miller','Sánchez'] and r2['ic']==[True,True,False] and 'dos compañeros' in r['x'],(r,r2))
            chk('si ya solo quedan de pie los dos cubiertos, la bengala deja de taparlos (no hay pelea sin blanco)',r2['solo'] in ('Kaminski','Luján'),r2)
            r3=await J('verde','Miller',['Sánchez','Dupree']);t=await ev(TURNO,['Miller']);r4=await ev("()=>DADOS.D.verde");chk('no se puede tirar otra mientras siga arriba, y se apaga cuando le vuelve a tocar a Miller',('sigue arriba' in r3['no']) and t=='Miller' and r4 is None,(r3,t,r4))
            await ev(LIMPIA,[None]);r=await ev("""()=>{const D=DADOS.D,A=DADOS._,m=D.u.find(u=>u.n==='Miller');D.u.forEach((u,i)=>{if(i>1&&u!==m)u.hp=0});const a=A.acDe(m,A.copia('verde'));D.i=D.ord.indexOf(m.id);const no3=A.noPuede(m,a);D.u[0].hp=0;const no2=A.noPuede(m,a);D.u.forEach(u=>u.hp=u.max);return {no3,no2}}""")
            chk('con tres de pie se puede jugar; con dos ya no (tiene que quedar alguien más en pie)',r['no3']=='' and 'alguien más' in r['no2'],r)
            # ---- Relevo: uno cubre a otro hasta su siguiente turno
            await ev(LIMPIA,[None]);r=await J('relevo','Sánchez',['Dupree','Miller']);a1=await A('Caminante','Miller');a2=await A('Caminante','Miller',{'n':'Tiro','b':9,'d':'1d6+2','t':'bala','al':2,'ef':[]});a3=await A('Corredor','Miller')
            ic=await ev("()=>{const D=DADOS.D;return document.querySelector(`.ddP .ddC[data-id=\"${D.u.find(u=>u.n==='Miller').id}\"]`).innerHTML.includes('LO CUBREN')}")
            chk('Relevo: el primero que escoges cubre al segundo: los golpes que iban para Miller los recibe Dupree, de cerca y de lejos',r['no']=='' and a1['q']==['Dupree'] and a2['q']==['Dupree'] and ic and 'cubre a otro' in r['x'],(r,a1,a2,ic))
            chk('«Se cuela» no respeta al que cubre',a3['q']==['Miller'],a3)
            t=await ev(TURNO,['Dupree']);r2=await ev("()=>DADOS.D.rel");chk('se acaba cuando le vuelve a tocar al que cubre',t=='Dupree' and r2 is None,(t,r2))
            # ---- Cambio de frente ya no existe
            r=await ev("()=>({c:!!DD_CARTAS.cfrente,o:'cfrente' in DD_ORI,m:'cfrente' in DD_MEJ,n:Object.values(DD_CARTAS).filter(c=>/Cambio de frente/.test(c.n)).length,combo:JSON.stringify(DD_COMBO).includes('cfrente')})")
            chk('«Cambio de frente» se retiró de las cartas, de la tienda y de los combos',r=={'c':False,'o':False,'m':False,'n':0,'combo':False},r)
            # ---- las seis de las familias que llegan después
            await ev(LIMPIA,[[1]]);r=await ev("""()=>{const D=DADOS.D,A=DADOS._,k=D.u.find(u=>u.n==='Kaminski');D.i=D.ord.indexOf(k.id);const a=A.acDe(k,A.copia('torre'));return {no:A.noPuede(k,a),x:DD_CARTAS.torre.x,mor:DD_CARTAS.mortero.x,atras:[DD_CARTAS.torre.atras,DD_CARTAS.mortero.atras]}}""")
            chk('Tiro desde la torre y Mortero ya no piden estar atrás',r['no']=='' and r['atras']==[None,None] and not re.search('atrás|fila',r['x']+r['mor']),r)
            await ev(LIMPIA,[None]);c0=await ev(CA);r=await J('pecho','Sánchez','Luján',1);c1=await ev(CA);chk('Pecho a tierra: él y el compañero que escoja, +3 de CA cada uno',[b-a for a,b in zip(c0,c1)]==[3,0,0,0,0,3] and 'fila' not in r['x'],(c0,c1,r))
            await ev(LIMPIA,[None]);c0=await ev(CA);r=await J('agach','Dupree',None,1);c1=await ev(CA);chk('Agáchense: sus compañeros tienen +2 de CA (él no)',[b-a for a,b in zip(c0,c1)]==[2,2,0,2,2,2] and 'compañeros' in r['x'],(c0,c1,r))
            await ev(LIMPIA,[None]);c0=await ev(CA);r=await J('emplaz','Dupree',None,1);c1=await ev(CA);r2=await ev("""()=>{const D=DADOS.D,A=DADOS._,d=D.u.find(u=>u.n==='Dupree');A.pon(d,'der',14,D.z[0]);delete d.est.der;return {empl:d.empl}}""");c2=await ev(CA)
            chk('Emplazar: +2 de CA mientras no lo tumben; al caer derribado lo pierde',[b-a for a,b in zip(c0,c1)]==[0,0,2,0,0,0] and r2=={'empl':0} and c2==c0 and 'no lo tumben' in r['x'],(c0,c1,c2,r2,r))
            await ev(LIMPIA,[None]);r=await J('puerta','Dupree',None,1);a1=await A('Caminante','Miller');a2=await A('Caminante','Miller')
            chk('Puerta cerrada: el primero que le pegue cuerpo a cuerpo a un compañero recibe el daño y le pega a Dupree (ahí nadie más se mete); con el siguiente la puerta ya no está',a1['z']>0 and a1['q']==['Dupree'] and 'cierra la puerta' in a1['log'] and not a1['enf'] and a2['z']==0 and 'cierra la puerta' not in a2['log'] and a2['q']==['El Viejo'],(a1,a2))
            # ---- lo que dicen: ninguna de las trece habla ya de filas, y el zapador dice lo que hace
            r=await ev("()=>({t:['torre','puerta','barri','sacos','trindob','portunel','verde','relevo','ordenat','pecho','mortero','emplaz','agach'].map(k=>DD_CARTAS[k].x),todas:Object.values(DD_CARTAS).filter(c=>/\\bfila\\b|tu frente|de atrás|desde atrás|al frente/.test(c.x)).map(c=>c.id),muro:DD_PAS['El Viejo']})")
            chk('ninguna carta habla ya de filas, de «tu frente» ni de «los de atrás»',r['todas']==[] and len(r['t'])==13,r['todas'])
            chk('la pasiva del zapador, «Muro», dice lo que hace ahora, y corta para que quepa en su carta',r['muro'][0]=='Muro' and 'recibe él el golpe cuerpo a cuerpo' in r['muro'][1] and len(r['muro'][1])<=80 and not re.search('frente|zombis',r['muro'][1]),r['muro'])
            chk('sin errores de página en las cartas',not E,E[:3]);await c.close()

        # ============ 5. LOS SOLDADOS: SU DISTANCIA, PASIVAS Y CARACTERES ============
        if '5' in PARTE:
            c,g=await abre();await arena(g,['Caminante','Soldado infectado','Bruto']);ev=g.evaluate;await ev(LIMPIA,[None])
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,u=D.u[0],h0=u.h,Z=d=>Object.assign({},D.z[0],{dist:d}),R={};
              u.h=Object.assign({},h0,{gp:0,gm:1,gt:'d',gx:1});R.d=[0,1,2].map(d=>A.distD(u,Z(d)));R.area=A.distD(u,Z(0),1);u.h=Object.assign({},h0,{gp:1,gm:null,gt:'d',gx:2});R.d2=[0,1,2].map(d=>A.distD(u,Z(d)));
              u.h=Object.assign({},h0,{gp:0,gm:1,gt:'c',gx:1});R.c=[0,1,2].map(d=>A.distCA(u,Z(d)));const z=D.z[0];z.dist=1;const b=A.caDe(u,z);z.dist=0;R.ca=[A.caDe(u,z)-b];z.dist=2;R.ca.push(A.caDe(u,z)-b);R.sinZ=A.caDe(u)-b;z.dist=0;R.dano=A.distD(u,Z(0));
              R.tx=A.distTx({h:u.h});u.h=h0;R.q='quimOn' in A||'filaD' in A||'filaCA' in A;return R}""")
            chk('su distancia, los que atacan: +2 de daño contra los de CERCA (o LEJOS), −2 contra su mala distancia, nada EN MEDIO; a toda una zona, la mitad; con «En su sitio», el doble',r['d']==[2,0,-2] and r['area']==1 and r['d2']==[0,0,4],r)
            chk('su distancia, los que aguantan: +1 de CA cuando les pega uno que está CERCA, −1 cuando es su mala distancia; no les suma daño',r['c']==[1,0,-1] and r['ca']==[1,-1] and r['sinZ']==0 and r['dano']==0,r)
            chk('su ficha dice «Su distancia» y «Su mala distancia», y ya no hay química de grupo',('Su distancia: CERCA' in r['tx']) and ('Su mala distancia: LEJOS' in r['tx']) and not re.search('uímica|[Ff]ila',r['tx']) and r['q'] is False,r['tx'])
            # la figura de tres rayas en la ficha del campo: arriba LEJOS, abajo CERCA
            r=await ev("""()=>{const D=DADOS.D,F=n=>{const u=D.u.find(u=>u.n===n),e=document.querySelector(`.ddP .ddC[data-id="${u.id}"] .gp`);return e?[...e.querySelectorAll('u')].map(x=>x.className.trim()).join(','):null};const e=document.querySelector('.ddP .ddC .gp'),r=e.getBoundingClientRect(),b=[...e.querySelectorAll('u')].map(x=>x.getBoundingClientRect());
              return {V:F('El Viejo'),K:F('Kaminski'),M:F('Miller'),S:F('Sánchez'),apil:b.length===3&&b[0].top<b[1].top&&b[1].top<b[2].top&&b[0].width>b[0].height*2,tip:e.outerHTML.includes('SU DISTANCIA')}}""")
            chk('la figura: tres rayas apiladas; El Viejo, la de abajo (CERCA) en amarillo; Kaminski, la de arriba (LEJOS); Miller, abajo amarilla y arriba roja; Sánchez no trae',r['V']==',,y' and r['K']=='y,,' and r['M']=='m,,y' and r['S'] is None and r['apil'] and r['tip'],r)
            # ---- pasivas de rango
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,u=D.u[3],v=D.u[5],h0=u.h,z=D.z[0],a=u.h.ac[0],R={},con=k=>{u.h=Object.assign({},h0,{gp:null,pr:[{k,n:'x',x:'',nv:1}]})};
              con('puntoalto');z.dist=2;R.pa=[A.prD(u,a,z)];z.dist=1;R.pa.push(A.prD(u,a,z));z.dist=0;R.pa.push(A.prD(u,a,z));
              con('emplazado');u.tumb=0;R.em=[A.prCA(u)];A.pon(u,'der',14,z);delete u.est.der;R.em.push(A.prCA(u));u.tumb=0;
              con('hermano');R.he=[A.prD(u,a,z)];const n0=v.n;v.n=u.n;R.he.push(A.prD(u,a,z));v.n=n0;
              con('cauteriza');v.est.san={k:1,n:3};A.prD(u,a,z);R.cau=!v.est.san;u.h=h0;return R}""")
            chk('Punto alto: +2 solo contra los de LEJOS · Emplazado: +1 de CA hasta que lo tumban · Hermano de armas: con otro de su familia en el pelotón · Cauteriza: a cualquier compañero',r=={'pa':[2,0,0],'em':[1,0],'he':[0,2],'cau':True},r)
            # ---- Túnel (pasiva): una vez por ronda, el primer golpe cuerpo a cuerpo que le tiren falla
            await ev(LIMPIA,[None]);await ev("()=>{const D=DADOS.D,v=D.u.find(u=>u.n==='El Viejo');v.h=Object.assign({},v.h,{pr:[{k:'tunel',n:'Túnel',x:'',nv:1}]})}")
            A=lambda zn,un,k=0,d20=19,o=None,pre='':g.evaluate(ATACA,[zn,un,k,d20,o,pre])
            a1=await A('Caminante','El Viejo');a2=await A('Caminante','El Viejo');await ev("DADOS.D.ronda++");a3=await A('Soldado infectado','El Viejo',1);a4=await A('Caminante','El Viejo')
            chk('Túnel: el primer golpe cuerpo a cuerpo de la ronda falla (aunque el dado pegara); el segundo ya entra; a los disparos no les hace nada',a1['q']==[] and 'se mete a su túnel' in a1['log'] and a2['q']==['El Viejo'] and a3['q']==['El Viejo'] and a4['q']==[],(a1,a2,a3,a4))
            # ---- caracteres: De primera línea y De retaguardia miran dónde está el enemigo
            r=await ev("""()=>{const D=DADOS.D,A=DADOS._,u=D.u[0],h0=u.h,Z=d=>Object.assign({},D.z[0],{dist:d}),R={};for(const k of ['primera','retaguardia']){u.h=Object.assign({},h0,{car:{k,n:'x',x:'',t:'d',v:1}});R[k]=[0,1,2].map(d=>A.carZ(u,Z(d))+A.carD(u))}u.h=h0;return R}""")
            chk('De primera línea: +4 contra los de CERCA y −4 contra los de LEJOS · De retaguardia: al revés',r=={'primera':[4,0,-4],'retaguardia':[-4,0,4]},r)
            chk('sin errores de página en los soldados',not E,E[:3]);await c.close()

        # una pelea de campaña de verdad (D.camp) con los cuatro del capítulo 1 contra Z; amu = los amuletos que traes · herido = quién llega con la mitad de su vida
        CAMPA="""async([Z,tab,amu,herido])=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();
          const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['El Viejo','Thomas Miller','Eddie Russo'].map(q);if(herido){const s=q(herido);s.hp=Math.max(1,Math.floor(s.hpMax/2))}
          const U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s))],bar=CAMP.ddBaraja(U),R=U.map(u=>({nom:u.nom,n:u.n,fila:'fila' in u,dst:u.dst,gp:u.gp,gm:u.gm,gt:u.gt,hp0:u.hp0,pg:u.pg}));window.__fin=DADOS.campana({U,Z,bar,tab:tab||'trinchera',mus:0,amu:amu||[]});return R}"""
        # ============ 6. LA CAMPAÑA: LA PELEA, LOS AMULETOS, EL INFORME Y LO QUE DICE ============
        if '6' in PARTE:
            for vp,nom in ((dict(width=1280,height=720),'compu'),(dict(width=844,height=390),'cel')):
                c,g=await abre(vp,has_touch=vp['width']<900);U=await g.evaluate(CAMPA,[['Soldado infectado','Caminante','Rezagado'],None,['pala','eslabon'],'Thomas Miller']);ok=await listo(g);await g.wait_for_timeout(300);r=await g.evaluate(CAJAS);bien,det=enLinea(r)
                chk('%s, en la campaña: el sargento y sus tres van en una sola línea y lo que manda la campaña ya no trae fila'%nom,ok and len(r['R'])==4 and bien and not any(u['fila'] for u in U) and r['fila']==0 and r['bt']==['rec','pasa'],(U,r,det))
                if nom=='compu':
                    ev=g.evaluate;await ev("DADOS.refl=0")
                    chk('las plantillas traen su distancia donde antes traían su fila (el zapador, de CERCA; el señalero, de LEJOS)',[u['dst'] for u in U[1:3]]==[0,1],U)
                    # ---- el eslabón: en la ronda 1 nadie ataca al más herido
                    r=await ev("""()=>{const D=DADOS.D,A=DADOS._,m=D.u.find(u=>u.nom==='Thomas Miller'),z=D.z[0],N=new Set;for(let i=0;i<300;i++){N.add(A.blanco(z,{al:0}).nom);N.add(A.blanco(z,{al:2}).nom)}const ic=document.querySelector(`.ddP .ddC[data-id="${m.id}"]`).innerHTML.includes('CUBIERTO'),r1=D.ronda,s1=!!A.aSalvo(m);D.ronda=2;const s2=!!A.aSalvo(m);D.ronda=r1;return {esl:D.esl===m.id,hp:[m.hp,m.max],N:N.size,toca:N.has('Thomas Miller'),ic,r1,s1,s2}}""")
                    chk('El eslabón: en la ronda 1 nadie ataca a tu soldado más herido (se le ve CUBIERTO); desde la ronda 2, ya sí',r['esl'] and r['hp'][0]<r['hp'][1] and r['N']==3 and not r['toca'] and r['ic'] and r['r1']==1 and r['s1'] and not r['s2'],r)
                    # ---- Su pala: +1 de CA contra los golpes cuerpo a cuerpo (y no contra los disparos)
                    await ev("()=>{const D=DADOS.D;D.ronda=2;D.u.forEach(u=>{u.hp=u.max;u.est={};u.enfR=2;u.enfN=9});D.z.forEach(z=>{z.dist=0;z.hp=z.max=900})}")
                    ca=await ev("()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(u=>u.nom==='Eddie Russo'),z=D.z.find(q=>q.n==='Soldado infectado');return {ca:A.caDe(u,z),b:z.f.atq.map(a=>[a.b,a.al]),un:u.n}}")
                    A=lambda zn,un,k=0,d20=19,o=None,pre='':g.evaluate(ATACA,[zn,un,k,d20,o,pre])
                    a1=await A('Soldado infectado',ca['un'],0,ca['ca']-ca['b'][0][0]);a2=await A('Soldado infectado',ca['un'],0,ca['ca']-ca['b'][0][0]+1);a3=await A('Soldado infectado',ca['un'],1,ca['ca']-ca['b'][1][0])
                    chk('Su pala: +1 de CA contra los golpes cuerpo a cuerpo (el que antes pegaba justo ahora falla) y nada contra los disparos',ca['b'][0][1]==0 and ca['b'][1][1]==2 and a1['q']==[] and len(a2['q'])==1 and len(a3['q'])==1,(ca,a1,a2,a3))
                await c.close()
            # ---- el informe: ya no se acomoda la formación
            INF="""(async()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();
              const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null);const L=['El Viejo','Thomas Miller','Eddie Russo'].map(q).filter(Boolean);P.van=L.map(s=>s.id);
              const mapa=document.querySelector('#camp').innerHTML,ter=P.mapa.N.filter(n=>n.t==='combate').map(n=>CAMP.tbCorto(CAMP.tbNodo(n)||'trinchera'));const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false);
              const de=document.querySelector('#camp .de'),s0=L[0];return {fase:CAMP.fase,h3:de.querySelector('h3').textContent,tx:de.innerText,ft:de.querySelectorAll('.cForm.cLin .pto .ft').length,hue:de.querySelectorAll('.hue').length,frm:de.querySelectorAll('[data-a=frm]').length,gp:de.querySelectorAll('.ft .gp u').length,ter,gusto:CAMP.ddGustoTxt(s0),ayuda:CAMP.ddAyuda()}})()"""
            for idi in ('es','en'):
                c,g=await abre(None,idi);r=await g.evaluate(INF);es=idi=='es'
                chk('%s · el informe: sale «%s» con los tres que van, sin puestos que acomodar ni letreros de FRENTE y ATRÁS'%(idi,'TU PELOTÓN' if es else 'YOUR PLATOON'),r['fase']=='informe' and r['h3']==('TU PELOTÓN' if es else 'YOUR PLATOON') and r['ft']==3 and r['hue']==0 and r['frm']==0 and not re.search('ATRÁS|FRENTE|REAR|FRONT|Arrastra|Drag',r['tx']) and ('una sola línea' if es else 'a single line') in r['tx'],{k:r[k] for k in ('fase','h3','tx','ft','hue','frm')})
                chk('%s · en cada ficha, la figura de su distancia son tres rayas'%idi,r['gp']==9,r['gp'])
                chk('%s · en el mapa la casilla dice solo cómo se llama el terreno'%idi,len(r['ter'])>0 and not any(re.search(r'\d|pozo|alto|dugout|high',t) for t in r['ter']),r['ter'])
                chk('%s · la ficha del búnker dice su distancia'%idi,(('Su distancia' in r['gusto']) if es else ('His distance' in r['gusto'])) and not re.search('[Ff]ila|row',r['gusto']),r['gusto'])
                a=r['ayuda']
                if es:chk('es · «Todas las reglas»: a quién le pegan, el zapador que se pone enfrente, a bocajarro y su distancia; ya no hablan de formación, filas ni química',all(k in a for k in ('<b>A quién le pegan.</b>','se pone enfrente','A BOCAJARRO','Su <b>distancia</b>','Recargar con un enemigo CERCA')) and not re.search('La formación|fila preferida|química|Cambiar de fila|tu frente|los de atrás',a),[k for k in ('<b>A quién le pegan.</b>','se pone enfrente','A BOCAJARRO','Su <b>distancia</b>') if k not in a]+re.findall('La formación|fila preferida|química|Cambiar de fila|tu frente|los de atrás',a))
                else:chk('en · «All the rules»: who gets hit, the sapper who steps in front, point-blank and his distance; no more formation, rows or chemistry',all(k in a for k in ('<b>Who gets hit.</b>','steps in front','POINT-BLANK','His <b>distance</b>','Reloading with an enemy CLOSE')) and not re.search('Formation\\.|favorite row|chemistry|Changing rows|front line|the rear',a),[k for k in ('<b>Who gets hit.</b>','steps in front','POINT-BLANK','His <b>distance</b>') if k not in a]+re.findall('Formation\\.|favorite row|chemistry|Changing rows|front line|the rear',a))
                # tocar a un soldado abre su ficha
                await g.click('#camp .de .cForm .pto .ft');await g.wait_for_timeout(500);z=await g.evaluate("({z:/En la pelea|In the fight/.test(document.querySelector('#camp').innerText),van:CAMP.P.van.length,fase:CAMP.fase})")
                chk('%s · tocar a uno abre su ficha y no lo saca de la salida'%idi,z=={'z':True,'van':3,'fase':'informe'},z)
                # lo que dicen las pasivas, los caracteres y la pasiva de clase del zapador, en los dos idiomas
                t=await g.evaluate("()=>{const i=LANG==='es'?0:1,R={};for(const k of ['bocajarro','sulugar','puntoalto','cauteriza','tapon','emplazado','tunel','desactivador','hermano','pies'])R[k]=CAMP.PR_DD[k][i];R.primera=CAMP.CAR_DD.primera[i];R.retaguardia=CAMP.CAR_DD.retaguardia[i];R.muro=CAMP.PASC_DD.muro[i];return R}")
                mal=[k for k,v in t.items() if re.search(r'\bfila\b|frente|atrás|\brow\b|\brear\b|front',v) and not (k=='muro' and re.search('enfrente|in front',v))]
                chk('%s · las diez pasivas, los dos caracteres y el «Muro» de clase ya no hablan de filas'%idi,not mal and (('enfrente dos veces' in t['muro']) if es else ('twice' in t['muro'])),(mal,t))
                await c.close()
            # ---- la partida guardada: las «Cambio de frente» se vuelven «Relevo»
            c,g=await abre();r=await g.evaluate("""(async()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P,n0=P.mazo.filter(k=>k==='d_relevo').length;CAMP.guardar();
              const K=Object.keys(localStorage).find(k=>{try{const p=JSON.parse(localStorage.getItem(k));return p&&p.v===1&&Array.isArray(p.mazo)&&p.plantel&&p.mapa}catch(e){return false}}),p=JSON.parse(localStorage.getItem(K));p.mazo.push('d_cfrente','d_cfrente');localStorage.setItem(K,JSON.stringify(p));return {K,n0,n:p.mazo.length}})()""")
            await g.reload(wait_until='domcontentloaded');await g.wait_for_timeout(1700)
            r2=await g.evaluate("""(async()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();for(let i=0;i<40&&!CAMP.P;i++)await new Promise(r=>setTimeout(r,100));if(!CAMP.P||!CAMP.P.mazo){const b=[...document.querySelectorAll('#camp button')].find(b=>/CONTINUAR|CONTINUE/.test(b.textContent));if(b)b.click();await new Promise(r=>setTimeout(r,600))}const P=CAMP.P;return P&&P.mazo?{cf:P.mazo.concat(P.mazoV||[]).filter(k=>/cfrente/.test(k)).length,rel:P.mazo.filter(k=>k==='d_relevo').length,n:P.mazo.length,ok:P.mazo.every(k=>!!CAMP.CARTAS[k])}:null})()""")
            chk('una partida guardada con dos «Cambio de frente»: al cargarla son dos «Relevo» más, y no se pierde ninguna carta',r2 is not None and r2['cf']==0 and r2['rel']==r['n0']+2 and r2['n']==r['n'] and r2['ok'],(r,r2))
            await c.close()
            # ---- la guía y el consejo
            c,g=await abre();await arena(g,['Caminante','Bruto']);t=await g.evaluate("()=>{const A=DADOS._;DADOS.guia('turnos');const tx=document.querySelector('.ddGC').innerText;DADOS.guiaCierra();return {tx,z:A.TUT.zonas.slice(0,2)}}")
            chk('la guía (Turnos) y el consejo de las zonas ya no hablan de cambiar de fila ni de «tu frente»',('carta rápida o dar una orden' in t['tx']) and not re.search('[Cc]ambiar de fila|tu frente|front line',t['tx']+' '.join(t['z'])) and 'cualquiera de los tuyos' in t['z'][0] and 'any of your men' in t['z'][1],t)
            chk('sin errores de página en la campaña y los textos',not E,E[:3]);await c.close()

        # ============ 7. EL JUGADOR SENCILLO (EL BOT) JUEGA COMPLETO ============
        if '7' in PARTE:
            c,g=await abre();ev=g.evaluate;await ev("()=>{document.querySelector('#intro').style.display='none';DADOS.abre()}")
            r=await ev("""async()=>{const bar={relevo:2,verde:2,portunel:2,sacos:2,barri:2,trindob:1,cubre:1,frente:1,cabeza:2,fila2:1,herida:1,quema:2,abanico:1,marca:2,cura:2,reani:1,ahora:2,cafe:1,muni:2,humo:1,casco:1,morf:1,calma:1,arenga:1,radio:1},R=[],J={};
              for(const L of [['Caminante','Rezagado','Corredor'],['Soldado infectado','Bruto','Emboscador'],['Portador','Zapador infectado','Centinela'],['Gaseado','Perro infectado','Caminante','Corredor'],['Comando infectado','Paracaidista infectado','Cavador'],['La Comadrona'],['Mammon'],['El Sacristán']]){
                for(let i=0;i<2;i++){let x=null,e='';try{x=await DADOS.simula(L,bar)}catch(q){e=String(q&&q.stack||q).slice(0,300)}R.push([L.join('+'),x&&x.fin,x&&x.r,e]);if(x)for(const k in x.jug)J[k]=(J[k]||0)+x.jug[k]}}return {R,J}}""")
            mal=[x for x in r['R'] if x[3] or x[1] not in ('gana','pierde')]
            chk('16 peleas completas con el jugador sencillo (tropa, élites, La Comadrona, El Sacristán y Mammon): todas acaban y ninguna truena',len(r['R'])==16 and not mal,mal or r['R'])
            usadas=[k for k in ('relevo','verde','portunel','sacos','barri','trindob') if r['J'].get(k)]
            chk('y juega las cartas que cambiaron: Sacos, Barricada, Trinchera doble, Por el túnel, Bengala verde y Relevo (al menos cinco de las seis)',len(usadas)>=5,(usadas,r['J']))
            # en la campaña: los cuatro, con sus cartas de verdad
            r=await ev("""async()=>{CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['El Viejo','Thomas Miller','Eddie Russo'].map(q),R=[];
              for(const Z of [['Caminante','Rezagado','Corredor'],['Soldado infectado','Emboscador','Portador'],['La Comadrona'],['Mammon']]){const U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s))],bar=CAMP.ddBaraja(U);let x=null,e='';try{x=await DADOS.campana({U,Z,bar,tab:'trinchera',mus:0,sim:1})}catch(k){e=String(k&&k.stack||k).slice(0,300)}R.push([Z.join('+'),x&&x.fin,x&&x.u&&x.u.length,e])}return R}""")
            mal=[x for x in r if x[3] or x[1] not in ('gana','pierde','retira') or x[2]!=4]
            chk('y 4 peleas de campaña con los cuatro del capítulo 1 (dos de tropa, La Comadrona y Mammon): todas acaban',len(r)==4 and not mal,mal or r)
            chk('sin errores de página con el bot',not E,E[:3]);await c.close()

        print('\n%d ok · %d MAL'%(len(OK),len(MAL)))
        for m in MAL:print('  MAL',m)
        await b.close()
asyncio.run(main())
