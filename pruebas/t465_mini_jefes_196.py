# t465 · v0.99.196 · LOS MINI JEFES DEL MAPA 1 CON ANIMACIONES PROPIAS. Raúl, 28-dic 17:03:
# «para los mini bosses, ya como lo estamos haciendo, que está quedando mucho mejor, animaciones mejores para ellos; igual, solo del mapa uno de momento».
#   El Sacristán: Garra de panteón, Incensario, Réquiem, Entiérrenlo y Misa de muertos. La Comadrona: Fórceps, Cordón, Parto de sangre, Canción de cuna y Regresa a mi vientre.
#   1) cada uno de sus diez ataques tiene su coreografía: sale de su carta, le llega a cada blanco que le toca (uno, dos, la fila o todos) y al terminar todo queda como estaba;
#   2) si falla o se lo paran, ni marca ni mueve al blanco; los que curan son sobre sí mismo;
#   3) en la pelea hacen lo mismo de siempre: es solo dibujo y sonido;
#   4) si se cierra a medias no deja nada; con menos movimiento o sin las piezas, atacan como siempre.
# Corre contra :8766 (o el puerto que se le pase).
# v0.99.204: con parry el enemigo ya viene en camino («si») y, si se lo paran, ahí mismo cambia a «para»; al que dispara le rebota la bala.
import asyncio,os,re,sys,struct
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
SAC,COM='El Sacristán','La Comadrona';TODOS=['Sánchez','Dupree','Luján','Kaminski','El Viejo','Miller'];FR=['Sánchez','Dupree','Luján']
# quién, cómo se llama, clase de daño, a quiénes
AT=[(SAC,'Garra de panteón','necrótico',1),(SAC,'Incensario','fuego',1),(SAC,'Réquiem','psíquico',TODOS),(SAC,'Entiérrenlo','golpe',1),(SAC,'Misa de muertos','cura',0),
    (COM,'Fórceps','filo',1),(COM,'Cordón','golpe',1),(COM,'Parto de sangre','necrótico',FR),(COM,'Canción de cuna','psíquico',['Dupree','Miller']),(COM,'Regresa a mi vientre','cura',0)]
