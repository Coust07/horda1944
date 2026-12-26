# v0.99.135 · Mammon se sale de la carta y flota en la CAMPAÑA de verdad (nueva partida → nodo del jefe del mapa 1), sin campo de pruebas ni ?prueba
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:400])
Z="CAMP.C.grupos.flat().find(z=>z.jefe)"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await w(300)
        r=await ev("(async()=>{CAMP.T.dados=0;CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.plantel.forEach(s=>{s.hpMax=60;s.hp=60});const n=P.mapa.N.find(x=>x.t==='jefe');await CAMP.prepararPelea(n,'jefe',false);await CAMP.empezar();const z="+Z+";return {ar:!!(CAMP.ARN&&CAMP.ARN.on),max:z.max,fase:z.fase,n:z.n,nv:CAMP.C.mamNv}})()");chk('pelea del jefe del mapa 1 de la campaña, con el Mammon de 3 partes',r['nv']==1 and r['fase']==1 and r['max']==90 and not r['ar'],r)
        r=await ev("(async()=>{const C=CAMP.C,z="+Z+";C.mesa.forEach(u=>u.oculto=false);await CAMP.golpe(z,99,'bala');await CAMP.finRonda();const f2=z.fase;C.quien=C.mesa[0];for(let i=0;i<3;i++)await CAMP.golpe(z,1,'bala');await CAMP.golpe(z,99,'bala');C.quien=null;return {f2,hp:z.hp,c:document.querySelectorAll('.mamS').length}})()");chk('en las partes 1 y 2 sigue dentro de su carta',r['f2']==2 and r['hp']==30 and r['c']==0,r)
        await ev("(()=>{CAMP.turbo=false;CAMP.C.mano=[];window.F=CAMP.finRonda()})()");await g.wait_for_function("document.querySelector('.ft.rompe')",timeout=60000);chk('al pasar a la parte 3 rompe la carta',True)
        await g.wait_for_function("document.querySelector('.ft.suelto')",timeout=20000);await w(4000);await g.screenshot(path='/tmp/camp-real.png')
        r=await ev("[document.querySelectorAll('.cTab>.mamS').length,"+Z+".fase,"+Z+".atq]");chk('queda afuera, flotando, con sus mismos números',r==[1,3,2],r)
        r=await ev("(()=>{const c=document.querySelector('.mamS'),g=c.getContext('2d'),y=()=>{const d=g.getImageData(c.width/2-20,0,40,c.height).data;for(let i=3;i<d.length;i+=4)if(d[i]>230)return Math.floor(i/4/40);return -1};return new Promise(f=>{const L=[];const t=setInterval(()=>{L.push(y());if(L.length>28){clearInterval(t);f([Math.min(...L),Math.max(...L)])}},160)})})()");chk('sube y baja',r[1]-r[0]>=12,r)
        await ev("(()=>{const C=CAMP.C;C.quien=C.mesa[0];window.G=CAMP.golpe("+Z+",99,'bala').then(()=>CAMP.reviso())})()");await w(9000);r=await ev("[CAMP.fase,document.querySelectorAll('.mamS').length,!!CAMP.P.premio]");await g.screenshot(path='/tmp/camp-real2.png');chk('al vencerlo la campaña sigue con su premio',r[1]==0 and r[0] in ('entre','premio') and r[2],r)
        chk('sin errores',not E,E);await b.close();print('t416:',OK,'OK',MAL,'MAL')
asyncio.run(main())
