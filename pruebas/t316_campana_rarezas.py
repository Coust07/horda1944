# 17-dic: rarezas de las armas (etapa 43). Raúl: «si la encuentras mejor ya tendrá más daño o habilidades dependiendo de la rareza;
# las legendarias no, esas son únicas y doradas».
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        sec='[Cartas]'
        r=await ev("CAMP.RAR_OK.filter(k=>!['poc','rar','epi'].every(r=>CAMP.CARTAS[k+'@'+r]))")
        chk(r==[],'cada arma normal tiene poco común, rara y épica '+str(r))
        r=await ev("['colt','colt@poc','colt@rar','colt@epi'].map(k=>[CAMP.CARTAS[k].d,CAMP.CARTAS[k].mun,!!CAMP.CARTAS[k].perf])")
        chk(r==[[3,10,False],[4,10,False],[5,5,False],[6,5,True]],'Colt: +1, +2 y -5 munición, +3 -5 y perforante '+str(r))
        r=await ev("[!!CAMP.CARTAS['boys@epi'],!!CAMP.CARTAS['katana@rar'],CAMP.CARTAS['springfield@epi'].quema]")
        chk(r==[False,False,1],'las legendarias no tienen rarezas; la épica de un arma que ya perfora sale incendiaria '+str(r))
        r=await ev("[CAMP.objCarta('colt').r,CAMP.objCarta('colt@poc').r,CAMP.objCarta('colt@rar').r,CAMP.objCarta('colt@epi').r,CAMP.objCarta('katana').r,CAMP.objCarta('colt+cal').r]")
        chk(r==['com','rpc','rra','rep','rlg','rar'],'marcos: gris, verde, azul, morado y dorado (sin borde brillante) '+str(r))
        r=await ev("[CAMP.CARTAS['colt@epi+cal'].base,CAMP.CARTAS['colt@epi+cal'].d,CAMP.CARTAS['thompson@rar+lig'].base]")
        chk(r==['colt',8,'thompson'],'las mejoras (+) también van sobre una rara o épica '+str(r))
        sec='[Dónde salen]'
        r=await ev("(()=>{CAMP.T.rareza=1;const c={};for(let i=0;i<3000;i++){const k=CAMP.conRar('colt','tienda');c[k]=(c[k]||0)+1}const e={};for(let i=0;i<3000;i++){const k=CAMP.conRar('colt','alijo');e[k]=(e[k]||0)+1}return [c,e]})()")
        t,a=r;chk(t.get('colt',0)>1500 and t.get('colt@epi',0)==0 and a.get('colt',0)==0 and a.get('colt@epi',0)>900,'tienda casi siempre común y nunca épica; alijo rara o épica '+str(r))
        r=await ev("(()=>{CAMP.T.rareza=0;return CAMP.conRar('colt','alijo')})()");chk(r=='colt','con la perilla apagada no hay rarezas')
        sec='[Pelea]'
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.T.legend=1;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const j=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(j,'combate',false);await CAMP.empezar();
 const C=CAMP.C;C.ola=C.olas.length;const t=CAMP.zom('Caminante');t.hp=t.max=999;const z=CAMP.zom('Artillero blindado');z.hp=z.max=30;C.grupos=[[z],[t]];C.muni=100;
 C.mano.push('colt@epi');await CAMP.jugarCarta(C.mano.length-1,{z});const a=30-z.hp;C.mano.push('thompson@rar');const m=C.muni;await CAMP.jugarCarta(C.mano.length-1,{z});return [a,m-C.muni]})()""")
        chk(r==[6,10],'el Colt épico perfora el blindaje del Artillero (6 completos); la Thompson rara gasta 5 menos '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
