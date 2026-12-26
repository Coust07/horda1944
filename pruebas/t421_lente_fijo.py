# v0.99.141 · LO QUE EL EXPLORADOR VE ES LO QUE PELEAS (Raúl, 24-dic 22:24: «el de binoculares tiene más sentido porque te dice quiénes hay y, como ya no hay hordas, ya sabes quién te toca»).
# El encuentro de dados queda fijo en la casilla (nd.dd) desde que se ve: el lente en el mapa, el informe y la pelea leen lo mismo. De noche llegan los mismos, con más vida.
import asyncio,re
from playwright.async_api import async_playwright
OK=MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1;print('ok ',n)
    else:MAL+=1;print('MAL',n,str(x)[:600])
INI="CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.fuera=true;DD_Z.forEach(z=>P.visto[z.n]=1);const N=P.mapa.N.filter(x=>x.t==='combate'||x.t==='rescate');"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];ev=g.evaluate;w=g.wait_for_timeout;g.on('pageerror',lambda e:E.append(str(e)[:300]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}");await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')")
        # ---- el lente, el informe y la pelea dicen lo mismo
        r=await ev("(async()=>{"+INI+"P.binos=5;const o=[];for(const n of N){const t=CAMP.detNodo(n),m=/^(\\d+) enemigos(?: · (.*))?$/.exec(t)||[];await CAMP.prepararPelea(n,n.t,false);const Z=CAMP.C.dd.Z,inf=CAMP.C.grupos.flat().map(z=>z.n);o.push({t,n:+m[1],nom:(m[2]||'').split(', ').filter(Boolean),Z,inf})}return o})()")
        chk('con el lente de élite el mapa dice cuántos enemigos trae cada casilla, y son los que salen en la pelea',len(r)>=8 and all(x['n']==len(x['Z']) and 2<=x['n']<=6 for x in r),[(x['t'],x['Z']) for x in r if x['n']!=len(x['Z'])][:3])
        chk('los dos peores que nombra están en la pelea',all(len(x['nom']) in (1,2) and all(q in [re.sub(r' infectad[oa]$','',z) for z in x['Z']] for q in x['nom']) for x in r),[(x['t'],x['Z']) for x in r][:3])
        chk('el informe trae a los mismos',all(sorted(x['inf'])==sorted(x['Z']) for x in r),r[:2])
        r=await ev("(async()=>{"+INI+"const o=[];for(const n of N.slice(0,6)){await CAMP.prepararPelea(n,n.t,false);const a=CAMP.C.dd.Z.join();await CAMP.prepararPelea(n,n.t,false);const b=CAMP.C.dd.Z.join();const n2=JSON.parse(JSON.stringify(n));o.push([a===b,CAMP.ddNodoZ(n2,CAMP.ddNU()).Z.join()===a,!!(n.dd&&n.dd.L&&n.dd.R.length===8)])}return o})()")
        chk('si te retiras y regresas, o guardas y vuelves a abrir, te tocan los mismos',all(x[0] and x[1] and x[2] for x in r),r)
        r=await ev("(async()=>{"+INI+"const n=N.find(x=>!x.z&&!x.dd);if(!n)return null;await CAMP.prepararPelea(n,n.t,false);const a=CAMP.C.dd.Z.join();await CAMP.prepararPelea(n,n.t,false);return [a===CAMP.C.dd.Z.join(),!!n.dd]})()")
        chk('una casilla a la que llegas a ciegas queda fija desde esa primera vez',r and r[0] and r[1],r)
        # ---- la noche: los mismos, con más vida
        r=await ev("(async()=>{"+INI+"const o=[];for(const n of N.slice(0,8)){await CAMP.prepararPelea(n,n.t,false);const a=CAMP.C.dd.Z.join(),h=CAMP.C.grupos.flat().map(z=>z.hp);await CAMP.prepararPelea(n,n.t,true);const C=CAMP.C,f=q=>DD_Z.find(z=>z.n===q);o.push([a===C.dd.Z.join(),C.dd.noche,C.grupos.flat().every(z=>z.hp===Math.round(f(z.n).pg*1.1)),h.every((v,i)=>v===f(a.split(',')[i]||'')?.pg||true)])}return o})()")
        chk('de noche llegan los mismos y el informe ya los trae con 10 % más de vida',all(x[0] and x[1]==1 and x[2] for x in r),r)
        r=await ev("(async()=>{const A=DADOS._;A.sim(true);try{await DADOS.empieza(['Caminante','Bruto','Mammon'],null,{zMas:.1});const D=DADOS.D,f=q=>DD_Z.find(z=>z.n===q);return D.z.map(z=>[z.n,z.max,z.hp,f(z.n).pg])}finally{A.sim(false)}})()")
        chk('en la pelea de noche traen esa vida de más; el jefe no',all((x[1]==round(x[3]*1.1+1e-9) or x[1]==int(x[3]*1.1+.5)) and x[1]==x[2] for x in r if x[0]!='Mammon') and all(x[1]==x[3] for x in r if x[0]=='Mammon') and len(r)==3,r)
        # ---- si van menos, el lente y la pelea bajan juntos
        r=await ev("(async()=>{"+INI+"P.binos=3;const n=N[N.length-1],a=CAMP.detNodo(n),nu=CAMP.ddNU();P.van=P.van.slice(0,2);const b=CAMP.detNodo(n);await CAMP.prepararPelea(n,n.t,false);return [a,b,CAMP.C.dd.Z.length,nu,CAMP.ddNU()]})()")
        chk('con menos soldados el lente cuenta menos, y la pelea trae esos',re.match(r'^\d+ enemigos$',r[0]) and re.match(r'^\d+ enemigos$',r[1]) and int(r[1].split()[0])==r[2] and int(r[1].split()[0])<=int(r[0].split()[0]) and r[4]==3 and r[3]>r[4],r)
        # ---- cuánto deja leer cada lente
        r=await ev("(()=>{"+INI+"const n=N[N.length-1],o=[];for(const b of [2,3,4,5]){P.binos=b;o.push(CAMP.detNodo(n))}P.visto={};P.binos=5;o.push(CAMP.detNodo(n));return o})()")
        chk('lente 2 no dice nada · 3 cuántos · 4 y el peor · 5 y los dos peores · lo que no conoces sale como «algo nuevo» o «dos nuevos»',r[0]=='' and re.match(r'^\d+ enemigos$',r[1]) and re.match(r'^\d+ enemigos · [^,]+$',r[2]) and re.match(r'^\d+ enemigos · [^,]+(, [^,]+)?$',r[3]) and ('algo nuevo' in r[4] or 'dos nuevos' in r[4]) and r[1].split()[0]==r[2].split()[0]==r[3].split()[0],r)
        # ---- élites y jefes, como estaban (la emboscada tampoco usa la lista de la casilla: sigue siendo sorpresa)
        r=await ev("(async()=>{"+INI+"const a=3;const e=P.mapa.N.find(x=>x.t==='elite');await CAMP.prepararPelea(e,'elite',false);const b=CAMP.C.dd.Z.slice();const j=P.mapa.N.find(x=>x.t==='jefe');await CAMP.prepararPelea(j,'jefe',false);return [a,b.length,!e.dd,CAMP.C.dd.Z]})()")
        chk('élite y jefe siguen igual (Mammon solo)',2<=r[1]<=6 and r[2] and r[3]==['Mammon'],r)
        chk('sin errores',not E,E)
        # ---- en clásico el lente sigue contando la horda de antes
        g2=await c.new_page();E2=[];g2.on('pageerror',lambda e:E2.append(str(e)[:300]));await g2.goto('http://localhost:8766/index.html?clasico',wait_until='domcontentloaded');await g2.wait_for_timeout(1800)
        r=await g2.evaluate("(()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');"+INI+"P.binos=3;const n=N[0];return [CAMP.detNodo(n),!n.dd,CAMP.T.dados]})()")
        chk('con ?clasico el lente cuenta zombis como antes y no guarda nada nuevo en la casilla',re.match(r'^\d+ zombis$',r[0]) and r[1] and r[2]==0 and not E2,[r,E2])
        await b.close();print('t421:',OK,'OK',MAL,'MAL')
asyncio.run(main())
