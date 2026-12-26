# v0.99.140 · CRÍTICOS Y PIFIAS CON PORCENTUAL (Raúl, 24-dic 21:33): 20 natural = porcentual, 1 a 50 daño ×2 y 51 a 100 daño ×3 · 1 natural = porcentual, 1 a 30 pierde turno, 31 a 60 se pega él, 61 a 100 le pega a un compañero · igual con los enemigos
import asyncio
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:500])
PRE="const A=DADOS._;A.sim(true);await DADOS.empieza(['Caminante','Soldado infectado','Perro infectado']);const D=DADOS.D,S=n=>D.u.find(u=>u.n===n);D.z.forEach(z=>{z.hp=z.max=900;z.dist=0;z.f=Object.assign({},z.f,{ras:[]})});D.u.forEach(u=>{u.hp=u.max=400});"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');DADOS.abre();DADOS.modo(1);DADOS.ojos=0;DADOS.refl=0");await w(300)
        async def caso(js):return await ev("(async()=>{"+PRE+"try{"+js+"}finally{A.sim(false)}})()")
        # ---- críticos de soldado
        r=await caso("const o=[];for(const p of [1,50,51,100]){const u=S('Kaminski'),a=u.h.ac[1],z=D.z[0];D.i=D.ord.indexOf(u.id);u.acc=0;const h=z.hp;DADOS.forza([20]);DADOS.forzaP([p]);await A.ataca(u,a,z);const d=h-z.hp,m=/(\\d+) de daño/.exec(D.log[D.log.length-1][0]);o.push([p,d,D.log.some(l=>l[0].includes('Porcentual '+p+': el daño vale ×'+(p<=50?2:3)))])}return o")
        chk('20 natural: se tira el porcentual; de 1 a 50 el daño vale ×2 y de 51 a 100 vale ×3',all(x[2] for x in r) and all(x[1]%(2 if x[0]<=50 else 3)==0 for x in r),r)
        r=await caso("const u=S('Kaminski'),a=u.h.ac[1],z=D.z[0];D.i=D.ord.indexOf(u.id);const o=[];for(let i=0;i<60;i++){u.acc=0;z.hp=900;const h=z.hp;DADOS.forza([20]);DADOS.forzaP([i%2?10:90]);await A.ataca(u,a,z);o.push(h-z.hp)}return [Math.min(...o.filter((_,i)=>i%2)),Math.max(...o.filter((_,i)=>i%2)),Math.min(...o.filter((_,i)=>!(i%2))),Math.max(...o.filter((_,i)=>!(i%2)))]")
        chk('con el cuchillo (1d6+4): ×2 da de 10 a 20 y ×3 de 15 a 30; los dados ya no se doblan',r[0]>=10 and r[1]<=20 and r[2]>=15 and r[3]<=30,r)
        r=await caso("const u=S('Kaminski'),a=u.h.ac[1],z=D.z[0];D.i=D.ord.indexOf(u.id);u.est.fino=1;u.acc=0;const h=z.hp;DADOS.forza([18]);DADOS.forzaP([99]);await A.ataca(u,a,z);return [h-z.hp,D.log.some(l=>/Porcentual/.test(l[0]))]")
        chk('el crítico que no es 20 (pulso firme con 18) sigue tirando el doble de dados, sin porcentual',not r[1] and 6<=r[0]<=16,r)
        # ---- pifias de soldado
        r=await caso("const u=S('Kaminski'),a=u.h.ac[0],z=D.z[0];D.i=D.ord.indexOf(u.id);u.acc=u.rap=0;const cg=u.cg.spring,hz=z.hp,hu=D.u.map(x=>x.hp).join();DADOS.forza([1]);DADOS.forzaP([30]);await A.ataca(u,a,z);const o={t:u.pifT,acc:u.acc,rap:u.rap,z:hz-z.hp,u:hu===D.u.map(x=>x.hp).join(),bala:cg-u.cg.spring,log:D.log[D.log.length-1][0]};o.salta=await A.abreTurno(u);o.t2=u.pifT;o.otra=await A.abreTurno(u);return o")
        chk('1 natural y 30 o menos: pierde su siguiente turno (y ya no se encasquilla el arma)',r['t']==1 and r['acc']==1 and r['rap']==1 and r['z']==0 and r['u'] and r['bala']==1 and 'Pierde su siguiente turno' in r['log'] and r['salta'] is True and r['t2']==0 and r['otra'] is False,r)
        r=await caso("const u=S('Kaminski'),a=u.h.ac[0],z=D.z[0];D.i=D.ord.indexOf(u.id);u.acc=0;const h=D.u.map(x=>x.hp),hz=z.hp;DADOS.forza([1]);DADOS.forzaP([31]);await A.ataca(u,a,z);const d=D.u.map((x,i)=>h[i]-x.hp);return {d,yo:D.u.indexOf(u),z:hz-z.hp,log:D.log[D.log.length-1][0],t:u.pifT||0}")
        chk('de 31 a 60: se pega él solo con el daño de su arma',r['d'][r['yo']]>=5 and sum(r['d'])==r['d'][r['yo']] and r['z']==0 and 'Se pega él solo' in r['log'] and not r['t'],r)
        r=await caso("const u=S('Kaminski'),a=u.h.ac[0],z=D.z[0];D.i=D.ord.indexOf(u.id);u.acc=0;const h=D.u.map(x=>x.hp);DADOS.forza([1]);DADOS.forzaP([61]);await A.ataca(u,a,z);const d=D.u.map((x,i)=>h[i]-x.hp);return {d,yo:D.u.indexOf(u),log:D.log[D.log.length-1][0]}")
        chk('de 61 a 100: le pega a un compañero',r['d'][r['yo']]==0 and sum(1 for x in r['d'] if x>0)==1 and 'Le pega a' in r['log'],r)
        r=await caso("const u=S('Kaminski'),a=u.h.ac[0],z=D.z[0];D.u.forEach(x=>{if(x!==u)x.hp=0});D.i=D.ord.indexOf(u.id);u.acc=0;const h=u.hp;DADOS.forza([1]);DADOS.forzaP([100]);await A.ataca(u,a,z);return [h-u.hp,D.log[D.log.length-1][0]]")
        chk('si ya no le queda compañero en pie, se pega él',r[0]>=5 and 'Se pega él solo' in r[1],r)
        r=await caso("const u=S('Dupree'),c=A.copia('abanico'),a=A.acDe(u,c),z=D.z[0];D.i=D.ord.indexOf(u.id);u.acc=0;const n0=D.log.length;DADOS.forza([1,15,15]);DADOS.forzaP([10]);await A.multi(u,a,z);const L=D.log.slice(n0).map(l=>l[0]);return [L.filter(t=>/1 natural/.test(t)).length,L.filter(t=>/contra CA/.test(t)).length,u.pifT]")
        chk('una carta de varios tiros se corta si el primero es pifia de perder turno',r==[1,0,1],r)
        # ---- enemigos: lo mismo
        r=await caso("const o=[];for(const p of [50,51]){const z=D.z[0],u=D.u[0],a=z.f.atq[0],h=u.hp;DADOS.forza([20]);DADOS.forzaP([p]);await A.pega(z,a,{u});o.push([h-u.hp,D.log.some(l=>l[0].includes(z.nom+': 20 natural. Porcentual '+p+': el daño vale ×'+(p<=50?2:3)))])}return o")
        chk('enemigos: su 20 natural también va por porcentual, ×2 o ×3',r[0][1] and r[1][1] and r[0][0]%2==0 and r[1][0]%3==0,r)
        r=await caso("const z=D.z[0],u=D.u[0],a=z.f.atq[0],h=u.hp;DADOS.forza([1]);DADOS.forzaP([30]);await A.pega(z,a,{u});const o={pif:z.est.pif,log:D.log[D.log.length-1][0]};await A.turnoZ(z);o.pif2=z.est.pif||0;o.perd=z.est.perd;o.u=h-u.hp;return o")
        chk('enemigos: pifia de 30 o menos, pierde su siguiente turno',r['pif']==1 and r['pif2']==0 and r['perd']==1 and r['u']==0 and 'Pierde su siguiente turno' in r['log'],r)
        r=await caso("const z=D.z[0],u=D.u[0],a=z.f.atq[0],h=D.z.map(q=>q.hp),hu=u.hp;DADOS.forza([1]);DADOS.forzaP([45]);await A.pega(z,a,{u});return [D.z.map((q,i)=>h[i]-q.hp),hu-u.hp,D.log[D.log.length-1][0]]")
        chk('enemigos: de 31 a 60 se pega él solo',r[0][0]>0 and r[0][1]==0 and r[0][2]==0 and r[1]==0 and 'Se pega él solo' in r[2],r)
        r=await caso("const z=D.z[0],u=D.u[0],a=z.f.atq[0],h=D.z.map(q=>q.hp),hu=u.hp;DADOS.forza([1]);DADOS.forzaP([99]);await A.pega(z,a,{u});return [D.z.map((q,i)=>h[i]-q.hp),hu-u.hp,D.log[D.log.length-1][0]]")
        chk('enemigos: de 61 a 100 le pega a uno de los suyos',r[0][0]==0 and (r[0][1]>0)!=(r[0][2]>0) and r[1]==0 and 'Le pega a' in r[2],r)
        # ---- se ve: el porcentual en la mesa de dados (modo manual) y en rápido
        await ev("DADOS.cierra();DADOS.abre();DADOS.modo(0);DADOS.empieza(['Caminante','Rezagado'])");await g.wait_for_function("DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&DADOS.D.ord[DADOS.D.i][0]==='u'",timeout=90000);await w(300)
        await ev("(()=>{const D=DADOS.D,A=DADOS._,u=D.u.find(x=>x.id===D.ord[D.i]),a=u.h.ac.find(q=>q.k==='atq'&&q.al>=1)||u.h.ac[0],z=D.z[0];z.dist=Math.min(z.dist,a.al);z.hp=z.max=300;DADOS.pinta();DADOS.forza([20,20]);DADOS.forzaP([73]);window.X=A.usa(u,{a},()=>A.tiro(u,a,z))})()");await w(1500)
        await g.mouse.click(173,625);await w(5200);await g.mouse.click(173,625);await w(1300);await g.screenshot(path='/tmp/t420-porcentual.png');await w(4300);await g.mouse.click(173,625);await w(5200)
        r=await ev("DADOS.D.log.map(l=>l[0]).filter(t=>/Porcentual 73|crítico/.test(t))");chk('en la mesa: d20, luego el porcentual con dos d10, luego el daño ×3',any('Porcentual 73: el daño vale ×3' in t for t in r) and any('crítico' in t for t in r),r)
        h=await ev("DADOS.cierra();DADOS.abre();(()=>{const d=document.createElement('div');return 1})()")
        r=await ev("(async()=>{DADOS.cierra();const t=await (await fetch('dados.js')).text();return [/doble de dados\\. Un 1 siempre falla, y si era un arma de fuego se encasquilla/.test(t),/de 1 a 50 el daño vale ×2, de 51 a 100 vale ×3/.test(t),/le pegas a un compañero\\. A los enemigos les pasa igual/.test(t)]})()");chk('las reglas escritas ya dicen el porcentual',r==[False,True,True],r)
        chk('sin errores',not E,E);await b.close();print('t420:',OK,'OK',MAL,'MAL')
asyncio.run(main())
