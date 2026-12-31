# t483 · v0.99.214 · LA PELEA EN INGLÉS. Raúl, 31-dic 07:31: «Cambia a inglés las cartas como dices» (cartas, enemigos y registro de la pelea seguían solo en español).
#   1) los archivos: dados-en.js se carga después de i18n.js y antes que la pelea, y TODA carta, enemigo, ataque, estado, rasgo, combo, pasiva y pacto trae su inglés;
#   2) en inglés no queda español: las 180 cartas (y con pacto), las hojas y habilidades de los 70 enemigos, tus soldados, las reglas y el registro de peleas simuladas;
#   3) el idioma no toca las reglas: con la misma suerte la pelea sale idéntica en los dos, renglón por renglón y con los mismos números;
#   4) en español todo sigue en español; y se puede cambiar de idioma a media pelea;
#   5) en inglés también cabe todo: los nombres de los enemigos en su carta y en la fila, y el nombre y el dato de las 180 cartas, en pantalla y en celular;
#   6) una pelea dibujada en inglés, en pantalla y en celular: nada de lo que sale (textos, letreros, dados, globitos al pasar el mouse) está en español;
#   7) en la campaña: las cartas de dados en la tienda, la baraja y los pactos, la carta y la ficha de cada soldado; y a tu gente no se le traduce el nombre.
# t483 … <puerto> [partes]; sin partes, todas
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '1234567'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1500],flush=True)
# ¿queda español (o inglés)? ESP(texto, 'es'|'en') → las palabras de ese idioma que no son también del otro
LEX=r"""()=>{const {F,V}=tD._,W=/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g,lim=s=>String(s).replace(/&[a-z]+;/g,' ').replace(/<[^>]*?data-tip="([^"]*)"[^>]*>/g,' $1 ').replace(/<[^>]*>/g,' ');const S=new Set(),E=new Set();
 for(const o of [F,V])for(const k in o){(lim(k).match(W)||[]).forEach(w=>S.add(w.toLowerCase()));(lim(o[k]).match(W)||[]).forEach(w=>E.add(w.toLowerCase()))}
 const NOM='thomas miller eddie russo grimaldo sánchez kaminski dupree luján novak haskell whitaker brennan garand springfield colt mammon abaddon azazel legion kar luger sten m d xp hold the line let have it son ya ha no a o us man all one he his him it is as at in on to up of or so be'.split(' '),X={es:new Set([...S].filter(w=>!E.has(w)&&w.length>1)),en:new Set([...E].filter(w=>!S.has(w)&&w.length>1))};NOM.forEach(w=>{X.es.delete(w);X.en.delete(w)});
 window.LIMP=lim;window.ESP=(t,id)=>[...new Set((lim(t).match(W)||[]).map(w=>w.toLowerCase()).filter(w=>X[id||'es'].has(w)||(id||'es')==='es'&&/[áéíóúñ]/.test(w)&&!NOM.includes(w)))]}"""
TODO=r"""id=>{const o=[],K=k=>DADOS._[k],n={c:0,z:0},ve=(d,h)=>{const m=ESP(h,id);if(m.length)o.push([d,m.slice(0,8).join(' ')])};
 for(const k in DD_CARTAS){n.c++;ve('carta '+k,MANOD.naipe(DD_CARTAS[k]));ve('detalle '+k,MANOD.detalle(k));for(const p in DD_PAC)if(DD_PAC_OK(k,p))ve('pacto '+k+' '+p,MANOD.naipe(K('copia')(k+'~'+p)))}
 for(const f of DD_Z){n.z++;const x={f,at:f.at,est:{san:{n:2,k:2},tox:{n:1},que:{n:3},tum:1},cg:f.hab.map((_,i)=>i%2),hp:f.pg-3,lg:0,trae:[]};ve('habilidades '+f.n,K('habil')(x));ve('hoja '+f.n,DADOS.hoja(x));ve('hoja 2 '+f.n,DADOS.hoja(f))}return {n,o}}"""
