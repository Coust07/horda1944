# t453 · v0.99.183 · LAS FRASES DEL PARRY. Raúl (27-dic): «Sí y graba frases para esas situaciones» · «son para cada ocasión, ¿verdad? Cuando es parry, cuando fallan y cuando es verde».
#   p = parry exacto (3 por soldado) · b = bloqueo a medias, el verde (3 por soldado) · si falla: las de herido (h) que ya tenía. 36 tomas nuevas en voz/fp-<quien>.mp3.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
SEIS=['sanchez','viejo','dupree','kaminski','miller','lujan']
# un golpe normal del zombi zn al soldado un con el d20 que conecta; off = cuándo toca el jugador respecto al cierre del aro (ms), None = no toca. Devuelve lo que se dijo y lo que sonó.
GOLPE="""async([zn,un,off,pre])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(q=>q.n===zn),u=D.u.find(q=>q.n===un);D.u.forEach(q=>{q.est={};q.tmp=0;q.hp=q.max;q.ctrU=1});D.z.forEach(q=>{q.est={};q.dist=0;q.hp=q.max=200});D.barr=0;
 A.FRV.fin=0;A.FRV.i=0;A.FRV.t=-1e9;document.querySelectorAll('.ddGl').forEach(e=>e.remove());window.__vt=[];
 if(pre)(new Function('D','u','z','A',pre))(D,u,z,A);A.parBot=()=>off;DADOS.forza([19]);const h0=u.hp,L0=A.FRV.log.length;let gl='';const mo=new MutationObserver(M=>M.forEach(m=>m.addedNodes.forEach(e=>{if(e.classList&&e.classList.contains('ddGl'))gl=e.textContent})));mo.observe(DADOS.raiz,{childList:true,subtree:true});
 await A.pega(z,z.f.atq[0],{u});mo.disconnect();DADOS.forza([]);A.parBot=null;
 return {r:A.parUlt&&A.parUlt.r,dan:h0-u.hp,hp:u.hp,max:u.max,dijo:A.FRV.log.slice(L0),globo:gl,sono:window.__vt.slice()}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        F=[];g.on('response',lambda r:F.append((r.url.split('/')[-1],r.status)) if '/voz/fp-' in r.url else None)
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)

        # ============ 1. LO GRABADO ============
        d=await ev("""async()=>{const O={};for(const v of %s){const F=FRASES_D[v]||{},o=O[v]={k:Object.keys(F),p:F.p||[],b:F.b||[]};const r=await fetch('voz/fp-'+v+'.mp3');o.st=r.status;o.kb=Math.round((await r.clone().arrayBuffer()).byteLength/1024);
          const ac=new (window.AudioContext||window.webkitAudioContext)();o.dur=(await ac.decodeAudioData(await r.arrayBuffer())).duration;ac.close()}return O}"""%json.dumps(SEIS))
        chk('los seis traen sus 3 frases de parry exacto (p) y sus 3 de bloqueo a medias (b)',all(len(d[v]['p'])==3 and len(d[v]['b'])==3 for v in SEIS),{v:(len(d[v]['p']),len(d[v]['b'])) for v in SEIS})
        L=[(v,q,l) for v in SEIS for q in 'pb' for l in d[v][q]]
        chk('son 36 y cada una apunta a voz/fp-<quien>.mp3, con texto en español y en inglés',len(L)==36 and all(l['src']=='voz/fp-%s.mp3'%v and l['es'].strip() and l['en'].strip() and not l['en'].startswith('[') for v,q,l in L),[(v,l) for v,q,l in L if l['src']!='voz/fp-%s.mp3'%v][:3])
        chk('los seis archivos de voz están y se pueden decodificar',all(d[v]['st']==200 and d[v]['dur']>8 for v in SEIS),{v:(d[v]['st'],d[v]['kb'],round(d[v]['dur'],1)) for v in SEIS})
        chk('cada tramo cae dentro de su archivo, dura entre 0.8 y 3.6 s, y no se encima con el siguiente',all(0<=l['tm'][0]<l['tm'][1]<=d[v]['dur']+.05 and .8<=l['tm'][1]-l['tm'][0]<=3.6 for v,q,l in L) and all(a['tm'][1]<=b2['tm'][0] for v in SEIS for a,b2 in zip((d[v]['p']+d[v]['b'])[:-1],(d[v]['p']+d[v]['b'])[1:])),[(v,l['en'],l['tm']) for v,q,l in L if not .8<=l['tm'][1]-l['tm'][0]<=3.6])
        chk('las frases que gritan salen con globo de grito y las demás con globo normal',all((l['e']=='grito')==(l['es']==l['es'].upper() and any(ch.isalpha() for ch in l['es'])) for v,q,l in L),[(l['es'],l['e']) for v,q,l in L if (l['e']=='grito')!=(l['es']==l['es'].upper())])
        chk('no se repite ninguna frase entre las 36',len({l['en'] for v,q,l in L})==36 and len({l['es'] for v,q,l in L})==36)
        chk('y a las frases de antes no se les movió nada: Sánchez conserva sus 13 claves y los otros cinco sus 7',[len(d[v]['k'])-2 for v in SEIS]==[13,7,7,7,7,7] and await ev("FRASES_D.sanchez.h.length>0&&FRASES_D.sanchez.h.every(l=>l.src==='voz/fd-sanchez.mp3')"),{v:d[v]['k'] for v in SEIS})

        # ============ 2. EN LA PELEA ============
        await ev("window.__pre=[];const _p=window.precargaVoz;window.precargaVoz=function(s){window.__pre.push(s);return _p&&_p.apply(this,arguments)};window.__vt=[];const _v=window.vozTramo;window.vozTramo=function(s,a,b){window.__vt.push([s,a,b]);return _v.apply(this,arguments)};0")
        await ev("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=1;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Soldado infectado','Perro infectado'];DADOS.pinta();0")
        await ev("DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        for _ in range(400):
            if await ev("(()=>{const D=DADOS.D;return !DADOS.ocup&&!document.querySelector('.ddPy')&&D.u.some(u=>u.id===D.ord[D.i])})()"):break
            await w(100)
        await ev("localStorage.setItem('nmd1944_parry_visto','{\"n\":2}');0")
        U=await ev("DADOS.D.u.map(u=>u.n)");pre=await ev("window.__pre.slice()")
        chk('al empezar la pelea de «Probar enemigos» se precargan las voces del parry de los que están',len(U)>=2 and all(('voz/fp-%s.mp3'%k) in pre for k in await ev("DADOS.D.u.map(u=>({'Sánchez':'sanchez','El Viejo':'viejo','Dupree':'dupree','Kaminski':'kaminski','Miller':'miller','Luján':'lujan'})[u.n]).filter(Boolean)")),[U,pre])
        fr=await ev("({p:DADOS._.FRP.p,b:DADOS._.FRP.b,h:DADOS._.FRP.h})")
        chk('qué tan seguido: casi siempre en el parry exacto (85 %), la mitad de las veces en el verde (50 %); herido sigue igual (55 %)',fr=={'p':.85,'b':.5,'h':.55},fr)
        await ev("DADOS._.FRP.p=1;DADOS._.FRP.b=1;DADOS._.FRP.h=1;0")
        G=lambda zn,un,off,pre='':g.evaluate(GOLPE,[zn,un,off,pre])
        KN={'Sánchez':'sanchez','El Viejo':'viejo','Dupree':'dupree','Kaminski':'kaminski','Miller':'miller','Luján':'lujan'}
        for un in [n for n in U if n in KN]:
            k=KN[un];P=[l['es'] for l in d[k]['p']];B=[l['es'] for l in d[k]['b']]
            r=await G('Rezagado',un,0)
            chk(f'{un} · PARRY EXACTO: dice una de sus tres frases de parry, con globo y con su voz',r['r']==2 and len(r['dijo'])>=1 and r['dijo'][0][0]==un and r['dijo'][0][1]=='p' and r['dijo'][0][2] in P and r['dijo'][0][2] in r['globo'] and len(r['sono'])>=1 and r['sono'][0][0]=='voz/fp-%s.mp3'%k,r)
            r=await G('Rezagado',un,-130)
            chk(f'{un} · VERDE: ya que le pegaron, dice una de sus tres frases de bloqueo a medias',r['r']==1 and r['dan']>0 and [x[1] for x in r['dijo']]==['b'] and r['dijo'][0][2] in B and r['dijo'][0][2] in r['globo'] and r['sono'][0][0]=='voz/fp-%s.mp3'%k,r)
            r=await G('Rezagado',un,None)
            chk(f'{un} · FALLA: no dice nada de parry ni de bloqueo',r['r']==0 and r['dan']>0 and not [x for x in r['dijo'] if x[1] in 'pb'],r)
        un=[n for n in U if n in KN][0];k=KN[un]
        # con poca vida gana la frase de herido
        r=await G('Rezagado',un,-130,"u.hp=Math.max(4,Math.ceil(u.max*.3))")
        chk('VERDE con poca vida: se duele con su frase de herido y no presume el bloqueo',r['r']==1 and r['hp']>0 and [x[1] for x in r['dijo']]==['h'] and r['sono'][0][0]=='voz/fd-%s.mp3'%k,r)
        r=await G('Rezagado',un,None,"u.hp=Math.max(6,Math.ceil(u.max*.3))")
        chk('FALLA con poca vida: la frase de herido de siempre',r['r']==0 and (r['hp']<=0 or [x[1] for x in r['dijo']]==['h']),r)
        # seis parrys seguidos: salen las tres frases y nunca la misma dos veces al hilo (van por bolsa, como las demás)
        # (si el golpe de arriba lo tiró, un compañero le grita: se espera a que acabe para que no se cuente aquí)
        await w(3000);S=[]
        for _ in range(6):
            r=await G('Rezagado',un,0);S.append(r['dijo'][0][2] if r['dijo'] else None)
        chk('seis parrys seguidos: salen sus tres frases y nunca la misma dos veces al hilo',len(set(S))==3 and None not in S and all(x!=y for x,y in zip(S,S[1:])),S)
        # no corta a un crítico ni a una caída: si alguien está diciendo algo más importante, se calla
        r=await G('Rezagado',un,0,"A.FRV.fin=performance.now()+9000;A.FRV.i=4")
        chk('si alguien está diciendo algo más importante (una caída), el parry no lo corta',r['r']==2 and not r['dijo'],r)
        r=await G('Rezagado',un,-130,"A.FRV.fin=performance.now()+9000;A.FRV.i=1")
        chk('y la del verde no corta a nadie que esté hablando',r['r']==1 and not [x for x in r['dijo'] if x[1]=='b'],r)
        # con EVENTOS apagado no hay aro y no hay frases
        await ev("DADOS.refl=0;0");r=await G('Rezagado',un,0);await ev("DADOS.refl=1;0")
        chk('con EVENTOS apagado no hay aro ni frases de parry',not [x for x in r['dijo'] if x[1] in 'pb'] and r['dan']>0,r)
        chk('los archivos de voz que pidió el juego respondieron bien',len(F)>=1 and all(s in(200,206,304) for _,s in F),F[:8])
        chk('sin errores de JavaScript',not E,E[:3])
        v=await ev("(document.body.innerText.match(/v0\\.99\\.\\d+/)||[''])[0]")
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');
    if MAL:print('MAL:',MAL)
asyncio.run(main())
