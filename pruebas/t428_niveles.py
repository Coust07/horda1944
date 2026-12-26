# v0.99.148 · NIVELES DEL SOLDADO (Raúl, 25-dic: «subida de nivel de sangre, ataque base, AC etc» · «el AC sí sube… va con reflejos»).
# Cada rango tiene 3 niveles; cada nivel da vida y 1 punto de atributo por turnos (DES, el fuerte, CON); la CA sale de la DES.
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:900])
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
# un soldado limpio de esa clase, rango y nivel (sin carácter ni pasivas que le muevan la vida)
MK="const mk=(cl,rg,nv)=>{const s=CAMP.sold('Prueba '+cl,cl,rg);s.hpMax=CAMP.HP[rg]+(cl==='senalero'?4:0);s.hp=s.hpMax;s.car=null;s.pr=[];s.ras=null;s.nv=nv;s.pel=5;s.inf=0;s.arma=1;return s};"
async def abre(c,url='http://localhost:8766/index.html'):
    g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await g.goto(url,wait_until='domcontentloaded');await g.wait_for_timeout(1800)
    await g.evaluate("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0;CAMP.T.elige5=0;CAMP.T.ddBotRet=0;CAMP.turbo=true;CAMP.nueva();0");await g.wait_for_timeout(300)
    return g,E
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        g,E=await abre(c);ev=g.evaluate;w=g.wait_for_timeout
        # ============ 1. la experiencia de cada escalón ============
        r=await ev("(()=>{"+MK+"const o={};for(const rg of 'EDCBAS')o[rg]=[1,2,3].map(nv=>CAMP.xpNec(mk('tirador',rg,nv)));return o})()")
        chk('la experiencia de un ascenso se parte en tres: E 33·33·34, D 50, C 73·73·74, B 100',r['E']==[33,33,34] and r['D']==[50,50,50] and r['C']==[73,73,74] and r['B']==[100,100,100],r)
        chk('en rango A son 120 por nivel y del A3 ya no se pasa con experiencia; en S son 150 y el S3 es el tope',r['A']==[120,120,0] and r['S']==[150,150,0],r)
        # ============ 2. subir de nivel y de rango ============
        r=await ev("(()=>{"+MK+"const s=mk('tirador','E',1);CAMP.P.plantel.push(s);s.xp=40;const n=[];CAMP.ascenso(s,n,false);return [s.rg,s.nv,s.xp,n.map(x=>x.slice(1).join(':'))]})()")
        chk('con 40 de experiencia un E1 sube a E2 y le sobran 7',r==['E',2,7,['nv:E2']],r)
        r=await ev("(()=>{"+MK+"const s=mk('tirador','E',1);CAMP.P.plantel.push(s);s.xp=100;const n=[],h0=s.hpMax;CAMP.ascenso(s,n,false);return [s.rg,s.nv,s.xp,s.hpMax-h0,n.map(x=>x.slice(1).join(':'))]})()")
        chk('con 100 pasa por E2 y E3 y asciende a D1: los mismos 100 de antes, y la vida del búnker sube con el rango como siempre',r[:4]==['D',1,0,1] and r[4][:3]==['nv:E2','nv:E3','rg'],r)
        r=await ev("(()=>{"+MK+"const s=mk('tirador','A',3);CAMP.P.plantel.push(s);s.xp=900;const n=[];CAMP.ascenso(s,n,false);const a=[s.rg,s.nv];CAMP.ascenso(s,n,true);return [a,[s.rg,s.nv]]})()")
        chk('un A3 no pasa a S por experiencia: solo cuando cae un jefe, y entra como S1',r==[['A',3],['S',1]],r)
        # ============ 3. lo que da cada escalón en la pelea (Tirador) ============
        r=await ev("(()=>{"+MK+"const o={pg:{},ca:{},b:{},at:{}};for(const rg of 'EDCBAS'){const L=[1,2,3].map(nv=>CAMP.ddSold(mk('tirador',rg,nv)));o.pg[rg]=L.map(h=>h.pg);o.ca[rg]=L.map(h=>h.ca);o.b[rg]=L.map(h=>h.ac[0].b);o.at[rg]=L.map(h=>h.at.join())}return o})()")
        chk('vida de un Tirador por escalón, como en el documento: E 25·26·28 … S 50·52·55',r['pg']=={'E':[25,26,28],'D':[29,30,32],'C':[33,35,36],'B':[37,39,40],'A':[41,44,47],'S':[50,52,55]},r['pg'])
        chk('la CA sale de los reflejos: 14 hasta D1, 15 desde D2, 16 desde B2 y 17 desde S2',r['ca']=={'E':[14,14,14],'D':[14,15,15],'C':[15,15,15],'B':[15,16,16],'A':[16,16,16],'S':[16,17,17]},r['ca'])
        chk('la puntería sube en escalones fijos y el nivel 1 vale lo que el rango de antes (D1 = +7 con el Springfield)',r['b']=={'E':[6,6,7],'D':[7,7,8],'C':[8,8,8],'B':[8,9,9],'A':[9,9,10],'S':[10,10,11]},r['b'])
        chk('atributos del Tirador: E1 los de la plantilla; cada nivel 1 punto por turnos (DES, SAB, CON); en S3 DES 24, CON 18 y SAB 21',r['at']['E'][0]=='10,18,13,12,15,13' and r['at']['E'][1]=='10,19,13,12,15,13' and r['at']['E'][2]=='10,19,13,12,16,13' and r['at']['D'][0]=='10,19,14,12,16,13' and r['at']['S'][2]=='10,24,18,12,21,13',r['at'])
        r=await ev("(()=>{"+MK+"const f=(cl,rg,nv)=>{const h=CAMP.ddSold(mk(cl,rg,nv));return [h.ca,h.at[0],h.at[1]]};return {g:[f('granadero','E',1),f('granadero','E',2),f('granadero','C',2),f('granadero','A',2)],z:[f('zapador','E',1),f('zapador','E',3),f('zapador','D',2),f('zapador','S',3)]}})()")
        chk('con DES impar (Granadero, 15) la CA sube antes: en E2, C2 y A2; su fuerte es FUE',r['g']==[[13,13,15],[14,13,16],[15,15,18],[16,17,20]],r['g'])
        chk('el Zapador (DES 10, fuerte FUE): CA 16 → 17 en D2 → 19 en S3, y FUE 17 → 23',r['z']==[[16,17,10],[16,18,11],[17,18,12],[19,23,16]],r['z'])
        # ============ 4. en la pelea de verdad y en la victoria ============
        await ev("(async()=>{const P=CAMP.P,k=P.plantel.find(s=>s.nom==='Kaminski');k.rg='D';k.nv=2;k.hpMax=7;k.hp=7;k.car=null;k.pr=[];k.pel=5;k.xp=45;k.inf=0;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'combate',false)})()");await w(600)
        await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        r=await ev("(()=>{const u=DADOS.D.u.find(u=>u.nom==='Kaminski');return [u.ca,u.at.join(),u.max,u.h.ac[0].b]})()")
        chk('Kaminski D2 entra a la pelea con sus números de nivel: CA 15, DES 20, 30 PG y +7',r==[15,'10,20,14,12,16,13',30,7],r)
        await ev("(()=>{const D=DADOS.D;D.z.forEach(z=>{z.hp=0});DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1500)
        await g.click('[data-a="bts"][data-i="1"]');await w(300);await g.click('[data-a="botin"]');await w(1200)
        for _ in range(3):   # si además le toca escoger pasiva de veterano, la escoge y sigue
            if not await ev("!!document.querySelector('[data-a=asc]')"):break
            await g.click('[data-a="ascsel"][data-i="0"]');await w(250);await g.click('[data-a="asc"]');await w(1000)
        t=await ev("(()=>{const e=document.querySelector('.vf-nv');return [e?e.innerText.replace(/\\s+/g,' '):'',(document.querySelector('.xpR')||{}).innerText||'',CAMP.P.plantel.find(s=>s.nom==='Kaminski').nv]})()")
        chk('al ganar junta su experiencia y sube a D3: la victoria lo dice con lo que ganó','Kaminski sube a D3' in t[0] and ('+1 de vida' in t[0] or '+2 de vida' in t[0]) and '+1 SAB (17)' in t[0] and '+1 para pegar' in t[0] and t[2]==3,t)
        chk('la barra de experiencia apunta al siguiente escalón (→ C1)','→ C1' in t[1].replace('\n',' '),t[1][:300])
        chk('sin errores de página en la partida suelta',E==[],E)
        await g.close()
        # ============ 5. el expediente del búnker ============
        g=await c.new_page();E2=[];g.on('pageerror',lambda e:E2.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(2300);await g.mouse.click(640,360);await w(900)
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1500)
        try:await g.click('[data-a=iniRec]',timeout=3000)
        except Exception:pass
        await w(800)
        for _ in range(40):
            if await ev("CAMP.PARTE===1"):
                await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]');break
            await w(150)
        await w(500);await ev("(document.querySelector('.ya')||{click(){}}).click();0");await w(700)
        await ev("(()=>{const P=CAMP.P;P.toca=null;const k=P.plantel.find(s=>s.nom==='Kaminski');k.rg='D';k.nv=2;k.hpMax=7;k.hp=7;k.car=null;k.pr=[];k.pel=5;k.xp=12;k.inf=0;const d=P.plantel.find(s=>s.nom==='Dupree');d.pel=0;d.xp=5})()")
        await ev("HORDA.irA('salaPel')");await w(1700);await g.click('[data-a="pelo"]');await w(600)
        kid=await ev("CAMP.P.plantel.find(s=>s.nom==='Kaminski').id");await g.click(f'.pxL [data-a="pxSel"][data-i="{kid}"]');await w(500)
        t=await ev("(()=>{const h=document.querySelector('.pxH');return [h.querySelector('.pxRg').innerText.replace(/\\s+/g,' '),[...h.querySelectorAll('.pxR')].map(e=>e.innerText.replace(/\\s+/g,' ')),!!h.querySelector('.pxXp u'),getComputedStyle(h.querySelector('.pxXp u')).width,h.scrollWidth<=h.clientWidth+1]})()")
        fila=lambda k:next((x for x in t[1] if x.upper().startswith(k)),'')
        chk('el expediente dice su rango y su nivel','Rango D · nivel 2' in t[0],t[0])
        chk('renglón NIVEL: D2, su experiencia contra lo que pide el siguiente escalón y su barra','D2' in fila('NIVEL') and '12 / 50 XP para D3' in fila('NIVEL') and t[2] and t[3]!='0px',[fila('NIVEL'),t[2],t[3]])
        chk('renglón EN LA PELEA: sus PG, su CA y sus seis atributos, con los que ya subieron','30 PG · CA 15' in fila('EN LA PELEA') and 'DES 20' in fila('EN LA PELEA') and 'CON 14' in fila('EN LA PELEA') and 'FUE 10' in fila('EN LA PELEA') and await ev("[...document.querySelectorAll('.pxH .pxAt b')].map(e=>e.textContent).join('|')")=='DES 20|CON 14|SAB 16',[fila('EN LA PELEA'),await ev("[...document.querySelectorAll('.pxH .pxAt b')].map(e=>e.textContent).join('|')")])
        await g.screenshot(path='/tmp/t428-kaminski.png')
        did=await ev("CAMP.P.plantel.find(s=>s.nom==='Dupree').id");await g.click(f'.pxL [data-a="pxSel"][data-i="{did}"]');await w(500)
        t2=await ev("(()=>{const h=document.querySelector('.pxH');return [h.querySelector('.pxRg').innerText.replace(/\\s+/g,' '),[...h.querySelectorAll('.pxR')].map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,40))]})()")
        chk('al recién llegado no se le conoce el rango: tampoco se le enseña el nivel','?' in t2[0] and 'nivel' not in t2[0] and not any(x.upper().startswith('NIVEL') for x in t2[1]),t2)
        await g.screenshot(path='/tmp/t428-expediente.png')
        chk('sin errores de página en el juego unido',E2==[],E2)
        await g.close()
        # ============ 6. con ?prueba se queda como antes ============
        g,E3=await abre(c,'http://localhost:8766/index.html?prueba');ev=g.evaluate
        r=await ev("(()=>{"+MK+"const s=mk('tirador','E',1);CAMP.P.plantel.push(s);s.xp=99;const n=[];CAMP.ascenso(s,n,false);const a=[s.rg,s.nv||1,CAMP.xpNec(s)];const h=CAMP.ddSold(mk('tirador','D',3));return [CAMP.T.niveles,a,h?[h.ca,h.at.join()]:null]})()")
        chk('con ?prueba los niveles se apagan: 99 de experiencia no sube a nadie y la ficha queda como la plantilla',r[0]==0 and r[1][:2]==['E',1] and r[1][2] in (0,100) and (r[2] is None or r[2]==[14,'10,18,13,12,15,13']),r)
        await b.close()
    print(f'\n{OK} ok, {MAL} mal');return MAL
import sys;sys.exit(1 if asyncio.run(main()) else 0)
