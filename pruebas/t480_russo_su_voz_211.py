# t480 · v0.99.211 · RUSSO HABLA CON SU VOZ. Raúl (30-dic 13:19): «si grabalas». Antes le tocaban al azar el carácter, la voz y la biografía de un recluta y se quedaba callado al caer, fallar, curarse…
#   1) lo grabado: 50 frases (38 nuevas y 12 que ya estaban de cuando era héroe), con su texto en los dos idiomas y cada tramo dentro de su archivo;
#   2) su ficha: 24 años, estudiante de medicina, de Brooklyn, cálido; y siempre lo mismo, en 15 campañas nuevas;
#   3) en una pelea de la campaña dice las suyas en cada momento; a los demás no se les movió nada.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
CU=dict(d=8,m=8,k=5,f=6,j=3,c=4,x=2,h=4,g=2,l=2,p=3,b=3)
CAMPA="""async()=>{document.querySelector('#intro').style.display='none';CAMP.abrir();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const P=CAMP.P;if(!P.plantel.find(s=>s.nom==='Eddie Russo'))CAMP.c1Russo();const q=n=>P.plantel.find(s=>s.nom===n)||(n==='El Viejo'?(()=>{const s=CAMP.sold('El Viejo','zapador','D');s.ini=1;P.plantel.push(s);return s})():null),L=['El Viejo','Thomas Miller','Eddie Russo'].map(q),U=[CAMP.ddHeroe(1),...L.map(s=>CAMP.ddSold(s))];U[0].fila=0;U[1].fila=0;U[2].fila=1;U[3].fila=1;const bar=CAMP.ddBaraja(U);
 window.__pre=[];const _p=window.precargaVoz;window.precargaVoz=function(s){window.__pre.push(s);return _p&&_p.apply(this,arguments)};window.__vt=[];const _v=window.vozTramo;window.vozTramo=function(s,a,b){window.__vt.push([s,a,b]);return _v.apply(this,arguments)};
 window.__fin=DADOS.campana({U,Z:['Caminante','Soldado infectado'],bar,tab:'trinchera',mus:0});return U.map(u=>[u.nom,u.n,u.frq||null])}"""