PON="""([ix,di,F])=>{const D=DADOS.D;if(!window.__Z){__Z=D.z.slice();__O=D.ord.slice()}D.z=ix.map(i=>__Z[i]);D.ord=__O.filter(i=>D.u.some(u=>u.id===i)||D.z.some(z=>z.id===i));D.z.forEach((z,i)=>{z.dist=di[i];z.est={};z.hp=z.max});D.u.forEach(u=>{u.fila=F.includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0;u.ex=u.fa=0;u.oculto=0});D.sel=null;D.i=D.ord.indexOf(D.u.find(q=>q.n==='Kaminski').id);document.querySelectorAll('.ddC.z').forEach(e=>{if(!D.z.some(z=>z.id===+e.dataset.id))e.remove()});DADOS.pinta()}"""
# un ataque con el reloj a mano. En cada instante: cuánto mide la figura contra su carta, qué hay pintado aparte y qué tanto cae sobre cada blanco
GOLPE="""async([nz,L,modo,tp,T])=>{const D=DADOS.D,z=D.z.find(z=>z.n===nz),U=L.length?L.map(n=>D.u.find(u=>u.n===n)):[z],q=i=>document.querySelector(`.ddC[data-id="${i}"]`),e=q(z.id),me=U[Math.floor((U.length-1)/2)],bl=U.map(u=>q(u.id)),re=DSALTO.reloj;let t=0;DSALTO.reloj=()=>t;const r2=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),o={pega:0,fin:0,son:[],L:[]};let zu=-1;
 const R=bl.map(b=>b.getBoundingClientRect()),g=DSALTO.golpe({id:z.id,carta:e,blanco:q(me.id),blancos:bl,capa:document.querySelector('.ddP'),img:z.img,tp,vel:1,modo,zumba:()=>{zu=t},suena:(n,r,v)=>o.son.push([n,t])});o.PEGA=g.PEGA;o.CASA=g.CASA;o.propio=g.propio;g.pega.then(()=>o.pega=o.pega||t);g.fin.then(()=>o.fin=t);
 const ve=x=>+getComputedStyle(x).opacity>.05,pisa=(r,B)=>Math.min(r.right,B.right)-Math.max(r.left,B.left)>5&&Math.min(r.bottom,B.bottom)-Math.max(r.top,B.top)>5;
 // lo que hay pintado en los lienzos dentro de una carta
 const tinta=(S,B)=>[...S.querySelectorAll('canvas')].reduce((n,c)=>{const C=c.getBoundingClientRect(),k=c.width/C.width,x=Math.round((B.left-C.left)*k),y=Math.round((B.top-C.top)*k),w=Math.round(B.width*k),h=Math.round(B.height*k);const d=c.getContext('2d').getImageData(x,y,w,h).data;let a=0;for(let i=3;i<d.length;i+=16)if(d[i]>90)a++;return n+a/(d.length/16)},0);
 for(t of [...new Set(T.filter(x=>x<g.PEGA-10).concat([g.PEGA+8,g.PEGA+70,g.PEGA+200]))]){await r2();const S=document.querySelector('.salC');if(!S){o.L.push({t,no:1});continue}const K=S.querySelector('.salK').getBoundingClientRect(),P=[...S.querySelectorAll('.salY img')].map(i=>i.getBoundingClientRect()),X=[...S.querySelectorAll('.salT')].filter(i=>ve(i)).map(i=>[i.src.split('/').pop().replace('.webp',''),i.getBoundingClientRect()]),J=[...S.children].filter(c=>c.tagName==='DIV'&&c.querySelector(':scope>img')&&ve(c)).map(c=>c.getBoundingClientRect());
  o.L.push({t,op:getComputedStyle(e).opacity,alto:+(Math.max(...P.map(r=>r.height))/K.height).toFixed(2),cosas:[...new Set(X.map(x=>x[0]))],n:X.length,llega:R.map(B=>P.some(r=>pisa(r,B))||X.some(x=>pisa(x[1],B))||J.some(r=>pisa(r,B))),cae:R.map(B=>X.filter(x=>pisa(x[1],B)).map(x=>x[0])),ola:J.length,tinta:R.map(B=>+tinta(S,B).toFixed(3)),marca:[...S.querySelectorAll('.salM:not(.salA)')].some(s=>[...s.children].some(ve)&&ve(s)),mueve:bl.map(b=>b.getAnimations().filter(a=>a.playState==='running'&&!a.animationName&&!a.transitionProperty).length)})}
 t=99999;await r2();await new Promise(r=>setTimeout(r,60));o.queda=document.querySelectorAll('.salC').length;o.op=getComputedStyle(e).opacity;o.act=Object.keys(DSALTO.ACT).length;o.zu=zu;DSALTO.reloj=re;bl.forEach(b=>b.getAnimations().forEach(a=>{if(!a.animationName&&!a.transitionProperty)a.cancel()}));return o}"""
# un ataque de verdad en la pelea: 'a<i>' un ataque base, o el nombre de la habilidad
PEGA="""async([nz,q,f,un,par])=>{const D=DADOS.D,A=DADOS._,z=D.z.find(z=>z.n===nz),u=D.u.find(u=>u.n===un);D.u.forEach(u=>{u.hp=u.max;u.est={};u.oculto=0});z.est={};z.hp=q==='cura'||z.f.hab.some(h=>h.n===q&&h.g==='cura')?Math.max(1,Math.round(z.max*.3)):z.max;const h0=z.hp;__L.length=0;if(f)DADOS.forza(f);if(par){DADOS.refl=1;A.parBot=()=>0}let vio=0,ma=0;const e=document.querySelector(`.ddC[data-id="${z.id}"]`),iv=setInterval(()=>{const s=document.querySelector('.salC');if(s){vio++;if(getComputedStyle(e).opacity!=='0')ma++}},12);
 const h=z.f.hab.find(h=>h.n===q),a=z.f.atq.find(a=>a.n===q),er=await (h?(h.g?A.apoyaZ(z,h):A.areaZ(z,h)):A.pega(z,a,{u,re:1})).then(()=>0,e=>String(e));if(par){A.parBot=null;DADOS.refl=0}await new Promise(r=>setTimeout(r,2300));clearInterval(iv);
 return {L:__L.map(q=>[q.modo,q.tp,(q.blancos||[]).length]),h:u.max-u.hp,cuantos:D.u.filter(u=>u.hp<u.max).length,cura:z.hp-h0,est:[...new Set(D.u.map(u=>Object.keys(u.est)).flat())].sort(),vio,ma,queda:document.querySelectorAll('.salC').length,op:getComputedStyle(e).opacity,er}}"""
