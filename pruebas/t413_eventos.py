# 24-dic (v0.99.129) · EVENTOS RÁPIDOS de élites, minijefes y jefes en el combate con dados; los del mapa, apagados
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
BOT="""window.BOT=bien=>{let a=0,t0=0,gg=null;DREF.bot=(g,t,q,U)=>{if(g!==gg){gg=g;a=0;t0=t}const c=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
 if(!bien){if(q.k==='quieto'&&t-t0>600)g.down(t);if(q.k==='trilero'&&g.ok>=0)g.num(t,(g.ok+1)%3);return}
 if(q.k==='aro'&&g.auto(t))g.down(t);if(q.k==='esquiva'&&g.k&&t-a>420){a=t;g.dir(t,g.k)}if(q.k==='zafa'&&t-a>110){a=t;g.down(t)}if(q.k==='aguanta'){if(!a){a=1;g.down(t)}else if(g.auto())g.up(t)}if(q.k==='puntos'&&t-a>150&&g.O[0]){a=t;const [x,y]=c(g.O[0].e);g.down(t,x,y,U)}if(q.k==='ritmo'&&t>=g.sig-10)g.down(t);if(q.k==='trilero'&&g.ok>=0)g.num(t,g.ok)}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd1944_refl_visto',JSON.stringify({aro:1,esquiva:1,zafa:1,aguanta:1,puntos:1,ritmo:1,quieto:1,trilero:1}))}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await w(1500);await ev("document.querySelector('#intro')?.remove();0");await ev(BOT)
        r=await ev("[CAMP.T.brillo,CAMP.T.rama]");chk(r==[0,0],'los eventos del mapa (el brillo y la rama) están apagados '+str(r))
        r=await ev("""(()=>{const G=z=>z.jefe||DD_CR[z.cr]>=1100,f=[],u={};let n=0;for(const z of DD_Z){for(const h of z.hab){const q=DREF.de(z.n,h);if(G(z)&&h.k==='S'){n++;if(!q||!DREF.JG[q.k])f.push(z.n+' '+h.n);else u[q.k]=(u[q.k]||0)+1}else if(q)f.push('sobra '+z.n+' '+h.n)}}const T=Object.keys(DREF.MAPA).filter(k=>{const [a,b]=k.split('|'),z=DD_Z.find(z=>z.n===a);return !z||!z.hab.some(h=>h.n===b)});return {n,f:f.concat(T),u,e:DD_Z.filter(z=>G(z)&&!z.jefe).length,j:DD_Z.filter(z=>z.jefe).length}})()""")
        chk(not r['f'] and r['j']==17 and len(r['u'])==8,f"las {r['n']} habilidades fuertes de {r['e']} élites y {r['j']} jefes tienen evento, y nadie más {r['u']} {r['f'][:4]}")
        await ev("DADOS.abre();DADOS.cfg.mano=0;DADOS.cfg.L=['Mammon'];DADOS.cfg.ver='Mammon';DADOS.pinta();0");await w(300)
        r=await ev("[...document.querySelectorAll('.evs button')].map(b=>b.textContent)");chk(len(r)==3,'en el menú se pueden probar los de cada quien '+str(r))
        await ev("DADOS.cfg.ver='Caminante';DADOS.pinta();0");chk(await ev("!document.querySelector('.evs')"),'un zombi normal no trae')
        # los 8 juegos, bien y mal
        casos=[('Mammon','Onda del cobro'),('El Notario','Cláusula final'),('El Sastre','Le cose los ojos'),('La Entidad','El otro lado'),('Mammon','Se cobra solo'),('Abaddon','Plaga'),('Abaddon','Se lo lleva la nube'),('El Sastre','Costura'),('El Tamborilero','A mi ritmo'),('Azazel','La hora'),('Azazel','Ayer te vi morir'),('Legión','Uno de los nuestros')]
        jug="([n,h])=>{const f=DD_Z.find(z=>z.n===n),a=f.hab.find(x=>x.n===h);return DREF.juega({raiz:DADOS.raiz,nom:n,img:f.img,t:/mapa/.test(f.tipo)?2:1,h:a,q:DREF.de(n,a),L:DD_H.slice(0,3),prueba:0})}"
        for bien in (1,0):
            await ev(f"BOT({bien})");F=[]
            for n,h in casos:
                r=await ev(jug,[n,h])
                if r!=bien:F.append(h+' '+str(r))
            chk(not F,('jugándolos bien se libran' if bien else 'sin hacer nada, o tocando cuando no, les entra')+f' ({len(casos)} eventos de los 8 juegos) {F}')
        await ev("DREF.bot=null");chk(await ev("!document.querySelector('.ddQ')&&!DREF.act"),'al acabar no queda nada en la pantalla')
        # con ratón y teclado de verdad
        await ev(f"window.R=null;({jug})(['El Zancudo','Lo ensarta']).then(r=>window.R=r);0")
        for _ in range(400):
            if await ev("!!document.querySelector('.aB.ya')"):break
            await w(10)
        await g.keyboard.press('Space');await w(1400);chk(await ev("window.R")==1,'el aro con la barra ESPACIO')
        await ev(f"window.R=null;({jug})(['Bruto','Barrida']).then(r=>window.R=r);0");await w(1050);await g.mouse.move(640,400);await g.mouse.down();await g.mouse.move(640,330,steps=4);await g.mouse.up();await w(1400);chk(await ev("window.R")==1,'esquivar arrastrando con el ratón')
        await ev(f"window.R=null;({jug})(['Bruto','Barrida']).then(r=>window.R=r);0");await w(1050);await g.keyboard.press('ArrowDown');await w(1400);chk(await ev("window.R")==0,'para el otro lado: les entra')
        # en la pelea: la mitad y sin castigo, o completo con castigo
        pel="""async([bien,on])=>{localStorage.horda1944_reflejos=on?'1':'0';BOT(bien);DADOS.cfg.rap=1;DADOS.vel=4;DADOS.ojos=0;DADOS.refl=1;await DADOS.empieza(['Mammon']);for(let i=0;i<400&&DADOS.ocup;i++)await new Promise(r=>setTimeout(r,30));const D=DADOS.D,z=D.z[0],U=DADOS._;D.u.forEach(u=>{u.max=u.hp=900});D.evR=0;DREF.hist.length=0;const h=z.f.hab.find(h=>h.n==='Onda del cobro'),a=D.u.map(u=>u.hp);const m0=Math.random;await U.areaZ(z,h);const d=D.u.map((u,i)=>a[i]-u.hp),der=D.u.filter(u=>u.est.der).length,n1=DREF.hist.length,ev1=D.log.some(l=>/Evento rápido/.test(l[0]));await U.areaZ(z,h);const n2=DREF.hist.length;await U.areaZ(z,h,1);return {d,der,n1,n2,n3:DREF.hist.length,ev1}}"""
        r=await ev(pel,[1,1]);chk(len(set(r['d']))==1 and 1<=r['d'][0]<=9 and r['der']==0 and r['ev1'],'pelea: si la libran, mitad de daño y nadie derribado '+str(r));chk([r['n1'],r['n2'],r['n3']]==[1,1,2],'uno por ronda, y el de media vida siempre sale')
        r=await ev(pel,[0,1]);chk(len(set(r['d']))==1 and r['d'][0]>=3 and r['der']==6,'pelea: si fallas, completo y todos derribados '+str(r))
        r=await ev(pel,[1,0]);chk(r['n3']==0 and not r['ev1'],'con EVENTOS: NO se tira el d20 como siempre '+str(r['n3']))
        r=await ev("""async()=>{localStorage.horda1944_reflejos='1';BOT(1);DREF.hist.length=0;const D=DADOS.D;D.evR=0;const z=D.z[0];await DADOS._.areaZ(z,{k:'S',n:'Panza de gas',cd:13,at:'CON',d:'2d6',t:'veneno',q:'f',al:2,ef:[]});return DREF.hist.length}""");chk(r==0,'lo que no es suyo (gas, guarida) no abre evento')
        await ev("DREF.bot=null;DADOS.cierra&&0")
        chk(not E,'sin errores '+str(E[:3]));print('---',ok,'OK,',mal,'MAL');await b.close()
asyncio.run(main())
