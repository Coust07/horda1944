# v0.99.134 · Mammon rompe su carta y se sale en la parte 3 (campana.js + mammon-suelto.js). Raúl: «en la 3/3 sale de la carta, así que la rompe; sus ataques serán los mismos, nomás la animación».
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:400])
async def abre(b,ini='',vp=(1280,720),**k):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and '404' not in m.text else 0)
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await g.wait_for_timeout(300);await g.evaluate("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();"+ini)
    await g.evaluate("(()=>{CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:3,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});CAMP.pintar();document.querySelector('[data-a=arVa]').click()})()")
    await g.wait_for_function("CAMP.C&&CAMP.C.grupos&&CAMP.C.grupos.flat().some(z=>z.fase===3)",timeout=60000);return c,g,E
Z="CAMP.C.grupos.flat().find(z=>z.jefe)"
EST="(()=>{const z="+Z+",e=z&&document.querySelector(`.ft[data-id=\"${z.id}\"]`),c=document.querySelector('.cTab>.mamS');return {cv:!!c,n:document.querySelectorAll('.mamS:not(.mamS2)').length,cls:e?e.className:'',hp:z&&z.hp,fx:document.querySelectorAll('#cFx .mBrz').length}})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c,g,E=await abre(b,'CAMP.turbo=false;');ev=g.evaluate;w=g.wait_for_timeout
        await w(300);r=await ev(EST);chk('al entrar a la parte 3 se rompe la carta: el lienzo está y su ficha se esconde',r['cv'] and ' rompe' in r['cls'],r)
        await g.wait_for_function("document.querySelector('.ft.suelto')",timeout=15000);await w(3500);r=await ev(EST);chk('ya afuera: ficha sin carta y un solo cuerpo',r['cv'] and r['n']==1 and 'suelto' in r['cls'] and 'rompe' not in r['cls'],r)
        chk('su carta ya no se ve',await ev("(()=>{const s=getComputedStyle(document.querySelector('.ft.suelto'));return s.backgroundImage==='none'&&s.boxShadow==='none'})()"))
        r=await ev("(()=>{for(let i=0;i<5;i++)CAMP.pintar();const c=document.querySelectorAll('.cTab>.mamS');const q=c[0].getContext('2d').getImageData(0,0,c[0].width,c[0].height).data;let n=0;for(let i=3;i<q.length;i+=4)n+=q[i]>200;return [c.length,n]})()");chk('repintar la mesa no lo pierde ni lo duplica',r[0]==1 and r[1]>20000,r)
        r=await ev("[[640,110],[560,130],[720,130]].map(p=>{const e=document.elementFromPoint(...p);return !!(e&&e.closest('.ft.suelto'))})");chk('se le puede tocar en la jaula',all(r),r)
        # apuntarle
        u=await ev("(()=>{const r=document.querySelector('.cS .ft.u').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()");await g.mouse.move(*u);await g.mouse.down();await g.mouse.move(u[0]+30,u[1]-60,steps=4);await g.mouse.move(640,140,steps=5);await w(500)
        r=await ev("(()=>{const a=document.querySelector('.ft.suelto').classList.contains('cblanco'),t=[...document.querySelectorAll('.cabeza')].map(e=>e.getAttribute('transform')).join(' ');return [a,t]})()");y=float(r[1].split('translate(')[1].split(')')[0].split()[1]);chk('la flecha se fija en la jaula, no en el letrero',r[0] and 120<y<190,r)
        await g.mouse.move(60,60,steps=3);await g.mouse.up();await w(300)
        # la mira de francotirador lo enseña
        r=await ev("(async()=>{const h=CAMP.vivos().find(z=>z.jefe).hp;CAMP.C.quien=null;await CAMP.golpe("+Z+",3,'bala');return [h,"+Z+".hp]})()");chk('un tiro le quita lo mismo de siempre',r[0]-r[1]==3,r)
        # se cura
        r=await ev("(async()=>{const z="+Z+";z.hp=12;await CAMP.mamCura();return [z.hp,document.querySelectorAll('#cFx .mBrz').length]})()");chk('se cura 10 y no deja brazos sueltos encima',r==[22,0],r)
        # sus 8 golpes
        r=await ev("(async()=>{const C=CAMP.C,z="+Z+";C.mesa.forEach(u=>{u.oculto=false;u.s.hp=u.s.max=60});localStorage.setItem('horda1944_reflejos','0');let mx=0,n=0;const t=setInterval(()=>{const k=document.querySelectorAll('#cFx .mBrz').length;mx=Math.max(mx,k);n+=k>0},30);window.LS=[];C.mano=[];await CAMP.finRonda();clearInterval(t);return {n,mx,g:(z.objs||[]).length,cv:document.querySelectorAll('.cTab>.mamS').length,fx:document.querySelectorAll('#cFx .mBrz').length}})()");chk('pega sus 8 golpes con sus brazos y todos regresan',r['g']==8 and r['n']>10 and r['cv']==1,r)
        await w(900);r=await ev(EST);chk('después de la ronda no quedan brazos en el aire',r['fx']==0 and r['n']==1,r)
        # cae
        await ev("(()=>{const C=CAMP.C;C.quien=C.mesa[0];window.FINP=CAMP.golpe("+Z+",99,'bala')})()");await w(1100);r=await ev("[document.querySelectorAll('.mamS:not(.mamS2)').length,document.querySelectorAll('.ft.jefe').length]");chk('al morir se deshace a la vista, sin que regrese su carta',r[0]==1 and await ev("![...document.querySelectorAll('.ft.jefe')].some(e=>getComputedStyle(e).display!=='none')"),r)
        await g.wait_for_function("!document.querySelector('.mamS')",timeout=12000);chk('y se limpia solo',True);chk('sin errores',not E,E);await c.close()
        # sin animaciones / rápido / menos movimiento / efectos apagados
        c,g,E=await abre(b);await g.wait_for_timeout(500);r=await g.evaluate(EST);chk('en modo rápido no hay cuerpo y su ficha es la de siempre',not r['cv'] and 'suelto' not in r['cls'],r);chk('sin errores (rápido)',not E,E);await c.close()
        c,g,E=await abre(b,'CAMP.turbo=false;',reduced_motion='reduce');await g.wait_for_timeout(1200);r=await g.evaluate(EST);chk('con «menos movimiento» sale sin romperse',r['cv'] and 'suelto' in r['cls'],r)
        # salirse de la pelea a medias
        await g.wait_for_timeout(3000);await g.evaluate("CAMP.arSale?CAMP.arSale():document.querySelector('[data-a=arX]')&&document.querySelector('[data-a=arX]').click()");await g.evaluate("(()=>{CAMP.C.grupos=[];CAMP.pintar()})()");await g.wait_for_timeout(300);r=await g.evaluate("document.querySelectorAll('.mamS').length");chk('si la pelea se acaba de otra forma, se quita',r==0,r);chk('sin errores (menos movimiento)',not E,E);await c.close()
        await b.close();print('t415:',OK,'OK',MAL,'MAL')
asyncio.run(main())
