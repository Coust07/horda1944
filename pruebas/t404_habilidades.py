# 23-dic (v0.99.116) · COMBATE CON DADOS: sin horda, cada zombi con sus ataques, habilidades, reacciones y estados; jefes con acciones legendarias
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,120);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        r=await ev("(()=>{const h=DD_Z.flatMap(z=>z.hab.map(h=>h.n)),pocos=DD_Z.filter(z=>z.atq.length+z.hab.length+(z.rea?1:0)<2).map(z=>z.n);return [DD_Z.length,h.length,new Set(h).size,pocos,DD_Z.filter(z=>!z.hab.length&&!z.rea).map(z=>z.n)]})()");chk(r[0]==70 and r[1]==r[2] and not r[3] and not r[4],'70 enemigos (con El Trapichero) y ninguno repite habilidad con otro '+str(r))
        r=await ev("(()=>{const x=[];DD_Z.forEach(z=>{const h=DADOS.hoja(z);if(/undefined|NaN|null/.test(h)||z.hab.some(q=>!h.includes(q.n)))x.push(z.n)});return x})()");chk(r==[],'la hoja de cada uno explica todo lo que hace '+str(r))
        r=await ev("(()=>{let m=0;for(let i=0;i<200;i++)for(const d of [0,1,2])m=Math.max(m,DADOS.azar(d).length);return m})()");chk(r<=6,f'al azar salen 6 o menos ({r})')
        # cada habilidad y cada ataque, uno por uno, sobre un pelotón entero
        r=await ev("""(async()=>{const X=[],U=DADOS._;U.sim(true);let n=0;const ef={};for(const z of DD_Z){for(let k=0;k<z.hab.length+z.atq.length+(z.gua?1:0);k++){U.sim(true);await DADOS.simula([z.n]).catch(()=>0);U.sim(true);
          const pr=DADOS.empieza([z.n,'Caminante']);await pr;const D=DADOS.D,q=D.z[0];q.hp=Math.ceil(q.max/3);q.dist=0;D.u.forEach(u=>{u.hp=u.max=200;u.est={};u.at=[1,1,1,1,1,1]});if(D.z[1]){D.z[1].dist=0}
          const a=k<z.atq.length?z.atq[k]:k<z.atq.length+z.hab.length?z.hab[k-z.atq.length]:z.gua;try{if(a.k==='G'){if(a.g==='levanta'){D.z[1].hp=0;D.muertos.push(D.z[1].id);await U.apoyaZ(q,a);if(!(D.z[1].hp>0))X.push(z.n+' '+a.n)}else await U.apoyaZ(q,a)}else if(a.k==='S'){for(let i=0;i<8;i++)await U.areaZ(q,a);const t=D.u.some(u=>u.hp<u.max||Object.keys(u.est).length||u.cg&&Object.values(u.cg).some(c=>c===0))||D.mano.some(c=>c.emb)||(q.trae||[]).length||D.cam>0;if(!t)X.push(z.n+' · '+a.n);a.ef.forEach(e=>ef[e.k]=1)}else{DADOS.forza([19]);await U.pega(q,a);if(!D.u.some(u=>u.hp<200||u.max<200))X.push(z.n+' · '+a.n);a.ef.forEach(e=>ef[e.k]=1)}n++}catch(e){X.push(z.n+' '+a.n+' '+e)}}}U.sim(false);return [n,X,Object.keys(ef).length]})()""");chk(r[0]>220 and not r[1],f'{r[0]} ataques y habilidades probados uno por uno; dejan {r[2]} efectos distintos '+str(r[1][:6]))
        pre="const U=DADOS._;U.sim(true);await DADOS.empieza(L);const D=DADOS.D,S=n=>D.u.find(u=>u.n===n),z=D.z[0];D.u.forEach(u=>{u.est={};u.hp=u.max});"
        async def caso(L,js):return await ev(f"(async()=>{{const L={json.dumps(L,ensure_ascii=False)};{pre}try{{{js}}}finally{{U.sim(false)}}}})()")
        r=await caso(['Bruto'],"const k=S('Kaminski');U.pon(k,'par',30,z);const p=await U.abreTurno(k),q=!!k.est.par;const s=S('Sánchez');U.pon(s,'der',0,z);z.dist=0;await U.abreTurno(s);const m=S('Miller');D.i=D.ord.indexOf(s.id);U.pon(m,'atu',0,z);await U.abreTurno(m);const a=[p,q,s.rap,!s.est.der,m.acc,m.rap];U.cierraTurno(m);a.push(!!m.est.atu);return a");chk(r==[True,True,1,True,1,0,False],'paralizado pierde el turno; derribado gasta la rápida en pararse; aturdido se queda sin acción y se le quita '+str(r))
        r=await caso(['Bruto'],"const l=S('Luján'),a=l.h.ac[0];z.dist=1;const p0=DADOS.ventajas(l,a,z).r;U.pon(l,'env',12,z);const p1=DADOS.ventajas(l,a,z).r;l.est.ven=1;return [p0,p1,DADOS.ventajas(l,a,z).r]");chk(r==[0,-1,0],'envenenado tira con desventaja, y una ventaja la cancela '+str(r))
        r=await caso(['Bruto'],"const s=S('Sánchez');z.dist=0;U.pon(s,'pre',13,z);const h=s.hp;await U.abreTurno(s);const b=s.hp<h;const v=S('Dupree');v.acc=0;D.i=D.ord.indexOf(v.id);z.hp=1;z.f=Object.assign({},z.f,{ras:[]});DADOS.forza([20]);await U.ataca(v,v.h.ac[0],z);return [b,!!s.est.pre]");chk(r==[True,False],'apresado pierde PG cada turno, y se suelta si matas al que lo agarra '+str(r))
        r=await caso(['Comando infectado'],"const s=S('Sánchez');z.dist=1;D.i=D.ord.indexOf(s.id);const h=z.hp;DADOS.forza([11]);await U.ataca(s,s.h.ac[0],z);const a=z.hp;s.acc=0;DADOS.forza([11]);await U.ataca(s,s.h.ac[0],z);return [h-a,z.rea,a-z.hp>0]");chk(r[0]==0 and r[1]==1 and r[2],'parada: para un golpe por ronda, el segundo ya no '+str(r))
        r=await caso(['Oficial infectado','Centinela'],"const s=S('Sánchez'),c=D.z[1];z.dist=c.dist=1;z.rea=1;D.i=D.ord.indexOf(s.id);DADOS.forza([20]);await U.ataca(s,s.h.ac[0],z);return [z.hp===z.max,c.hp<c.max]");chk(r==[True,True],'el Centinela se atraviesa y recibe el tiro del Oficial')
        r=await caso(['Caminante','Enfermera infectada'],"z.hp=0;D.muertos.push(z.id);const e=D.z[1];const h=e.f.hab.find(h=>h.g==='levanta');await U.apoyaZ(e,h);return [z.hp,D.z.length]");chk(r[0]>0 and r[1]==2,'la Enfermera vuelve a parar a uno que ya había caído '+str(r))
        r=await caso(['Mammon'],"z.dist=0;z.lg=2;D.u.forEach(u=>{u.hp=u.max=300});let g=0;for(let i=0;i<40&&z.lg;i++)await U.legendaria();const a=[z.lg<2,D.u.some(u=>u.hp<300)];D.u.forEach(u=>u.hp=300);D.ronda=2;await U.guarida();a.push(D.u.filter(u=>u.hp<300).length);z.hp=Math.floor(z.max/2)+2;const s=S('Sánchez');D.i=D.ord.indexOf(s.id);DADOS.forza([20,20]);await U.ataca(s,s.h.ac[0],z);a.push(D.fase===z.id);return a");chk(r[0] and r[1] and r[2]>=1 and r[3],'jefe: ataca fuera de su turno, su guarida pega cada 2 rondas y a la mitad suelta lo fuerte '+str(r))
        r=await ev("(async()=>{const o=[];for(let i=0;i<120;i++){const l=DADOS.azar(i%3),n=l.length;DADOS._.sim(true);const x=await DADOS.simula(l);o.push(x&&x.fin)}DADOS._.sim(false);return [o.filter(x=>x==='gana').length,o.filter(x=>x!=='gana'&&x!=='pierde').length]})()");chk(r[1]==0 and 70<=r[0]<=108,f'120 peleas al azar: todas terminan y se ganan {r[0]}')
        # en pantalla
        await ev("DADOS.abre();DADOS.ojos=0;DADOS.cfg.mano=0;DADOS.cfg.L=['Aullador','Bruto'];DADOS.pinta();DADOS.vel=2;0");await g.click('[data-dd=arma]');await g.click('[data-dd=va]')
        async def hasta(js,ms=20000):
            for _ in range(ms//60):
                if await ev(js):return True
                await w(60)
            return False
        await hasta("DADOS.D&&!DADOS.D.ini&&!DADOS.ocup");n=await ev("DADOS.D.z.length");await ev("(()=>{const D=DADOS.D,a=D.z[0],o=D.u[0];D.ord=[o.id,a.id,...D.ord.filter(i=>i!==o.id&&i!==a.id)];D.i=0;a.dist=0;a.f.atq[0]=a.f.atq[0];document.querySelector('[data-dd=pasa]').click()})()")
        v=await hasta("!!document.querySelector('.ddBan')",25000);chk(v,'la habilidad se anuncia con su franja');await hasta("!DADOS.ocup",20000);chk(await ev("DADOS.D.z.length")==n,'nadie más llega: son los que son')
        await ev("(()=>{const D=DADOS.D,u=D.u[0];D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;u.hp=u.max;u.est={pre:{cd:5,t:0,de:D.z[0].id}};DADOS.pinta();DADOS.forza([19])})()");t=await ev("document.querySelector('[data-dd=suelta]')&&document.querySelector('[data-dd=suelta]').innerText");await ev("document.querySelector('[data-dd=suelta]').click()");await hasta("!DADOS.ocup",6000);chk('SOLTARSE' in (t or '') and not await ev("!!DADOS.D.u[0].est.pre"),'apresado: sale el botón SOLTARSE y funciona')
        await ev("document.querySelector('[data-dd=reg]').click()");t=await ev("document.querySelector('.ddS').innerText");chk('PARALIZADO' in t and 'legendarios' in t and 'undefined' not in t,'las reglas explican los estados')
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
