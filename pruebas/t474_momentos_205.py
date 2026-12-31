# t474 · v0.99.205 · CADA CARTA FUERTE CON SU MOMENTO, LO QUE SE AVIENTA VA PINTADO Y LA VENDA SE VE. Raúl, 29-dic 13:01: «dale» (puntos 3, 4 y 5 de la auditoría de animaciones).
#   1) todas las cartas de ataque (menos el cepo, el gancho, el lazo, el agua bendita y el exorcismo, que ya tenían lo suyo) hacen su momento: empieza, pega, acaba y no deja nada en pantalla;
#   2) es solo dibujo: con los mismos dados, la vida, las distancias, los estados y lo que dice el registro quedan idénticos con el momento y sin él, le pegue, falle o lo mate;
#   3) Grimaldo, que tiene su dibujo de espaldas, tira él mismo con el fusil; los demás sacan el arma de la carta (desde la v0.99.208 El Viejo pega con su pala y Grimaldo con la bayoneta, por su propia mano);
#   4) curar: la venda da sus vueltas y el número sale cuando se aprieta; también la ronda, el hospital y el que estaba caído;
#   5) si no han bajado los dibujos o se pidió menos movimiento, se ve como antes; en RÁPIDO corre más; los dibujos van sin pérdida.
# Corre contra :8766 (o el puerto que se le pase). t474 … <puerto> <parte>: 1 = todas, le pegan · 2 = fallan · 3 = matan · 4 = curar, lo que espera y lo que falta · 5 = teléfono y RÁPIDO; sin parte, todas.
import asyncio,os,re,sys,struct,json,time
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;PARTE=sys.argv[2] if len(sys.argv)>2 else '12345'
AQUI=os.path.dirname(os.path.abspath(__file__));JUEGO=os.environ.get('JUEGO',os.path.join(AQUI,'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:1200],flush=True)
SUYO={'gancho','exor','aguab','cepo','lomio'}   # los que ya tenían lo suyo (soga, luz, cepo) y no se tocan
QUIEN={'springfield':'Kaminski','escopeta':'Dupree','viuda':'Dupree','pala':'El Viejo','pico':'El Viejo','lanza':'El Viejo','bar':'Miller','carabina':'Miller','pistola':'Miller','bazuca':'Miller','garand':'Sánchez'}
SUYA={('palazo','El Viejo'),('pcab','El Viejo'),('bayo','Sánchez')}   # v0.99.208: las da él mismo con lo que trae en la mano
# a quién va cada una de las que no son un ataque directo: z = a una zona, o = a un enemigo
APO={'cegadora':'z','tquemada':'z','panico':'z','beng':'z','carnada':'o','brasas':'z','nido':'u'}
LUEGO={'vigila','guardia','puerta','fuego','barrera','regalo','pegajosa','nido'}  # pegan después, en el turno de otro
FOTO="""()=>{const D=DADOS.D,cl=o=>JSON.parse(JSON.stringify(o,(k,v)=>k==='f'||k==='h'||k==='rcc'||k==='mCo'||k==='mt'?undefined:v)),d={};for(const k in D)if(!/^(u|z)$/.test(k)&&typeof D[k]!=='function')try{d[k]=D[k]===undefined?undefined:JSON.parse(JSON.stringify(D[k]))}catch(e){}
 window.__F={d,u:D.u.map(cl),z:D.z.map(cl)}}"""
# regresa la pelea a como estaba y juega una carta; con = con su momento, sin = como antes
JUEGA="""async([ca,un,di,o])=>{const D=DADOS.D,A=DADOS._,F=window.__F,re=(x,s)=>{const f=x.f,h=x.h;for(const k in x)if(k!=='f'&&k!=='h')delete x[k];Object.assign(x,JSON.parse(JSON.stringify(s)));if(f)x.f=f;if(h)x.h=h},V0=window.__V||(window.__V={sabe:DMOM.sabe,cura:DMOM.cura,reac:DMOM.reac,vende:DMOM.vende,saca:DMOM.saca}),R0=window.__R||(window.__R=Math.random);
 for(const k in D)if(!/^(u|z)$/.test(k)&&!(k in F.d)&&typeof D[k]!=='function')delete D[k];for(const k in F.d)D[k]=F.d[k]===undefined?undefined:JSON.parse(JSON.stringify(F.d[k]));D.u.forEach((x,i)=>re(x,F.u[i]));D.z.forEach((x,i)=>re(x,F.z[i]));
 D.z.forEach((z,i)=>{z.dist=di[i];z.hp=z.max=400;z.rea=1;z.volvio=1;z.oc=0;z.est={}});D.u.forEach(u=>{u.hp=u.max;u.est={};u.acc=u.rap=0;if(u.n===un)u.ex=u.fa=0});if(o.h)D.z.forEach((z,i)=>{if(i<2)z.hp=o.h});if(o.pre)eval(o.pre);
 const u=D.u.find(u=>u.n===un),z=D.z[0];D.i=D.ord.indexOf(u.id);u.xa=1;/* que no se pase solo el turno */DADOS.pinta();Object.assign(DMOM,V0);if(o.sin){DMOM.sabe=()=>false;DMOM.cura=()=>null;DMOM.reac=()=>false;DMOM.vende=()=>false;DMOM.saca=()=>false}DMOM.log.length=0;DADOS.vel=o.vel||3;
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const L0=D.log.length,c=A.copia(ca),a=A.acDe(u,c);DADOS.forza(o.d);let nn=0,tn=0;Math.random=()=>{const t=performance.now();if(t-tn>3){tn=t;nn=0}return ++nn>300?(nn=0,R0()):.55};/* los dados siempre iguales; el azar de verdad solo entra para romper los «que no se repita la misma frase»: 300 llamadas seguidas en el mismo instante. (v0.99.213: antes entraba cada 300 llamadas aunque fueran de las chispas del dibujo, y a veces le tocaba a un dado: con la ráfaga salía «no queda igual» la mitad de las veces, también en la v0.99.211) */let er='',nue=0,ar=0,vis=0;const T0=performance.now();
 const ojo=setInterval(()=>{if(document.querySelector('.salC'))nue=1;if(DMOM.vivas)vis++;if(Object.keys(DMOM._.AF).length)ar=1},15);
 try{await Promise.race([o.js?eval('(async()=>{'+o.js+'})()'):A.usa(u,{c},()=>o.a?A.apoyo(u,a,o.a==='o'?z:o.a==='z'?z.dist:o.a==='u'?u:D.u.find(x=>x.n===o.a)):a.k==='sal'||a.k==='tres'?A.zona(u,a,z.dist):A.tiro(u,a,z)),new Promise((r,x)=>setTimeout(()=>x('no acabó'),16000))])}catch(e){er=String(e&&e.stack||e)}
 const W=()=>JSON.stringify({z:D.z.map(z=>[z.hp,z.dist,z.est]),u:D.u.map(u=>[u.hp,u.fila,u.est,u.cg]),l:D.log.slice(L0).map(x=>x[0]),ar:D.arde,mu:D.muertos}),e=W(),T1=performance.now();
 let q=0;for(;q<160;q++){if(!DMOM.vivas&&!document.querySelector('.salC,.momL,.momV')&&!Object.keys(DSALTO.ACT).length)break;await new Promise(r=>setTimeout(r,25))}clearInterval(ojo);Math.random=R0;const g=DMOM.log.map(l=>[l[0],l[1],Math.round(l[3]),Math.round(l[4])]);Object.assign(DMOM,V0);
 return {e,g,er,nue,ar,vis,ms:[Math.round(T1-T0),Math.round(performance.now()-T1)],queda:[DMOM.vivas,document.querySelectorAll('.salC,.momL,.momV,.momH').length,Object.keys(DSALTO.ACT).length,Object.keys(DMOM._.AF).length],ha:D.z.map(z=>z.hp)}}"""
async def abre(b,vp=None,mov=None,ruta=None,**k):
    c=await b.new_context(viewport=vp or dict(width=1280,height=720),reduced_motion=mov or 'no-preference',**k);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and re.search('momento|salto|muerte',m.text) else None)
    if ruta:await c.route(ruta,lambda r:r.abort())
    await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
    return c,g,E
async def pelea(g,L):
    await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
    await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[L])
    await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
    for _ in range(600):
        await g.wait_for_timeout(50)
        if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!!document.querySelector('[data-dd=rec]')&&!document.querySelector('.ddPy')"):break
    await g.wait_for_timeout(300)
    await g.evaluate("""()=>{const D=DADOS.D;D.u.forEach(u=>{u.fila=['Sánchez','Dupree','El Viejo'].includes(u.n)?0:1;u.acc=u.rap=0;u.est={};u.hp=u.max;u.tmp=0;u.rev=0});D.sel=null;DADOS._.FRV&&(DADOS._.FRV.t=1e12);DADOS.pinta()}""")
    await g.evaluate(FOTO)
