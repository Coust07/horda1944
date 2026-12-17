# 16-dic: RASGOS DEL TERRENO (etapa 21). Cada puesto tuyo es frente, pozo o alto según el tablero. El puesto preferido del Tirador es un punto alto
# y el del Mortero y la Ametralladora pesada, cualquier pozo; los demás siguen con su puesto de siempre. En la Trinchera no hay alto para los tuyos.
# Con ?prueba la perilla T.rasgo viene apagada. Necesita T.tablero y T.gusto.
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
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA)
        sec='[Apagado]';chk(await ev("CAMP.T.rasgo")==0,'con ?prueba la perilla de rasgos viene apagada')
        # pelotón: 1 escopetero al frente (pref. 0), 2 tirador atrás (pref. 3), 3 mortero atrás (pref. 3), 4 camillero, 5 zapador
        ARM="(async()=>{await arma([['Caminante','Caminante']],%s,{sinBeng:1,cl:{1:'escopetero',2:'tirador',3:'mortero'}});const g={1:0,2:3,3:3,4:1,5:2};CAMP.P.plantel.forEach(s=>{s.rg='D';s.car=null;s.pr=null;s.ras=null;s.gp=g[s.id]});CAMP.turbo=true;return true})()"
        on="(()=>{const o={};[1,2,3].forEach(i=>{const u=un(i);o[i]=[u.pos,CAMP.rsOn(u)]});return o})()"
        await ev("Object.assign(CAMP.T,{gusto:1,tablero:1,rasgo:0});0")
        await ev(ARM%"{1:0,2:3,3:4,4:1,5:2}");r=await ev(on)
        sec='[Sin rasgos]';chk(r=={'1':[0,True],'2':[3,True],'3':[4,False]},'perilla apagada: cuenta solo su puesto exacto (tirador en el suyo sí, mortero en el otro pozo no) '+str(r))
        await ev("CAMP.T.rasgo=1;0");r=await ev(on)
        sec='[Trinchera]';chk(r=={'1':[0,True],'2':[3,False],'3':[4,True]},'con rasgos: el escopetero igual, el Tirador ya no (no hay alto) y el Mortero sí en cualquier pozo '+str(r))
        r=await ev("[0,1,2,3,4].map(p=>CAMP.tbRasgo(p))")
        chk(r==['frente','frente','frente','pozo','pozo'],'la Trinchera tiene 3 de frente y 2 pozos, ningún alto '+str(r))
        r=await ev("(()=>{const t=un(2),m=un(3),e=un(1);const d=u=>{const z=CAMP.vivos()[0];return CAMP.danoVer?CAMP.danoVer(u,z):null};return [[0,1,2,3,4].map(p=>CAMP.gpVale(t.s,p)),[0,1,2,3,4].map(p=>CAMP.gpVale(m.s,p)),[0,1,2,3,4].map(p=>CAMP.gpVale(e.s,p))]})()")
        chk(r==[[False]*5,[False,False,False,True,True],[True,False,False,False,False]],'puestos que le valen a cada uno: Tirador ninguno, Mortero los dos pozos, Escopetero el suyo '+str(r))
        r=await ev("(()=>{const t=un(2).s,m=un(3).s,e=un(1).s;return [CAMP.rsTxt(t),CAMP.rsTxt(m),CAMP.rsTxt(e),CAMP.rsTag(t,3),CAMP.rsTag(m,4)]})()")
        chk('punto alto' in r[0] and 'en este terreno no hay' in r[0],'la ficha del Tirador dice que su puesto es un punto alto y que aquí no hay')
        chk('pozo' in r[1] and 'no hay' not in r[1] and 'frente izquierdo' in r[2],'la del Mortero dice pozo; la del Escopetero sigue diciendo su puesto de siempre')
        chk(r[3].count('class="r y"')+r[3].count(' y"')==0 and 'gp on' not in r[3] and 'gp on' in r[4] and r[4].count(' y"')==2,'la figura de cinco cuadros: al Tirador no le marca ninguno; al Mortero le marca los dos pozos y se enciende')
        # un tablero con punto alto para los tuyos (se simula cambiando el rasgo de un puesto)
        sec='[Con alto]'
        r=await ev("(()=>{const B=CAMP.tbDe(),a=B.rasgo[3];B.rasgo[3]='alto';const u=un(2),o=[CAMP.rsOn(u),CAMP.gpVale(u.s,3),CAMP.gpVale(u.s,4),CAMP.gpVale(un(3).s,3),CAMP.rsTxt(u.s).includes('no hay')];B.rasgo[3]=a;return o})()")
        chk(r==[True,True,False,False,False],'si el tablero tiene un punto alto, el Tirador ahí sí está en su sitio (y ese puesto ya no le vale al Mortero) '+str(r))
        # el daño de verdad: el bono es T.gustoDano
        sec='[Daño]'
        r=await ev("(async()=>{const z=()=>{const x=CAMP.vivos()[0];x.hp=x.max=60;return x};const pega=async(id)=>{const u=un(id),x=z();u.usado=false;CAMP.C.mando=3;CAMP.C.muni=99;await CAMP.atacar(u,x);return 60-x.hp};const m1=await pega(1);CAMP.T.rasgo=0;const t0=await pega(2);CAMP.T.rasgo=1;const t1=await pega(2);return [m1,t0,t1,CAMP.T.gustoDano]})()")
        chk(r[1]-r[2]==r[3] and r[2]>0,'el Tirador en la Trinchera pega %s en vez de %s: pierde justo el bono de su puesto (%s)'%(r[2],r[1],r[3]))
        sec='[Informe]'
        r=await ev("CAMP.tbDe().x[0]")
        chk('Sin punto alto' in r and 'Tirador' in r and 'Mortero' in r,'el renglón de terreno del informe avisa del Tirador y del Mortero')
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
