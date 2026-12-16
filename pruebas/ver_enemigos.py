# capturas de una pelea con los 10 enemigos nuevos: python3 ver_enemigos.py ESCENA movil|compu  → /tmp/ver/tipos-ESCENA-TAM.jpg
import asyncio,sys,re,os,io
from playwright.async_api import async_playwright
ESC=sys.argv[1];TAM=sys.argv[2] if len(sys.argv)>2 else 'movil'
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
PRE="""window.idx=id=>CAMP.C.mesa.indexOf(un(id));window.arr=async(g,cl,form)=>{await arma(g,form||{1:0,3:1,5:2,2:3,4:4},{sinBeng:1,cl,hp:9});CAMP.P.plantel.forEach(s=>{s.rt=null;s.hp=s.hpMax=8});zs().forEach(z=>{z.atq=Math.min(z.atq,2)});CAMP.C.mano=['garand','granada','botiquin','mun10'];CAMP.C.muni=60;return true};0"""
E={
 'a':"async()=>{await arr([['La Barricada','Caminante','Francotirador infectado'],['La Marea','El Obús']],{1:'tirador'});zs().forEach(z=>{if(z.n==='Francotirador infectado'){z.ocu=1;z.fondo=1}});await ronda(0);CAMP.turbo=false;CAMP.C.mando=3;CAMP.pintar();return 1}",
 'b':"async()=>{await arr([['La Procesión','El Devuelto'],['El Susurrador','La Sirena']],{1:'tirador'});CAMP.C.proc.pos=1;await ronda(0);const z=zn('El Devuelto');z.lev=1;CAMP.turbo=false;CAMP.C.mando=3;CAMP.C.sel={t:'z',i:0};CAMP.pintar();return 1}",
 'd':"async()=>{await arr([['El Impenitente','El Sastre'],['El Tamborilero','El Huésped']],{1:'tirador'});await ronda(.5);CAMP.turbo=false;CAMP.C.mando=3;CAMP.pintar();return 1}",
 'e':"async()=>{await arr([['El Notario','La Comadrona'],['El Coro','Caminante']],{1:'tirador'});await ronda(.5);CAMP.turbo=false;CAMP.C.mando=3;CAMP.pintar();return 1}",
 'c':"async()=>{await arr([['El Carnicero'],['El Pánico']],{1:'tirador'});S=id=>CAMP.P.plantel.find(s=>s.id===id);S(3).her=2;S(3).hpMax=6;S(3).hp=5;CAMP.turbo=false;CAMP.C.mando=3;CAMP.pintar();return 1}",
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);v=dict(width=844,height=390) if TAM=='movil' else dict(width=1280,height=720)
        ctx=await b.new_context(viewport=v,device_scale_factor=2 if TAM=='movil' else 1);await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await pg.evaluate(ARMA);await pg.evaluate(PRE);await pg.evaluate("Object.assign(CAMP.T,{tipos:1,bestia3:1,fondo:1,demMenor:1});0")
        r=await pg.evaluate('('+E[ESC]+')()');await pg.wait_for_timeout(1400)
        os.makedirs('/tmp/ver',exist_ok=True);f=f'/tmp/ver/enem-{ESC}-{TAM}.jpg';await pg.screenshot(path=f,type='jpeg',quality=82);print(f,r,errs[:2]);await b.close()
asyncio.run(main())