# peleas simuladas con la suerte amarrada: [enemigos, renglones del registro, resultado]
SIM=r"""async n=>{const L=[],P=Array.prototype.push,Z=DD_Z.map(z=>z.n),C=Object.keys(DD_CARTAS),R0=Math.random;let x=1;const R=()=>{x=(x*1664525+1013904223)%4294967296;return x/4294967296},el=a=>a[Math.floor(R()*a.length)],out=[];
 for(let i=0;i<n;i++){x=i+501;Math.random=R;const E=Array.from({length:1+i%5},(_,j)=>j?el(Z):Z[(i*3)%Z.length]),b={};while(Object.keys(b).length<34)b[el(C)]=1;const l=[];Array.prototype.push=function(...a){if(a.length===1&&Array.isArray(a[0])&&a[0].length===3&&typeof a[0][0]==='string'&&typeof a[0][1]==='string'&&typeof a[0][2]==='number')P.call(l,a[0][0]);return P.apply(this,a)};
  let r;try{r=await DADOS.simula(E,b)}catch(e){r=String(e)}finally{Array.prototype.push=P;Math.random=R0}out.push([E.join(),l,JSON.stringify(r),[...new Set(l.flatMap(t=>ESP(t,LANG==='en'?'es':'en').map(w=>w+' ← '+t)))].slice(0,3)])}return out}"""
OJO=r"""()=>{window.__M=new Map();window.__V=0;const ve=(t,d)=>{t=String(t||'').trim();if(!t)return;__V++;const m=ESP(t,'es');if(m.length)__M.set(d+'|'+LIMP(t).replace(/\s+/g,' ').slice(0,160),m.join(' '))},A=['title','data-tip','aria-label','placeholder'];
 const nodo=n=>{if(n.nodeType===3)return ve(n.data,'texto');if(n.nodeType!==1||/STYLE|SCRIPT/.test(n.tagName))return;const w=document.createTreeWalker(n,5);let q=n;do{if(q.nodeType===3){if(!q.parentElement||!/STYLE|SCRIPT/.test(q.parentElement.tagName))ve(q.data,'texto')}else for(const a of A)if(q.hasAttribute&&q.hasAttribute(a))ve(q.getAttribute(a),a)}while(q=w.nextNode())};
 new MutationObserver(L=>L.forEach(m=>{if(m.type==='characterData')nodo(m.target);else if(m.type==='attributes')ve(m.target.getAttribute(m.attributeName),m.attributeName);else m.addedNodes.forEach(nodo)})).observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:A});
 const f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t){ve(t,'dibujado');return f.apply(this,arguments)}}"""
# el bot juega una pelea DIBUJADA (y de vez en cuando abre una ficha)
BOT=r"""([Z,s])=>{let x=s;const R0=Math.random;Math.random=()=>{x=(x*1664525+1013904223)%4294967296;return x/4294967296};DADOS._.parBot=()=>[0,1,2][Math.floor(Math.random()*3)];const C=Object.keys(DD_CARTAS),b={};while(Object.keys(b).length<40)b[C[Math.floor(Math.random()*C.length)]]=1;
 window.__fin=0;window.__j=0;window.__er=[];const _=DADOS._,w=ms=>new Promise(r=>setTimeout(r,ms)),cl=q=>{const e=DADOS.raiz.querySelector(q);if(e){e.click();return 1}};
 (async()=>{DADOS.modo(1);DADOS.empieza(Z,b);DADOS.vel=6;let vac=0,n=0;while(!window.__alto){const D=DADOS.D;if(!D||D.fin){if(vac++>25)break;await w(60);continue}const u=D.i>=0?_.turno():null;if(DADOS.ocup||D.ini||!u||u.lado!=='u'){await w(40);continue}DADOS.vel=6;
  if(++n%5===0){const L=[...DADOS.raiz.querySelectorAll('.ddC')],e=L[Math.floor(Math.random()*L.length)];if(e){try{_.derecho({target:e,preventDefault(){},stopPropagation(){}})}catch(q){}await w(40);e.click();await w(40);cl('.ddM [data-dd]');DADOS.pinta()}}
  let O=[];try{O=_.opciones(u)}catch(e){__er.push(String(e))}
  if(O.length&&!(u.acc&&u.rap)){const o=O[Math.floor(Math.random()*Math.min(4,O.length))];__j++;try{await Promise.race([_.usa(u,o,o.f),w(9000)])}catch(e){__er.push(o.a.id+' '+String(e))}await w(30);u.ju=(u.jr===D.ronda?u.ju||0:0)+1;u.jr=D.ronda;if(u.ju<4)continue}
  if(!cl('[data-dd=pasa]'))await w(60);await w(60)}window.__fin=1})().catch(e=>window.__fin='ERR '+e)}"""