async def baja(g):
    await g.evaluate("DMOM.trae(Object.keys(DMOM.M));DMUE.trae();0")
    for _ in range(150):
        if await g.evaluate("Object.keys(DMOM.M).every(k=>DMOM.sabe({id:k}))&&DMOM.vende()&&DMUE.sabe()"):return True
        await g.wait_for_timeout(100)
    return False
async def cartas(g):
    return await g.evaluate("()=>Object.keys(DD_CARTAS).filter(k=>/^(atq|multi|sal|tres)$/.test(DD_CARTAS[k].k)||DMOM.M[k]).map(k=>({id:k,n:DD_CARTAS[k].n,k:DD_CARTAS[k].k,al:DD_CARTAS[k].al,m:DMOM.M[k]?{f:DMOM.M[k].f,z:DMOM.M[k].z,ar:DMOM.M[k].ar,fu:DMOM.M[k].fu}:null}))")
async def ronda(b,que):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Corredor']);chk('los dibujos de todos los momentos bajan',await baja(g));CA=await cartas(g)
    sin=[x['id'] for x in CA if not x['m'] and x['id'] not in SUYO]
    if que=='pega':chk('todas las cartas de ataque tienen su momento, menos las que ya tenían lo suyo',not sin and all(not x['m'] for x in CA if x['id'] in SUYO),sin)
    o={'pega':dict(d=[15]*9),'falla':dict(d=[2]*9),'mata':dict(d=[15]*9,h=1)}[que];R=[];n=0;lento=[];TI=[];vio=set()
    SO=os.environ.get('SOLO','').split(',') if os.environ.get('SOLO') else None
    for x in CA:
        if SO and x['id'] not in SO:continue
        if not x['m'] or x['id'] in LUEGO or (que!='pega' and x['id'] in APO):continue
        cerca=x['al']==0 or x['id'] in('pegado',);di=[0,0,2] if cerca else [1,1,2];qs=[QUIEN.get(x['m'].get('ar'),'Sánchez')]
        if x['m'].get('fu') and que=='pega':qs.append('Sánchez')
        for un in dict.fromkeys(qs):
            P=dict(o);a=APO.get(x['id']);P['a']=a if a else None
            if x['id']=='brasas':P['pre']="D.z.forEach(z=>z.est.que={n:2,d:'1d6'})"
            r=await g.evaluate(JUEGA,[x['id'],un,di,{k:v for k,v in P.items() if v is not None}]);s=await g.evaluate(JUEGA,[x['id'],un,di,{k:v for k,v in {**P,'sin':1}.items() if v is not None}]);n+=1
            if os.environ.get('VER'):print('   ',que,x['id'],un,r['g'],r['ms'],s['ms'],'' if r['e']==s['e'] else 'DISTINTO',r['er'][:80],flush=True)
            if s['g']:R.append((x['id'],un,'sin el momento no debía hacer nada',s['g']))
            if r['er'] or s['er']:R.append((x['id'],un,'truena',r['er'],s['er']))
            if r['e']!=s['e']:R.append((x['id'],un,'NO QUEDA IGUAL',r['e'][:500],s['e'][:500]))
            if any(r['queda']):R.append((x['id'],un,'se queda algo',r['queda']))
            m=[q for q in r['g'] if q[0]==x['id']]
            if not m:R.append((x['id'],un,'no hizo su momento',r['g']))
            else:
                TI.append(round(m[0][2]*1.8))
                if not m[0][2] or m[0][2]*1.8>2600:lento.append((x['id'],un,m[0]))
                if x['m'].get('fu') and x['m'].get('f')!='llama' and un=='Sánchez' and que=='pega' and not r['nue']:R.append((x['id'],'Grimaldo no tiró él'))
                if (x['id'],un) in SUYA:
                    if r['ar'] or not r['nue']:R.append((x['id'],un,'no la dio él mismo',r['ar'],r['nue']))
                elif x['m'].get('ar') and not(x['m'].get('fu') and un=='Sánchez') and not r['ar'] and x['id']!='torre':R.append((x['id'],un,'no sacó su arma'))
            if que=='mata' and r['ha'][0]>0 and x['k']=='atq':R.append((x['id'],un,'no lo mató',r['ha']))
            if que=='falla' and x['k']=='atq' and x['id']!='perfor' and r['ha'][0]!=400:R.append((x['id'],un,'falló y le quitó',r['ha']))   # la perforante le baja la defensa: con un 2 le entra
    Q={'pega':'le pegan','falla':'fallan','mata':'lo matan'}[que]
    chk(f'{n} jugadas que {Q}: cada una hace su momento, no truena, no deja nada en pantalla y todo queda igual que sin él (vida, distancias, estados, balas y registro)',not R,R)
    chk(f'cuando {Q}, el golpe no tarda (de {min(TI)} a {max(TI)} ms en esta máquina, que pinta despacio; con el reloj a mano la más larga llega en 1.1 s)',not lento,lento);chk(f'sin errores de página cuando {Q}',not E,E);await c.close()
