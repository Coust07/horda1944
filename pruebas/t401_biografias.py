# 23-dic (v0.99.112) · 100 biografías: nombre completo, edad, oficio e historia en su carta; en la placa, edad y oficio sin la historia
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
        r=await ev("[BIOS.length,new Set(BIOS.map(b=>b.n.split(' ').pop())).size,BIOS.filter(b=>!FRASES[b.k]||!FRASES[b.k][b.sx]||!(b.e>=18&&b.e<=38)||!b.o[1]||!b.h[1]).map(b=>b.n)]");chk(r==[100,100,[]],'100 personas, apellidos distintos, todo en los dos idiomas '+str(r))
        r=await ev("(()=>{const n=[];for(let i=0;i<100;i++)n.push(CAMP.recluta([['E',1]]).nom);return [new Set(n).size,n.slice(0,4)]})()");chk(r[0]>=90,'100 reclutas seguidos y casi nadie se repite (el que falta no le queda a la clase que tocó) '+str(r))
        r=await ev("CAMP.P.plantel.map(s=>[s.nom,s.sx,CAMP.bioLin(s),CAMP.perNom(s)])");print(json.dumps(r,ensure_ascii=False));chk(all(x[1]=='h' for x in r) and all(x[2] for x in r),'los iniciales traen la suya y son hombres, como sus voces de la fogata')
        r=await ev("(()=>{const P=CAMP.P,o=[];for(const n of ['Rosie Callahan','Earl Hutchins','Penny Whitfield']){const s=CAMP.sold(n,'granadero','E');P.plantel.push(s);o.push([s.sx,CAMP.edadDe(s),CAMP.frTem(s),CAMP.perNom(s),/ret\\/.*-(h|m)\\d/.exec(s.rt)[1]])}return o})()");chk(r==[['m',24,'bravo','Brava','m'],['h',35,'frio','Frío','h'],['m',19,'nervioso','Nerviosa','m']],'retrato, edad y personalidad salen de su biografía '+str(r))
        r=await ev("(()=>{const s=CAMP.P.plantel.find(s=>s.nom==='Earl Hutchins');s.nom='Tanner';delete s.edad;const b=CAMP.bioDe(s);const o=[!!b,CAMP.bioDe(s)===b,b.sx];s.nom='Earl Hutchins';delete s.bi;return o})()");chk(r==[True,True,'h'],'a los de una partida vieja les toca una y se les queda')
        await ev("""(()=>{const s=CAMP.P.plantel.find(s=>s.nom==='Penny Whitfield');s.caido=1;s.hp=0;s.cayoDia=4;s.pel=3;s.cayoPor='Caminante';const q=CAMP.sold('Connie Marlow','ametrallador','D');q.caido=1;q.hp=0;q.cayoDia=5;q.pel=6;q.cayoPor='Caminante';CAMP.P.plantel.push(q);(document.querySelector('.ya')||{click(){}}).click();0})()""");await w(600);await ev("HORDA.irLugar(-1)&&0");await w(1800)
        await ev("document.querySelectorAll('.cPl')[1].click()");await w(900);await ev("document.querySelector('.cPlG').click()");await w(1500);t=await ev("[...document.querySelectorAll('.cPlB p')].map(p=>p.innerText.replace(/\\s+/g,' ')).join(' | ')");chk('25' in t and 'TORNERA' in t.upper() and 'Taladro' not in t,'la placa del caído: edad y oficio, sin la historia · '+t);await g.screenshot(path='/tmp/bio-placa.png');await ev("document.querySelector('.cHomV').click()");await w(500);await ev("HORDA.irLugar(1)&&0");await w(1500)
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.P.dia=3;CAMP.abrir();CAMP.salir();0");await w(900)
        await ev("""(()=>{const P=CAMP.P,a=CAMP.alcanzables().find(a=>a.n.t!=='jefe').n;a.t='combate';delete a.jo;delete a.dm;P.rac=9;const s=P.plantel.find(s=>s.nom==='Rosie Callahan');P.van=[s.id,...P.van.filter(i=>i!==s.id)].slice(0,5);CAMP.pintar();CAMP.irA(a.id)})()&&0""");await hasta("CAMP.fase==='informe'")
        i=await ev("CAMP.P.plantel.find(s=>s.nom==='Rosie Callahan').id")
        for vp in ((1280,720),(844,390)):
            await g.set_viewport_size(dict(width=vp[0],height=vp[1]));await w(600)
            el=await g.query_selector(f'.ft.u[data-i="{i}"]')
            if el:await el.click(button='right')
            await w(700);t=await ev("document.querySelector('#camp').innerText");chk('Remachadora de aviones' in t and 'mil trescientos al día' in t and 'Brava' in t,f'su carta dice quién es ({vp[0]}×{vp[1]})');await g.screenshot(path=f'/tmp/bio-{vp[0]}.png')
            await ev("(document.querySelector('.insX')||document.body).click()");await w(300)
        await g.set_viewport_size(dict(width=1280,height=720))
        chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