def de(f,n):
    t=open(os.path.join(AQUI,f),encoding='utf8').read();return t
async def abre(b,ID='en',vp=None,**k):
    c=await b.new_context(viewport=vp or dict(width=1280,height=720),**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{if(!localStorage.getItem('horda1944_idioma'))localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2,d:2}))}catch(e){}"%ID)
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);await g.evaluate(LEX);return c,g,E
async def libre(g,n=600):
    for _ in range(n):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!document.querySelector('.ddPy')&&!!document.querySelector('.tn')"):return True
    return False
MENU="([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}"
async def p1(b):
    s=open(JUEGO+'/campana.js',encoding='utf8').read();v=int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1));chk('la versión es la 0.99.214 o posterior',v>=214,v)
    ix=open(JUEGO+'/index.html',encoding='utf8').read();S=re.findall(r'<script src="([^"]+)"',ix);i=S.index('dados-en.js') if 'dados-en.js' in S else -1
    chk('dados-en.js se carga una vez, después de i18n.js y antes que todo lo de la pelea y la campaña',S.count('dados-en.js')==1 and S.index('i18n.js')<i and all(S.index(f)>i for f in S if (f.startswith('dados') and f!='dados-en.js') or f=='campana.js'),S)
    c,g,E=await abre(b);r=await g.evaluate(r"""()=>{const {V}=tD._,H=k=>Object.prototype.hasOwnProperty.call(V,k),f=[],n={};const ve=(t,k)=>{if(!k)return;n[t]=(n[t]||0)+1;if(!H(k)&&!(t==='orden'))f.push(t+': '+String(k).slice(0,80))};
      Object.values(DD_CARTAS).forEach(c=>{ve('carta',c.n);ve('texto de carta',c.x);ve('familia',c.de&&DD_CLASE[c.de])});DD_Z.forEach(z=>{ve('enemigo',z.n);ve('tipo',z.tipo);z.atq.forEach(a=>ve('ataque',a.n));z.hab.forEach(a=>ve('habilidad',a.n));if(z.gua)ve('guarida',z.gua.n);z.atq.concat(z.hab).forEach(a=>a.t&&ve('daño',DD_TP[a.t]||a.t))});
      for(const [t,o] of [['estado',DD_EST],['efecto',DD_EFE],['rasgo',DD_RAS],['reacción',DD_REA],['pasiva',DD_PAS]])for(const k in o){ve(t,o[k][0]);ve(t,o[k][1])}DD_COMBO.forEach(c=>ve('combo',c[2]));for(const k in DD_PAC)DD_PAC[k].forEach(x=>ve('pacto',x));for(const k in DD_MEJN)ve('mejora',DD_MEJN[k][0]);DD_H.concat(DD_H2).forEach(h=>{ve('clase',h.cl);h.ac.forEach(a=>{ve('ataque base',a.n);ve('ataque base',a.x)})});
      const raro=[];for(const o of [tD._.F,tD._.V])for(const k in o)if(/[¡¿]|[a-z]*[áéíóúñ]/.test(o[k].replace(/Sánchez|Luján/gi,'')))raro.push(o[k].slice(0,60));return {n,f,raro}}""")
    chk(f"todo trae su inglés: {r['n']}",r['n']['carta']>=180 and r['n']['enemigo']>=70 and r['n']['combo']>=162 and not r['f'],r['f'][:20]);chk('ningún texto en inglés trae acentos ni ¡¿ del español',not r['raro'],r['raro'][:10]);chk('sin errores al cargar',not E,E);await c.close()
