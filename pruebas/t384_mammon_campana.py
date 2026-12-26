# t384 · v0.99.89 · MAMMON NUEVO EN LA CAMPAÑA + sus 2 frases («¿Qué es esto?» y se ríe; «Tú tienes dos manos. Yo tengo ocho.»). Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,str(x)[:700])
PREP="(async()=>{const P=CAMP.P;P.plantel.forEach(s=>{s.hpMax=60;s.hp=60});const n=P.mapa.N.find(x=>x.t==='jefe');await CAMP.prepararPelea(n,'jefe',false);const inf=document.getElementById('camp').innerHTML;await CAMP.empezar();const C=CAMP.C,z=C.grupos.flat().find(q=>q.jefe);window.Z=z;return {nv:C.mamNv||0,max:z.max,hp:z.hp,fase:z.fase||0,atq:z.atq,x:z.x[0],inf}})()"
LOG="window.VZ=[];const P0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){VZ.push(decodeURIComponent((this.currentSrc||this.src).split('/').pop()));return P0.apply(this,arguments)};"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){};"+LOG)
        pg=await ctx.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
        async def abre(u=''):
            await pg.goto('http://localhost:8766/index.html'+u,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400);await ev("CAMP.T.dados=0;CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva()")
        await abre();r=await ev(PREP);chk('en la campaña sale el Mammon nuevo, con 90 de vida y en la parte 1',r['nv']==1 and r['hp']==90 and r['fase']==1 and 'En 3 partes' in r['x'],{k:r[k] for k in r if k!='inf'})
        chk('el informe antes de pelear ya explica las 3 partes nuevas','8 brazos' in r['inf'] and 'pone precio' not in r['inf'].lower(),r['inf'][:300])
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P;C.quien=C.mesa[0];await CAMP.golpe(Z,99,'bala');C.quien=null;const a=Z.hp,m0=P.mazo.length;await CAMP.finRonda();const o={a,f:Z.fase,orb:C.orb&&C.orb.L.length,r:C.ronda};C.quien=C.mesa.find(u=>u.s.hp>0);await CAMP.golpe(Z,5,'bala');o.pierde=m0-P.mazo.length;for(let i=0;i<4&&C.orb;i++)await CAMP.golpe(Z,1,'bala');o.pierde2=m0-P.mazo.length;await CAMP.golpe(Z,99,'bala');C.quien=null;o.h=Z.hp;await CAMP.finRonda();o.f3=Z.fase;o.precio=C.precio||null;o.jaula=(C.jaula||[]).length;return o})()")
        chk('en la campaña pasa a 2/3 y te roba 3 cartas',r['a']==60 and r['f']==2 and r['orb']==3,r);chk('en la campaña pierdes para siempre solo la primera carta que rompes',r['pierde']==1 and r['pierde2']==1,r)
        chk('pasa a 3/3 y ya no usa la jaula ni el precio de antes',r['h']==30 and r['f3']==3 and not r['precio'] and r['jaula']==0,r)
        r=await ev("(async()=>{const C=CAMP.C;C.quien=C.mesa.find(u=>u.s.hp>0);Z.hp=1;await CAMP.golpe(Z,50,'bala');await CAMP.reviso();return {hp:Z.hp,fin:CAMP.P.fin||'',f:CAMP.fase}})()");chk('al caer sigue la campaña como siempre',r['hp']<=0 and r['f']!='pelea',r)
        await abre();await ev("CAMP.T.mamCamp=0");r=await ev(PREP);chk('con la perilla apagada regresa el de antes',r['nv']==0 and 'en 3 fases' in r['x'],r['x'][:80])
        # frases, sin turbo, en el campo de pruebas
        A="(async d=>{CAMP.turbo=false;CAMP.arena();Object.assign(CAMP.ARN.cfg,{tab:'jefes',desde:d,foe:{t:'jefe',m:1,nv:1,n:'Mammon'}});CAMP.T.mamCamp=1;VZ.length=0;CAMP.pintar();document.querySelector('[data-a=arVa]').click()})"
        await abre()
        for d,frase in ((2,'¿Qué es esto?'),(3,'Yo tengo ocho')):
            await ev(A+f"({d})");await pg.wait_for_function("VZ.some(x=>x.includes('burla'))",timeout=60000);v=await ev("[VZ.filter(x=>x.includes('burla')),CAMP.C.dice]")
            chk(f'parte {d}: dice su frase con voz y subtítulo','burla' in v[0][0] and frase in (v[1] or ''),v)
            await pg.wait_for_function("CAMP.C&&!CAMP.C.turnoZ&&!CAMP.ocupado",timeout=60000);n=await ev("VZ.filter(x=>x.includes('hurtador-pelea')&&!x.includes('t=0.05')).length");chk(f'parte {d}: nada encima de esa voz al empezar la ronda',n==0,await ev("VZ"))
            await pg.wait_for_timeout(500);await ev("CAMP.turbo=true;CAMP.C&&CAMP.arFin(0,1)")
        chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
