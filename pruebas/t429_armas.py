# v0.99.149 · ARMAS CON RANGO Y TIPO, ARMERO, INTENDENTE Y BOTÍN DE ÉLITE (Raúl, 25-dic: «si encuentras un arma rango C tipo 2 es porque tu soldado
# tiene que ser rango C nivel 2 para usarla»; «pueden salir con el tendero o encontrártelas»; «ve metiendo las rarezas de armas»).
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:900])
TURNO="DADOS.D&&!DADOS.D.fin&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'"
MK="const mk=(cl,rg,nv)=>{const s=CAMP.sold('Prueba '+cl,cl,rg);s.hpMax=CAMP.HP[rg];s.hp=s.hpMax;s.car=null;s.pr=[];s.ras=null;s.nv=nv;s.pel=5;s.inf=0;CAMP.P.plantel.push(s);return s},W=(fam,rg,tp,rar,q)=>({id:900+Math.floor(Math.random()*1e6),fam,rg,tp,rar:rar||'com',q:q||[]});"
PRE="const A=DADOS._;A.sim(true);await DADOS.empieza(ZZ);const D=DADOS.D,S=n=>D.u.find(u=>u.n===n);D.z.forEach(z=>{z.hp=z.max=900;z.dist=0;z.f=Object.assign({},z.f,{ras:[]})});D.u.forEach(u=>{u.hp=u.max=400});"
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
        # ============ 1. con qué arma se empieza y cuánto pega cada una ============
        r=await ev("CAMP.P.plantel.filter(s=>!CAMP.esStaff(s)).map(s=>[s.wp&&s.wp.rg+s.wp.tp+s.wp.rar,CAMP.wpBono(CAMP.wpDe(s)),CAMP.ddSold(s).ar])")
        chk('todos empiezan con el arma de su familia en Rango E · Tipo 1 · Común, sin bono',len(r)>=5 and all(x==['E1com',0,0] for x in r),r)
        r=await ev("(()=>{const b=(rg,tp,rar)=>CAMP.wpBono({rg,tp,rar:rar||'com'});return [b('E',1),b('E',3),b('D',1),b('C',2),b('A',3),b('S',3),b('C',2,'poc'),b('C',2,'rar'),b('C',2,'epi')]})()")
        chk('el arma suma 1 por escalón arriba de E1 (E3 +2, D1 +3, C2 +7, S3 +17) y la rareza encima: +1, +2 y +3',r==[0,2,3,7,14,17,8,9,10],r)
        r=await ev("(()=>{"+MK+"const s=mk('tirador','C',2);s.wp=W('Kaminski','C',2,'epi',['cert','largo']);const h=CAMP.ddSold(s),t=CAMP.ddSold(mk('tirador','C',2));return [h.ar,h.arT,h.ac[0].n,h.ac[0].d,h.ac[0].b-t.ac[0].b,h.ac[0].cg-t.ac[0].cg,h.arQ.join(),t.ac[0].n,t.ac[0].d]})()")
        chk('un Kar 98k C2 épico en la pelea: +10 al ataque base, su nombre en el ataque, Certera +1 para pegar y Cargador largo 2 balas más',r==[10,'Kar 98k capturado · Rango C · Tipo 2 · Épica','Kar 98k capturado','1d10+14',1,2,'cert,largo','Springfield 1903','1d10+4'],r)
        # ============ 2. quién puede usarla ============
        r=await ev("(()=>{"+MK+"const w=W('Kaminski','C',2);return [CAMP.wpSirve(mk('tirador','E',3),w),CAMP.wpSirve(mk('tirador','C',1),w),CAMP.wpSirve(mk('tirador','C',2),w),CAMP.wpSirve(mk('tirador','B',1),w),CAMP.wpSirve(mk('escopetero','S',3),w)]})()")
        chk('un arma C2 la usa el de su familia que ya esté en C2 o más: ni el E3, ni el C1, ni uno de otra familia',r==[False,False,True,True,False],r)
        r=await ev("(()=>{"+MK+"const s=mk('tirador','C',2),A=CAMP.wpArm();A.length=0;const w=W('Kaminski','C',1,'rar',['dent']),alta=W('Kaminski','B',1);A.push(w,alta);const no=CAMP.wpDar(s.id,alta.id),si=CAMP.wpDar(s.id,w.id),a1=A.map(x=>x.rg+x.tp);const w2=W('Kaminski','C',2);A.push(w2);const si2=CAMP.wpDar(s.id,w2.id);return [no,si,a1,si2,A.map(x=>x.rg+x.tp+x.rar).sort(),s.wp.rg+s.wp.tp]})()")
        chk('dársela: la que no alcanza no se puede; la E1 de fábrica no se guarda; la que traía (si no es la de fábrica) regresa al armero',r==[False,True,['B1'],True,['B1com','C1rar'],'C2'],r)
        # ============ 3. el tipo se sube con puntos; el rango no ============
        r=await ev("(()=>{"+MK+"const s=mk('tirador','E',1),o=[];o.push(CAMP.armaPuede(s));s.nv=2;s.xpT=199;o.push(CAMP.armaPuede(s),CAMP.armaCosto(s));s.xpT=200;o.push(CAMP.armaPuede(s));o.push(CAMP.armaSube(s.id),s.wp.tp,CAMP.armaPts(s),CAMP.armaCosto(s),CAMP.armaPuede(s));s.nv=3;s.xpT=500;o.push(CAMP.armaPuede(s),CAMP.armaSube(s.id),s.wp.rg+s.wp.tp,CAMP.armaPts(s),CAMP.armaPuede(s),CAMP.armaSube(s.id));return o})()")
        chk('un E1 no puede pasar su arma a tipo 2 hasta ser E2; pide 200 puntos y luego 300; en tipo 3 ya no sube: el rango hay que conseguirlo',r==['rango','pts',200,'ok',True,2,0,300,'rango','ok',True,'E3',0,'max',False],r)
        r=await ev("(()=>{"+MK+"const o=[];for(const n of [1,3,5]){const s=mk('tirador','A',1);delete s.wp;s.arma=n;const w=CAMP.wpDe(s);o.push(w.rg+w.tp+w.rar)}return o})()")
        chk('partidas de antes: el nivel de arma 1, 3 y 5 despierta como arma E1, C1 y A1',r==['E1com','C1com','A1com'],r)
        # ============ 4. las que salen ============
        r=await ev("(()=>{const P=CAMP.P,fam=new Set(P.plantel.filter(s=>!CAMP.esStaff(s)&&!s.caido).map(s=>CAMP.ddSold(s).n)),T=[],E=[],O=[];for(let i=0;i<300;i++){T.push(CAMP.wpNueva('tienda'));E.push(CAMP.wpNueva('elite'));O.push(CAMP.wpNueva('oculto'))}const nq={com:0,poc:0,rar:1,epi:2},ok=L=>L.every(w=>fam.has(w.fam)&&w.tp>=1&&w.tp<=3&&!(w.rg==='E'&&w.tp===1)&&w.q.length===nq[w.rar]&&new Set(w.q).size===w.q.length);return {t:[ok(T),T.every(w=>w.rar==='com'),[...new Set(T.map(w=>w.rg))].sort().join()],e:[ok(E),E.every(w=>w.rg==='D'&&w.rar!=='com'),['poc','rar','epi'].map(k=>E.filter(w=>w.rar===k).length)],o:[ok(O),O.every(w=>w.rar!=='com')],pala:E.concat(O).filter(w=>w.fam==='El Viejo').every(w=>!w.q.includes('largo')&&!w.q.includes('engr')),ids:new Set(T.concat(E,O).map(w=>w.id)).size}})()")
        chk('Intendente (mapa 1): siempre común, de rango E o D, de la familia de alguien que traes; la E nunca viene en tipo 1',r['t']==[True,True,'D,E'],r['t'])
        chk('élite (mapa 1): rango D y nunca común; más o menos 40 % poco común, 45 % rara y 15 % épica; rara trae 1 cualidad y épica 2',r['e'][0] and r['e'][1] and 85<=r['e'][2][0]<=155 and 100<=r['e'][2][1]<=170 and 20<=r['e'][2][2]<=75,r['e'])
        chk('jefe oculto: tampoco común; a la pala no le salen Cargador largo ni Engrasada; cada arma tiene su número',r['o']==[True,True] and r['pala'] and r['ids']==900,[r['o'],r['pala'],r['ids']])
        # ============ 5. el que cae deja su arma ============
        r=await ev("(()=>{"+MK+"const A=CAMP.wpArm();A.length=0;const s=mk('tirador','D',2),t=mk('tirador','D',2);s.wp=W('Kaminski','D',2,'rar',['bend']);CAMP.wpSuelta(s);CAMP.wpSuelta(t);return [A.map(x=>x.rg+x.tp+x.rar),s.wp,t.wp]})()")
        chk('si un soldado cae, su arma vuelve al armero (la de fábrica no)',r==[['D2rar'],None,None],r)
        # ============ 6. las tres cualidades que pasan dentro de la pelea ============
        async def caso(zz,js):return await ev("(async()=>{const ZZ="+zz+";"+PRE+"try{"+js+"}finally{A.sim(false)}})()")
        r=await caso("['Caminante','Soldado infectado']","const u=S('Kaminski'),a=u.h.ac[1],z=D.z[0],o=[];for(const q of [['dent'],[]]){u.h=Object.assign({},u.h,{arQ:q});delete z.est.san;D.i=D.ord.indexOf(u.id);u.acc=0;DADOS.forza([18]);await A.ataca(u,a,z);const con18=!!z.est.san;delete z.est.san;u.acc=0;DADOS.forza([17]);await A.ataca(u,a,z);o.push([con18,!!z.est.san])}return o")
        chk('Dentada: con 18 en el dado el enemigo queda sangrando; con 17 no, y sin la cualidad tampoco',r==[[True,False],[False,False]],r)
        r=await caso("['Mammon','Caminante']","const u=S('Kaminski'),a=u.h.ac[1],dm=D.z.find(z=>z.n==='Mammon'),ca=D.z.find(z=>z.n==='Caminante'),o={};for(const [k,z] of [['dem',dm],['cam',ca]])for(const q of ['bend','']){let t=0;u.h=Object.assign({},u.h,{arQ:q?[q]:[]});for(let i=0;i<60;i++){z.hp=z.max=5000;const h=z.hp;D.i=D.ord.indexOf(u.id);u.acc=0;DADOS.forza([15]);await A.ataca(u,a,z);t+=h-z.hp}o[k+q]=t/60}return o")
        chk('Bendecida: a un demonio le hace cerca de 3.5 más por golpe (1d6); a uno que no lo es, nada',2.3<=r['dembend']-r['dem']<=4.7 and abs(r['cambend']-r['cam'])<1.2,r)
        r=await caso("['Cortacables','Caminante']","const u=S('Kaminski'),z=D.z[0],o=[];for(const q of [['engr'],[]]){u.h=Object.assign({},u.h,{arQ:q});const k=Object.keys(u.cg)[0];u.cg[k]=5;A.pon(u,'tra',13,z);o.push(u.cg[k])}return o")
        chk('Engrasada: cuando le traban el arma no pierde sus balas; sin la cualidad se queda en 0',r==[5,0],r)
        # ============ 7. el Intendente vende 2 ============
        await ev("(()=>{const P=CAMP.P;P.fuera=false;P.rac=30;P.tienda=null;CAMP.wpArm().length=0;CAMP.turbo=false;CAMP.pintar()})()");await w(400);await g.click('[data-a="tienda"]');await w(500)
        t=await ev("(()=>{const B=[...document.querySelectorAll('.wpT [data-a=wpCompra]')];return {n:B.length,tx:B.map(e=>e.innerText.replace(/\\s+/g,' ')),th:(document.querySelector('.wpTh')||{}).innerText||'',w:CAMP.P.tienda.w.map(w=>[w.rg,w.tp,CAMP.wpPrecio(w),CAMP.wpMod(w)]),img:B.map(e=>getComputedStyle(e.querySelector('i')).backgroundImage.includes('c-'))}})()")
        chk('el Intendente enseña el ARMERO DEL BÚNKER con 2 a la venta: modelo, rango, tipo, rareza, bono, para quién y su precio en raciones',t['n']==2 and 'ARMERO' in t['th'] and all(t['tx'][i].rstrip().endswith(str(x[2])) and x[3] in t['tx'][i] and f'Rango {x[0]} · Tipo {x[1]} · Común' in t['tx'][i] and 'de daño' in t['tx'][i] for i,x in enumerate(t['w'])) and all(t['img']) and all(x[2]==(4 if x[0]=='E' else 6) for x in t['w']),t)
        await g.screenshot(path='/tmp/t429-intendente.png')
        await g.click('.wpT [data-a="wpCompra"][data-i="0"]');await w(500)
        t2=await ev("(()=>{const B=[...document.querySelectorAll('.wpT [data-a=wpCompra]')],w=CAMP.P.tienda.w[0];return [CAMP.P.rac,CAMP.wpArm().some(x=>x.id===w.id)||!!CAMP.wpTrae(w)?1:0,B[0].disabled,B[0].innerText.includes('Vendida'),B[1].disabled]})()")
        chk('compras una: baja las raciones, se va al armero (o se la pone sola el de su familia, desde la v0.99.159) y ya no se puede comprar otra vez',t2==[30-t['w'][0][2],1,True,True,False],t2)
        await ev("document.querySelector('[data-a=tX]').click()");await w(300)
        # ============ 8. la élite suelta una ============
        await ev("(async()=>{const P=CAMP.P;P.fuera=true;const n=P.mapa.N.find(x=>x.t==='combate');CAMP.turbo=false;await CAMP.prepararPelea(n,'elite',false)})()");await w(600)
        await g.click('[data-a="pelear"]');await g.wait_for_function(TURNO,timeout=90000);await w(300)
        n0=await ev("CAMP.wpArm().length")
        await ev("(()=>{const D=DADOS.D;D.z.forEach(z=>{z.hp=0});DADOS._.pasa()})()");await g.wait_for_function("DADOS.D&&DADOS.D.fin",timeout=60000);await w(400);await g.click('[data-dd="sigueC"]');await w(1500)
        for _ in range(8):
            if await ev("!!document.querySelector('.vf-wp')"):break
            await ev("(()=>{const q=s=>document.querySelector(s);const a=q('[data-a=b3s][data-i=\"0\"]');if(a&&!q('.sel[data-a=b3s]')){a.click();return}for(const s of ['[data-a=amuSi]','[data-a=b3][data-i]','[data-a=ascsel][data-i=\"0\"]','[data-a=asc]','[data-a=bts][data-i=\"1\"]:not(.sel)','[data-a=botin]']){const e=q(s);if(e&&!e.disabled){e.click();return}}})()");await w(900)
        t=await ev("(()=>{const e=document.querySelector('.vf-wp'),R=CAMP.P.premio||{};return [e?e.innerText.replace(/\\s+/g,' '):'',R.wp?[R.wp.rg,R.wp.rar,CAMP.wpMod(R.wp)]:null,R.wp&&(CAMP.wpArm().some(x=>x.id===R.wp.id)||!!CAMP.wpTrae(R.wp))?1:0]})()")
        chk('al ganarle a una élite sale un arma de rango D que no es común, se guarda en el armero (o se la pone sola quien la puede usar) y la victoria lo dice',t[1] is not None and t[1][0]=='D' and t[1][1]!='com' and t[2]==1 and 'Arma encontrada' in t[0] and t[1][2] in t[0] and ('armero' in t[0] or 'Se la puso' in t[0]),t)
        if await ev("!!document.querySelector('.vf-wp')"):
            await ev("document.querySelector('.vf-wp').scrollIntoView({block:'center'})");await w(400);await g.screenshot(path='/tmp/t429-victoria.png')
        chk('sin errores de página en la partida suelta',E==[],E)
        await g.close()
        # ============ 9. el expediente: su arma y el armero ============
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
        await ev("(()=>{const P=CAMP.P;P.toca=null;const k=P.plantel.find(s=>s.nom==='Kaminski');k.rg='D';k.nv=2;k.hpMax=7;k.hp=7;k.car=null;k.pr=[];k.pel=5;k.xp=12;k.xpT=260;k.gasto=0;k.inf=0;k.wp={id:1,fam:'Kaminski',rg:'E',tp:3,rar:'com',q:[]};const A=CAMP.wpArm();A.length=0;A.push({id:11,fam:'Kaminski',rg:'D',tp:2,rar:'rar',q:['dent']},{id:12,fam:'Kaminski',rg:'C',tp:2,rar:'epi',q:['cert','bend']},{id:13,fam:'Dupree',rg:'D',tp:1,rar:'poc',q:[]})})()")
        await ev("HORDA.irA('salaPel')");await w(1700);await g.click('[data-a="pelo"]');await w(600)
        kid=await ev("CAMP.P.plantel.find(s=>s.nom==='Kaminski').id");await g.click(f'.pxL [data-a="pxSel"][data-i="{kid}"]');await w(500)
        F="(()=>{const h=document.querySelector('.pxH'),f=h.querySelector('.pxA');return {pie:f?f.innerText.replace(/\\s+/g,' '):'',cls:f?f.className:'',arm:(h.querySelector('.pxAr h4')||{}).innerText||'',filas:[...h.querySelectorAll('.pxW')].map(e=>[e.className.replace('pxW','').trim(),e.innerText.replace(/\\s+/g,' '),!!e.querySelector('[data-a=wpDar]')]),img:!!h.querySelector('.pxA .pxWi')&&getComputedStyle(h.querySelector('.pxA .pxWi')).backgroundImage.includes('c-springfield'),ancho:h.scrollWidth<=h.clientWidth+1}})()"
        t=await ev(F)
        chk('el pie del expediente dice su arma: modelo, rango, tipo, rareza, bono y sus puntos; con tipo 3 ya no sube y dice qué rango sigue','springfield 1903' in t['pie'].lower() and 'Rango E · Tipo 3 · Común' in t['pie'] and '+2 de daño' in t['pie'] and '260 puntos' in t['pie'] and 'rango D' in t['pie'] and 'rt' in t['cls'] and t['img'],t)
        chk('ARMERO: las de su familia, la mejor arriba; la que ya puede usar trae DÁRSELA con lo que gana, la que no dice qué pide; las de otros se cuentan aparte',len(t['filas'])==2 and 'Kar 98k capturado' in t['filas'][0][1] and 'pide C2' in t['filas'][0][1] and t['filas'][0][0]=='no' and not t['filas'][0][2] and 'Springfield 1903' in t['filas'][1][1] and 'Rango D · Tipo 2 · Rara' in t['filas'][1][1] and 'Dentada' in t['filas'][1][1] and 'DÁRSELA (+4)' in t['filas'][1][1] and t['filas'][1][2] and '1 de otras familias' in t['arm'] and t['ancho'],t)
        await g.screenshot(path='/tmp/t429-expediente.png')
        await g.click('.pxW [data-a="wpDar"]');await w(600);t=await ev(F);a=await ev("[CAMP.P.plantel.find(s=>s.nom==='Kaminski').wp.id,CAMP.wpArm().map(w=>w.id).sort().join()]")
        chk('se la das: ahora trae la D2 rara (+6) y la E3 que traía quedó en el armero','Rango D · Tipo 2 · Rara' in t['pie'] and '+6 de daño' in t['pie'] and 'Dentada' in t['pie'] and a==[11,'1,12,13'] and any('Rango E · Tipo 3' in f[1] for f in t['filas']),[t,a])
        t=await ev("(()=>{const f=document.querySelector('.pxH .pxAf');return [f.className,f.innerText.replace(/\\s+/g,' '),!!f.querySelector('[data-a=armasube]')]})()")
        chk('con 260 puntos y en D2 no puede pasarla a tipo 3 (pide D3); el botón no sale','rango' in t[0] and 'D3' in t[1] and not t[2],t)
        await ev("(()=>{const k=CAMP.P.plantel.find(s=>s.nom==='Kaminski');k.nv=3;k.xpT=320;CAMP.pintar()})()");await g.click(f'.pxL [data-a="pxSel"][data-i="{kid}"]');await w(400)
        await g.click('.pxH [data-a="armasube"]');await w(600);a=await ev("(()=>{const k=CAMP.P.plantel.find(s=>s.nom==='Kaminski');return [k.wp.rg+k.wp.tp,CAMP.armaPts(k),document.querySelector('.pxH .pxA').innerText.replace(/\\s+/g,' ')]})()")
        chk('ya en D3 y con 320 puntos sube a tipo 3: gasta 300 y su arma queda en +7','D3'==a[0] and a[1]==20 and '+7 de daño' in a[2] and 'Tipo 3' in a[2],a)
        chk('sin errores de página en el juego unido',E2==[],E2)
        await g.close()
        # ============ 10. con ?prueba sigue el nivel de arma de antes ============
        g,E3=await abre(c,'http://localhost:8766/index.html?prueba');ev=g.evaluate
        r=await ev("(()=>{const s=CAMP.P.plantel.find(x=>!CAMP.esStaff(x));return [CAMP.T.armaRT,s.wp||null,CAMP.wpDe(s),s.arma]})()")
        chk('con ?prueba las armas con rango se apagan y nadie recibe una',r==[0,None,None,1],r)
        await b.close()
    print(f'\n{OK} ok, {MAL} mal');return MAL
import sys;sys.exit(1 if asyncio.run(main()) else 0)