async def p2(b):
    c,g,E=await abre(b);r=await g.evaluate(TODO,'es');chk(f"en inglés: las {r['n']['c']} cartas y los {r['n']['z']} enemigos, con sus detalles, hojas y pactos, sin una palabra en español",r['n']['c']>=180 and r['n']['z']>=70 and not r['o'],(len(r['o']),r['o'][:8]))
    await g.evaluate(MENU,[['Caminante','Bruto']]);await g.wait_for_timeout(300);o=[]
    for q in ("","[data-dd=reg]","[data-dd=arma]"):
        if q:await g.evaluate("q=>{const e=document.querySelector('#dd '+q)||document.querySelector(q);e&&e.click()}",q);await g.wait_for_timeout(300)
        o+=await g.evaluate("q=>{const h=DADOS.raiz.cloneNode(true);h.querySelectorAll('style,script').forEach(e=>e.remove());return ESP(h.innerHTML,'es').map(w=>q+' '+w)}",q);await g.keyboard.press('Escape');await g.wait_for_timeout(120)
        if q=='[data-dd=reg]':await g.evaluate("()=>{DADOS.cierra();DADOS.abre();DADOS.pinta()}")
    chk('«Probar enemigos», las reglas y «Arma tu baraja», en inglés',not o,o[:12])
    r=await g.evaluate(SIM,40);chk(f"el registro de {len(r)} peleas ({sum(len(x[1]) for x in r)} renglones) sale todo en inglés",sum(len(x[1]) for x in r)>1500 and not any(x[3] for x in r),[x[3] for x in r if x[3]][:6]);chk('sin errores',not E,E);await c.close()
async def p3(b):
    R={}
    for ID in ('es','en'):
        c,g,E=await abre(b,ID);R[ID]=await g.evaluate(SIM,40);chk(f'{ID}: sin errores en las peleas',not E and not any('Error' in x[2] for x in R[ID]),E or [x[2][:200] for x in R[ID] if 'Error' in x[2]][:2]);await c.close()
    a,z=R['es'],R['en'];chk('con la misma suerte, las 40 peleas acaban idénticas en los dos idiomas',all(x[2]==y[2] and len(x[1])==len(y[1]) for x,y in zip(a,z)),[(x[0],len(x[1]),len(y[1])) for x,y in zip(a,z) if x[2]!=y[2] or len(x[1])!=len(y[1])][:4])
    num=lambda t:sorted(re.findall(r'\d+',t));m=[(u,v) for x,y in zip(a,z) for u,v in zip(x[1],y[1]) if num(u)!=num(v)];chk('cada renglón dice los mismos números',not m,m[:4]);chk('y no es el mismo texto: en inglés sí cambió',sum(u!=v for x,y in zip(a,z) for u,v in zip(x[1],y[1]))>.98*sum(len(x[1]) for x in a),'')
    chk('en español el registro sigue en español',not any(x[3] for x in a),[x[3] for x in a if x[3]][:5])
async def p4(b):
    c,g,E=await abre(b,'es');r=await g.evaluate("()=>[tD.v('Caminante 2'),tD('FALLA'),tD`${'Bruto'} avanza.`,tD.en(),DADOS._.cxtz]");chk('en español regresa lo mismo que recibe',r[:4]==['Caminante 2','FALLA','Bruto avanza.',False],r)
    r=await g.evaluate(TODO,'en');chk('en español, ni una palabra en inglés en las cartas ni en los enemigos',not r['o'],(len(r['o']),r['o'][:8]))
    await g.evaluate(MENU,[['Bruto','Caminante','Caminante']]);await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]');await libre(g);T="()=>[document.querySelector('.ddC.z .pi b').textContent,document.querySelector('.ddA .g-d,.ddA span')?document.querySelector('.ba .bs em').textContent:'',[...document.querySelectorAll('.ddT button,.ba button')].map(e=>e.textContent).join('|')]"
    a=await g.evaluate(T);await g.evaluate("()=>{ponerIdioma('en');DADOS.pinta()}");await g.wait_for_timeout(200);z=await g.evaluate(T);await g.evaluate("()=>{ponerIdioma('es');DADOS.pinta()}");await g.wait_for_timeout(200);y=await g.evaluate(T)
    chk('a media pelea se cambia de idioma y de regreso',a[0]=='Bruto' and z[0]=='Brute' and 'TERMINAR TURNO' in a[2] and 'END TURN' in z[2] and y==a,[a,z,y]);chk('sin errores',not E,E);await c.close()
