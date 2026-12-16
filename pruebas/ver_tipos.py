# capturas de una pelea con tipos nuevos: python3 ver_tipos.py ESCENA movil|compu  → /tmp/ver/tipos-ESCENA-TAM.jpg
import asyncio,sys,re,os,io
from playwright.async_api import async_playwright
ESC=sys.argv[1];TAM=sys.argv[2] if len(sys.argv)>2 else 'movil'
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
PRE="""window.idx=id=>CAMP.C.mesa.indexOf(un(id));window.arr=async(g,cl,form)=>{await arma(g,form||{1:0,3:1,5:2,2:3,4:4},{sinBeng:1,cl,hp:9});CAMP.P.plantel.forEach(s=>{s.rt=null;s.hp=s.hpMax=8});zs().forEach(z=>{z.atq=Math.min(z.atq,2)});CAMP.C.mano=['garand','granada','botiquin','mun10'];CAMP.C.muni=60;return true};0"""
E={
 'a':"async()=>{await arr([['Caminante','Carroñero','Caminante'],['Artillero blindado','Caminante']],{1:'telefonista',3:'trinchero',5:'parapetero',2:'mortero',4:'capellan'});const g=zs();await pega(3,g[1]);await pega(2,g[3]);un(3).usado=true;un(2).usado=true;CAMP.C.mando=2;CAMP.turbo=false;CAMP.C.sel={t:'u',i:idx(5)};CAMP.pintar();return 1}",
 'b':"async()=>{await arr([['Caminante','Usurero','Caminante'],['El Buzo']],{1:'guia',3:'subfusilero',5:'minador',2:'pesada',4:'practicante'});await CAMP.rondaTipos();CAMP.C.mando=3;CAMP.turbo=false;CAMP.C.sel={t:'u',i:idx(1)};CAMP.pintar();return 1}",
 'c':"async()=>{await arr([['Caminante','Tanquista infectado'],['Perro infectado','Caminante']],{1:'bar',3:'cremador',5:'bazuquero',2:'antitanque',4:'incendiario'},{5:0,3:1,1:2,2:3,4:4});const g=zs();await pega(3,g[1]);await pega(1,g[2]);await pega(5,g[0]);await ronda(.5);CAMP.C.mando=3;CAMP.turbo=false;CAMP.C.sel={t:'u',i:idx(5)};CAMP.pintar();return 1}",
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);v=dict(width=844,height=390) if TAM=='movil' else dict(width=1280,height=720)
        ctx=await b.new_context(viewport=v,device_scale_factor=2 if TAM=='movil' else 1);await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await pg.evaluate(ARMA);await pg.evaluate(PRE);await pg.evaluate("Object.assign(CAMP.T,{tipos:1});0")
        r=await pg.evaluate('('+E[ESC]+')()');await pg.wait_for_timeout(1400)
        os.makedirs('/tmp/ver',exist_ok=True);f=f'/tmp/ver/tipos-{ESC}-{TAM}.jpg';await pg.screenshot(path=f,type='jpeg',quality=82);print(f,r,errs[:2]);await b.close()
asyncio.run(main())