async def abre(b,vp,**k):
    c=await b.new_context(viewport=vp,**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[L])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(400)
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.196 o posterior y el juego carga las coreografías de los mini jefes',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=196 and 'src="dados-salto-jefes.js"' in ix and ix.index('src="dados-salto.js"')<ix.index('src="dados-salto-jefes.js"'))
    j=open(JUEGO+'/dados-salto-jefes.js',encoding='utf8').read();PIDE=set()
    for n in('sacristan','comadrona'):
        l=re.search(r"\{n:'"+n+r"'.*?co:\{",j,re.S).group(0);PIDE|={n+'-sombra',n+'-fondo'}|({n+'-fondo2'} if 'fo2:1' in l else set())|({n+'-'+re.search(r"fija:'([a-z]+)'",l).group(1)} if 'fija:' in l else set())|{n+'-'+p for p in re.findall(r"\['([a-z0-9-]+)',(?:\[|null)",l)}|{x for x in re.findall(r"'([^']+)'",re.search(r"ex:\[([^\]]*)\]",l).group(1)) if '/' not in x}
    HAY={f[:-5] for f in os.listdir(JUEGO+'/fx/salto') if f.endswith('.webp')};MIO={h for h in HAY if h.startswith(('sacristan-','comadrona-'))}
    chk('están todas las piezas de los dos y no sobra ninguna suya',PIDE<=HAY and MIO<=PIDE and len(PIDE)>30,[sorted(PIDE-HAY),sorted(MIO-PIDE)]);chk('ninguna va comprimida con pérdida',all(sinperdida(f'{JUEGO}/fx/salto/{x}.webp') for x in PIDE&HAY),[x for x in PIDE&HAY if not sinperdida(f'{JUEGO}/fx/salto/{x}.webp')])
    chk('están los dos sonidos nuevos: la campana rota y la caja de música',all(os.path.getsize(f'{JUEGO}/sfx/{n}.mp3')>8000 for n in('jefe-campana','jefe-cuna') if os.path.exists(f'{JUEGO}/sfx/{n}.mp3')) and all(os.path.exists(f'{JUEGO}/sfx/{n}.mp3') for n in('jefe-campana','jefe-cuna')))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c,g,E=await abre(b,vp);await pelea(g,[SAC,COM,'Caminante']);ev=g.evaluate;w=g.wait_for_timeout
            Q=await ev("DADOS.D.z.map(z=>z.n)");I={n:Q.index(n) for n in Q};IM=await ev("Object.fromEntries(DADOS.D.z.map(z=>[z.n,z.img]))")
            for _ in range(80):
                if await ev("([T])=>T.every(q=>DSALTO.listo(q))",[[IM[SAC],IM[COM]]]):break
                await w(100)
            r=await ev("([T])=>T.map(q=>DSALTO.listo(q[0],q[1]))",[[[IM[n],tp] for n,_,tp,_ in AT]]);chk(f'{nom}: los diez ataques de los dos tienen su coreografía',all(r),r)
            for n,na,tp,a in AT:
                for lado in(('izq','der') if a==1 else ('',)):
                    pone,di=([I['Caminante'],I[n]],[0,0]) if lado=='izq' else ([I[n],I['Caminante']],[0,0]);un=['Sánchez'] if lado=='izq' else ['Luján'] if a==1 else (a or [])
                    await ev(PON,[pone,di,FR]);await w(650);r=await ev(GOLPE,[n,un,'si',tp,[0,300,620,900,1100]]);L=r['L'];Z=L[-3:];cosas=set(x for l in L for x in l['cosas'])
                    chk(f"{nom}: {na}{' a su izquierda' if lado=='izq' else ' a su derecha' if lado else ''} · su carta se esconde, él sale más grande que ella, y al terminar todo queda como estaba",all(x['op']=='0' for x in L) and L[0]['alto']<1.3 and max(x['alto'] for x in L)>1.12 and r['PEGA']<=r['pega']<=r['PEGA']+20 and r['fin']>r['CASA'] and r['queda']==0 and r['op']=='1' and r['act']==0,r)
                    if na=='Garra de panteón':chk(f'{nom}: {na} · la mano le cae encima, le deja los zarpazos y le saca almas',Z[0]['llega'][0] and Z[1]['marca'] and not L[1]['llega'][0] and any('alma' in x['cosas'] for x in Z),Z)
                    if na=='Incensario':chk(f'{nom}: {na} · el incensario le pega justo a él',any('incensario' in x['cae'][0] for x in Z[:2]) and any('incensario' in l['cosas'] for l in L),Z)
                    if na=='Réquiem':chk(f'{nom}: {na} · la campana crece, dobla, y se cimbran los seis',{'campana','badajo'}<=set(Z[0]['cosas']) and all(m>0 for m in Z[1]['mueve']) and [q[0] for q in r['son']][:1]==['jefe-campana'] and abs(r['son'][0][1]-r['PEGA'])<30,[Z,r['son']])
                    if na=='Entiérrenlo':chk(f'{nom}: {na} · salen las manos de los muertos a los lados de él y lo jalan',Z[1]['cae'][0].count('sacristan-mano-a')>=3 and Z[1]['mueve'][0]>0,Z[1])
                    if na=='Misa de muertos':chk(f'{nom}: {na} · las almas vuelan hacia él',any(x['cosas']==['alma'] and x['n']>=5 for x in L),L)
                    if na=='Fórceps':chk(f'{nom}: {na} · los fórceps lo prensan, le dejan la marca y él se encoge',any('forceps' in x['cae'][0] for x in Z) and Z[1]['marca'] and Z[1]['mueve'][0]>0 and not L[1]['marca'],Z)
                    if na=='Cordón':chk(f'{nom}: {na} · el cordón se le enreda y lo jala',Z[2]['tinta'][0]>.10 and Z[2]['tinta'][0]>L[1]['tinta'][0]+.05 and Z[1]['mueve'][0]>0,[l['tinta'] for l in L])
                    if na=='Parto de sangre':chk(f'{nom}: {na} · la oleada sale y les cae a los tres de enfrente',any(l['ola'] for l in L[3:]) and all(any(x.startswith('sangre-mancha') for x in q) for q in Z[2]['cae']) and all(m>0 for m in Z[1]['mueve']),Z)
                    if na=='Canción de cuna':chk(f'{nom}: {na} · suena la caja de música y a los dos que la oyen se les va la luz',r['son'][:1] and r['son'][0][0]=='jefe-cuna' and all(m>0 for m in Z[0]['mueve']),[Z[0],r['son']])
                    if na=='Regresa a mi vientre':chk(f'{nom}: {na} · las almitas rojas le regresan',any(x['cosas']==['alma-roja'] and x['n']>=5 for x in L),L)
                if a==1 and na!='Entiérrenlo':
                    for mo in('falla','para'):
                        r=await ev(GOLPE,[n,['Dupree'],mo,tp,[0,500]]);chk(f"{nom}: {na} y {'falla' if mo=='falla' else 'se lo paran'} · no le deja marca ni lo mueve",not any(x['marca'] or any(x['mueve']) for x in r['L']) and r['queda']==0 and r['op']=='1',r)
            if nom=='pantalla':
                await ev("()=>{window.__L=[];window.__g0=DSALTO.golpe;DSALTO.golpe=q=>{__L.push(q);return __g0(q)}}")
                EST={'Garra de panteón':[],'Incensario':None,'Fórceps':['presa'],'Cordón':None}
                for n,na,tp,a in AT:
                    await ev(PON,[[I['Caminante'],I[n]],[1,0],FR]);await w(700)
                    if na in EST:
                        r=[await ev(PEGA,[n,na,f,'Dupree',0]) for f in([15],[2])]+[await ev(PEGA,[n,na,[15],'Dupree',1])]
                        chk(f'en la pelea: {na} · si le da quita vida, si falla no, y con parry exacto tampoco; siempre se ve y no queda nada colgado',[[q[0] for q in x['L']] for x in r]==[['si'],['falla'],['si','para']] and r[0]['h']>0 and r[1]['h']==r[2]['h']==0 and all(x['vio']>3 and x['ma']==0 and x['queda']==0 and x['op']=='1' and not x['er'] for x in r),r)
                    else:
                        r=await ev(PEGA,[n,na,None,'Dupree',0]);esp=1 if a==1 else len(a) if a else 1
                        chk(f"en la pelea: «{na}» se sale de su carta y {'se cura' if tp=='cura' else 'hace su daño'}",len(r['L'])==1 and r['L'][0][:2]==['si',tp] and r['L'][0][2]==esp and (r['cura']>0 if tp=='cura' else r['cuantos']==esp) and r['vio']>3 and r['ma']==0 and r['queda']==0 and r['op']=='1' and not r['er'],r)
                r=await ev("""()=>{__L.length=0;DADOS._.sim(true);for(let i=0;i<3;i++)DADOS.empieza(['El Sacristán','La Comadrona']);DADOS._.sim(false);return [__L.length,document.querySelectorAll('.salC').length]}""");chk('en las cuentas simuladas nadie se dibuja',r==[0,0],r)
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        c,g,E=await abre(b,dict(width=1280,height=720));V={}
        for n,na,tp,a in AT:
            await pelea(g,[n]);await g.wait_for_timeout(300);await g.evaluate("async()=>{await DSALTO.trae(DADOS.D.z[0].img);DADOS.D.z[0].dist=0;DADOS.D.z[0].hp=20}")
            V[na]=await g.evaluate("""async([q])=>{const D=DADOS.D,A=DADOS._,z=D.z[0],u=D.u.find(u=>!u.fila),h=z.f.hab.find(h=>h.n===q);DADOS.forza([15]);const p=(h?(h.g?A.apoyaZ(z,h):A.areaZ(z,h)):A.pega(z,z.f.atq.find(a=>a.n===q),{u,re:1})).then(()=>'bien',e=>'E '+e);let v=0;for(let i=0;i<400&&!v;i++){await new Promise(r=>setTimeout(r,15));v=!!document.querySelector('.salC')}await new Promise(r=>setTimeout(r,430));DADOS.cierra();const x=await Promise.race([p,new Promise(r=>setTimeout(()=>r('sigue'),4500))]);await new Promise(r=>setTimeout(r,300));return [v,x,document.querySelectorAll('.salC').length,Object.keys(DSALTO.ACT).length]}""",[na])
        chk('si se cierra la pelea a medio ataque, ninguno de los diez deja nada colgado ni truena',all(v==[True,'bien',0,0] for v in V.values()) and not E,[V,E]);await c.close()
        for nom,k,corta in(('menos movimiento',dict(reduced_motion='reduce'),0),('sin las piezas',{},1)):
            c,g,E=await abre(b,dict(width=1280,height=720),**k)
            if corta:await g.route('**/fx/salto/**',lambda r:r.abort())
            await pelea(g,[SAC,COM]);await g.evaluate("window.__L=[];DADOS.D.z.forEach(z=>z.dist=0);DADOS.D.u.forEach(u=>u.fila=['Sánchez','Dupree','Luján'].includes(u.n)?0:1);0");R={}
            for n,na,tp,a in AT:R[na]=await g.evaluate(PEGA,[n,na,[15],'Dupree',0])
            chk(f'{nom}: los diez atacan con la animación de siempre y hacen lo suyo',all(x['vio']==0 and (x['h']>0 or x['cura']>0 or x['cuantos']>0) and not x['er'] for x in R.values()) and not E,[R,E]);await c.close()
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