# lo que dice «quien» en el momento q, n veces seguidas (de = quién lo cura o con qué lo mató)
DICE="""([quien,q,n,de])=>{const D=DADOS.D,A=DADOS._,u=D.u.find(x=>x.nom===quien),L=[];const d=typeof de==='string'?D.u.find(x=>x.nom===de):de;for(let i=0;i<n;i++){A.FRV.fin=0;A.FRV.i=0;A.FRV.t=-1e9;window.__vt.length=0;const hp=u.hp;u.hp=Math.max(1,hp);const r=A.dice(u,q,1,d);u.hp=hp;const g=document.querySelector('.ddGl');L.push([r,r?A.FRV.log[A.FRV.log.length-1][2]:null,g?g.textContent:'',(window.__vt[0]||[])[0]||null,g?g.className:''])}if(A.FRV.a)A.FRV.a.pause();document.querySelectorAll('.ddGl').forEach(e=>e.remove());return L}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def abre(idi):
            c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}"%idi);await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700);return c,g,E
        c,g,E=await abre('es');ev=g.evaluate
        # ============ 1. LO GRABADO ============
        d=await ev("""async()=>{const o={F:FRASES_D.russo,otros:Object.fromEntries(Object.keys(FRASES_D).filter(k=>k!=='russo').map(k=>[k,Object.values(FRASES_D[k]).flat().length])),t:[]};for(const v in FRASES_D)for(const q in FRASES_D[v])for(const l of FRASES_D[v][q])o.t.push([v,l.en.toLowerCase(),l.es.toLowerCase()]);const ac=new AudioContext();o.dur={};for(const f of ['fd-russo','fp-russo']){const r=await fetch('voz/'+f+'.mp3');o.dur['voz/'+f+'.mp3']=(await ac.decodeAudioData(await r.arrayBuffer())).duration}ac.close();return o}""")
        F=d['F'];L=[(q,l) for q in F for l in F[q]]
        chk('trae sus 50 frases, en los doce momentos',{q:len(F[q]) for q in F}==CU,{q:len(F[q]) for q in F})
        chk('todas con español e inglés, y sin las indicaciones de actuación',all(l['es'].strip() and l['en'].strip() and '[' not in l['en']+l['es'] and l['es'][0] not in '!~' for q,l in L))
        chk('las del parry van en su archivo aparte (así no se bajan si no hay parry) y las demás en el suyo',all(l['src']==('voz/fp-russo.mp3' if q in 'pb' else 'voz/fd-russo.mp3') for q,l in L))
        T={}
        for q,l in L:T.setdefault(l['src'],[]).append(l['tm'])
        chk('cada tramo cae dentro de su archivo, dura entre 1.5 y 5.2 s y no se encima con el siguiente',all(1.5<=b2-a<=5.2 and b2<=d['dur'][s]+.05 for s in T for a,b2 in T[s]) and all(x[1]<y[0] for s in T for x,y in zip(sorted(T[s]),sorted(T[s])[1:])),T)
        chk('ninguna es igual a la de otro soldado, ni en español ni en inglés',all(sum(t[1]==l['en'].lower() for t in d['t'])==1 and sum(t[2]==l['es'].lower() for t in d['t'])==1 for q,l in L),[l['en'] for q,l in L if sum(t[1]==l['en'].lower() for t in d['t'])!=1])
        chk('las que gritan van en mayúsculas y con globo de grito',all((l['e']=='grito')==(l['es']==l['es'].upper()) for q,l in L),[(l['es'],l['e']) for q,l in L if (l['e']=='grito')!=(l['es']==l['es'].upper())])
        chk('a los otros seis no se les movió ninguna',d['otros']=={'sanchez':55,'viejo':32,'dupree':32,'kaminski':32,'miller':32,'lujan':32},d['otros'])
        # ============ 2. SU FICHA ============
        r=await ev("""()=>{document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;const O=[];for(let i=0;i<15;i++){CAMP.turbo=true;CAMP.nueva();CAMP.P.plantel=CAMP.P.plantel.filter(s=>s.nom!=='Eddie Russo');CAMP.c1Russo();const s=CAMP.P.plantel.find(s=>s.nom==='Eddie Russo'),h=CAMP.ddSold(s);O.push(JSON.stringify([CAMP.perNom(s),CAMP.bioLin(s),CAMP.frTem(s),h.frq,h.oj]))}CAMP.turbo=false;const s=CAMP.P.plantel.find(s=>s.nom==='Eddie Russo');return {O:[...new Set(O)],per:CAMP.perTxt(s),bio:CAMP.bioTxt(s)}}""")
        chk('en 15 campañas nuevas siempre es él: cálido, 24 años, estudiante de medicina, de Brooklyn, y con su voz',len(r['O'])==1 and json.loads(r['O'][0])==['Cálido','24 años · Estudiante de medicina · Brooklyn','russo',['russo'],None],r['O'])
        chk('su ficha lo dice completo','Cálido' in r['per'] and 'no se duerme hasta que los revisa a todos' in r['per'] and 'no deja que nadie le diga doctor' in r['bio'],r)
        # ============ 3. EN LA PELEA ============
        u=await ev(CAMPA);ok=False
        for _ in range(700):
            await g.wait_for_timeout(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):ok=True;break
        chk('se abre una pelea de la campaña con Sánchez, El Viejo, Miller y Russo',ok and [x[0] for x in u][1:]==['El Viejo','Thomas Miller','Eddie Russo'],[u,E]);chk('Russo entra con su voz y los demás con la de siempre',[x[2] for x in u]==[None,None,None,['russo']],u)
        pre=await ev("window.__pre.slice()");chk('al empezar se baja su archivo de voz, ya no el de un recluta, y también el de su parry (desde la v0.99.212 el parry sale en la campaña)','voz/fd-russo.mp3' in pre and 'voz/fp-russo.mp3' in pre and not [x for x in pre if 'fr-' in x and 'miller' not in x and 'viejo' not in x],pre)
        for q,nom in dict(d='dispara',m='mata',k='pega un crítico',f='falla',j='se le traba',c='cae un compañero',h='lo hieren',g='ganan').items():
            S=await ev(DICE,['Eddie Russo',q,len(F[q])*2,{'t':'bala'} if q=='m' else None]);E1={l['es'] for l in F[q]}
            chk(f'cuando {nom} dice las {len(E1)} suyas, con globo y con su voz, sin repetir la misma dos veces al hilo',all(s[0] and s[1] in s[2] and s[3]=='voz/fd-russo.mp3' for s in S) and {s[1] for s in S}==E1 and all(a[1]!=b2[1] for a,b2 in zip(S,S[1:])),S)
        S=await ev(DICE,['Eddie Russo','m',40,{'t':'golpe'}]);chk('si lo mató a puñetazos no dice «Tiro limpio»; las otras siete sí',{s[1] for s in S}=={l['es'] for l in F['m'] if not l.get('bala')},{s[1] for s in S})
        S=await ev(DICE,['Eddie Russo','x',6,None]);chk('si alguien muere dice una de las dos de «Lo tenía…» y «Perdón»',{s[1] for s in S}=={l['es'] for l in F['x']} and all(s[3]=='voz/fd-russo.mp3' for s in S),S)
        S=await ev(DICE,['Eddie Russo','l',6,'Eddie Russo']);chk('si se cura solo dice «Como nuevo… Casi», no la de que lo curó otro',{s[1] for s in S}=={F['l'][0]['es']},S)
        S=await ev(DICE,['Eddie Russo','l',8,'Thomas Miller']);chk('si lo cura otro le tocan las dos',{s[1] for s in S}=={l['es'] for l in F['l']},S)
        S=await ev(DICE,['Thomas Miller','l',6,'Eddie Russo']);chk('Miller, curado por Russo, no le da las gracias a Luján',all('Luján' not in s[1] for s in S) and len(S)==6,S)
        S=await ev(DICE,['El Viejo','x',6,None]);V=await ev("[0,3].map(i=>FRASES_D.viejo.c[i].es)");chk('El Viejo sigue diciendo las de antes cuando alguien muere',{s[1] for s in S}==set(V),S)
        S=await ev(DICE,['Thomas Miller','m',26,{'t':'golpe'}]);chk('a Miller no se le quitó ninguna de cuando mata',len({s[1] for s in S})==14,len({s[1] for s in S}))
        chk('sin errores',not E,E[:3]);await g.screenshot(path='/tmp/t480.png');await c.close()
        # en inglés: el globo en inglés
        c,g,E=await abre('en');ev=g.evaluate;r=await ev("()=>{document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.c1Russo();CAMP.turbo=false;const s=CAMP.P.plantel.find(s=>s.nom==='Eddie Russo');return [CAMP.perNom(s),CAMP.bioTxt(s),CAMP.perTxt(s)]}");chk('en inglés: Warm, Medical student, y su historia en inglés',r[0]=='Warm' and '24 years old · Medical student · Brooklyn' in r[1] and "won't let anyone call him doctor" in r[1] and "won't sleep till he's looked at everybody" in r[2],r)
        await ev(CAMPA)
        for _ in range(700):
            await g.wait_for_timeout(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        S=await ev(DICE,['Eddie Russo','c',4,None]);chk('en inglés el globo sale en inglés',all(any(l['en'] in s[2] for l in F['c']) for s in S),S);chk('sin errores en inglés',not E,E[:3]);await b.close()
    print('t480:',len(OK),'ok',len(MAL),'MAL');sys.exit(1 if MAL else 0)
asyncio.run(main())
