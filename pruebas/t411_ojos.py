# 24-dic (v0.99.125) · BETA 2 · COMBATE CON DADOS: momentos tensos con los ojos (Raúl 10:23) y baraja recomendada (10:31)
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;FO='foto' in sys.argv
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t,flush=True)
    else: mal+=1;print('MAL',t,flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");g=await c.new_page();E=[];F=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('response',lambda r:r.status==404 and F.append(r.url));ev=g.evaluate;w=g.wait_for_timeout
        async def foto(n):
            if FO:await g.screenshot(path=f'/tmp/t411-{n}.jpg',type='jpeg',quality=90)
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800);await ev("localStorage.horda1944_idioma='es';document.querySelector('#intro')?.remove();DADOS.abre();DADOS.cfg.L=['Caminante','Rezagado'];DADOS.pinta();0")
        # baraja recomendada
        await g.click('[data-dd=arma]');chk(await ev("document.querySelector('.ddK span.re.si')?.innerText.includes('LLEVAS LA RECOMENDADA')"),'si ya la llevas, lo dice');await g.click('[data-k=perfor]');chk(await ev("document.querySelector('button.re')?.innerText")=='★ BARAJA RECOMENDADA','si cambias algo sale el botón dorado')
        await g.click('[data-dd=reco]');chk(await ev("!DADOS.cfg.bar.perfor&&DADOS.cfg.mia.perfor===1&&document.querySelector('.cta em').innerText.startsWith('✓ Recomendada')&&!document.querySelector('[data-dd=va]').disabled"),'la pone, guarda la tuya y lo avisa');await g.click('[data-dd=mia]');chk(await ev("DADOS.cfg.bar.perfor===1&&!!document.querySelector('[data-dd=reco]')"),'te regresa tu baraja')
        await g.click('[data-dd=vacia]');chk(await ev("document.querySelector('[data-dd=va]').disabled"),'vacía no puedes salir');await g.click('[data-dd=reco]');chk(await ev("DADOS.cfg.bar.cabeza===1&&!document.querySelector('[data-dd=va]').disabled"),'desde vacía la recomendada te deja salir de un toque')
        await ev("DADOS.modo(1)");await g.click('[data-dd=va]')
        async def libre():
            for _ in range(400):
                await w(50)
                if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):return
        await libre()
        # cuándo
        P="""(n,o)=>{const D=DADOS.D,u=D.u.find(u=>u.n===n);D.ten=null;D.i=D.ord.indexOf(u.id);D.u.forEach(q=>{q.hp=q.max;q.muerto=0;q.quieto=0;q.ex=q.fa=0;q.fila=q.fila;q.acc=q.rap=0;Object.keys(q.cg).forEach(k=>q.cg[k]=5)});D.z.forEach((z,i)=>{z.dist=i?1:0;z.hp=z.max=300;z.f=Object.assign({},z.f,{ras:[],rea:null,jefe:0})});o&&o(D,u);DADOS.pinta();return [D,u]}"""
        T=lambda o:f"(()=>{{const [D,u]=({P})('Sánchez',{o});return !!DADOS._.tenso(u,{{d:'4d10+4'}},D.z[0])}})()"
        chk(not await ev(T('null')),'un tiro cualquiera no saca los ojos');chk(await ev(T("(D,u)=>{u.hp=Math.floor(u.max*.25)}")),'con la cuarta parte de su vida y un zombi encima: sí');chk(not await ev(T("(D,u)=>{u.hp=Math.floor(u.max*.25);D.z.forEach(z=>z.dist=1)}")),'malherido pero sin nadie encima: no')
        chk(await ev(T("(D,u)=>{D.u.forEach(q=>{if(q!==u)q.hp=0})}")),'el último en pie: sí');chk(await ev(T("(D,u)=>{D.z[0].f.jefe=1;D.z[0].hp=20}")),'el tiro que puede tumbar al jefe: sí');chk(not await ev(T("(D,u)=>{D.z[0].f.jefe=1;D.z[0].hp=120}")),'a un jefe entero: no')
        chk(await ev(f"(()=>{{const [D,u]=({P})('Sánchez',(D,u)=>u.hp=5),r0=D.ronda,t=()=>!!DADOS._.tenso(u,{{d:'1d10'}},D.z[0]),L=[];for(let i=0;i<12;i++){{L.push(t()?1:0);D.ronda++}}D.ronda=r0;return L.join('')}})()")=='101010000000','no se repite cada turno: máximo 3 por pelea, con una ronda de descanso')
        chk(await ev(f"(()=>{{const [D,u]=({P})('Sánchez',(D,u)=>u.hp=5);return DADOS._.tenso(u,{{d:'1d10',nb:3}},D.z[0])===null}})()"),'los ataques a varios no la usan')
        # falla: cierra los ojos
        A="([n,v])=>{const [D,u]=(%s)(n,(D,u)=>u.hp=Math.ceil(u.max*.2));D.z.forEach(z=>z.ca=12);DADOS.forza([v,v]);window._f=0;window._p=DADOS._.ataca(u,DADOS._.acDe(u,u.h.ac[0]),D.z[0]).then(()=>window._f=1)}"%P
        N=await ev("DADOS.D.u.map(u=>u.n)");chk(len(N)==6 and await ev("DADOS.D.u.every(u=>!!DADOS._.tenso)"),'seis soldados '+str(N))
        async def tira():
            await g.mouse.move(150,635);await g.mouse.down();await g.mouse.move(300,560,steps=3);await g.mouse.move(620,440,steps=3);await g.mouse.up()
        await ev('window._sfxLog=[];0');await ev(A,['Sánchez',3]);await w(1100);chk(await ev("!!document.querySelector('.ddOj[data-o=\"1\"]')&&!!document.querySelector('#ddLz.me')&&DADOS.cfg.rap===1"),'aunque vayas en RÁPIDO los dados se quedan en tu mano y salen los ojos abiertos');r=await ev("[document.querySelector('.ddOj').getBoundingClientRect().bottom,innerHeight/37.5*8.9]");chk(r[0]<r[1],'la franja no tapa los dados '+str([round(x) for x in r]));chk(await ev("window._sfxLog.filter(x=>x==='mam-latido').length>0"),'late el corazón');await foto('a')
        await tira();S=[];t=0
        for k in range(200):
            await w(40);o=await ev("(e=>e?[e.dataset.o,e.className,!!document.querySelector('#ddLz.me')]:null)(document.querySelector('.ddOj'))")
            if o is None:break
            if not S or S[-1]!=o:
                S.append(o)
                if o[1]=='ddOj no' and not o[2]:await foto('b')
        V=[s[0] for s in S];chk('2' in V and V[-1]=='3' and any('no' in s[1] for s in S),'falla: a medio cerrar, cerrados y se apaga '+str(S));chk(any('no' in s[1] and not s[2] for s in S),'los ojos se quedan cerrados cuando los dados ya se fueron');await ev('window._p');chk(await ev("window._f===1&&!document.querySelector('.ddOj,.ddVe')"),'se quita todo y la pelea sigue');await libre()
        for i,n in enumerate(N):
            await ev(A,[n,16]);await w(1000);await foto('s%d'%i);await g.mouse.click(150,670);R=set()
            for k in range(200):
                await w(40);o=await ev("(e=>e?e.dataset.o+e.className:null)(document.querySelector('.ddOj'))")
                if o is None:break
                R.add(o)
            await ev('window._p');chk(any('si' in q for q in R) and not any(q[0]!='1' for q in R),f'{n}: pega y no cierra los ojos')
        # la última tirada por su vida
        for v,q in ((4,'3'),(20,'1')):
            await ev(f"(()=>{{const [D,u]=({P})('Sánchez',(D,u)=>{{const x=D.u.find(q=>q.n==='Miller');x.hp=0;x.fa=2;x.rev=0;x.muerto=0;x.quieto=0}}),x=D.u.find(q=>q.n==='Miller'),a=D.ord;D.ord=[u.id,x.id].concat(a.filter(i=>i!==u.id&&i!==x.id));D.i=0;DADOS.forza([{v}]);DADOS._.pasa()}})()");await w(1500);chk(await ev("!!document.querySelector('.ddOj[data-o=\"2\"]')"),'última tirada por su vida: empieza con los ojos a medio cerrar');await foto('m'+q);await g.mouse.click(150,670);R=[]
            for k in range(200):
                await w(40);o=await ev("(e=>e?e.dataset.o:null)(document.querySelector('.ddOj'))")
                if o is None:break
                R.append(o)
            chk(R and R[-1]==q,('los cierra y se muere' if q=='3' else 'con 20 los abre y se levanta')+' '+''.join(sorted(set(R))));await w(900);chk(await ev("!!DADOS.D.u.find(q=>q.n==='Miller').muerto")==(q=='3'),'queda como debe');await ev("DADOS.D.z.forEach(z=>{z.est.ator=1})");await libre()
        # una pelea dura completa en RÁPIDO: la juega el bot y las tiradas tensas las toca un dedo
        await ev("DADOS._;document.querySelector('[data-dd=fuera]')?.click();0");await ev("(()=>{DADOS.modo(1);DADOS.empieza(DADOS.azar(2));window._b=0;window._o=0;(async()=>{const A=DADOS._;while(DADOS.D&&!DADOS.D.fin){await new Promise(r=>setTimeout(r,25));if(DADOS.ocup||DADOS.D.ini)continue;const D=DADOS.D,u=D.u.find(q=>q.id===(D.xtA||D.ord[D.i]));if(!u||u.hp<=0)continue;const o=A.opciones(u)[0];if(o)await A.usa(u,o,o.f);else await A.pasa()}window._b=1})()})()");oj=0;vi=0
        for k in range(5000):
            await w(100);q=await ev("[window._b,!!document.querySelector('.ddOj'),!!document.querySelector('#ddLz.me')]")
            if q[0]:break
            if q[1] and not vi:oj+=1
            vi=q[1]
            if q[1] and q[2]:await g.mouse.click(150,670)
        chk(q[0]==1,'pelea difícil completa: '+str(await ev("[DADOS.D.fin,DADOS.D.ronda]"))+f', los ojos salieron {oj} veces');await w(800);chk(await ev("!document.querySelector('.ddOj,.ddVe')"),'no queda nada encima al terminar')
        chk(await ev("(async()=>{DADOS.ojos=0;const r=await DADOS.simula(DADOS.azar(0));DADOS.ojos=1;return !!r.fin})()"),'las simulaciones siguen corriendo');chk(not E and not [f for f in F if 'ojos' in f],'sin errores '+str(E[:3])+str(F[:3]));print(f'--- {ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