def sinperdida(p):
    d=open(p,'rb').read();i=12
    while i<len(d):
        t,n=d[i:i+4],struct.unpack('<I',d[i+4:i+8])[0]
        if t==b'VP8L':return True
        if t==b'VP8 ':return False
        i+=8+n+(n&1)
    return False
async def curar(b):
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Corredor']);await baja(g);R=[];T={}
    for id,un,vn,pre in(('cura','Luján','Dupree',"D.u.find(u=>u.n==='Dupree').hp=5"),('cura','Luján','Luján',"D.u.find(u=>u.n==='Luján').hp=5"),('curarse','Miller','Miller',"D.u.find(u=>u.n==='Miller').hp=5"),('doblev','Luján','Sánchez',"D.u.find(u=>u.n==='Sánchez').hp=5"),('torniq','Luján','Dupree',"{const x=D.u.find(u=>u.n==='Dupree');x.hp=5;x.est.san={n:3,d:'1d4'}}"),
        ('botiq','Luján','Dupree',"{const x=D.u.find(u=>u.n==='Dupree');x.hp=0}"),('reani','Luján','Kaminski',"{const x=D.u.find(u=>u.n==='Kaminski');x.hp=0}"),('ronda','Luján','Dupree',"D.u.forEach(u=>u.hp=u.n==='Dupree'||u.n==='Miller'||u.n==='Sánchez'?6:u.max)")):
        P=dict(d=[12]*4,a=vn,pre=pre);r=await g.evaluate(JUEGA,[id,un,[1,1,2],P]);s=await g.evaluate(JUEGA,[id,un,[1,1,2],{**P,'sin':1}]);k=(id,vn)
        if r['er'] or s['er'] or r['e']!=s['e'] or any(r['queda']) or s['g']:R.append((k,r,s['e'][:600]))
        n=[q for q in r['g'] if q[0]==id and q[1]=='venda'];T[f'{id}→{vn}']=[round(q[2]*1.8) for q in n]
        if len(n)!=(3 if id=='ronda' else 1) or not all(300<q[2]*1.8<1600 for q in n):R.append((k,'la venda',r['g']))
    chk(f'curar: la venda da sus vueltas antes del número, a otro, a sí mismo, al caído y a tres a la vez; cura lo mismo que antes y no deja nada {T}',not R,R)
    r=await g.evaluate("""async()=>{const D=DADOS.D,A=DADOS._;D.u.forEach(u=>u.hp=u.max);const u=D.u.find(u=>u.n==='Dupree');u.hp=5;DADOS.pinta();DADOS.vel=1;DMOM.log.length=0;DADOS.forza([12]);const c=A.copia('cura'),L=D.u.find(u=>u.n==='Luján'),a=A.acDe(L,c),t=performance.now();let th=0,tv=0;const iv=setInterval(()=>{if(!th&&u.hp>5)th=performance.now()},4);await A.usa(L,{c},()=>A.apoyo(L,a,u));clearInterval(iv);const g=DMOM.log.find(l=>l[0]==='cura');return {falta:Math.round(th-(g[2]+g[3])),n:g[3]}}""")
    chk('el número sale justo cuando la venda se aprieta',0<=r['falta']<=60,r)
    r=await g.evaluate(JUEGA,['cura','Luján',[1,1,2],dict(d=[12],pre="D.u.find(u=>u.n==='Dupree').hp=6;D.u.find(u=>u.n==='Miller').hp=6;D.hosp={de:D.u.find(u=>u.n==='Luján').id,d:'2d6'}",js='await A.rondaX()')]);chk('el hospital de campaña les pone su venda a los heridos al empezar la ronda',len([q for q in r['g'] if q[0]=='hospital'])==2 and not r['er'] and not any(r['queda']),r)
    chk('sin errores de página al curar',not E,E);await c.close()
