# v0.99.155 · FOGATAS (Raúl, 26-dic 00:12 y 00:14).
# 1) Las 8 fotos de la fogata (fog-<quien>.jpg): «están cambiadas las fotos, el viejo se ve súper joven», «ocupamos imágenes para todos en la fogata».
# 2) fogatas-mapa1.zip: Sánchez dice en voz alta la respuesta que escoges (op.v → voz/cam1-respuestas.mp3) y «Come callado» suena (sfx/cam1-come.mp3).
# 3) fogatas-mapa2.zip, completo: Miller, El Viejo y la mesa (CAM2), líneas con condición {si}, lo que se ve si falta alguno, sueltas y diálogos del mapa 2.
import asyncio,json,os,re,subprocess,sys
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,d=''):
    global OK,MAL
    if c:OK+=1;print('OK ',n)
    else:MAL+=1;print('MAL',n,'::',str(d)[:900])
M='/home/claude/mazo/';URL=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8766/index.html'
def datos(f,nom):
    s=open(M+f,encoding='utf8').read();i=s.index('const '+nom+'=')+len(nom)+7;return json.JSONDecoder().raw_decode(s[i:])[0]
def dur(f):
    return float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',M+f],capture_output=True,text=True).stdout.strip() or 0)
def ids(x,L):
    if isinstance(x,str):L.append(x)
    elif isinstance(x,list):
        for y in x:ids(y,L)
    elif isinstance(x,dict):
        for k,y in x.items():
            if k in('l','r','cierre','pasos','op','v'):ids(y,L)
    return L
def son(l,C,i):
    a=[k for k in C['t'] if i in C['t'][k]][0];t=C['t'][a][i]
    try:f=[float(x) for x in l[3].split(',')]
    except ValueError:return False
    return len(f)==2 and abs(f[0]-t[0])<.006 and abs(f[1]-t[1])<.006
FOTOS=['miller','viejo','lujan','kaminski','dupree','novak','haskell','whitaker']
AYU=r"""window.__A=[];{const p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){__A.push(this.src);return p0.apply(this,arguments)}}
// corre la plática que toque escogiendo estas respuestas (por su lugar en la lista que se enseña). Regresa cada línea [quién, texto, clase, tramo de voz que sonó, foto], los sonidos y las opciones que se vieron
window.corre=async ops=>{__A.length=0;const L=[],O=[],el=document.getElementById('fogata'),d=el.querySelector('.fogDlg'),sig=ms=>new Promise(r=>setTimeout(r,ms));let a0=0;el.querySelector('.sentarse').click();await sig(120);
 for(let n=0,i=0;n<4000&&(n<8||el.classList.contains('platica'));n++){const B=[...el.querySelectorAll('.fogOps.on .fogOp')];if(B.length){O.push(B.map(b=>b.textContent));B[Math.min(ops[i++]||0,B.length-1)].click()}
  else if(d.onclick){const v=__A.slice(a0).filter(x=>/#t=/.test(x)).pop()||'';a0=__A.length;d.onclick();L.push([d.querySelector('.quien').textContent,d.querySelector('.dice').textContent,d.className,v.split('#t=')[1]||'',(d.querySelector('i').style.backgroundImage.match(/([^\/"(]+)"?\)$/)||[])[1]||'']);if(d.onclick)d.onclick()}await sig(25)}
 return {L,S:__A.filter(x=>/sfx\/cam/.test(x)).map(x=>'sfx/'+x.split('sfx/')[1]),O}};0"""
