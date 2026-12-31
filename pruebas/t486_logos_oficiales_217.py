# t486 · v0.99.217 · LOS LOGOS OFICIALES (Raúl, 31-dic 15:28, con las dos imágenes: «estos serán los logos oficiales»).
#   El título sale en el inicio, el prólogo, el menú, los créditos, la tarjeta del montaje y el final de la demo; el signo es el ícono del cel, de la pestaña y del programa.
# Corre contra :8766 (o el puerto que se le pase); MAZO= para revisar otra carpeta.
import asyncio,io,json,os,re,sys
from PIL import Image
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;M=os.path.join(os.environ.get('MAZO') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'),'')
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:600],flush=True)
IMG=lambda s:"(()=>{const i=[...document.querySelectorAll('%s')].find(e=>/logo-titulo\\.webp/.test(e.src)),q=i&&i.getBoundingClientRect();return i?{w:i.naturalWidth,h:i.naturalHeight,ok:i.complete,q:[q.left,q.top,q.right,q.bottom].map(v=>Math.round(v*10)/10),alt:i.alt,W:innerWidth,H:innerHeight}:null})()"%s
cabe=lambda r:bool(r) and r['ok'] and r['w']==1840 and r['h']==1016 and r['q'][0]>=0 and r['q'][1]>=0 and r['q'][2]<=r['W']+.5 and r['q'][3]<=r['H']+.5 and abs((r['q'][2]-r['q'][0])/(r['q'][3]-r['q'][1])-1840/1016)<.02
async def main():
    # ============ LOS ARCHIVOS ============
    ix=open(M+'index.html',encoding='utf8').read();js=open(M+'campana.js',encoding='utf8').read();pr=open(M+'prologo/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.217 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",js).group(1))>=217)
    b=open(M+'logo-titulo.webp','rb').read();t=Image.open(io.BytesIO(b));chk('el título va sin fondo y sin pérdida (webp VP8L, 1840×1016)',b'VP8L' in b[:40] and t.mode=='RGBA' and t.size==(1840,1016),[b[:40],t.mode,t.size])
    a=t.getchannel('A');chk('las esquinas son transparentes y el disco del eclipse, negro y sólido',all(a.getpixel(p)==0 for p in ((0,0),(1839,0),(0,1015),(1839,1015))) and t.getpixel((1151,509))[3]==255 and max(t.getpixel((1151,509))[:3])<12,[t.getpixel((1151,509))])
    chk('nada del dibujo toca la orilla (no quedó cortado)',max(a.crop(c).getextrema()[1] for c in ((0,0,1840,6),(0,1010,1840,1016),(0,0,6,1016),(1834,0,1840,1016)))<40)
    for f,n in (('nmd-64.png',64),('nmd-180.png',180),('nmd-192.png',192),('nmd-512.png',512)):
        i=Image.open(M+f);chk(f'{f} mide {n}×{n}',i.size==(n,n),i.size)
    i=Image.open(M+'nmd-512.png').convert('RGB');R=[(x,y) for y in range(0,512,4) for x in range(0,512,4) if max(i.getpixel((x,y)))>60];far=max(((x-256)**2+(y-256)**2)**.5 for x,y in R);chk('en el de instalar, el aro cabe en el círculo que Android respeta (80 %)',190<far<=205,far)
    i=Image.open(M+'nmd-64.png');chk('el de la pestaña no trae fondo',i.mode=='RGBA' and i.getpixel((0,0))[3]==0 and i.getpixel((32,3))[3]>200,[i.mode,i.getpixel((0,0))])
    i=Image.open(M+'nmd-180.png').convert('RGB');chk('el del iPhone va con fondo negro (si no, iOS lo pinta él)',i.getpixel((2,2))==(0,0,0) and Image.open(M+'nmd-180.png').mode=='RGB')
    m=json.load(open(M+'manifest.json',encoding='utf8'));chk('el manifiesto pide los íconos nuevos (con ?v= para que no salgan los de antes)',all('?v=' in q['src'] and os.path.exists(M+q['src'].split('?')[0]) for q in m['icons']) and len(m['icons'])==2,m['icons'])
    for k in ('rel="apple-touch-icon" href="nmd-180.png?v=','rel="icon" type="image/png" href="nmd-64.png?v=','rel="manifest" href="manifest.json?v='):chk('la página trae '+k.split('"')[1],k in ix)
    for n,s in (('index.html',ix),('la tarjeta del montaje',pr)):chk(n+': ya no trae el título en letras','<span>DOOR</span>' not in s and '>DOOR</b>' not in s,n)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def pag(W,H,l='es',**k):
            c=await b.new_context(viewport=dict(width=W,height=H),**k);g=await c.new_page();g.E=[];g.N=[];g.on('pageerror',lambda e:g.E.append(str(e)[:300]));g.on('response',lambda r:g.N.append(r.url.split('/')[-1]) if r.status==404 and re.search(r'logo-titulo|nmd-|manifest',r.url) else None)
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s')}catch(e){}"%l);await g.goto(URL+'index.html',wait_until='load');await g.wait_for_timeout(1300);return c,g
        for W,H,l,k in ((1280,720,'es',{}),(844,390,'en',dict(is_mobile=True,has_touch=True,device_scale_factor=2)),(568,320,'en',dict(is_mobile=True,has_touch=True,device_scale_factor=2)),(1024,768,'es',{}),(2560,1080,'en',{})):
            c,g=await pag(W,H,l,**k);ev=g.evaluate;z=f'{W}×{H} {l}'
            r=await ev(IMG('#intro .ini img'));f=await ev("(()=>{const o=[];document.querySelectorAll('#intro .ini p,#intro .ini small,#intro .ini button').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>innerHeight||q.top<0)o.push(e.textContent)});return o})()")
            chk(f'{z}: el inicio lo trae, completo, y abajo cabe lo demás',cabe(r) and f==[] and r['alt']=="No Man's Door 1944",[r,f])
            r=await ev(IMG('#intro .logo img'));chk(f'{z}: el golpe del prólogo también',cabe(r),r)
            await ev("document.querySelector('#intro').style.display='none';const b=document.querySelector('#mSeguir');b.style.display='';b.textContent='CONTINUAR';0");await g.wait_for_timeout(200);r=await ev(IMG('#menu h1 img'))
            q=await ev("(()=>{const g=e=>{const q=e.getBoundingClientRect();return [q.left,q.top,q.right,q.bottom]},s=document.createRange();s.selectNodeContents(document.querySelector('#menu .sub'));return {s:g(s),b:g(document.querySelector('#menu .btns'))}})()")
            chk(f'{z}: el menú lo trae y el renglón y los botones quedan centrados debajo, sin salirse',cabe(r) and q['s'][0]>=r['q'][0]-1 and q['s'][2]<=r['q'][2]+1 and q['b'][0]>=r['q'][0]-1 and q['b'][2]<=r['q'][2]+1 and q['b'][3]<=H and abs((q['b'][0]+q['b'][2])-(r['q'][0]+r['q'][2]))<3 and q['s'][1]>=r['q'][3]-8,[r,q])
            chk(f'{z}: sin errores y sin archivos perdidos',not g.E and not g.N,[g.E,g.N]);await c.close()
        # ============ CRÉDITOS Y FINAL DE LA DEMO ============
        c,g=await pag(1280,720);ev=g.evaluate;await ev("document.querySelector('#intro').style.display='none';window._rapido=0;rodarCreditos();0");await g.wait_for_timeout(300)
        r=await ev("(()=>{const h=document.querySelector('#creditos .rol h2'),i=h.querySelector('img');return [!!i&&/logo-titulo/.test(i.src),h.textContent.trim(),document.querySelectorAll('#creditos h4').length]})()");chk('los créditos empiezan con el título y siguen completos',r[0] and r[1]=='' and r[2]>=8,r);chk('sin errores (créditos)',not g.E,g.E);await c.close()
        LLEGA="(async()=>{HORDA.comic=async()=>{};HORDA.montaje=async()=>{};CAMP.c1Nueva();const P=CAMP.P;P.c1.p=10;CAMP.c1Russo();CAMP.c1Lujan();P.dia=14;P.stats.peleas=11;P.cm.h1=P.cm.h2=P.cm.h3=1;CAMP.guardar();await HORDA.irA('cuartel');P.loop={n:1,dia:14,dem:'Mammon'};P.fuera=false;CAMP.guardar();CAMP.abrir()})()&&0"
        for W,H,l in ((1280,720,'es'),(844,390,'en'),(667,375,'es')):
            c,g=await pag(W,H,l);ev=g.evaluate;await ev("document.querySelector('#intro').style.display='none';0");await ev(LLEGA);await g.wait_for_selector('#camp [data-a=otroMapa]',timeout=15000);await ev("document.querySelector('#camp [data-a=otroMapa]').click()");await g.wait_for_selector('#camp .dmF',timeout=15000);await g.wait_for_timeout(1300)
            r=await ev(IMG('#camp .dmF img'));o=await ev("(()=>{const q=s=>document.querySelector('#camp .dmF '+s).getBoundingClientRect(),T=[q('img'),q('h2'),q('.dmT>p'),q('.dmG'),q('.dmN'),q('.ops')],o=[];T.forEach((a,i)=>{if(a.top<0||a.bottom>innerHeight||a.right>innerWidth)o.push('fuera '+i);if(i&&a.top<T[i-1].bottom-(i===1?a.height*.2:1))o.push('encima '+i)});return o})()")
            chk(f'{W}×{H} {l}: el final de la demo empieza con el título y todo cabe sin encimarse',cabe(r) and o==[],[r,o]);chk(f'{W}×{H} {l}: sin errores (demo)',not g.E,g.E);await c.close()
        # ============ LA TARJETA DEL MONTAJE ============
        for W,H,l in ((1280,720,'es'),(844,390,'en')):
            c=await b.new_context(viewport=dict(width=W,height=H));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await g.goto(URL+f'prologo/index.html?juego=1&h=fusilero&c=soldado&cn=Miller&l={l}&mont=no',wait_until='load');await g.wait_for_timeout(900);ev=g.evaluate
            await ev("tituloFinal(()=>{},true);0");A="['t2a','t2b','t2c','t2sub'].map(k=>{const e=document.getElementById(k),s=getComputedStyle(e);return s.visibility==='hidden'?0:+(+s.opacity).toFixed(2)})"
            await g.wait_for_timeout(900);r0=await ev(A);await g.wait_for_timeout(1050);r1=await ev(A);await g.wait_for_timeout(700);r2=await ev(A);await g.wait_for_timeout(1900);r3=await ev(A)
            chk(f'{W}×{H}: cae en orden: NO MAN\'S, DOOR, 1944 y luego el renglón',r0==[0,0,0,0] and r1==[1,0,0,0] and r2[:2]==[1,1] and r2[3]==0 and r3[:3]==[1,1,1],[r0,r1,r2,r3])
            await g.wait_for_timeout(2300);r=await ev("(()=>{const q=document.querySelector('#titulo2 h1').getBoundingClientRect(),s=document.getElementById('t2sub'),r=document.createRange();r.selectNodeContents(s);const k=r.getBoundingClientRect(),cl=['t2a','t2b','t2c'].map(k=>getComputedStyle(document.getElementById(k)).clipPath.match(/[\\d.]+/g).map(Number));return {q:[q.left,q.top,q.right,q.bottom],k:[k.left,k.top,k.right,k.bottom],t:s.textContent,cl,W:innerWidth,H:innerHeight,ok:[...document.querySelectorAll('#titulo2 h1 img')].every(i=>i.naturalWidth===1840)}})()")
            chk(f'{W}×{H}: los tres pedazos son la misma imagen y juntos la completan',r['ok'] and abs(r['cl'][0][2]+r['cl'][1][0]-100)<.01 and abs(r['cl'][1][2]+r['cl'][2][0]-100)<.01,r['cl'])
            chk(f'{W}×{H}: no tapa la puerta del fondo (queda en la mitad izquierda) y el renglón cabe debajo',r['q'][0]>=0 and r['q'][2]<=W*.47 and r['k'][2]<=r['q'][2]+1 and r['k'][3]<=H and r['t']==('NADIE SE VA SIN SU NOMBRE' if l=='es' else 'NOBODY LEAVES WITHOUT HIS NAME'),r)
            chk(f'{W}×{H}: sin errores (montaje)',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
