# v0.99.159 · LO DE LA CAMPAÑA (26-dic, de 02:23 a 03:13):
#   · Los pactos encuentran cartas de dados, las marcan con ✠ y llegan así a la pelea. El Botín de guerra da una carta más. De dónde salen las generales de jefe.
#   · «estas armas se ponen solas, ¿no?» … «sí, haz eso automático»: al comprar o encontrar un arma se la pone el de su familia al que más le sube.
#   · «ahí debería de haber una opción para mandarlos a la enfermería» … «dale»: botón ENFERMERÍA bajo el herido; sana el doble; caben 2 (3 con el Camillero en rango C).
#   · «esa placa está enorme, tiene que hacerse más chica en el cómic»: la placa en blanco de la última viñeta de la hoja 1, a la mitad.
import asyncio,json,os,re,sys
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
M='/home/claude/mazo/'
URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8766/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1400,height=820));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:400]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL,wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]')
        if await hasta("CAMP.PARTE===1",7000):await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]')
        await w(350);await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;CAMP.P.cm=CAMP.P.cm||{};CAMP.P.cm.h1=1;CAMP.P.cm.nueva=0;0");await w(400)
        v=await ev("document.body.innerText.match(/v0\\.99\\.(\\d+)/)?.[1]");chk('la versión es 0.99.159 o más',v and int(v)>=159,v)
        # ============ 1. LA ENFERMERÍA ============
        await ev("CAMP.abrirEscena('pel')");await w(800)
        Q="(()=>({bot:[...document.querySelectorAll('#camp .bkEnf')].map(b=>[b.textContent,b.disabled,b.closest('.bkS').querySelector('.bkSn').textContent]),cnt:[...document.querySelectorAll('#camp .bkCnt')].map(e=>e.textContent),pista:[...document.querySelectorAll('#camp .bkPista')].map(e=>e.textContent),enf:(CAMP.P.enf||[]).slice(),van:CAMP.P.van.slice(),sello:[...document.querySelectorAll('#camp .bkS')].map(e=>e.querySelector('.bkSn').textContent+':'+(e.querySelector('.bkSe')||{}).textContent)}))()"
        r=await ev(Q);chk('con todos sanos no hay botón de enfermería, pero sí su cupo: 0 de 2',r['bot']==[] and 'Enfermería 0/2' in r['cnt'],r)
        nom=await ev("(()=>{const P=CAMP.P,L=P.plantel.filter(s=>s.cl!=='camillero');L[1].hp=1;L[2].hp=1;L[3].hp=Math.max(1,L[3].hpMax-1);CAMP.pintar();return L.slice(1,4).map(s=>[s.id,s.hpMax])})()");await w(300)
        r=await ev(Q);chk('bajo cada soldado herido sale el botón ENFERMERÍA, y un letrero dice para qué sirve',len(r['bot'])==3 and all(x[0]=='ENFERMERÍA' and not x[1] for x in r['bot']) and any('enfermería' in t for t in r['pista']),r)
        B=await g.query_selector_all('#camp .bkEnf');await B[0].click();await w(250);B=await g.query_selector_all('#camp .bkEnf:not(.on)');await B[0].click();await w(250)
        r=await ev(Q);chk('mandas a dos: ya no salen, su sello dice ENFERMERÍA, el cupo va 2 de 2 y al tercero ya no le deja',r['enf']==[nom[0][0],nom[1][0]] and not any(i in r['van'] for i in r['enf']) and sum(1 for x in r['sello'] if x.endswith('ENFERMERÍA'))==2 and 'Enfermería 2/2' in r['cnt'] and [x[0] for x in r['bot']]==['SACARLO','SACARLO','ENFERMERÍA'] and r['bot'][2][1] is True,r)
        await ev("document.querySelectorAll('#camp .bkS')[2].click()");await w(250);r2=await ev(Q)
        chk('tocar al que está en la enfermería lo saca (se queda en la puerta, sin salir)',len(r2['enf'])==1 and nom[1][0] not in r2['van'],r2)
        await ev("document.querySelectorAll('#camp .bkEnf:not(.on)')[0].click()");await w(250)
        h0=await ev("CAMP.P.plantel.map(s=>[s.id,s.hp,s.hpMax])");e0=await ev("CAMP.P.enf.slice()")
        await ev("CAMP.descansar()");await w(1400);h1=await ev("CAMP.P.plantel.map(s=>[s.id,s.hp,s.hpMax])");nota=await ev("(CAMP.P.nota||[]).map(n=>n.replace(/<[^>]+>/g,''))");e1=await ev("CAMP.P.enf.slice()")
        d={a[0]:(b[1]-a[1],a[2]-a[1]) for a,b in zip(h0,h1)}
        chk('esa noche los de la enfermería sanan el doble (8 en vez de 4) y el parte lo dice',all(d[i][0]==min(8,d[i][1]) for i in e0) and d[nom[2][0]][0]==min(4,d[nom[2][0]][1]) and any(n.startswith('Enfermería:') for n in nota),[d,e0,nota])
        chk('el que amanece completo sale solo de la enfermería',e1==[i for i in e0 if d[i][0]<d[i][1]],[e0,e1,d])
        r=await ev("(()=>{const P=CAMP.P,c=P.plantel.find(s=>s.cl==='camillero'),o={};const rg=c.rg;c.rg='C';o.c=CAMP.enfCabe();c.rg=rg;c.caido=1;o.sin=CAMP.enfCabe();c.caido=0;o.con=CAMP.enfCabe();return o})()")
        chk('caben 2; con el Camillero en rango C, 3; sin camillero no hay enfermería',r=={'c':3,'sin':0,'con':2},r)
        # ============ 2. LAS ARMAS SE PONEN SOLAS ============
        await ev("(()=>{const P=CAMP.P;P.rac=60;P.tienda=null;CAMP.surtir();const F=[...new Set(P.plantel.filter(s=>!s.caido&&DD_FCL[s.cl]).map(s=>DD_FCL[s.cl]))];P.tienda.w.forEach((w,i)=>{w.fam=F[i%F.length];w.rg='E';w.tp=3;w.rar=i?'rar':'poc'});CAMP.abrirSala('tienda')})()");await w(900)
        r=await ev("(()=>{const P=CAMP.P,Tn=P.tienda;return {w:Tn.w.map(w=>[w.fam,CAMP.wpBono(w),w.id]),tx:[...document.querySelectorAll('#camp .wpT .opB')].map(b=>b.querySelector('span').textContent),s:P.plantel.map(s=>{const w=CAMP.wpDe(s);return [s.id,w?CAMP.wpBono(w):null]})}})()")
        chk('el Intendente dice quién se pondrá el arma al comprarla',len(r['tx'])==2 and all(('se la pone al comprarla' in t) or ('ya trae una igual o mejor' in t) or ('todavía nadie' in t) or ('no traes a nadie' in t) for t in r['tx']),r['tx'])
        for i in range(2):
            B=await g.query_selector_all('#camp .wpT .opB')
            if await B[i].is_enabled():await B[i].click();await w(450)
        r2=await ev("(()=>{const P=CAMP.P,Tn=P.tienda;return {armero:CAMP.wpArm().map(w=>w.id),tx:[...document.querySelectorAll('#camp .wpT .opB')].map(b=>b.querySelector('span').textContent),trae:Tn.w.map(w=>{const s=CAMP.wpTrae(w);return s?[s.id,CAMP.wpBono(CAMP.wpDe(s))]:null}),ya:Tn.wya}})()")
        ok=all((t and t[1]==w[1]) or ('se la pone' not in x) for w,t,x in zip(r['w'],r2['trae'],r['tx']))
        chk('al comprarla se la pone sola el soldado de su familia (ya trae ese bono de daño), no se queda en el armero, y el Intendente dice quién la trae',ok and any(t for t in r2['trae']) and all((not t) or (w[2] not in r2['armero']) for w,t in zip(r['w'],r2['trae'])) and any('ya la trae' in t for t in r2['tx']),[r['w'],r2])
        r=await ev("""(()=>{const P=CAMP.P,o={};const s=P.plantel.find(q=>q.wp&&q.wp.id!=null);if(!s)return {sin:1};const w=s.wp;
 // una peor que tú le das a mano se respeta; la mejor regresa al armero y ya no se le cambia sola
 const peor={id:9001,fam:w.fam,rg:'E',tp:1,rar:'com',q:[]};CAMP.wpArm().push(peor);o.dar=CAMP.wpDar(s.id,9001);s.wpFijo=9001;o.auto=CAMP.wpAuto().length;o.trae=s.wp.id;o.arm=CAMP.wpArm().some(x=>x.id===w.id);s.wpFijo=0;o.auto2=CAMP.wpAuto().length;o.trae2=s.wp.id===w.id;return o})()""")
        chk('la que tú das a mano se respeta: no se la cambia sola; si le quitas eso, vuelve a ponerse la mejor',r.get('dar') and r['auto']==0 and r['trae']==9001 and r['arm'] and r['auto2']==1 and r['trae2'],r)
        chk('el arma encontrada con un élite o un jefe oculto también se pone sola al terminar la pelea, y el parte lo dice',"C=null;wpAuto();P.premio=R" in open(M+'campana.js',encoding='utf8').read() and 'Se la puso' in open(M+'campana.js',encoding='utf8').read())
        await ev("(document.querySelector('#camp [data-a=tX]')||{click(){}}).click()");await w(400)
        # ============ 3. LOS PACTOS EN LA CAMPAÑA ============
        await ev("CAMP.abrir();CAMP.salirMapa()");await w(1300)
        R={}
        for dem,pac in [('mammon','hambrienta'),('notario','sinnombre'),('abaddon','ceniza')]:
            await ev(f"CAMP.T.pactos=1;CAMP.pacOfrece('{pac}','{dem}');CAMP.pintar()");await w(500)
            r=await ev("(()=>{const m=CAMP.modal,B=[...document.querySelectorAll('#camp .cModal .bot3 .opB')].map(b=>b.querySelector('b').textContent);return {pac:m&&m.pac,B,x:(m&&m.x||'').replace(/<[^>]+>/g,' '),of:CAMP.P.pacOf&&CAMP.P.pacOf.is.map(i=>CAMP.P.mazo[i])}})()")
            R[pac]=r
            if r['B']:await g.click('#camp .cModal .bot3 .opB');await w(400)
            await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(250)
        sirve=[await ev(f"{json.dumps(R[p]['of'])}.every(k=>CAMP.pacOk(k,'{p}'))") for p in R]
        chk('los pactos ya encuentran cartas de dados: cada demonio ofrece hasta 3 cartas tuyas que le sirven (antes decía «No tienes ninguna carta que le sirva»)',all(1<=len(R[p]['B'])<=3 and R[p]['pac'] for p in R) and all(sirve),{p:R[p]['B'] for p in R})
        chk('lo que ofrece está dicho con dados',('la mitad más de dados' in R['hambrienta']['x']) and ('se vuelve RÁPIDA' in R['sinnombre']['x']) and ('+1d6 a cada enemigo' in R['ceniza']['x']) and 'Mando' not in R['sinnombre']['x'],[R[p]['x'][:200] for p in R])
        r=await ev("""(()=>{const P=CAMP.P,L=P.mazo.filter(k=>/\\+pac_/.test(k)),o={L,n:CAMP.pacN()};o.c=L.map(k=>{const c=CAMP.CARTAS[k];return [c.n[0],c.pac,c.dd,c.x[0]]});
 const U=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(Boolean).map(s=>CAMP.ddSold(s)).filter(Boolean);o.bar=Object.keys(CAMP.ddBaraja(U)).filter(k=>k.includes('~'));
 const h=L.find(k=>/hambrienta/.test(k));o.h=h&&[DD_CARTAS[CAMP.CARTAS[h].dd].d,CAMP.CARTAS[h].x[0].split('.')[0]];const sn=L.find(k=>/sinnombre/.test(k));o.sn=sn&&CAMP.CARTAS[sn].x[0].split('.')[0];
 o.tiene=L.map(k=>CAMP.ddTiene(CAMP.CARTAS[k].dd));o.pozo=L.map(k=>{const d=CAMP.CARTAS[k].dd;return DD_TOPE(DD_CARTAS[d])===1?CAMP.ddPozo('BTMJX').includes('d_'+d):null});return o})()""")
        chk('la carta escogida queda en tu baraja con su pacto (✠) y así llega a la pelea; llevas 3 pactos',len(r['L'])==3 and r['n']==3 and all(x[0].endswith(' ✠') and x[1] for x in r['c']) and len(r['bar'])>=1 and all('~' in k for k in r['bar']),r)
        chk('la carta dice lo que el pacto le cambió: los dados de la Hambrienta ya van aumentados y la de Sin nombre dice Rápida',r['h'] and re.search(r'\d+d\d+',r['h'][1]) and r['h'][0] not in r['h'][1] and (r['sn'] or '').startswith('Rápida'),[r['h'],r['sn']])
        chk('la carta con pacto cuenta como que ya la tienes (no te ofrecen otra copia de una carta de familia)',all(r['tiene']) and not any(x for x in r['pozo'] if x),[r['tiene'],r['pozo']])
        await ev("CAMP.pacOfrece('eco','legion');CAMP.pintar()");await w(400);r=await ev("(CAMP.modal&&CAMP.modal.x||'').replace(/<[^>]+>/g,' ')")
        chk('con 3 pactos ya no cabe otro',"Ya cargas 3 pactos" in r,r[-120:]);await ev("(document.querySelector('#camp .cModal [data-a=okm]')||{click(){}}).click()");await w(250)
        # ============ 4. EL BOTÍN DE GUERRA Y LAS DE JEFE ============
        n0=await ev("CAMP.P.mazo.length")
        await ev("(()=>{const P=CAMP.P;P.botinX=1;P.premio={rac:2,tipo:'combate',nuevos:[],caidos:[]};P.fuera=true;CAMP.abrir()})()");await w(700)
        for _ in range(4):
            if await ev("!!(CAMP.modal&&CAMP.modal.cartas)"):break
            await ev("(document.querySelector('#camp [data-a=sigue]')||{click(){}}).click()");await w(450)
        r=await ev("(()=>{const m=CAMP.modal;return m&&{t:m.t,n:(m.cartas||[]).length,ok:(m.cartas||[]).every(k=>CAMP.CARTAS[k]&&CAMP.CARTAS[k].t==='dado'),f:CAMP.fase,x:CAMP.P.botinX}})()")
        chk('Botín de guerra: al salir del premio te ofrece una carta más (3 para escoger)',bool(r) and r['t']=='BOTÍN DE GUERRA' and r['n']==3 and r['ok'] and r['x']==0,r)
        if r:await g.click('#camp .cModal .bot3.opCs [data-a=toma]');await w(400)
        chk('la carta escogida entra a tu baraja',await ev("CAMP.P.mazo.length")==n0+1 and not await ev("!!CAMP.modal"),[n0,await ev("CAMP.P.mazo.length")])
        r=await ev("""(()=>{const P=CAMP.P,o={};o.J=CAMP.ddJefeF();o.gen=o.J.filter(k=>!DD_CARTAS[k.slice(2)].de).sort();P.mazo.push('d_espejo');o.gen2=CAMP.ddJefeF().filter(k=>!DD_CARTAS[k.slice(2)].de).sort();P.mazo.pop();return o})()""")
        chk('el jefe oculto puede dejar las generales de jefe (Ojo de Abaddon, Reloj de Azazel, Espejo de Legión y La puerta entreabierta), menos la que ya tienes; la Garra sigue siendo de Mammon y el Naipe, del Payaso',r['gen']==['d_espejo','d_ojoab','d_puertae','d_relojaz'] and r['gen2']==['d_ojoab','d_puertae','d_relojaz'],r)
        s=open(M+'campana.js',encoding='utf8').read()
        chk('El Payaso suelta el Naipe del Payaso, y el Eco cobra su infección al ganar',"C.jo==='payaso'&&T.dados&&CARTAS.d_payaso&&!ddTiene('payaso')" in s and "if(r.eco&&C)C.ecoUso=1" in s)
        # ============ 5. LA PLACA DEL CÓMIC ============
        h=open(M+'comic-mapa1/index.html',encoding='utf8').read();m=re.search(r'\{"id": "blanca", "src": "s4-placa\.webp", "l": ([\d.]+), "t": ([\d.]+), "w": ([\d.]+), "h": ([\d.]+)',h)
        chk('la placa en blanco de la última viñeta de la hoja 1 mide la mitad (7.5 % del ancho; era 15 %) y sigue cayendo en el mismo lugar de la cobija',bool(m) and float(m.group(3))==7.5 and float(m.group(4))==14.75 and abs(float(m.group(1))+.75*7.5-74.25)<.3 and abs(float(m.group(2))+.8*14.75-85.6)<.3,m and m.groups())
        from PIL import Image,ImageChops
        a=Image.open(M+'comic-mapa1/s4-fin.jpg').convert('L');o=M+'_originales/comic-mapa1-26dic/s4-fin.jpg'
        if os.path.exists(o):
            d=ImageChops.difference(a,Image.open(o).convert('L')).point(lambda v:255 if v>45 else 0).getbbox()
            chk('la foto de esa viñeta en la hoja de papel se rehízo: solo cambia la zona de la placa',d is not None and d[0]>900 and d[1]>500 and (d[2]-d[0])<420 and (d[3]-d[1])<330,d)
        chk('sin errores de la página',E==[],E[:4])
        print(f'\nTOTAL {OK} bien, {MAL} mal');await b.close()
asyncio.run(main())