async def main():
    global OK,MAL
    # ---------- los archivos ----------
    C1=datos('cam1-fogata.js','CAM1');C2=datos('cam2-fogata.js','CAM2')
    chk('las 8 fotos de la fogata están, cada una la que mandó',all(os.path.getsize(M+f'fog-{k}.jpg')>1_000_000 for k in FOTOS) and len({os.path.getsize(M+f'fog-{k}.jpg') for k in FOTOS})==8)
    R1=[o for F in C1['fogata'].values() for p in F['pasos'] for o in p['op']]
    chk('mapa 1: cada respuesta trae su voz, menos «Come callado», que trae su sonido',all(('v' in o)!=bool(o.get('acc')) for o in R1) and [o['sfx'] for o in R1 if o.get('acc')]==['sfx/cam1-come.mp3'] and len(C1['t']['cam1-respuestas'])==17,[o['t'][1] for o in R1 if 'v' not in o])
    for nom,C in (('mapa 1',C1),('mapa 2',C2)):
        L=ids([F for F in C['fogata'].values()],[])+[i for q in C['sueltas'] for k,i in q.items() if k in('miller','viejo')]+[i for e in C['entre'] for i in e]
        if 'mesa' in C:L+=list(C['mesa']['pide'].values())+list(C['mesa']['come'].values())+ids(C['mesa']['op'],[])
        T={i:(a,t) for a,d in C['t'].items() for i,t in d.items()};D={a:dur(f'voz/{a}.mp3') for a in C['t']}
        chk(f'{nom}: todas las líneas que se dicen tienen su tramo de voz y su texto en los dos idiomas',all(i in T and i in C['x'] and len(C['x'][i])==2 and all(C['x'][i]) for i in L),[i for i in L if i not in T or i not in C['x']][:8])
        chk(f'{nom}: ningún tramo se sale de su archivo de voz',all(D[a]>0 and 0<=t[0]<t[1]<=D[a]+.05 for a,t in T.values()),[(i,a,t,D[a]) for i,(a,t) in T.items() if not(0<=t[0]<t[1]<=D[a]+.05)][:4])
    chk('mapa 2: Miller y El Viejo con 4 momentos de 3 respuestas, la mesa, lo que se ve si faltan y los sonidos',[(k,[len(p['op']) for p in F['pasos']]) for k,F in C2['fogata'].items()]==[('miller',[3]*4),('viejo',[3]*4)] and len(C2['mesa']['op'])==3 and set(C2['falta'])=={'miller','viejo'} and all(os.path.exists(M+f) for f in ['sfx/cam2-patada.mp3','sfx/cam2-brasa.mp3','sfx/cam2-rasca.mp3','sfx/cam2-prende.mp3','sfx/cam2-risa.mp3','sfx/cam1-come.mp3']))
    ix=open(M+'index.html',encoding='utf8').read()
    chk('el juego carga las pláticas del mapa 2 y dice la respuesta escogida como pide su LEEME','<script src="cam2-fogata.js"></script>' in ix and "if(o.v)await dicho(yo,o.v,'tu');else{if(o.sfx)audio(o.sfx,.8);await fogLinea(yo,o.acc?dual(o.t[1],o.t[0]):'“'+dual(o.t[1],o.t[0])+'”',null,'tu'+(o.acc?' acc':''))}" in ix)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));F4=[];g.on('response',lambda r:r.status>=400 and ('fog-' in r.url or 'cam' in r.url) and F4.append(r.url));V=[];g.on('request',lambda r:('voz/cam' in r.url or 'sfx/cam' in r.url) and V.append(r.url.split('/')[-1].split('#')[0]))
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL,wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,360);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=12000):
            for _ in range(ms//150):
                if await ev(js):return True
                await w(150)
            return False
        async def parte():
            if await hasta("CAMP.PARTE===1",2500):
                await ev("CAMP.P.toca=null;CAMP.pintar()");await g.click('[data-a=parteOk]')
            await w(350)
        await ev("localStorage.removeItem('nmd1944_campana_nv');(async()=>{await HORDA.irA('cuartel');CAMP.unionNueva()})()&&0");await w(1300);await g.click('[data-a=iniRec]');await parte()
        await ev("(document.querySelector('.ya')||{click(){}}).click();CAMP.T.cmFr=0;0");await ev(AYU)
        # otra noche: la fogata vuelve a estar libre (dia nuevo, sin el cómic de la primera noche)
        async def noche(js=''):
            await ev("(()=>{const P=CAMP.P;P.dia++;P.cm=P.cm||{};P.cm.h1=1;P.cm.nueva=0;P.cfD=0;"+js+";CAMP.guardar()})()");await ev("HORDA.irA('salaPel')");await w(500);await ev("HORDA.irA('cuartel')");await w(900);await parte();await ev("document.querySelectorAll('#calG.on').forEach(e=>e.classList.remove('on','ver'))")
            q=await ev("CAMP.fogQuien()")
            if q:await ev("document.getElementById('irFog').click()");await w(1100)
            return q
        # ---------- mapa 1 ----------
        q=await noche()
        chk('mapa 1: la primera plática sigue siendo la de Miller y trae su foto de la fogata',bool(q) and q['f']=='miller' and q['fimg']=='fog-miller.jpg' and not q.get('cam'),q)
        r=await ev("[...document.querySelectorAll('#fogata .sent')].map(e=>[e.querySelector('b').textContent,e.querySelector('i').style.backgroundImage])")
        chk('en los círculos de la fogata cada quien sale con su foto nueva (Miller, El Viejo, Luján, Kaminski)',r==[['Miller','url("fog-miller.jpg")'],['El Viejo','url("fog-viejo.jpg")'],['Luján','url("fog-lujan.jpg")'],['Kaminski','url("fog-kaminski.jpg")']],r)
        r=await ev("corre([0,1,2])");L=r['L'];tu=[l for l in L if 'tu' in l[2]]
        esp=[C1['fogata']['miller']['pasos'][i]['op'][e]['v'] for i,e in enumerate([0,1,2])]
        chk('mapa 1: lo que escoges lo dice Sánchez con voz (cam1-respuestas) y con el texto de la opción',all(any(l[0]=='SÁNCHEZ' and l[1]=='“'+C1['x'][i][1]+'”' and son(l,C1,i) for l in tu) for i in esp) and all(i in C1['t']['cam1-respuestas'] for i in esp) and 'cam1-respuestas.mp3' in V,[tu[:4],esp])
        chk('mapa 1: quien habla sale con su foto de la fogata en el diálogo',all(l[4]=='fog-miller.jpg' for l in L if l[0]=='MILLER') and any(l[0]=='MILLER' and l[3] for l in L),[l for l in L if l[0]=='MILLER'][:2])
        r=await ev("[CAMP.P.cf.miller.r,CAMP.P.cfD===CAMP.P.dia,!!CAMP.fogQuien()]");chk('mapa 1: se guardan las 3 respuestas y ya no hay otra plática esa noche',r==[[0,1,2],True,False],r)
        q=await noche();chk('mapa 1: la segunda noche toca El Viejo, con su foto',bool(q) and q['f']=='viejo' and q['fimg']=='fog-viejo.jpg',q)
        # «Come callado»: es la acotación, sin voz y con su sonido
        pa=[(i,[j for j,o in enumerate(p['op']) if o.get('acc')]) for i,p in enumerate(C1['fogata']['viejo']['pasos'])];come=[(i,j[0]) for i,j in pa if j][0]
        r=await ev(f"corre({json.dumps([come[1] if i==come[0] else 0 for i in range(len(pa))])})");L=r['L']
        chk('mapa 1: «Come callado» no es frase: se enseña como acotación y suena su sonido','sfx/cam1-come.mp3' in r['S'] and any('acc' in l[2] and 'tu' in l[2] and l[3]=='' and l[1]==C1['fogata']['viejo']['pasos'][come[0]]['op'][come[1]]['t'][1] for l in L),[r['S'],[l for l in L if 'tu' in l[2]][:4]])
        r1=await ev("CAMP.P.cf.viejo.r");chk('mapa 1: la respuesta de El Viejo queda guardada con su número',len(r1)==len(pa) and r1[come[0]]==come[1],r1)
        # ---------- mapa 2 ----------
        q=await noche("P.mapa.n=2;P.cf.viejo={r:[0,2,1],am:3,d:P.dia-1}")
        chk('mapa 2: la primera noche toca Miller, otra vez, con las pláticas nuevas',bool(q) and q['f']=='miller' and q.get('cam')==2 and q['fimg']=='fog-miller.jpg',q)
        r=await ev("corre([0,1,2,0])");L=r['L'];F=C2['fogata']['miller']
        chk('mapa 2 · Miller: son sus 4 momentos con 3 respuestas cada uno',len(r['O'])==4 and all(len(o)==3 for o in r['O']),r['O'])
        esp=[F['pasos'][i]['op'][e]['v'] for i,e in enumerate([0,1,2,0])]
        chk('mapa 2 · Miller: Sánchez dice en voz alta lo que escoges (cam2-respuestas)',all(any(l[0]=='SÁNCHEZ' and 'tu' in l[2] and l[1]=='“'+C2['x'][i][1]+'”' and son(l,C2,i) for l in L) for i in esp) and all(i in C2['t']['cam2-respuestas'] for i in esp) and 'cam2-respuestas.mp3' in V,[esp,[l for l in L if 'tu' in l[2]][:5]])
        chk('mapa 2 · Miller: sus líneas salen de cam2-miller y las de Sánchez de cam2-sanchez',(lambda dq:all(l[0]==('SÁNCHEZ' if i[0]=='s' else 'MILLER') and son(l,C2,i) for l,i in dq) and len(dq)>=20 and {'cam2-miller.mp3','cam2-sanchez.mp3'}<=set(V))([(l,[i for i in C2['x'] if '“'+C2['x'][i][1]+'”'==l[1]][0]) for l in L if l[1][:1]=='“']),[l for l in L if l[1][:1]=='“'][:4])
        fx=[x['sfx'] for p in F['pasos'] for x in p['l'] if isinstance(x,dict) and x.get('sfx')]+[x['sfx'] for x in F['cierre'] if isinstance(x,dict) and x.get('sfx')]
        chk('mapa 2 · Miller: las acotaciones con sonido suenan',all(s in r['S'] for s in fx),[fx,r['S']])
        r=await ev("[CAMP.P.cf2.miller.r,CAMP.P.cf2.miller.am,CAMP.P.cf.miller.r,!!CAMP.fogQuien()]")
        chk('mapa 2 · Miller: se guardan las 4 respuestas aparte de las del mapa 1',r[0]==[0,1,2,0] and r[1]==sum(F['pasos'][i]['op'][e]['p'] for i,e in enumerate([0,1,2,0])) and r[2]==[0,1,2] and r[3] is False,r)
        # El Viejo: lo que dice depende de lo que le contestaste en el mapa 1
        q=await noche();chk('mapa 2: la segunda noche toca El Viejo',bool(q) and q['f']=='viejo' and q.get('cam')==2,q)
        r=await ev("corre([0,0,0,0])");T=[l[1] for l in r['L']];t=lambda i:'“'+C2['x'][i][1]+'”'
        chk('mapa 2 · El Viejo: con «paso 2, opción 1» y «paso 1, opción 2» del mapa 1, dice las líneas de las dos',all(t(i) in T for i in ['s123','fsA','fsB','s124','fsC','s125','fsD']),[x for x in ['s123','fsA','fsB','s124','fsC','s125','fsD'] if t(x) not in T])
        chk('mapa 2 · El Viejo: van en su lugar, entre la acotación de la pieza y la de la oreja',T.index(t('f1b'))<T.index(t('s123'))<T.index(t('fsA'))<T.index(t('fsB'))<T.index(t('fsD'))<T.index(t('s126')))
        await ev("(()=>{const P=CAMP.P;delete P.cf2.viejo;P.cfD=0;P.cf.viejo.r=[0,0,0];document.getElementById('fogata').classList.add('invita')})()");await ev("HORDA.irA('salaPel')");await w(400);await ev("document.getElementById('irFog').click()");await w(900)
        r=await ev("corre([1,1,1,1])");T=[l[1] for l in r['L']]
        chk('mapa 2 · El Viejo: si en el mapa 1 contestaste otra cosa, esas líneas no se dicen',not any(t(i) in T for i in ['s123','fsA','fsB','s124','fsC','s125','fsD']) and t('s126') in T and t('f2B') in T,[x for x in ['s123','fsA','fsB'] if t(x) in T])
        r=await ev("CAMP.P.cf2.viejo.r");chk('mapa 2 · El Viejo: se guardan sus 4 respuestas',r==[1,1,1,1],r)
        # la mesa
        q=await noche();chk('mapa 2: la tercera noche es la mesa, con todos',bool(q) and q['f']=='mesa' and q.get('cam')==2,q)
        r=await ev("[document.querySelector('#irFog small').textContent,document.querySelector('#fogata .sentarse').textContent,CAMP.mesaGente().map(x=>x.f),CAMP.mesaFalta()]");pres=r[2];chk('la mesa: el aviso dice que todos están en la única mesa; se sientan los del pelotón que siguen vivos, en su orden',r[0]=='Todos en la única mesa' and pres==[k for k in C2['mesa']['orden'] if k in pres] and len(pres)>=4 and {'miller','viejo'}<=set(pres) and r[3] is False,r)
        r=await ev("corre([0])");L=r['L'];T=[l[1] for l in L];MS=C2['mesa'];nomM=lambda k:('El Viejo' if k=='viejo' else C1['fogata'].get(k,{}).get('nom') or {'lujan':'Luján'}.get(k,k.capitalize())).upper();pre=[k for k in pres if k in MS['pide'] and L[1][0]==nomM(k) and L[1][1]==t(MS['pide'][k])]
        chk('la mesa: empieza con la acotación y luego pregunta uno solo, que está vivo',T[0]==MS['ac']['ac'][1] and len(pre)==1 and son(L[1],C2,MS['pide'][pre[0]]) and L[1][4]==f'fog-{pre[0]}.jpg',[L[:2],pre])
        resp=[k for l in L for k,i in MS['come'].items() if l[1]==t(i)];otros=[k for k in pres if k not in(pre[0],'viejo')]
        chk('la mesa: contestan todos; el que preguntó, casi al final, y El Viejo al último',resp==otros+[pre[0],'viejo'],resp)
        chk('la mesa: cada respuesta sale con el nombre, la foto y la voz de quien la dice',all(any(l[1]==t(i) and l[0]==nomM(k) and l[4]==f'fog-{k}.jpg' and son(l,C2,i) for l in L) for k,i in MS['come'].items() if k in pres) and not any(l[1]==t(i) for l in L for k,i in MS['come'].items() if k not in pres) and 'cam2-soldados.mp3' in V,[l for l in L if l[1]==t('tk')])
        chk('la mesa: con El Viejo vivo hay 3 respuestas; con la del pay todos se ríen y Miller contesta',len(r['O'])==1 and len(r['O'][0])==3 and t('s313') in T and 'Todos se ríen.' in T and 'sfx/cam2-risa.mp3' in r['S'] and T[-1]==t('tmA') and MS['falta']['ac'][1] not in T,[r['O'],T[-3:]])
        r=await ev("[CAMP.P.cf2.mesa.r,!!CAMP.fogQuien()]");chk('la mesa: se guarda su respuesta y con eso se acaban las pláticas del mapa 2',r==[[0],False],r)
        q=await noche();chk('mapa 2: ya dichas las tres, no vuelve a salir ninguna',q is None,q)
        # si falta alguien
        otro=[k for k in pres if k not in('miller','viejo')][0]
        await ev("(()=>{const P=CAMP.P;delete P.cf2.mesa;P.cfD=0;CAMP.cmS('viejo').caido=2;CAMP.cmS('"+otro+"').caido=2})()");q=await noche()
        chk('la mesa sin El Viejo ni otro más: sigue saliendo',bool(q) and q['f']=='mesa',q)
        r=await ev("corre([2])");T=[l[1] for l in r['L']]
        chk('la mesa sin El Viejo: no hablan los que faltan, se ve el plato servido y no sale «Yo también quiero tamales»',t('tv') not in T and t(MS['come'][otro]) not in T and not any(l[0]==nomM(otro) for l in r['L']) and MS['falta']['ac'][1] in T and len(r['O'][0])==2 and '“Yo también quiero tamales.”' not in r['O'][0],[r['O'],[x for x in T if 'plato' in x]])
        r=await ev("(()=>{const P=CAMP.P;delete P.cf2.mesa;P.cfD=0;P.dia++;P.plantel.forEach(s=>{if(s.ini&&s.nom!==CAMP.cmS('miller').nom)s.caido=2});const a=CAMP.fogQuien();CAMP.cmS('"+otro+"').caido=0;return [a,CAMP.fogQuien()&&CAMP.fogQuien().f]})()")
        chk('la mesa pide por lo menos 2 vivos además de Sánchez',r==[None,'mesa'],r)
        # la noche de su plática, si ya cayó
        r=await ev("(()=>{const P=CAMP.P;P.plantel.forEach(s=>s.caido=0);P.cf2={};P.cfD=0;P.dia++;CAMP.cmS('miller').caido=2;P.nota=[];CAMP.cmDia();const a=[P.nota.slice(),P.cf2.miller,CAMP.fogQuien().f];P.dia++;P.nota=[];CAMP.cmDia();return a.concat([P.nota.length])})()")
        chk('mapa 2: si Miller ya cayó, esa noche se cuenta lo de la puerta y sigue El Viejo; no se repite',r[0]==[C2['falta']['miller'][0]['ac'][1]] and r[1].get('falta')==1 and r[2]=='viejo' and r[3]==0,r)
        await w(1700);chk('…y se oye cómo rascan la puerta','cam2-rasca.mp3' in V,sorted(set(V)))
        r=await ev("(()=>{const P=CAMP.P;P.plantel.forEach(s=>s.caido=0);P.cf2={miller:{r:[0,0,0,0],am:4,d:1}};CAMP.cmS('viejo').caido=2;P.nota=[];CAMP.cmDia();return [P.nota.slice(),CAMP.fogQuien().f]})()")
        chk('mapa 2: si el que ya cayó es El Viejo, la estufa no prende y sigue la mesa',r==[[C2['falta']['viejo'][0]['ac'][1]],'mesa'],r)
        # las frases sueltas y los diálogos entre los dos, en el mapa 2
        GLO="const glo=()=>(document.getElementById('cmGlo')||{}).textContent||'',hasta=async(f,ms)=>{for(let t=0;t<ms&&!f();t+=100)await new Promise(r=>setTimeout(r,100));return f()};"
        sal=[C2['x'][i][1] for i in ('x2-sale','y2-sale')];rel=[C2['x'][i][1] for i in ('x2-reloj','y2-reloj')]
        r=await ev("(async()=>{"+GLO+"const P=CAMP.P,S="+json.dumps(sal)+",R="+json.dumps(rel)+";P.plantel.forEach(s=>s.caido=0);P.cs={};P.csD=0;const a=CAMP.cmSuelta('sale',()=>true,1);await hasta(()=>S.some(x=>glo().includes(x)),8000);const t=glo();P.csD=0;const b=CAMP.cmSuelta('reloj',()=>true,1);await hasta(()=>R.some(x=>glo().includes(x)),9000);return [a,t,b,glo(),Object.keys(P.cs)]})()")
        chk('mapa 2: las frases sueltas son las nuevas (al salir, el reloj) y se apuntan para no repetirse',r[0] is True and any(x in r[1] for x in sal) and r[2] is True and any(x in r[3] for x in rel) and len(r[4])==2 and all(i[1:3]=='2-' for i in r[4]),r)
        r=await ev("(async()=>{"+GLO+"const P=CAMP.P;P.csD=0;CAMP.T.cmFr=1;const a=CAMP.cmEntre();CAMP.T.cmFr=0;await hasta(()=>glo().includes("+json.dumps(C2['x']['e3a'][1])+"),9000);const t=glo();await hasta(()=>glo().includes("+json.dumps(C2['x']['e3c'][1])+"),15000);const t3=glo();P.mapa.n=1;P.csD=0;P.cs={};CAMP.cmSuelta('sale',()=>true,1);await hasta(()=>Object.keys(P.cs).length>0,9000);return [a,t,t3,Object.keys(P.cs)]})()")
        chk('mapa 2: los diálogos entre Miller y El Viejo son los nuevos, completos; en el mapa 1 siguen las frases de antes',r[0] is True and C2['x']['e3a'][1] in r[1] and C2['x']['e3c'][1] in r[2] and len(r[3])==1 and r[3][0] in (C1['sueltas'][0]['miller'],C1['sueltas'][0]['viejo']),r)
        s=open(M+'campana.js',encoding='utf8').read()
        chk('el reloj y el silbato salen al entrar a un nodo del mapa 2',"k=k0==='anda'&&cm2()?elige(['anda','reloj','silbato']):k0" in s)
        chk('no faltó ningún archivo y no hubo errores de la página',E==[] and F4==[],[E[:3],F4[:3]])
        await b.close()
    print('TOTAL',OK,'bien,',MAL,'mal')
asyncio.run(main())