async def espera(b):
    # lo que pega después: la guardia, la vigilancia, la puerta, el obús, la granada pegada y el nido
    c,g,E=await abre(b);await pelea(g,['Bruto','Caminante','Corredor']);await baja(g);R=[]
    for id,un,di,js in(('guardia','Dupree',[1,2,2],"D.gua=u.id;D.guaD='4d8+4';await A.avanzaZ(z,1)"),('vigila','Kaminski',[0,2,2],"D.vig=u.id;D.vigD='4d10+4';await A.pega(z,z.f.atq[0],{u:D.u.find(x=>x.n==='Sánchez')})"),('puerta','Dupree',[0,2,2],"D.puerta={de:u.id,d:'2d8'};D.ojo=1;{const k=D.u.find(x=>x.n==='Kaminski');z.plan={u:k.id,f:k.fila}}await A.pega(z,z.f.atq[0],{})"),
        ('fuego','Miller',[2,2,1],"await A.explota('Obús','8d6','expl',14,'DES',2,'Artillería',null,{id:'fuego'})"),('barrera','Miller',[2,2,1],"await A.explota('Obús','5d6','expl',14,'DES',2,'Artillería',null,{id:'barrera'})"),('pegajosa','Miller',[1,1,2],"await A.explota('Granada pegajosa','5d6','expl',14,'DES',1,u.nom,u,{carta:1,id:'pegajosa'})"),('regalo','Miller',[0,0,2],"await A.explota('Regalo','4d6','expl',14,'DES',0,u.nom,u,{carta:1,id:'regalo'})")):
        P=dict(d=[15]*9,js=js);r=await g.evaluate(JUEGA,[id,un,di,P]);s=await g.evaluate(JUEGA,[id,un,di,{**P,'sin':1}])
        if os.environ.get('VER'):print('   ',id,r['g'],r['ms'],r['ha'],r['er'][:200])
        if r['er'] or s['er'] or r['e']!=s['e'] or any(r['queda']) or s['g'] or not[q for q in r['g'] if q[0]==id and q[2]]:R.append((id,r,s['e'][:700]))
    chk('lo que pega después (guardia, vigilancia, puerta, obús, barrera, granada pegada y regalo) también hace su momento y deja todo igual',not R and not E,[R,E]);await c.close()
