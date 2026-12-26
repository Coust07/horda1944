# 24-dic (v0.99.136) · BETA 2 · COMBATE CON DADOS: agarrar las cartas y soltarlas, como en la campaña (Raúl 18:56). Con mouse y con el dedo
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t,flush=True)
    else: mal+=1;print('MAL',t,flush=True)
async def corre(b,tac,W,H):
    N='dedo' if tac else 'mouse';c=await b.new_context(viewport=dict(width=W,height=H),has_touch=tac,device_scale_factor=2 if tac else 1);await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
    await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(2000);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.modo(1);DADOS.empieza(['Caminante','Bruto','La Sirena']);0")
    async def lib():
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):return
    await lib();cd=await c.new_cdp_session(g);P=[0,0]
    async def baja(x,y):
        P[:]=[x,y]
        if tac:await cd.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        else:await g.mouse.move(x,y);await w(60);await g.mouse.down()
    async def va(x,y,n=8):
        x0,y0=P
        for i in range(1,n+1):
            q=(x0+(x-x0)*i/n,y0+(y-y0)*i/n)
            if tac:await cd.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=q[0],y=q[1])]))
            else:await g.mouse.move(*q)
            await w(14)
        P[:]=[x,y]
    async def sube():
        if tac:await cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
        else:await g.mouse.up()
    async def turno(n,M,vida=0):
        await ev("([n,M])=>{const D=DADOS.D,u=D.u.find(u=>u.n===n);D.sel=null;D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;D.minas=[];D.u.forEach(x=>{x.est={};x.muerto=0;x.hp=Math.max(6,x.max-12)});D.mano=M.map(DADOS._.copia);D.desc=[];D.log.length=0;D.z.forEach((z,i)=>{z.est={};z.dist=i%3;z.hp=z.max=200});DADOS.pinta()}",[n,M]);await w(650)
    ce=lambda i:ev("i=>{const e=[...document.querySelectorAll('.mn .mc>.ddA')].sort((a,b)=>a._q-b._q)[i],r=e.getBoundingClientRect();return [r.left+r.width/2,Math.min(innerHeight-6,r.top+r.height*.45)]}",i)
    en=lambda s,i=0:ev("([s,i])=>{const r=document.querySelectorAll(s)[i].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}",[s,i])
    est=lambda:ev("({n:DADOS.D.mano.length,sel:!!DADOS.D.sel,caer:document.querySelectorAll('.ddC.caer').length,zn:document.querySelectorAll('.zn.caer').length,fl:!!document.querySelector('#ddFl.on'),fijo:!!document.querySelector('#ddFl.fijo'),vuelo:document.querySelectorAll('.ddA.vuelo').length,lista:document.querySelectorAll('.ddA.lista').length,z:DADOS.D.z.map(z=>z.hp),u:DADOS.D.u.map(z=>z.hp),dist:DADOS.D.z.map(z=>z.dist)})")
    # crece bajo el dedo y las vecinas se abren
    await turno('Kaminski',['cabeza','aliento','mk2','cura','arenga','radio']);x,y=await ce(2);a0=await ev("[...document.querySelectorAll('.mn .mc>.ddA')].sort((a,b)=>a._q-b._q).map(e=>e.getBoundingClientRect()).map(r=>[r.left,r.width])")
    if tac:await baja(x,y)
    else:await g.mouse.move(x,y)
    await w(380);a1=await ev("[...document.querySelectorAll('.mn .mc>.ddA')].sort((a,b)=>a._q-b._q).map(e=>e.getBoundingClientRect()).map(r=>[r.left,r.width])");chk(a1[2][1]>a0[2][1]*1.3 and a1[1][0]<a0[1][0] and a1[3][0]>a0[3][0],f'{N}: la carta crece y las vecinas se abren')
    if tac:
        x2,y2=await ce(4);await va(x2,y,6);await w(300);r=await ev("[...document.querySelectorAll('.mn .mc>.ddA')].sort((a,b)=>a._q-b._q).findIndex(e=>e.classList.contains('alza'))");chk(r in(3,4,5),f'{N}: de lado cambias de carta {r}');await sube();await w(300);chk(not (await est())['sel'],f'{N}: deslizar de lado no escoge nada')
    # tocar sigue explicando
    x,y=await ce(0)
    if tac:await g.touchscreen.tap(x,y)
    else:await g.mouse.click(x,y)
    await w(300);chk(await ev("!!document.querySelector('.ba .dx')&&DADOS.D.sel.c.id==='cabeza'"),f'{N}: un toque la explica, como antes')
    # contra un zombi: flecha
    await turno('Kaminski',['cabeza','aliento','mk2','cura','arenga','radio']);x,y=await ce(0);await baja(x,y);await va(x+8,y-60*H/720,4);t=await en('.ddC.z',1);await va(t[0]+10,t[1]+14,10);await w(300);r=await est();chk(r['fl'] and r['fijo'] and r['caer']==1 and r['sel'],f'{N}: sale la flecha y se fija en el zombi')
    await ev("DADOS.forza([18,6,6,6,6,6,6,6,6])");await sube();await lib();r=await est();chk(r['z'][1]<200 and r['z'][0]==200 and r['n']==5 and not r['vuelo'],f"{N}: al soltar le dispara a ese {r['z']}")
    # regresarla la cancela
    await turno('Kaminski',['cabeza','aliento','mk2']);x,y=await ce(0);await baja(x,y);await va(x,y-120*H/720,6);await va(x,H-8,6);await w(60);await sube();await w(450);r=await est();chk(r['n']==3 and not r['sel'] and not r['vuelo'] and not r['fl'],f'{N}: regresarla a la mano la cancela')
    # a una zona
    await turno('Kaminski',['mk2','aliento']);await ev("DADOS.D.z.forEach(z=>z.dist=1);DADOS.pinta()");await w(300);x,y=await ce(0);await baja(x,y);await va(x,y-60*H/720,4);t=await en('.ddC.z',0);await va(*t,10);await w(250);r=await est();chk(r['caer']==3 and r['zn']==1,f"{N}: una granada marca a toda la zona {r['caer']}");await sube();await lib();r=await est();chk(sum(z<200 for z in r['z'])>=2 and r['n']==1,f"{N}: y le pega a los de esa zona {r['z']}")
    # a un compañero
    await turno('Luján',['cura','aliento','mk2']);x,y=await ce(0);await baja(x,y);await va(x,y-60*H/720,4);t=await en('.ddC.u',2);u0=(await est())['u'];await va(*t,10);await w(250);r=await est();chk(r['caer']==1 and r['lista']==1 and not r['fl'],f'{N}: la de curar se fija en el soldado');await sube();await lib();r=await est();r=await ev("DADOS.D.log.map(l=>l[0]).filter(t=>/Luján cura a/.test(t))");chk(len(r)==1 and 'Dupree' in r[0]+await ev("DADOS.D.u[2].n"),f"{N}: y cura solo a ese {r}")
    # sin blanco
    await turno('Sánchez',['cafe','mk2']);await ev("DADOS.D.mz=['mk2','mk2','cafe','traz'].map(DADOS._.copia)");x,y=await ce(0);await baja(x,y);await va(W*.5,H*.5,10);await w(200);chk((await est())['lista']==1,f'{N}: la que no pide blanco se prende al subirla');await sube();await lib();chk(await ev("DADOS.D.desc.some(c=>c.id==='cafe')||DADOS.D.mz.some(c=>c.id==='cafe')&&!DADOS.D.mano.some(c=>c.id==='cafe')") and (await est())['n']>=3,f'{N}: y se juega al soltarla (Café roba 2)')
    # la que no se puede
    await turno('Sánchez',['cura','mk2']);x,y=await ce(0);await baja(x,y);await va(W*.5,H*.45,10);await w(200);r=await ev("document.querySelector('.ddAv')?.textContent");chk(r and 'Luján' in r,f'{N}: la ajena dice por qué no: {r}');await sube();await w(450);r=await est();chk(r['n']==2 and not r['sel'] and not r['vuelo'],f'{N}: y regresa a la mano')
    # dos soldados: arrastras una vez y te pide el otro
    dos=await ev("(Object.values(DD_CARTAS).find(c=>c.dos&&c.k==='cura')||{}).id")
    if dos:
        due=await ev(f"DD_CARTAS['{dos}'].de");await turno(due or 'Luján',[dos,'mk2']);x,y=await ce(0);await baja(x,y);await va(x,y-60*H/720,4);t=await en('.ddC.u',1);await va(*t,10);await w(150);await sube();await w(450);r=await ev("[!!DADOS.D.sel&&!!DADOS.D.sel.v1,DADOS.ocup,DADOS.D.mano.length]");chk(r[0] and r[2]==2,f'{N}: la de dos soldados guarda al primero y pide al otro {r}')
        x,y=await ce(0);u0=(await est())['u'];await baja(x,y);await va(x,y-60*H/720,4);t=await en('.ddC.u',3);await va(*t,10);await w(150);await sube();await lib();r=await est();r=await ev("DADOS.D.log.map(l=>l[0]).filter(t=>/ cura a/.test(t))");chk(len(r)==2 or len(r)==1 and ' y ' in r[0],f"{N}: la arrastras otra vez y cura a los dos {r}")
    # la de concusión pregunta para dónde
    await turno('Sánchez',['concu','mk2']);await ev("DADOS.D.z.forEach(z=>{z.dist=1;z.at=z.at.map(()=>1)});DADOS.pinta()");await w(200);x,y=await ce(0);await baja(x,y);await va(x,y-60*H/720,4);t=await en('.ddC.z',0);await va(*t,10);await sube();await w(250);chk(await ev("!!document.querySelector('.ddDir')"),f'{N}: la de concusión pregunta para dónde')
    if tac:await g.touchscreen.tap(*(await en('.ddDir button',0)))
    else:await g.mouse.click(*(await en('.ddDir button',0)))
    v=0
    for _ in range(120):
        await w(40);r=await est();v=max(v,sum(q==2 for q in r['dist']));
        if v==3:break
    chk(v==3,f"{N}: y los manda atrás {v}");await lib()
    # soltar una mientras corre la animación de otra
    await turno('Kaminski',['cabeza','aliento','mk2']);await ev("DADOS.forza([18,6,6,6,6,6,6,6]);(()=>{const D=DADOS.D;D.sel={a:D.mano[1],c:D.mano[1],no:0};DADOS.pinta();setTimeout(()=>document.querySelector('[data-dd=usa]').click(),0)})()");await w(1050);oc=await ev("DADOS.ocup")
    x,y=await ce(0);await baja(x,y);await va(x,y-60*H/720,3);t=await en('.ddC.z',0);await va(*t,4);await sube();await w(300);await lib();await w(200);await lib();r=await est();chk(r['z'][0]<200 or r['n']==2 and not r['vuelo'],f"{N}: soltarla durante otra animación no la pierde (ocupado: {oc}) {r['z']} {r['n']}")
    # no es tu turno
    await turno('Kaminski',['cabeza','aliento','mk2']);await ev("(()=>{const D=DADOS.D;D.i=D.ord.findIndex(i=>D.z.some(z=>z.id===i));DADOS.pinta()})()");await w(500);x,y=await ce(1);await baja(x,y);await va(W*.5,H*.4,8);await sube();await w(500);r=await est();chk(r['n']==3 and not r['vuelo'],f'{N}: en turno de los zombis no se juega')
    if tac:
        await turno('Kaminski',['cabeza','aliento','mk2']);x,y=await ce(0);await baja(x,y);await w(1150);chk(await ev("!!document.querySelector('.ddS .ho')"),f'{N}: dejar el dedo quieto la abre en grande');await sube();await w(400);await ev("document.querySelector('[data-dd=cierra]')?.click()");await w(300);chk((await est())['vuelo']==0 and await ev("!MANOD.MV.d"),f'{N}: y no se queda agarrada')
    chk(not E,f'{N}: sin errores {E[:2]}');await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);await corre(b,False,1280,720);await corre(b,True,844,390);await b.close();print('t417:',ok,'OK',mal,'MAL')
asyncio.run(main())
