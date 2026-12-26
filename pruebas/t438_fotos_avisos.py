# v0.99.157 y v0.99.158 · 26-dic 02:35 y 02:44 · · Raúl, con captura de la RELIQUIA: «eso se tiene que arreglar».
# La foto del aviso salía recortada: el dibujo del amuleto es cuadrado y el aviso lo estiraba en la tira ancha (solo se veía la franja de en medio).
# Ahora el aviso mide la imagen: la cuadrada o de pie sale ENTERA en un marco de su misma forma. Los retratos z-… siguen en su foto de 4:3 y las escenas e-… en su tira.
import asyncio,json,sys
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8766/index.html'
MIDE="(()=>{const i=document.querySelector('#camp .cModal .img'),r=i.getBoundingClientRect(),c=document.querySelector('#camp .cModal .caja').getBoundingClientRect(),b=document.querySelector('#camp .cModal [data-a=okm]').getBoundingClientRect();return {cl:i.className.trim(),pr:+(r.width/r.height).toFixed(2),w:Math.round(r.width),h:Math.round(r.height),cabe:c.bottom<=innerHeight+1&&c.top>=-1,bot:b.bottom<=innerHeight+1,bg:getComputedStyle(i).backgroundImage}})()"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL,wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]')
        if await hasta("CAMP.PARTE===1",7000):await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]')
        await w(350);await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.P.cm=CAMP.P.cm||{};CAMP.P.cm.h1=1;CAMP.P.cm.nueva=0;0")
        v=await ev("document.body.innerText.match(/v0\\.99\\.(\\d+)/)?.[1]");chk('la versión es 0.99.158 o más',v and int(v)>=158,v)
        await ev("CAMP.salirMapa()");await w(1200)
        # ---------- la casilla de RELIQUIA de verdad: corre lo mismo que corre la casilla (SEC_FN.reliquia) y se mira su aviso ----------
        await ev("CAMP.SEC_FN.reliquia();CAMP.pintar()");await w(500)
        img=await ev("CAMP.modal&&CAMP.modal.img");tit=await ev("CAMP.modal&&CAMP.modal.t");tx=await ev("CAMP.modal&&CAMP.modal.x")
        chk('la casilla de reliquia abre su aviso con su imagen',tit=='RELIQUIA' and bool(img),[tit,img,tx])
        for W,H in ((1428,794),(1280,720),(1024,560),(900,1400)):
            await g.set_viewport_size(dict(width=W,height=H));await w(250)
            await ev("CAMP.modal={t:"+json.dumps(tit)+",img:"+json.dumps(img)+",x:"+json.dumps(tx)+"};CAMP.pintar()");await hasta("CAMP.mPr("+json.dumps(img)+")>0",4000);await w(350)
            m=await ev(MIDE);pr=await ev("CAMP.mPr("+json.dumps(img)+")")
            chk(f'{W}x{H} · la reliquia: la foto tiene la forma del dibujo (se ve entero, sin recortar)',abs(m['pr']-pr)<.06 and 'ret' in m['cl'],[m,pr])
            chk(f'{W}x{H} · la reliquia: la foto no queda diminuta (al menos 120 de alto) y el aviso cabe en la pantalla con su botón',m['h']>=120 and m['cabe'] and m['bot'],m)
        await g.set_viewport_size(dict(width=1280,height=720));await w(250)
        # ---------- lo que no debe cambiar ----------
        await ev("CAMP.modal={t:'El Devuelto',img:'z-devuelto.png',x:'<b>CA 13 · 52 de vida</b>'};CAMP.pintar()");await hasta("CAMP.mPr('z-devuelto.png')>0",4000);await w(350);m=await ev(MIDE)
        chk('un retrato z-… sigue en su foto de 4:3',abs(m['pr']-1.33)<.06 and 'ret' in m['cl'],m)
        await ev("CAMP.modal={t:'ALIJO ESCONDIDO',img:'e-bunker.jpg',x:'Bajo unas tablas, un cajón.'};CAMP.pintar()");await hasta("CAMP.mPr('e-bunker.jpg')>0",4000);await w(350);m=await ev(MIDE)
        chk('una escena e-… sigue en la tira ancha de siempre',m['pr']>2.5 and 'ret' not in m['cl'],m)
        # una imagen de pie inventada (un lienzo de 300x500): también sale entera
        u=await ev("(()=>{const c=document.createElement('canvas');c.width=300;c.height=500;const x=c.getContext('2d');x.fillStyle='#853';x.fillRect(0,0,300,500);x.fillStyle='#fd3';x.fillRect(20,20,260,30);x.fillRect(20,450,260,30);return c.toDataURL('image/png')})()")
        await ev("CAMP.modal={t:'DE PIE',img:"+json.dumps(u)+",x:'Una imagen de pie.'};CAMP.pintar()");await hasta("CAMP.mPr("+json.dumps(u)+")>0",4000);await w(350);m=await ev(MIDE)
        chk('una imagen de pie sale entera, en un marco de pie (no más angosto que 0.7)',abs(m['pr']-.7)<.06 and 'ret' in m['cl'] and m['cabe'],{k:m[k] for k in ('cl','pr','w','h','cabe')})
        # ---------- v0.99.158 · 26-dic 02:44 · Raúl, con captura del ALIJO: «también creo que está mal». Con 3 cartas para escoger la foto quedaba aplastada en una rayita ----------
        for W,H in ((1280,720),(1428,794),(1024,560),(1700,900),(1287,829),(1920,1080),(1366,768)):
            await g.set_viewport_size(dict(width=W,height=H));await w(250)
            await ev("CAMP.SEC_FN.alijo({});CAMP.pintar()");await w(700)
            r=await ev("(()=>{const c=document.querySelector('#camp .cModal .caja'),cr=c.getBoundingClientRect(),i=c.querySelector('.img').getBoundingClientRect(),o=c.querySelector('.ops button').getBoundingClientRect(),fs=parseFloat(getComputedStyle(c).fontSize),K=[...c.querySelectorAll('.bot3.opCs>*')].map(e=>e.getBoundingClientRect());return {n:CAMP.modal.cartas.length,em:+(i.height/fs).toFixed(1),pr:+(i.width/i.height).toFixed(2),sobra:c.scrollHeight-c.clientHeight,cabe:cr.top>=0&&cr.bottom<=innerHeight&&o.bottom<=cr.bottom+1,cartas:K.length,cAlto:K.length?Math.round(K[0].height):0,cDentro:K.every(k=>k.top>=cr.top&&k.bottom<=cr.bottom)}})()")
            chk(f'{W}x{H} · alijo con 3 cartas: la foto no se aplasta (5 em o más de alto, de 4:3) y se ve entera',r['em']>=5 and abs(r['pr']-1.33)<.08,r)
            chk(f'{W}x{H} · alijo con 3 cartas: todo cabe sin barra (foto, texto, las 3 cartas y NINGUNA)',r['n']==3 and r['cartas']>=3 and r['sobra']<=1 and r['cabe'] and r['cDentro'],r)
            await ev("CAMP.modal=null;CAMP.pintar()")
        await g.set_viewport_size(dict(width=1280,height=720));await w(200)
        await ev("CAMP.modal=null;CAMP.pintar()")
        chk('sin errores de página',not E,E[:3])
        print(f'\n{OK} OK · {MAL} MAL');await b.close()
asyncio.run(main())