async def falta(b):
    # sin dibujos: como antes
    for n,kw in(('no bajan sus dibujos',dict(ruta='**/fx/mom/**')),('se pidió menos movimiento',dict(mov='reduce'))):
        c,g,E=await abre(b,**kw);await pelea(g,['Bruto','Caminante','Corredor']);await g.evaluate("DMOM.trae(Object.keys(DMOM.M));0");await g.wait_for_timeout(1500);R=[]
        for id,un,a,pre in(('cabeza','Kaminski',None,None),('quema','Dupree',None,None),('mk2','Sánchez',None,None) ,('bazuca','Miller',None,None),('barrer','Sánchez',None,None),('pcab','El Viejo',None,None),('cura','Luján','Dupree',"D.u.find(u=>u.n==='Dupree').hp=5"),('cegadora','Sánchez','z',None)):
            cerca=id in('quema','pcab');P={k:v for k,v in dict(d=[15]*6,a=a,pre=pre).items() if v};r=await g.evaluate(JUEGA,[id,un,[0,0,2] if cerca else [1,1,2],P]);s=await g.evaluate(JUEGA,[id,un,[0,0,2] if cerca else [1,1,2],{**P,'sin':1}])
            if r['er'] or r['e']!=s['e'] or any(r['queda']) or (r['g'] and not(id in('mk2','pcab') and 'ruta' in kw)):R.append((id,r))
        chk(f'si {n}, cada carta se ve como antes y hace lo mismo',not R and not E,[R,E]);await c.close()
