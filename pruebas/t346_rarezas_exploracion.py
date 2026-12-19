# t346 · v0.99.17 · RAREZAS COMO PREMIO DE EXPLORACIÓN: armas y trampas poco comunes, raras y épicas solo en alijos, remates y jefes ocultos;
# en peleas normales y con el Intendente todo sale común. Trampas con rareza: se disparan 2, 3 o 4 veces.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:800])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false")
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("(()=>{const o={r:CAMP.T.rareza,e:CAMP.T.rarExp,L:[]};for(let i=0;i<60;i++)o.L.push(CAMP.conRar('thompson','alijo'),CAMP.conRar('tr_minado','alijo'));o.u=[...new Set(o.L)];delete o.L;return o})()")
        chk('con ?prueba las rarezas siguen apagadas',not r['r'] and not r['e'] and sorted(r['u'])==['thompson','tr_minado'],r)
        await abre('http://localhost:8766/index.html?vieja')
        r=await ev("({r:CAMP.T.rareza,e:!!CAMP.T.rarExp,t:CAMP.conRar('tr_minado','alijo')})")
        chk('base anterior: rarezas de armas como estaban, sin trampas con rareza',r['r'] and not r['e'] and r['t']=='tr_minado',r)
        NV='http://localhost:8766/index.html?nueva'
        await abre(NV)
        r=await ev("""(()=>{const c=(k,de)=>{const o={};for(let i=0;i<600;i++){const x=CAMP.conRar(k,de),r=x.includes('@')?x.split('@')[1]:'com';o[r]=(o[r]||0)+1}return o};
          return {r:CAMP.T.rareza,e:CAMP.T.rarExp,botin:c('thompson','botin'),tienda:c('thompson','tienda'),trB:c('tr_minado','botin'),cj:c('thompson','callejon'),al:c('thompson','alijo'),rem:c('springfield','remate'),trCj:c('tr_emb','callejon'),trAl:c('tr_cuerda','alijo'),otra:c('cubierto','alijo'),leg:c('katana','alijo')}})()""")
        chk('base nueva: rarezas prendidas y solo por exploración',r['r'] and r['e'],r)
        chk('en pelea normal y con el Intendente, armas y trampas salen comunes',r['botin']=={'com':600} and r['tienda']=={'com':600} and r['trB']=={'com':600},r)
        chk('alijo de callejón: nunca común; mitad poco común, épica rara vez','com' not in r['cj'] and 240<r['cj'].get('poc',0)<360 and 180<r['cj'].get('rar',0)<300 and 30<r['cj'].get('epi',0)<100,r)
        chk('alijo oculto: solo rara o épica','com' not in r['al'] and 'poc' not in r['al'] and r['al'].get('epi',0)>180,r)
        chk('remate: nunca común','com' not in r['rem'] and r['rem'].get('epi',0)>70,r)
        chk('las trampas también traen rareza; una orden cualquiera o una legendaria, no','com' not in r['trCj'] and 'com' not in r['trAl'] and r['otra']=={'com':600} and r['leg']=={'com':600},r)
        # --- la carta de trampa con rareza
        r=await ev("""(()=>{const K=CAMP.CARTAS||null;const q=k=>{const o=CAMP.objCarta(k);return {x:o.x,rzc:o.rzc,r:o.r,t:o.t}};return {com:q('tr_minado'),poc:q('tr_minado@poc'),rar:q('tr_minado@rar'),epi:q('tr_minado@epi'),u:['poc','rar','epi'].map(r=>CAMP.TR_RAR[r].u)}})()""")
        chk('poco común 2 disparos, rara 3, épica 4; la común no cambia',r['u']==[2,3,4] and '2 veces' in r['poc']['x'] and '3 veces' in r['rar']['x'] and '4 veces' in r['epi']['x'] and 'veces' not in r['com']['x'],r)
        chk('la carta toma el color de su rareza (verde, azul, morado); la común sigue igual',r['poc']['rzc']=='#3f9a2e' and r['rar']['rzc']=='#2f6fd0' and r['epi']['rzc']=='#8a3fd0' and not r['com']['rzc'] and r['rar']['t']=='trampa',r)
        # --- en la pelea: se dispara varias veces
        r=await ev("""(async()=>{CAMP.turbo=true;const P=CAMP.P;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C,o={};
          C.tr=[{k:'tr_minado@rar',r:1}];C.desc=[];const a=CAMP.trUsa('tr_minado');o.uno={a,n:C.tr.length,q:CAMP.trN(C.tr[0]),d:C.desc.length};CAMP.trUsa('tr_minado');o.dos={n:C.tr.length,q:CAMP.trN(C.tr[0])};CAMP.trUsa('tr_minado');o.tres={n:C.tr.length,d:C.desc.slice(),hay:CAMP.trHay('tr_minado')};
          C.tr=[{k:'tr_minado',r:1}];C.desc=[];CAMP.trUsa('tr_minado');o.com={n:C.tr.length,d:C.desc.slice()};
          const u=CAMP.enPie()[0];C.tr=[{k:'tr_cuerda@poc',r:1,u:u.s.id}];C.desc=[];CAMP.trUsa('tr_cuerda',u);o.sold1=C.tr.length;CAMP.trUsa('tr_cuerda',u);o.sold2=C.tr.length;
          C.tr=[{k:'tr_emb@epi',r:1},{k:'tr_beng',r:1}];CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,300));const e=[...document.querySelectorAll('.cTr i')];o.html=e.map(x=>x.textContent);o.col=e[0]&&e[0].getAttribute('style');CAMP.turbo=true;return o})()""")
        chk('rara: tras el 1.er disparo sigue puesta con 2; tras el 3.º se gasta y va al descarte',r['uno']['a'] and r['uno']['n']==1 and r['uno']['q']==2 and r['uno']['d']==0 and r['dos']['q']==1 and r['tres']['n']==0 and r['tres']['d']==['tr_minado@rar'] and not r['tres']['hay'],r)
        chk('la común se gasta al primer disparo, como siempre',r['com']['n']==0 and r['com']['d']==['tr_minado'],r)
        chk('la de soldado poco común aguanta 2 ataques sobre el mismo soldado',r['sold1']==1 and r['sold2']==0,r)
        chk('el hueco de la trampa enseña cuántos disparos le quedan y el color de su rareza',r['html'][:2]==['4',''] and '#8a3fd0' in (r['col'] or ''),r)
        # --- alijos
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,o={cj:[],oc:[],legCj:0,legOc:0,forma:0};const LEG=['motosierra','katana','mg42','boys','mosin','viuda'],base=k=>k.split('@')[0].split('+')[0];
          for(let i=0;i<80;i++){CAMP.SEC_FN.alijo({sec:0});const c=CAMP.modal.cartas;o.cj.push(c);if(c.some(k=>LEG.includes(base(k))))o.legCj++;CAMP.SEC_FN.alijo({sec:1});const d=CAMP.modal.cartas;o.oc.push(d);if(LEG.includes(base(d[0])))o.legOc++}
          const t=k=>CAMP.objCarta(k).t,rz=k=>k.includes('@')?k.split('@')[1]:'com';
          o.forma=o.cj.every(c=>c.length===3&&t(c[0])==='arma'&&t(c[1])==='trampa'&&rz(c[0])!=='com'&&rz(c[1])!=='com');o.oc2=o.oc.every(c=>t(c[1])==='trampa'&&['rar','epi'].includes(rz(c[1])));o.ter=o.cj.every(c=>t(c[2])!=='mun');o.tit=CAMP.modal.t;delete o.cj;delete o.oc;CAMP.modal=null;return o})()""")
        chk('alijo de callejón: un arma y una trampa con rareza y una tercera carta; nunca una legendaria',r['forma'] and r['ter'] and r['legCj']==0,r)
        chk('alijo oculto: trae la legendaria y su trampa es rara o épica',r['legOc']>=70 and r['oc2'],r)
        r=await ev("""(async()=>{const P=CAMP.P;CAMP.salir();await new Promise(r=>setTimeout(r,500));CAMP.SEC_FN.alijo({sec:0});CAMP.modal.cartas=['thompson@rar','tr_minado@epi','cubierto'];CAMP.pintar();await new Promise(r=>setTimeout(r,300));
          const B=[...document.querySelectorAll('.cModal .bot3 .opB')],o={n:B.length,rz:B.map(x=>x.classList.contains('rz')),et:B.map(x=>(x.querySelector('.rzE')||{}).textContent||''),col:B.map(x=>x.style.borderColor),nin:!!document.querySelector('.cModal [data-a=toma][data-id2=""]')};
          const m0=P.mazo.length;document.querySelector('.cModal [data-a=toma][data-id2=""]').click();await new Promise(r=>setTimeout(r,300));o.ninguna=P.mazo.length===m0&&!CAMP.modal;
          CAMP.SEC_FN.alijo({sec:0});CAMP.modal.cartas=['thompson@rar','tr_minado@epi','cubierto'];CAMP.pintar();await new Promise(r=>setTimeout(r,300));document.querySelectorAll('.cModal .bot3 .opB')[1].click();await new Promise(r=>setTimeout(r,300));o.toma=P.mazo[P.mazo.length-1];return o})()""")
        chk('el alijo enseña las 3 cartas con su etiqueta y el marco del color de su rareza',r['n']==3 and r['rz']==[True,True,False] and r['et']==['RARA','ÉPICA',''] and 'rgb(47, 111, 208)' in r['col'][0] and 'rgb(138, 63, 208)' in r['col'][1],r)
        chk('se puede no llevarse ninguna; al tocar una carta, esa entra a la baraja',r['nin'] and r['ninguna'] and r['toma']=='tr_minado@epi',r)
        # --- el botín de un remate
        r=await ev("""(async()=>{CAMP.turbo=true;const P=CAMP.P,M=P.mapa,rem=M.N.find(n=>n.rem&&n.t==='elite'),nor=M.N.find(n=>n.t==='combate'),rz=k=>k.includes('@')?k.split('@')[1].split('+')[0]:'com',t=k=>CAMP.objCarta(k).t,o={r:[],n:[]};
          await CAMP.prepararPelea(rem,'elite',false);for(let i=0;i<40;i++){const b=CAMP.armarBotin('elite').find(x=>x.t==='cartas');o.r.push(b.ks)}
          await CAMP.prepararPelea(nor,'combate',false);for(let i=0;i<40;i++){const b=CAMP.armarBotin('combate').find(x=>x.t==='cartas');o.n.push(b.ks)}
          o.rem=o.r.every(k=>k.length===3&&t(k[1])==='arma'&&rz(k[1])!=='com'&&t(k[2])==='trampa'&&rz(k[2])!=='com'&&k[0].includes('+'));o.nor=o.n.every(k=>k.every(q=>rz(q)==='com'));o.ej=o.r[0];delete o.r;delete o.n;return o})()""")
        chk('botín de un remate: la carta con mejora, un arma con rareza y una trampa con rareza',r['rem'],r)
        chk('botín de una pelea normal: todo común',r['nor'],r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
