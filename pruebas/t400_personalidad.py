# 23-dic (v0.99.111) · Voces de las frases de combate y la personalidad en la bio
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F4=[];g.on('response',lambda r:r.status>=400 and 'fr-' in r.url and F4.append(r.url));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        r=await ev("(()=>{const o={n:0,sin:[],mal:[]};for(const k in FRASES)for(const x of ['h','m']){if(!FRASES[k][x])continue;for(const q of ['d','m'])CAMP.frLista(k,x,q).forEach((l,i)=>{o.n++;if(!l.tm)o.sin.push(k+x+q+i);else if(l.tm[1]-l.tm[0]<.25||l.tm[1]-l.tm[0]>6.5)o.mal.push(k+x+q+i)})}return o})()");chk(r['n']==364 and not r['sin'] and not r['mal'],'las 364 frases traen su voz '+json.dumps(r))
        r=await ev("(async()=>{const o=[];for(const a in FRASES_T){const u=new Audio('voz/fr-'+a+'.mp3');await new Promise(r=>{u.onloadedmetadata=r;u.onerror=r;u.load()});const f=FRASES_T[a].m.slice(-1)[0][1];if(!(u.duration>=f-.1))o.push([a,u.duration,f])}return [Object.keys(FRASES_T).length,o]})()");chk(r==[14,[]],'los 14 archivos existen y alcanzan su última frase '+str(r))
        await ev("(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await hasta("CAMP.PARTE===1");await g.click('[data-a=parteOk]');await w(300)
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.T.rama=0;CAMP.T.brillo=0;CAMP.T.cm1=0;CAMP.P.cm={h1:1};CAMP.P.dia=3;CAMP.abrir();CAMP.salir();0");await w(900)
        r=await ev("CAMP.P.plantel.map(s=>[s.nom,CAMP.perNom(s)])");d=dict(r);chk(d['Thomas Miller']=='Entusiasta' and d['El Viejo']=='Protector' and d['Luján']=='Devoto','cada soldado sabe la suya '+str(r))
        await ev("""(()=>{const P=CAMP.P,a=CAMP.alcanzables().find(a=>a.n.t!=='jefe').n;a.t='combate';delete a.jo;delete a.dm;P.rac=9;CAMP.pintar();CAMP.irA(a.id)})()&&0""");await hasta("CAMP.fase==='informe'")
        await w(500);await ev("CAMP.zoomEn?0:0");txt=''
        s=await g.query_selector('.ft.u[data-a=sold],.ft.u[data-a=frm]')
        if s:
            await s.click(button='right');await w(700);txt=await ev("document.querySelector('#camp').innerText");await g.screenshot(path='/tmp/bio.png');await g.keyboard.press('Escape');await w(200);await ev("(document.querySelector('.insX')||document.querySelector('[data-a=zoomx]')||{click(){}}).click()")
        chk('ersonalidad:' in txt or 'PERSONALIDAD:' in txt.upper(),'la bio la dice al tocar su carta')
        # rescatado
        r=await ev("(()=>{const s=CAMP.P.plantel[1];return CAMP.perTxt(Object.assign({},s,{ini:0,sx:'m',id:'zz9',nom:'Ruth Adler'}))})()");chk(any(x in r for x in ('Brava','Burlona','Fría','Nerviosa','Devota','Presumida')),'a una soldada se le dice en femenino '+r[:80])
        await hasta("CAMP.fase==='informe'",2000);await ev("CAMP.empezar()&&0");await hasta("CAMP.fase==='pelea'&&CAMP.vivos().length>0");await w(3500);await hasta("HORDA.vozLibre()&&!document.querySelector('#cGlobo.on')")
        await ev("Object.assign(CAMP.T,{frD:1,frM:1,frGap:0});CAMP.C.frR=0;CAMP.FR.t=-1e9;CAMP.FR.s=null;window.VT=[];{const v=HORDA.vozTramo;HORDA.vozTramo=function(...a){window.VT.push(a);return v.apply(this,a)}};0")
        r=await ev("(()=>{const u=CAMP.C.mesa.find(u=>!u.pancho&&u.s.hp>0);return [CAMP.frDice(u,'m',{}),CAMP.FR.voz,window.VT]})()");chk(r[0] and r[1] and r[1]==r[2][0][0],'al hablar suena su voz, la misma frase del globo '+str(r))
        await w(500);chk(await ev("!HORDA.vozLibre()"),'y cuenta como voz: nadie más le habla encima')
        t=await ev("CAMP.C.frR=0,CAMP.FR.t=-1e9,CAMP.FR.s=null,CAMP.frDice(CAMP.C.mesa.find(u=>!u.pancho&&u.s.hp>0),'d')");chk(t is False,'con una voz sonando, no habla otro')
        chk(not F4,'no falta ningún archivo '+str(F4[:3]));chk(not E,'sin errores '+str(E[:3]));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