async def chicos(b):
    for n,vp,k in(('teléfono',dict(width=844,height=390),dict(device_scale_factor=2,has_touch=True,is_mobile=True)),('pantalla grande',dict(width=1920,height=1080),{})):
        c,g,E=await abre(b,vp,**k);await pelea(g,['Bruto','Caminante','Corredor']);await baja(g);R=[];T={}
        for id,un in(('cabeza','Kaminski'),('quema','Dupree'),('barrer','Sánchez'),('mk2','Sánchez'),('bazuca','Miller'),('pcab','El Viejo'),('cura','Luján')):
            cerca=id in('quema','pcab');P=dict(d=[15]*6)
            if id=='cura':P.update(a='Dupree',pre="D.u.find(u=>u.n==='Dupree').hp=5")
            t=[]
            for v in(1,3):
                r=await g.evaluate(JUEGA,[id,un,[0,0,2] if cerca else [1,1,2],{**P,'vel':v}]);m=[q for q in r['g'] if q[0]==id]
                if r['er'] or any(r['queda']) or not m:R.append((id,v,r))
                else:t.append(m[0][2])
            T[id]=t
            if len(t)==2 and not 1.35<t[0]/t[1]<(2.9 if id=='pcab' else 2.4):R.append((id,'RÁPIDO',t))   # pcab ya la da él con su figura: a 1920x1080 esta máquina la pinta despacio (con reloj a mano son 448 y 256)
        d=await g.evaluate("()=>{const e=document.querySelector('.ddP');return [document.documentElement.scrollWidth>innerWidth+1,document.documentElement.scrollHeight>innerHeight+1]}")
        chk(f'en {n} se ven igual, en RÁPIDO corren más {T} y no se sale nada de la pantalla',not R and not E and not any(d),[R,E,d]);await c.close()
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();ix=open(JUEGO+'/index.html',encoding='utf8').read()
    chk('la versión es la 0.99.205 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=205)
    chk('el archivo de los momentos se carga después del de las muertes',0<ix.find('src="dados-muerte.js"')<ix.find('src="dados-momentos.js"'))
    F=sorted(os.listdir(JUEGO+'/fx/mom'));chk(f'los {len(F)} dibujos nuevos van sin comprimir',len(F)>=20 and all(f.endswith('.webp') and sinperdida(JUEGO+'/fx/mom/'+f) for f in F),F)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        if '1' in PARTE:await ronda(b,'pega')
        if '2' in PARTE:await ronda(b,'falla')
        if '3' in PARTE:await ronda(b,'mata')
        if '4' in PARTE:await curar(b);await espera(b);await falta(b)
        if '5' in PARTE:await chicos(b)
        await b.close()
    print(f'\n{len(OK)} ok · {len(MAL)} MAL');[print('  MAL',m) for m in MAL];sys.exit(1 if MAL else 0)
asyncio.run(main())
