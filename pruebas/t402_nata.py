# 23-dic (v0.99.113) · la habilidad nata y (a veces) la pasiva general salen de la historia de cada quien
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
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        r=await ev("(()=>{const K=CAMP.CARACTER,n={b:0,d:0,m:0},u={};let x=[];for(const b of BIOS){if(!K[b.a]||b.a==='oficio'||b.a==='curado')x.push(b.n);else{n[K[b.a].t]++;u[b.a]=1}if(b.p&&(!CAMP.PR[b.p]||CAMP.PR[b.p].f!=='g'||CAMP.PR[b.p].off))x.push(b.n+' '+b.p);if(b.h.some(t=>!t||t.length>190))x.push(b.n+' largo '+b.h.map(t=>t.length))}return [BIOS.length,new Set(BIOS.map(b=>b.n.split(' ').pop())).size,n,Object.keys(u).length,x]})()");chk(r==[100,100,dict(b=45,d=30,m=25),26,[]],'100 personas, 45 buenas / 30 mixtas / 25 malas, las 26 habilidades '+str(r))
        r=await ev("(()=>{let n=0,x=[],m=0,B={};for(let i=0;i<4000;i++){const q=CAMP.recluta([['E',1]]),s=CAMP.sold(q.nom,q.cl,q.rg),b=BIOS.find(b=>b.n===q.nom);if(!b||s.car!==b.a)x.push([q.nom,q.cl,s.car,b&&b.a]);if(b&&b.p&&s.pr&&s.pr[2]!==b.p)x.push([q.nom,s.pr]);if(s.carV)x.push('visto');if(!CAMP.carOk('retaguardia',q.cl)){m++;if(s.car==='retaguardia')x.push('mal')};const t=CAMP.CARACTER[s.car].t;B[t]=(B[t]||0)+1}return [x.length,x.slice(0,4),m,B]})()");chk(r[0]==0 and r[2]>50,'4000 reclutas: siempre la de su historia, en «???», y le sirve a su clase '+str(r))
        r=await ev("(()=>{const f=n=>{const s=CAMP.sold(n,'granadero','E');return [s.car,CAMP.CARACTER[s.car].n[0],s.pr&&s.pr[2],s.hpMax]};return [f('Walt Grady'),f('Clyde Tanner'),f('Walter Baker'),f('Dickie Sims')]})()");chk(r[0][0]=='curtido' and r[0][2]=='pies' and r[1][0]=='terco' and r[2][0]=='espalda' and r[3][0]=='miedogrande','el herrero trae Nervios de acero; Clyde, Terco '+str(r))
        r=await ev("(()=>{const s=CAMP.sold('Roy Webb','escopetero','E');return s.car!=='retaguardia'&&CAMP.carOk(s.car,'escopetero')})()");chk(r,'si la clase no puede usarla, le toca otra que sí')
        r=await ev("(()=>{const m=CAMP.T.auxMal,P=CAMP.P,x=[];CAMP.T.auxMal=1;for(let i=0;i<200;i++){const n=P.plantel.length,t=CAMP.senBotin('aux','msj');if(P.plantel.length>n){const s=P.plantel.pop(),b=BIOS.find(b=>b.n===s.nom);if(s.car!==(b&&b.a)||CAMP.CARACTER[s.car].t!=='m'||!s.carV||s.hp<1||s.hp>s.hpMax)x.push([s.nom,s.car,s.hp,s.hpMax]);else x.ok=(x.ok||0)+1}}CAMP.T.auxMal=m;return [x.ok,x.slice(0,4)]})()");chk(r[0] and r[1]==[],'el auxilio con un mal: su historia también lo cuenta '+str(r))
        r=await ev("(()=>{const s=CAMP.sold('Rosie Callahan','granadero','E');s.nom='Zeta';s.car='terco';s.sx='h';delete s.bi;return CAMP.bioDe(s).a})()");chk(r=='terco','partida vieja: le toca una historia que explica la que ya trae')
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.P.dia=3;CAMP.abrir();CAMP.salir();0");await w(900)
        await ev("(()=>{const P=CAMP.P,a=CAMP.alcanzables().find(a=>a.n.t!=='jefe').n;a.t='combate';delete a.jo;delete a.dm;P.rac=9;const s=CAMP.sold('Walt Grady','granadero','E');P.plantel.push(s);P.van=[s.id,...P.van].slice(0,5);CAMP.pintar();CAMP.irA(a.id)})()&&0");await hasta("CAMP.fase==='informe'")
        i=await ev("CAMP.P.plantel.find(s=>s.nom==='Walt Grady').id")
        for vp in ((1280,720),(844,390)):
            await g.set_viewport_size(dict(width=vp[0],height=vp[1]));await w(600);el=await g.query_selector(f'.ft.u[data-i="{i}"]')
            if el:await el.click(button='right')
            await w(700);t=await ev("document.querySelector('#camp').innerText");chk('lobos' in t and '???' in t and 'Curtido' not in t,f'su carta: los lobos y la habilidad en «???» ({vp[0]}×{vp[1]})');await g.screenshot(path=f'/tmp/nata-{vp[0]}.png');await ev("(document.querySelector('.insX')||document.body).click()");await w(300)
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
