# t383 · v0.99.88 · la Entidad: sonidos propios (ni un gruñido de zombi) y carta que se mueve. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,str(x)[:500])
A="document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.arena();Object.assign(CAMP.ARN.cfg,{desde:1,tab:'jefes',foe:%s});CAMP.pintar();document.querySelector('[data-a=arVa]').click()"
L="CAMP.C&&!CAMP.C.turnoZ&&!CAMP.ocupado&&CAMP.C.ronda=="
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for movil in (0,1):
            c=await b.new_context(viewport=dict(width=844,height=390) if movil else dict(width=1280,height=720),has_touch=bool(movil),is_mobile=bool(movil));pg=await c.new_page();E=[];M=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]));pg.on('response',lambda r:M.append(r.url) if r.status>=400 else None);t='cel: ' if movil else 'compu: '
            await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await pg.mouse.click(5,5);await pg.evaluate("window._sfxLog=[]")
            await pg.evaluate(A%"{t:'jefe',m:5,n:'La Entidad'}");await pg.wait_for_function(L+'1',timeout=60000);await pg.wait_for_timeout(2500)
            r=await pg.evaluate("(()=>{const z=CAMP.vivos().find(z=>z.jefe),e=document.querySelector('.ft.z[data-id=\"'+z.id+'\"]'),g=getComputedStyle(e);return {im:g.backgroundImage,an:g.animationName,k:[...e.querySelectorAll('.entG i')].map(i=>getComputedStyle(i).animationName),v:getComputedStyle(e.querySelector('.entG')).display,img:z.img}})()")
            chk(t+'usa la ilustración viva',('z-entidad-viva.webp' in r['im']) and r['img']=='z-entidad.jpg',r);chk(t+'trae el glitch de su carta original',r['an']=='entSaltoC' and r['k']==['entAC','entBC','entCC'] and r['v']!='none',r)
            chk(t+'aparece con su sonido',await pg.evaluate("_sfxLog.includes('z-ent-aparece')&&!_sfxLog.includes('z-entidad-aparece')"))
            q=await pg.evaluate("(async()=>{_sfxLog.length=0;const z=CAMP.vivos().find(z=>z.jefe);CAMP.C.quien=CAMP.C.mesa[0];await CAMP.golpe(z,6,'bala');CAMP.C.quien=null;return _sfxLog.slice()})()")
            chk(t+'al pegarle ya no suena a zombi','z-ent-herido' in q and not any(x.startswith('z-herido') or x.startswith('zv-') for x in q),q)
            q=await pg.evaluate("(()=>{const e=()=>document.querySelector('.ft.z.jefe').getAnimations({subtree:false}).find(a=>a.animationName==='entFlo'),f=a=>getComputedStyle(document.querySelector('.ft.z.jefe')).translate;const t=()=>{const q=document.querySelector('.ft.z.jefe').getAnimations({subtree:false})[0],m=q.effect.getComputedTiming(),d=m.duration;return [((((q.currentTime-m.delay)%d)+d)%d),d,performance.now()]};const a=t();CAMP.pintar();const b=t(),x=Math.abs(((b[0]-a[0]-(b[2]-a[2]))%a[1]+a[1])%a[1]);return [Math.min(x,a[1]-x),a,b]})()")
            chk(t+'al repintar el glitch sigue donde iba',q[0]<120,q);print(t,q)
            await pg.evaluate("CAMP.P.plantel.forEach(s=>s.hp=s.hpMax=90);_sfxLog.length=0;document.querySelector('[data-a=fin]').click()");
            for i in range(45):
                await pg.wait_for_timeout(700);await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#camp button')].find(b=>/^(LISTO|DONE)/.test(b.textContent));if(b)b.click()})()")
                if await pg.evaluate("!!("+L+"2)"):break
            else:chk(t+'llega a la ronda 2',0,await pg.evaluate("[CAMP.C&&CAMP.C.ronda,CAMP.C&&CAMP.C.turnoZ,CAMP.ocupado,CAMP.fase]"));await pg.screenshot(path='/tmp/ent/atora.png')
            await pg.wait_for_timeout(1500);q=await pg.evaluate("[_sfxLog.slice(),CAMP.vivos().some(z=>z.eco),document.querySelectorAll('.ft.z.entV').length]")
            chk(t+'ataca y deja su Eco con sus sonidos','z-ent-ataca' in q[0] and 'z-ent-eco' in q[0] and q[1] and q[2]==2,q)
            chk(t+'sin errores ni archivos perdidos',not E and not [x for x in M if 'z-ent-' in x],[E,[x for x in M if 'z-ent-' in x]])
            if not movil:
                await pg.reload(wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await pg.evaluate("window._sfxLog=[]");await pg.evaluate(A%"{t:'jefe',m:4,n:'Legión'}");await pg.wait_for_function(L+'1',timeout=60000)
                chk('los otros jefes no cambian',await pg.evaluate("_sfxLog.includes('z-espejo-aparece')&&!document.querySelector('.entV')"))
            await c.close()
        await b.close();print(len(OK),'OK',len(MAL),'MAL')
asyncio.run(main())
