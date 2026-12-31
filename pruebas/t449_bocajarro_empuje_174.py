# t449 · v0.99.174 · ETAPA 3 del documento «Los 6 soldados»: el tiro A BOCAJARRO con su nombre y la pasiva que lo quita, y los golpes que empujan
# (la pala de El Viejo y los culatazos mandan al zombi de CERCA a EN MEDIO si falla su tirada de FUE; una vez por soldado en cada ronda; jefes y grandes no).
# Usa el laboratorio de t435 (lab0, U, A, pelea). Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';U='http://localhost:%s/'%PT;M=os.path.dirname(os.path.abspath(__file__))+'/'
AYU=re.search(r'AYU=r"""(.*?)"""',open(M+'t435_pendiente155.py',encoding='utf8').read(),re.S).group(1)
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:600])
# un golpe con el ataque base: quién, a cuál zombi, los d20 que salen (el del golpe y luego el de la FUE del zombi) y un arreglo antes
GOLPE="""window.golpe=async(n,iz,F,pre,ac)=>{const D=DADOS.D,u=U(n),z=D.z[iz];D.i=D.ord.indexOf(u.id);u.acc=0;if(pre)pre(D,u,z);DADOS.forza(F);const L0=D.log.length,h=z.hp;await A.ataca(u,u.h.ac[ac||0],z);DADOS.forza([]);return {dist:z.dist,da:h-z.hp,mov:!!z.est.mov,empR:u.empR||0,ronda:D.ronda,log:D.log.slice(L0).map(l=>l[0]).join(' | ')}};0"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto(U+'index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0")
        s=open(M+'../campana.js',encoding='utf8').read();chk('la versión es la 0.99.174 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=174)
        await ev(AYU);await ev(GOLPE);r=await ev("pelea(['Sánchez','El Viejo','Dupree','Kaminski'])");chk('el laboratorio arma la pelea',r==['Sánchez','El Viejo','Dupree','Kaminski'],r)
        # ============ 1. A BOCAJARRO ============
        r=await ev("""(()=>{lab0();const D=DADOS.D,s=U('Sánchez'),v=U('El Viejo'),k=U('Kaminski'),V=DADOS.ventajas,o={};D.z.forEach((z,i)=>z.dist=[2,1,0,2][i]);
          // v0.99.213 (ya no hay frente ni atrás): A BOCAJARRO es el rifle o la carabina CONTRA el que está CERCA, tire quien tire
          o.rifle=V(s,s.h.ac[0],D.z[2]);o.pRifle=DADOS.probab(s,s.h.ac[0],D.z[2]);o.bayo=V(s,s.h.ac[1],D.z[2]).d;o.coltCerca=V(v,v.h.ac[1],D.z[2]).d;o.coltMedio=V(v,v.h.ac[1],D.z[1]).d;o.tirador=V(k,k.h.ac[0],D.z[2]).d;o.lejos=V(s,s.h.ac[0],D.z[0]).d;
          D.z[2].dist=1;o.sinNadie=V(s,s.h.ac[0],D.z[2]);D.z[2].dist=0;
          s.h=Object.assign({},s.h,{pr:[{k:'bocajarro',n:'Tiro a bocajarro',x:'',nv:1}]});o.conPasiva=V(s,s.h.ac[0],D.z[2]).d;o.pCon=DADOS.probab(s,s.h.ac[0],D.z[2]);return o})()""")
        chk('el rifle contra uno que está CERCA: desventaja «A BOCAJARRO»',r['rifle']['d']==['A BOCAJARRO'] and r['rifle']['r']==-1,r['rifle'])
        chk('y es menos probable que le dé (el porcentaje baja); si ese mismo está EN MEDIO, ya no',r['pRifle']<r['pCon'] and r['sinNadie']['d']==[],[r['pRifle'],r['pCon'],r['sinNadie']])
        chk('la bayoneta y la pistola no la sufren, ni contra el de CERCA ni contra otro',r['bayo']==[] and r['coltCerca']==[] and r['coltMedio']==[],[r['bayo'],r['coltCerca'],r['coltMedio']])
        chk('le pasa a cualquiera que tire de rifle (también al Tirador), y solo contra el que está CERCA: al de LEJOS le tira normal aunque tenga a otro encima',r['tirador']==['A BOCAJARRO'] and r['lejos']==[],[r['tirador'],r['lejos']])
        chk('con la pasiva «Tiro a bocajarro» se quita la desventaja',r['conPasiva']==[] and r['pCon']>r['pRifle'],[r['conPasiva'],r['pCon'],r['pRifle']])
        chk('la pasiva existe en la campaña, en la bolsa del Tirador, con su texto para los dados',await ev("(()=>{const p=CAMP.PR_DD.bocajarro;return !!p&&/BOCAJARRO/.test(p[0])})()") and "bocajarro:{f:'tir',n:['Tiro a bocajarro'" in s)
        tx=await ev("DADOS.D&&document.body.innerHTML.length>0&&(()=>{const m=/const [^=]*=/;return 1})()");ds=limpio(open(M+'../dados.js',encoding='utf8').read())
        chk('las reglas de la pelea la nombran y dicen cómo se quita','es el tiro <b>A BOCAJARRO</b>' in ds and 'La pasiva «Tiro a bocajarro» quita esa desventaja' in ds and 'hay zombis encima' not in ds)
        # ============ 2. GOLPES QUE EMPUJAN ============
        r=await ev("({pala:U('El Viejo').h.ac[0],cul:U('Dupree').h.ac[1],bayo:U('Sánchez').h.ac[1],cuch:U('Kaminski').h.ac[1]})")
        chk('la pala y el culatazo empujan y lo dicen; la bayoneta y el cuchillo no',r['pala'].get('empB')==1 and r['cul'].get('empB')==1 and 'EN MEDIO' in r['pala']['x'] and not r['bayo'].get('empB') and not r['cuch'].get('empB'),r)
        cd=8+r['pala']['b']
        r=await ev("(async()=>{lab0();const o={};o.a=await golpe('El Viejo',2,[15,1]);return o})()")
        chk('la pala pega y el zombi falla su FUE: retrocede de CERCA a EN MEDIO',r['a']['dist']==1 and r['a']['da']>0 and 'para atrás' in r['a']['log'] and ('contra %d'%cd) in r['a']['log'],r['a'])
        chk('queda marcado como movido (sirve para «Blanco en movimiento»)',r['a']['mov'])
        r=await ev("(async()=>{lab0();return await golpe('El Viejo',2,[15,20])})()")
        chk('si el zombi gana la tirada, aguanta y se queda en CERCA',r['dist']==0 and r['da']>0 and r['empR']==r['ronda'],r)
        r=await ev("(async()=>{lab0();const D=DADOS.D;D.z[1].dist=0;const a=await golpe('El Viejo',2,[15,1],(D,u)=>{u.empR=0}),b=await golpe('El Viejo',1,[15,1]);D.ronda++;const c=await golpe('El Viejo',1,[15,1]);return {a,b,c}})()")
        chk('un empujón por soldado en cada ronda: el segundo golpe de esa ronda ya no empuja',r['a']['dist']==1 and r['b']['dist']==0 and r['b']['da']>0,[r['a']['dist'],r['b']['dist']])
        chk('y a la ronda siguiente vuelve a empujar',r['c']['dist']==1,r['c'])
        r=await ev("(async()=>{lab0();const a=await golpe('El Viejo',2,[2,1],(D,u)=>{u.empR=0});const b=await golpe('El Viejo',2,[15,1]);return {a,b}})()")
        chk('si el golpe falla no hay empujón, y no gasta el de esa ronda',r['a']['dist']==0 and r['a']['da']==0 and r['a']['empR']==0 and r['b']['dist']==1,r)
        r=await ev("""(async()=>{const o={};for(const [k,f] of [['jefe',z=>{z.f.jefe=1}],['grande',z=>{z.f.tipo='Muerto grande'}],['muro',z=>{z.f.tipo='Muro de cuerpos'}],['quieto',z=>{z.f.ras=['quieto']}],['oculto',z=>{z.f.tipo='Jefe oculto'}]]){lab0();o[k]=(await golpe('El Viejo',2,[15,1],(D,u,z)=>{u.empR=0;f(z)})).dist}return o})()""")
        chk('a los jefes, a los grandes, a los muros y a los emplazados no los mueve',r=={'jefe':0,'grande':0,'muro':0,'quieto':0,'oculto':0},r)
        r=await ev("(async()=>{lab0();const a=await golpe('Dupree',2,[15,1],(D,u)=>{u.empR=0},1);lab0();const b=await golpe('Sánchez',2,[15,1],(D,u)=>{u.empR=0},1);lab0();const c=await golpe('Kaminski',2,[15,1],(D,u)=>{u.empR=0;u.fila=0},1);return {a:a.dist,b:b.dist,c:c.dist}})()")
        chk('el culatazo también empuja; la bayoneta y el cuchillo no',r=={'a':1,'b':0,'c':0},r)
        r=await ev("(async()=>{lab0();const D=DADOS.D;D.z[2].dist=1;const a=await golpe('El Viejo',2,[15,1],(D,u)=>{u.empR=0;D.z[2].dist=0;D.z[2].hp=1});return a})()")
        chk('si el golpe lo mata, no hay nada que empujar',r['dist']==0 and r['empR']==0,r)
        chk('las reglas de la pelea lo explican','<b>Golpes que empujan:</b>' in ds)
        # en la campaña: El Viejo conserva el empujón con su arma mejorada
        r=await ev("""(()=>{DADOS.cierra&&DADOS.cierra();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;const P=CAMP.P,v=P.plantel.find(s=>s.nom==='El Viejo'),o={n:P.plantel.map(s=>s.nom)};o.b1=CAMP.ddSold(v).ac[0];v.wp=v.wp||{};const h=CAMP.ddSold(v);o.id=h.ac[0].id;o.emp=h.ac[0].empB;CAMP.turbo=false;return o})()""")
        chk('en la campaña del capítulo, la pala de El Viejo empuja',r['id']=='pala0' and r['emp']==1 and 'El Viejo' in r['n'],r)
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
