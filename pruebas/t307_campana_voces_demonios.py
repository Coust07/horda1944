# 16-dic: VOCES DE LOS 7 DEMONIOS MENORES (etapa 19). Cada demonio trae voz/dm-<demonio>.mp3 con 5 frases (filtro sin glitch);
# habla al salir, al usar su habilidad y al morir, con subtítulo flotante en el idioma del jugador. Con ?prueba la perilla T.demVoz viene apagada.
import asyncio,sys,re,os,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.llano=()=>{CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null})};
window.mata=async(z,t)=>{CAMP.C.quien=null;await CAMP.golpe(z,99,t||'bala');CAMP.limpia()};
window.ESP=[];HORDA.vozTramo=(src,a,b)=>{ESP.push([src,a,b]);return null};HORDA.precargaVoz=()=>{};
window.sub=()=>{const e=document.getElementById('cDmSub');return e?[e.textContent,e.style.opacity]:null};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev(MAS)
        sec='[Apagado]';chk(await ev("CAMP.T.demVoz")==0,'con ?prueba la perilla de voces viene apagada')
        sec='[Guion]'
        r=await ev("(()=>{let n=0,mal=[];for(const nom in CAMP.DM_K){const d=CAMP.DM_K[nom],tx=CAMP.DM_TX[d]||{},vt=CAMP.DM_VT[d]||{};for(const k in tx){n++;const t=vt[k];if(!t||!(t[1]>t[0]+1)||!tx[k][0]||!tx[k][1])mal.push(d+k)}if(!tx.pres||!tx.muere)mal.push(d+' sin pres/muere')}return [Object.keys(CAMP.DM_K).length,n,mal]})()")
        chk(r==[7,35,[]],'7 demonios, 35 frases, todas con tramo de voz y texto en español e inglés '+str(r))
        r=await ev("(()=>{const m=[];for(const d in CAMP.DM_ALT)for(const k in CAMP.DM_ALT[d])CAMP.DM_ALT[d][k].forEach(x=>{if(!CAMP.DM_TX[d][x])m.push(d+x)});return m})()")
        chk(r==[],'las frases que se turnan existen todas '+str(r))
        prohib=re.compile(r'\b(dead|died|hell|muert[oa]s?|infierno)\b',re.I)
        r=await ev("Object.values(CAMP.DM_TX).flatMap(o=>Object.values(o)).flat()")
        chk(not [x for x in r if prohib.search(x)],'ningún demonio dice que están muertos ni nombra el infierno')
        sec='[Archivos]'
        r=await ev("""(async()=>{const o=[];for(const nom in CAMP.DM_K){const d=CAMP.DM_K[nom];const a=new Audio('voz/dm-'+d+'.mp3');const dur=await new Promise(r=>{a.addEventListener('loadedmetadata',()=>r(a.duration));a.addEventListener('error',()=>r(-1));setTimeout(()=>r(-2),8000)});
          const fin=Math.max(...Object.values(CAMP.DM_VT[d]).map(t=>t[1]));o.push([d,dur>=fin-.05,Math.round(dur)])}return o})()""")
        chk(len(r)==7 and all(x[1] for x in r),'los 7 archivos cargan y duran lo que dicen sus tramos '+str(r))
        # ---------------- habla ----------------
        await ev("Object.assign(CAMP.T,{demMenor:1,demVoz:1,voces:1,bestia3:1,caracter:0,rangos:0,gusto:0,contrato:0,fondo:1,alto:0,tipos:1});0")
        A=lambda g:"(async()=>{await arma(%s,%s,{sinBeng:1,cl:{1:'tirador'}});llano();CAMP.turbo=true;return true})()"%(g,F)
        sec='[Habla]';await ev(A("[['El Notario']]"))
        r=await ev("(()=>{ESP.length=0;return [CAMP.dmHabla('El Notario','pres',1),ESP.length]})()")
        chk(r==[None,0],'en modo robot (turbo) no habla ni suena '+str(r))
        r=await ev("(()=>{CAMP.turbo=false;ESP.length=0;const k=CAMP.dmHabla('El Notario','pres',1);const t=CAMP.DM_VT.notario.pres;return [k,ESP[0],t,sub()]})()")
        chk(r[0]=='pres' and r[1]==['voz/dm-notario.mp3',r[2][0],r[2][1]],'suena su tramo del archivo del Notario '+str(r[1]))
        chk(r[3] and 'EL NOTARIO' in r[3][0] and 'Nombres, por favor' in r[3][0] and r[3][1]=='1','subtítulo flotante con su nombre y la frase en español '+str(r[3]))
        r=await ev("(()=>{ESP.length=0;return [CAMP.dmHabla('El Notario','anota'),ESP.length]})()")
        chk(r==[None,0],'una frase normal no pisa a la que está sonando '+str(r))
        r=await ev("[1,2,3,4].map(()=>CAMP.dmHabla('El Notario','anota',1))")
        chk(r==['anota1','anota2','anota3','anota1'],'las frases de habilidad se van turnando '+str(r))
        r=await ev("[CAMP.dmHabla('Caminante','pres',1),CAMP.dmHabla('El Notario','noexiste',1)]")
        chk(r==[None,None],'un zombi normal o una clave que no existe no hacen nada '+str(r))
        r=await ev("(()=>{CAMP.T.demVoz=0;const a=CAMP.dmHabla('El Notario','pres',1);CAMP.T.demVoz=1;CAMP.T.voces=0;ESP.length=0;const b=CAMP.dmHabla('El Notario','pres',1);CAMP.T.voces=1;return [a,b,ESP.length]})()")
        chk(r==[None,'pres',0],'perilla apagada: nada; voces apagadas: solo subtítulo, sin sonido '+str(r))
        # ---------------- en la pelea ----------------
        sec='[Pelea]';await ev(A("[['El Impenitente']]"))
        r=await ev("(async()=>{CAMP.turbo=false;ESP.length=0;const z=zn('El Impenitente');await mata(z);const t=CAMP.DM_VT.impen;const u=ESP[ESP.length-1];return [z.hp>0,u&&u[0],u&&(u[1]===t.alza1[0]||u[1]===t.alza2[0]),sub()&&sub()[0]]})()")
        chk(r[0] and r[1]=='voz/dm-impen.mp3' and r[2],'el Impenitente habla al levantarse '+str(r))
        r=await ev("(async()=>{ESP.length=0;const z=zn('El Impenitente');z.lev=CAMP.T.impVeces;await mata(z);const u=ESP[ESP.length-1],t=CAMP.DM_VT.impen.muere;return [u&&u[0],u&&u[1]===t[0],(sub()||[''])[0]]})()")
        chk(r[0]=='voz/dm-impen.mp3' and r[1] and 'suelten' in r[2],'y dice su frase final cuando muere de verdad '+str(r))
        await ev(A("[['Caminante','El Tamborilero']]"))
        r=await ev("(async()=>{CAMP.turbo=false;ESP.length=0;CAMP.vivos().forEach(z=>{z.dmV=null});await CAMP.dmRondaM();const u=ESP[0],t=CAMP.DM_VT.tambor.pres;return [u&&u[0],u&&u[1]===t[0],ESP.length,(sub()||[''])[0]]})()")
        chk(r[0]=='voz/dm-tambor.mp3' and r[1] and r[2]==1,'el Tamborilero se presenta al salir y esa ronda no se pisa con otra frase '+str(r))
        await pg.wait_for_timeout(300);await ev("CAMP.turbo=true;0")
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
