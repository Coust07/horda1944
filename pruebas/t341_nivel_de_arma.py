# t341 · v0.99.11 · NIVEL DE ARMA: el rango da vida y habilidades; el daño lo da el arma, que se sube con los puntos de XP (tope por rango).
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:500])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.T.rangos=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;
 for(let q=0;q<6&&C.cola.length;q++)await CAMP.entra(C.cola.shift());return CAMP.enPie().map(u=>u.cl)})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        await abre('http://localhost:8766/index.html?prueba')
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const e=CAMP.sold('E','tirador','E'),a=CAMP.sold('A','tirador','A');return {on:CAMP.T.armaNv,e:CAMP.bonoD(e),a:CAMP.bonoD(a)}})()")
        chk('base anterior: el daño lo sigue dando el rango (E −1, A +2)',not r['on'] and r['e']==-1 and r['a']==2,r)
        NV='http://localhost:8766/index.html?prueba&nueva'
        await abre(NV)
        r=await ev("""(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P,T=CAMP.T,e=CAMP.sold('E','tirador','E'),bq=CAMP.sold('B','tirador','B');P.plantel.push(e,bq);
          const o={on:T.armaNv,tope:T.armaTope,costo:T.armaCosto,ini:P.plantel.map(s=>s.arma),e:CAMP.bonoD(e),b:CAMP.bonoD(bq),pe0:CAMP.armaPuede(bq)};
          bq.xpT=250;bq.xp=40;o.pts=CAMP.armaPts(bq);o.p1=CAMP.armaPuede(bq);o.ok=CAMP.armaSube(bq.id);o.nv=bq.arma;o.pts2=CAMP.armaPts(bq);o.xp=bq.xp;o.xpT=bq.xpT;o.bono=CAMP.bonoD(bq);o.p2=CAMP.armaPuede(bq);
          bq.xpT=2000;CAMP.armaSube(bq.id);CAMP.armaSube(bq.id);o.nv4=bq.arma;o.p4=CAMP.armaPuede(bq);o.no=CAMP.armaSube(bq.id);bq.rg='A';o.p5=CAMP.armaPuede(bq);CAMP.armaSube(bq.id);o.nv5=bq.arma;o.max=CAMP.armaPuede(bq);o.gasto=bq.gasto;
          e.xpT=5000;o.eTope=CAMP.armaPuede(e);o.eNo=CAMP.armaSube(e.id);return o})()""")
        chk('base nueva: tope E1 D2 C3 B4 A5 S5 y costos 200/300/400/500',r['on'] and r['tope']=={'E':1,'D':2,'C':3,'B':4,'A':5,'S':5} and r['costo']==[200,300,400,500],r)
        chk('todos empiezan con arma nivel 1, también el que llega con rango B',all(x==1 for x in r['ini']),r['ini'])
        chk('con nivel 1 nadie suma ni resta por rango (E ya no pega −1; B ya no trae +1)',r['e']==0 and r['b']==0,r)
        chk('sin puntos no se puede',r['pe0']=='pts',r)
        chk('con 250 puntos sube a nivel 2: cuesta 200 y da +1',r['p1']=='ok' and r['ok'] and r['nv']==2 and r['pts2']==50 and r['bono']==1,r)
        chk('gastar no baja la barra de rango ni el total ganado',r['xp']==40 and r['xpT']==250,r)
        chk('le faltan puntos para el siguiente',r['p2']=='pts',r)
        chk('rango B topa en nivel 4',r['nv4']==4 and r['p4']=='rango' and not r['no'],r)
        chk('al ascender a A puede llegar a 5, y ahí es el máximo',r['p5']=='ok' and r['nv5']==5 and r['max']=='max' and r['gasto']==1400,r)
        chk('rango E no pasa de nivel 1 aunque le sobren puntos',r['eTope']=='rango' and not r['eNo'],r)
        # --- en la pelea: +1 de daño por nivel, y ahí no se puede subir
        await ev(PREP)
        r=await ev("""(()=>{const u=CAMP.enPie().find(x=>x.cl==='tirador')||CAMP.enPie()[0],s=u.s;s.arma=1;const d1=CAMP.danoVer(u).d;s.arma=3;const d3=CAMP.danoVer(u).d;s.arma=1;s.xpT=900;s.rg='B';const no=CAMP.armaSube(s.id);return {d1,d3,no,nv:s.arma,lin:CAMP.armaLin(s)}})()""")
        chk('cada nivel de arma es +1 de daño en la carta',r['d3']-r['d1']==2,r)
        chk('en plena pelea no se sube el arma (y el renglón lo dice sin botón)',(not r['no']) and r['nv']==1 and '<button' not in r['lin'] and 'búnker' in r['lin'],r)
        # --- partidas de antes: nadie pierde daño al despertar
        r=await ev("""(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;const L=['E','D','C','B','A','S'].map(g=>CAMP.sold('R'+g,'tirador',g));L.forEach(s=>{delete s.arma});P.plantel=L;delete P.armaIni;CAMP.armaIniPon();const a=L.map(s=>s.arma),bn=L.map(s=>CAMP.bonoD(s));
          L[0].arma=1;CAMP.armaIniPon();const nuevo=CAMP.sold('N','tirador','A');return {a,bn,ini:P.armaIni,n:nuevo.arma}})()""")
        chk('una partida vieja despierta con el arma que iguala su bono de rango (E1 D1 C2 B2 A3 S4)',r['a']==[1,1,2,2,3,4] and r['bn']==[0,0,1,1,2,3] and r['ini']==1,r)
        chk('y los reclutas que lleguen después empiezan en 1',r['n']==1,r)
        # --- el búnker: PELOTÓN Y ARMAS, botón y aviso
        await abre(NV)
        await ev("""(()=>{CAMP.turbo=true;CAMP.T.elige5=0;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P,s=P.plantel[1];s.rg='C';s.xpT=520;s.pel=3;CAMP.pintar()})()""");await pg.wait_for_timeout(400)
        r=await ev("""({fase:CAMP.fase,btn:(document.querySelector('[data-a="pelo"]')||{}).innerText,ok:document.querySelectorAll('.ft .anvF.ok').length,tags:[...document.querySelectorAll('.ft .anvF')].map(e=>e.textContent)})""")
        chk('el botón del pelotón avisa que hay 1 arma por subir',r['fase']=='bunker' and '▲1' in (r['btn'] or '') and r['ok']==1,r)
        chk('cada ficha enseña el nivel de su arma',len(r['tags'])>=5 and all('1' in t for t in r['tags']),r['tags'])
        await pg.click('[data-a="pelo"]');await pg.wait_for_timeout(400)
        n0=await ev("[document.querySelectorAll('[data-a=\"armasube\"]').length,document.querySelectorAll('.pxL .pxI u').length]");await pg.click('.pxL [data-a="pxSel"][data-i="'+str(await ev("CAMP.P.plantel[1].id"))+'"]');await pg.wait_for_timeout(350)
        n=await ev("document.querySelectorAll('[data-a=\"armasube\"]').length");chk('en el expediente del pelotón solo lleva el ▲ y el botón de subir el que puede',n==1 and n0==[0,1],[n0,n])
        await pg.click('[data-a="armasube"]');await pg.wait_for_timeout(500)
        r=await ev("""(()=>{const s=CAMP.P.plantel[1];return {nv:s.arma,pts:CAMP.armaPts(s),btn:document.querySelectorAll('[data-a="armasube"]').length,abierto:!!document.querySelector('.cModal')}})()""")
        chk('tocar el botón sube el arma a 2, cobra 200 y deja el pelotón abierto',r['nv']==2 and r['pts']==320 and r['abierto'],r)
        chk('y como le alcanzan 300 más y su rango C da hasta 3, vuelve a salir el botón',r['btn']==1,r)
        await pg.click('[data-a="armasube"]');await pg.wait_for_timeout(400)
        r=await ev("""(()=>{const s=CAMP.P.plantel[1];return {nv:s.arma,pts:CAMP.armaPts(s),btn:document.querySelectorAll('[data-a="armasube"]').length}})()""")
        chk('segunda subida: nivel 3, le quedan 20 y ya no hay botón (topó su rango)',r['nv']==3 and r['pts']==20 and r['btn']==0,r)
        # --- el bot
        r=await ev("""(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.plantel.forEach((s,i)=>{s.rg='B';s.xpT=i?250:1000});CAMP.botArmas();return P.plantel.map(s=>s.arma)})()""")
        chk('el bot sube las armas que puede (el de 1000 puntos llega a 4; los de 250, a 2)',r[0]==4 and all(x==2 for x in r[1:]),r)
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