async def p5(b):
    MIDE=re.search(r'MIDE="""(.*?)"""',de('t471_nombres_largos_202.py',0),re.S).group(1);CART=re.search(r'r=await g\.evaluate\("""(\(\)=>\{const R=DADOS\.raiz,h=document\.createElement.*?)"""\)',de('t479_cartas_de_apoyo_210.py',0),re.S).group(1)
    for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
        c,g,E=await abre(b,'en',vp);N=await g.evaluate("DD_Z.map(z=>z.n)");await g.evaluate(MENU,[['Caminante','Soldado infectado','Corredor','Bruto']]);await g.wait_for_timeout(300)
        r=await g.evaluate("()=>[...document.querySelectorAll('.ddG')].map(e=>{const u=e.querySelector('u'),q=u.querySelector('.nw'),a=q.getBoundingClientRect(),b=e.getBoundingClientRect();return [q.textContent,(a.left-b.left)/b.width,(b.right-a.right)/b.width]})");chk(f'{nom}: en «Test enemies» caben los {len(r)} nombres',len(r)>=60 and all(x[1]>.07 and x[2]>.07 for x in r),[x for x in r if not(x[1]>.07 and x[2]>.07)])
        await g.click('[data-dd=arma]');await g.wait_for_timeout(300);r=await g.evaluate("()=>{const t=document.createRange();t.selectNodeContents(document.querySelector('.ddK h2'));return [document.querySelector('.ddK .re').getBoundingClientRect().left-t.getBoundingClientRect().right,[...document.querySelectorAll('.tabs button')].filter(e=>e.scrollHeight>e.clientHeight+2||e.querySelector('b').getClientRects().length>1).map(e=>e.textContent)]}");chk(f'{nom}: en «Build your deck» la pastilla no tapa el título y las pestañas van en su lugar',r[0]>0 and not r[1],r)
        await g.click('[data-dd=va]');await libre(g);await g.wait_for_timeout(300);nz=await g.evaluate("DADOS.D.z.length");R=[]
        for num in (0,1):
            for i in range(0,len(N),nz):
                for x in await g.evaluate(MIDE,[N[i:i+nz],num]):x['num']=num;R.append(x)
        chk(f'{nom}: los {len(N)} nombres en inglés caben completos en su carta, también con número',len(R)==2*len(N) and all(x['izq']>1 and x['der']>1 and not x['corta'] for x in R),[x for x in R if not(x['izq']>1 and x['der']>1 and not x['corta'])][:4]);C={}
        for x in R:
            if not x['num']:C.setdefault(x['ft'],[]).append(x['n'])
        chk(f'{nom}: en la fila caben y ninguno se confunde con otro',all(x['fi']>-1 and x['fd']>-1 for x in R) and all(len(v)==1 for v in C.values()),{k:v for k,v in C.items() if len(v)>1} or [(x['ft'],x['fi'],x['fd']) for x in R if not(x['fi']>-1 and x['fd']>-1)][:5])
        r=await g.evaluate(CART);chk(f"{nom}: en las {r['n']} cartas el nombre y el dato se leen completos",r['n']>=180 and not r['o'],r['o'][:8])
        r=await g.evaluate("""()=>{const o=[];document.querySelectorAll('.ddC .pi b,.ba b,.ba button,.to button,.fms b,.mo span').forEach(e=>{if(e.offsetParent&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline')o.push([e.className||e.tagName,e.textContent.slice(0,40),e.scrollWidth-e.clientWidth])});return o}""");chk(f'{nom}: los botones y los nombres de tus soldados no se cortan',not r,r[:8]);chk(f'{nom}: sin errores',not E,E);await c.close()
async def p6(b):
    for vp,nom,Z,s in ((dict(width=1280,height=720),'pantalla',['Bruto','Monaguillo','Oficial infectado','Usurero'],31),(dict(width=844,height=390),'celular',['El Payaso','Soldado infectado','Cortacables'],77)):
        c,g,E=await abre(b,'en',vp);await g.evaluate(OJO);await g.evaluate("()=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=1;DADOS.cfg.dif=1}");await g.evaluate(BOT,[Z,s])
        for _ in range(120):
            await g.wait_for_timeout(500)
            if await g.evaluate("window.__fin!==0"):break
        await g.evaluate("window.__alto=1");r=await g.evaluate("()=>({v:__V,j:__j,er:__er,mal:[...__M].map(x=>x[1]+' ← '+x[0])})")
        chk(f"{nom}: una pelea dibujada en inglés ({r['j']} jugadas, {r['v']} textos) sin nada en español",r['j']>=5 and r['v']>4000 and not r['mal'],r['mal'][:12] or r);chk(f'{nom}: sin errores',not E and not r['er'],(E+r['er'])[:4]);await c.close()
