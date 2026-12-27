# t447 · v0.99.172 · fuera de la pelea, la carta de combate toma ENTERA el color de su rareza (no solo el contorno). Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys
from playwright.async_api import async_playwright
P=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%P
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:600])
ESP={'com':'grayscale(1)','poc':'hue-rotate(100deg)','rar':'hue-rotate(200deg) saturate(1.35)','epi':'hue-rotate(265deg)','leg':'sepia(1)'}
COL={'com':'#8f8c80','poc':'#3f9a2e','rar':'#2f6fd0','epi':'#8a3fd0','leg':'#d9a520'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate
        await g.goto(U+'index.html',wait_until='load');await g.wait_for_timeout(1500)
        r=await ev("""(async()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();
          const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);const C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id));ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));
          await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0);CAMP.turbo=false;
          const K=Object.keys(CAMP.CARTAS).filter(k=>CAMP.CARTAS[k].t==='dado'&&!k.includes('+')),de=r=>K.find(k=>(CAMP.CARTAS[k].rar||'com')===r),Z=['com','poc','rar','epi','leg'];P.premio.botin=null;P.premio.elige3=null;P.premio.cartas=Z.map(de);CAMP.pintar();await new Promise(r=>setTimeout(r,600));
          const R={};[...document.querySelectorAll('#camp .v3Fila .v3C .ct')].forEach((e,i)=>{const m=[...e.querySelectorAll('div')].find(x=>/marco\\.jpg/.test(x.style.background)),h=e.innerHTML.toLowerCase();
           R[Z[i]]={f:m?getComputedStyle(m).filter:'',azul:h.includes('#2c5f8a')||h.includes('#3a74a8'),col:h,gal:(h.match(/stroke="(#[0-9a-f]{6})"/g)||[]).slice(-1)[0]||''}});return R})()""")
        for z in ESP:
            chk('%s: el marco entero lleva su color (%s)'%(z,ESP[z].split('(')[0]),(r[z]['f'] or '').startswith(ESP[z]),r[z]['f'])
            chk('%s: el aro del ícono y la raya del título también, ya sin el azul de «apoyo»'%z,not r[z]['azul'] and r[z]['col'].count(COL[z])>=3,[r[z]['azul'],r[z]['col'].count(COL[z])])
        chk('los galones de la tira llevan el color de su rareza (verde, azul, morado, dorado)',[r[z]['gal'] for z in ['poc','rar','epi','leg']]==['stroke="#5fbf4a"','stroke="#4a8fe0"','stroke="#a45be0"','stroke="#e6bc3f"'],[r[z]['gal'] for z in ESP])
        await g.screenshot(path='/tmp/t447-victoria.png');chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
