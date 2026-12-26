# 24-dic (v0.99.133) · LE DUELE / LE RESBALA y los 6 enemigos que tocan tus cartas, en el combate con dados
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t,flush=True)
    else: mal+=1;print('MAL',t,flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1500);ev=g.evaluate;w=g.wait_for_timeout;await ev("document.querySelector('#intro')?.remove();DADOS.ojos=0;0")
        r=await ev("[DD_Z.filter(z=>(z.du||[]).length).length,DD_Z.filter(z=>(z.re||[]).length).length,DD_Z.filter(z=>!z.du).map(z=>z.n),DD_Z.filter(z=>z.du&&!z.du.length).map(z=>z.n)]");chk(r[:3]==[63,20,['Mammon','Abaddon','Azazel','Legión','La Entidad']] and sorted(r[3])==['El Trapichero','Soldado infectado'],'63 traen algo que les duele, 20 algo que les resbala; los 5 grandes nada, y el Soldado infectado y El Trapichero tampoco '+str(r[:2])+str(r[3]))
        pre="""const U=DADOS._;U.sim(true);await DADOS.empieza(L);const D=DADOS.D,S=n=>D.u.find(u=>u.n===n),sa=S('Sánchez'),va=u=>{D.i=D.ord.indexOf(u.id);u.acc=u.rap=u.base=0},Z=n=>D.z.find(z=>z.n===n);D.ord=[sa,...D.u.filter(u=>u!==sa),...D.z].map(x=>x.id);D.z.forEach(z=>{z.lim=z.f;z.hp=z.max=400;z.mit=1});D.u.forEach(u=>{u.est={};u.hp=u.max=200});va(sa);const M=(...k)=>{D.mano=k.map(q=>U.copia(q))};"""
        async def caso(js,L):return await ev(f"(async()=>{{const L={json.dumps(L)};{pre}try{{{js}}}finally{{U.sim(false)}}}})()")
        G="const p=async(n,d,t,o)=>{const z=Z(n);z.hp=400;await U.hiereZ(z,d,t,o||{});return 400-z.hp};"
        r=await caso(G+"return [await p('Caminante',20,'fuego'),await p('Caminante',20,'bala'),await p('Bruto',20,'golpe'),await p('Bruto',21,'fuego')]",['Caminante','Bruto']);chk(r==[30,20,10,32],'lo que le duele hace la mitad más y lo que le resbala la mitad '+str(r))
        r=await caso(G+"return [await p('Centinela',20,'bala'),await p('Centinela',20,'golpe'),await p('Centinela',20,'filo'),await p('Ratas de trinchera',20,'fuego'),await p('Ratas de trinchera',20,'bala'),await p('El Susurrador',20,'sagrado'),await p('El Susurrador',20,'bala')]",['Centinela','Ratas de trinchera','El Susurrador']);chk(r==[10,30,17,40,10,30,10],'el duro no resta además de resbalar, el enjambre sigue igual y lo sagrado sí le entra al Susurrador '+str(r))
        r=await caso("const lu=S('Luján');va(lu);M('exor');const a=U.acDe(lu,D.mano[0]);return [!DADOS.noPuede(lu,a)]",['Monaguillo']);r2=await caso("const lu=S('Luján');va(lu);M('exor');return [DADOS.noPuede(lu,U.acDe(lu,D.mano[0]))]",['Bruto']);chk(r==[True] and 'demonios' in r2[0],'Exorcismo ya sirve contra los que les duele lo sagrado '+str(r2))
        # se lleva tu carta
        r=await caso("const z=Z('Saqueador infectado');M('mk2','cafe','cabeza');await U.pon(sa,'lle',13,z,3);const a=D.mano.map(c=>c.id),t=z.trae.map(c=>c.id);z.hp=1;z.volvio=1;await U.hiereZ(z,9,'bala',{});return [a,t,D.mano.map(c=>c.id),z.trae,D.mano.length+D.mz.length+D.desc.length>3]",['Saqueador infectado','Bruto']);chk(r[:4]==[['mk2','cafe'],['cabeza'],['mk2','cafe','cabeza'],None],'el Saqueador se lleva la última y al morir regresa '+str(r[:4]))
        r=await caso("const z=Z('Saqueador infectado');M('mk2','cabeza');await U.pon(sa,'lle',13,z,3);await U.muere(S('Kaminski'));z.hp=1;await U.hiereZ(z,9,'bala',{});return D.mano.map(c=>c.id)",['Saqueador infectado','Bruto']);chk(r==['mk2'],'si el dueño de la carta ya murió, no regresa '+str(r))
        r=await caso("const z=Z('Saqueador infectado');M('mk2');await U.pon(sa,'lle',13,z,3);M('mk2','mk2','mk2','mk2','mk2','mk2','mk2','mk2');const n=D.desc.length;z.hp=1;await U.hiereZ(z,9,'bala',{});return [D.mano.length,D.desc.length-n]",['Saqueador infectado','Bruto']);chk(r==[8,1],'si ya no cabe en la mano, cae al descarte '+str(r))
        # embargo
        r=await caso("const z=Z('Usurero');M('mk2');await U.pon(sa,'emb',14,z,0);const a=DADOS.noPuede(sa,U.acDe(sa,D.mano[0]));await U.pon(sa,'emb',14,z,0);z.hp=1;await U.hiereZ(z,99,'fuego',{});return [a,!!D.mano[0].emb,DADOS.noPuede(sa,U.acDe(sa,D.mano[0]))]",['Usurero','Bruto']);chk('embargada' in r[0] and 'Usurero' in r[0] and r[1:]==[False,''],'el Usurero embarga una carta hasta que muere '+str(r))
        r=await caso("const z=Z('Usurero');D.mano=[];await U.pon(sa,'emb',14,z,0);await U.pon(sa,'lle',14,z,0);return [D.mano.length,z.trae||0]",['Usurero','Bruto']);chk(r==[0,0],'sin cartas en la mano no pasa nada '+str(r))
        # el Pagador cobra
        r=await caso("M('cafe','mk2');const h=sa.hp;await U.usa(sa,{c:D.mano[0],a:D.mano[0]},async()=>{});const a=h-sa.hp,h2=sa.hp;const m=D.mano.find(c=>c.id==='mk2');await U.usa(sa,{c:m,a:m},async()=>{});const b=h2-sa.hp;sa.hp=2;M('cafe');await U.usa(sa,{c:D.mano[0],a:D.mano[0]},async()=>{});return [a,b,sa.hp]",['Pagador','Bruto']);chk(1<=r[0]<=6 and r[1]==0 and r[2]==1,'el Pagador cobra 1 a 6 por cada rápida, nada por las de acción, y no tumba '+str(r))
        # corta la línea
        r=await caso("const z=Z('Cortacables');D.mano=[];const n0=D.mz.length;await U.apoyaZ(z,z.f.hab.find(h=>h.g==='corta'));const c=D.corta;D.u.forEach(u=>u.acc=u.rap=1);D.z.forEach(z=>{z.est.perd=0});D.i=D.ord.length-1;await U.pasa();const a=D.mano.length;return [c,a,D.corta]",['Cortacables']);chk(r==[1,1,0],'Corta la línea: la siguiente ronda robas 1 '+str(r))
        # ya me la sé
        r=await caso("const z=Z('El Devuelto'),k=S('Kaminski');va(k);M('cabeza');z.hp=1;const f=async()=>U.hiereZ(z,20,'filo',{u:k});await U.usa(k,{c:D.mano[0],a:D.mano[0]},f);const h=z.hp,i=z.inm;await U.usa(k,{a:{id:'cabeza'}},f);const h2=z.hp;await U.usa(k,{a:{id:'perfor'}},async()=>U.hiereZ(z,5,'filo',{u:k}));return [i,h===h2,h-z.hp]",['El Devuelto','Bruto']);chk(r==['cabeza',True,5],'El Devuelto se levanta y esa carta ya no le hace nada; las demás sí '+str(r))
        # alto ahí
        r=await caso("const z=Z('Centinela');z.f=Object.assign({},z.f,{atq:[Object.assign({},z.f.atq[0],{b:99})]});const h=D.u.reduce((s,u)=>s+u.hp,0),[a,b]=[S('El Viejo'),S('Kaminski')];await U.apoyo(sa,U.copia('relevo'),[a,b]);const h1=D.u.reduce((s,u)=>s+u.hp,0);await U.apoyo(sa,U.copia('relevo'),[a,b]);const h2=D.u.reduce((s,u)=>s+u.hp,0);return [h1<h,h1===h2]",['Centinela','Bruto']);chk(r==[True,True],'el Centinela le dispara al primero que cambia de fila, una vez por ronda '+str(r))
        r=await ev("(async()=>{let n=0;for(let i=0;i<40;i++){const x=await DADOS.simula(['Saqueador infectado','Usurero','Pagador','Cortacables','El Devuelto','Centinela']);if(!x||!x.fin)n++}return n})()");chk(r==0,'40 peleas con los 6 juntos, ninguna se atora')
        # en pantalla
        await ev("DADOS.abre();DADOS.cfg.mano=0;DADOS.vel=2;DADOS.empieza(['Saqueador infectado','Usurero','Pagador','Caminante','Bruto']);0")
        for _ in range(200):
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
            await w(100)
        await ev("(()=>{const D=DADOS.D,U=DADOS._,k=D.u[0];D.z.forEach(z=>{z.hp=z.max=300});D.i=D.ord.indexOf(k.id);D.u.forEach(u=>u.est={});k.acc=k.rap=0;D.mano=['molo','cafe','cabeza','mk2','empujon'].map(q=>U.copia(q));DADOS.pinta();0})()");await w(400)
        r=await ev("[...document.querySelectorAll('.mn .ddA.cob')].length");chk(r==2,'las rápidas avisan que cuestan vida mientras viva el Pagador '+str(r))
        await ev("(async()=>{const D=DADOS.D,U=DADOS._;window.F=0;await U.pon(D.u[0],'lle',13,D.z[0],3);await U.pon(D.u[0],'emb',14,D.z[1],0);window.F=1})();0")
        for _ in range(60):
            if await ev("window.F"):break
            await w(60)
        await w(300);await g.screenshot(path='/tmp/t414-a.png');r=await ev("[document.querySelectorAll('.mn .ddA.emb').length,DADOS.D.mano.length,document.querySelectorAll('.mn .ddA').length,[...document.querySelectorAll('.ddC.z .es i')].some(e=>/TU CARTA/.test(e.innerText))]");chk(r[1:]==[4,4,True],'la carta vuela, el enemigo la trae puesta y la mano queda en 4 '+str(r));chk(r[0]==1,'la embargada lleva su sello')
        await ev("(()=>{const D=DADOS.D;D.mano.forEach(c=>c.emb=0);const m=D.mano.find(c=>c.id==='molo')||D.mano[0];DADOS.pinta();document.querySelector(`.mn .ddA[data-c=\"${m.i}\"]`).click()})()");await w(350);r=await ev("[...document.querySelectorAll('.ddC.z .dl')].map(e=>e.innerText)");await g.screenshot(path='/tmp/t414-b.png');chk('LE DUELE' in r,'al escoger la molotov dice a quién le duele '+str(r))
        await ev("document.querySelectorAll('[data-dd=ficha]')[0]&&0");r=await ev("(()=>{const o=[];for(const n of ['Usurero','Bruto','Mammon']){const e=document.createElement('div');e.innerHTML=DADOS.hoja(DD_Z.find(z=>z.n===n));const q=e.querySelector('.ddr');o.push(q?q.innerText:'')}return o})()");chk('Le duele' in r[0] and 'Le resbala' in r[1] and r[2]=='','sale en su ficha '+str(r))
        chk(not E,'sin errores '+str(E[:3]));print('---',ok,'OK,',mal,'MAL');await b.close()
asyncio.run(main())