async def p7(b):
    c,g,E=await abre(b,'en');r=await g.evaluate(r"""()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const C=CAMP.CARTAS,o=[],K=Object.keys(C).filter(k=>/^d_[a-z0-9]+$/i.test(k));let ig=0;
      K.forEach(k=>{const m=ESP(C[k].n[1]+' '+C[k].x[1],'es'),q=ESP(C[k].n[0]+' '+C[k].x[0],'en');if(m.length)o.push(['en',k,m.join(' ')]);if(q.length)o.push(['es',k,q.join(' ')]);const d=DD_CARTAS[C[k].dd];if(C[k].n[0]!==d.n||!C[k].x[0].endsWith(d.x))ig++;for(const p in DD_PAC)if(CAMP.pacOk(k,p)){const j=C[CAMP.pacGen(k,p)],w=ESP(j.n[1]+' '+j.x[1],'es');if(w.length)o.push(['pacto',k+p,w.join(' ')])}});return {n:K.length,o,ig,x:C.d_cabeza.x,nm:C.d_cabeza.n}}""")
    chk(f"campaña: las {r['n']} cartas de dados en los dos idiomas, y también con pacto",r['n']>=180 and not r['o'] and not r['ig'] and r['nm']==['Tiro a la cabeza','Headshot'] and r['x'][1].startswith('Action · Marksman · 4d10+4'),r)
    r=await g.evaluate(r"""async()=>{const P=CAMP.P,o=[];if(!P.plantel.find(s=>s.nom==='Eddie Russo'))try{CAMP.c1Russo()}catch(e){}const L=P.plantel.slice(),U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s)).filter(Boolean)];const J=U[1];const n0=[J.nom,J.cor];
      tD.per([].concat('Jack Muro','Muro'));const a=[tD.v('Muro'),tD.v('Caminante')];tD.per([]);const z=[tD.v('Muro')];
      L.forEach(s=>{for(const f of ['ddCartaX','ddIns'])if(typeof CAMP[f]==='function'){const m=ESP(CAMP[f](s),'es');if(m.length)o.push([f,s.nom,m.join(' ')])}});return {n:U.length,o,a,z,n0,f:['ddCartaX','ddIns'].map(f=>typeof CAMP[f])}}""")
    chk('a tu gente no se le traduce el nombre aunque se llame como una carta',r['a']==['Muro','Walker'] and r['z']==['Wall'],r);chk('la ficha de cada soldado sale en inglés',not r['o'],r['o'][:6])
    await g.evaluate(OJO);r=await g.evaluate(r"""async()=>{const P=CAMP.P,q=n=>P.plantel.find(s=>s.nom===n),U=[CAMP.ddHeroe(1),...['El Viejo','Thomas Miller','Luján'].map(q).filter(Boolean).map(s=>CAMP.ddSold(s))],bar=CAMP.ddBaraja(U);window.__p=DADOS.campana({U,Z:['Caminante','Soldado infectado','Corredor'],bar,tab:'trinchera',mus:0});return U.map(u=>u.cor)}""")
    await libre(g);await g.wait_for_timeout(500);r2=await g.evaluate(r"""()=>({n:[...document.querySelectorAll('.ddC.u .pi b')].map(e=>e.textContent),pie:[...new Set([...document.querySelectorAll('.ddA em')].map(e=>e.textContent))],mal:[...__M].map(x=>x[1]+' ← '+x[0])})""")
    chk('la pelea de la campaña en inglés: «Old Man», los demás con su nombre, y el pie de las cartas dice la clase','Old Man' in r2['n'] and 'Miller' in r2['n'] and not any('KAMINSKI' in x or 'VIEJO' in x for x in r2['pie']) and not r2['mal'],[r,r2]);chk('sin errores en la campaña',not E,E);await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for q in PARTE:
            print('—— parte',q,flush=True)
            await {'1':p1,'2':p2,'3':p3,'4':p4,'5':p5,'6':p6,'7':p7}[q](b)
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
