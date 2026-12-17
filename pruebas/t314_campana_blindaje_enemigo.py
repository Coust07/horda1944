# 17-dic: Portaescudos y Furriel (etapa 40). Raúl: «ocupamos uno que les dé blindaje como yo a mis soldados».
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
PELEA="""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';
 const j=P.mapa.N.find(x=>x.t==='combate')||P.mapa.N.find(x=>x.t!=='ini');await CAMP.prepararPelea(j,'combate',false);await CAMP.empezar();P.salud=99;CAMP.enPie().forEach(u=>{u.s.hp=60;u.s.hpMax=60});return 1})()"""
def MESA(L): return "(()=>{const C=CAMP.C;C.ola=C.olas.length;const t=CAMP.zom('Caminante');t.hp=t.max=999;C.grupos=%s.map(g=>g.map(n=>CAMP.zom(n))).concat([[t]]);CAMP.pintar();return C.grupos.length})()"%L
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        sec='[Pozos]';await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(800);await ev("document.querySelector('#mBeta').click()");await pg.wait_for_timeout(400)
        r=await ev("(()=>{const M=CAMP.POZO_M;return [M[1][2].includes('Portaescudos infectado'),M[1].flat().includes('Furriel infectado'),M[2][1].includes('Furriel infectado'),M[2][2].includes('Portaescudos infectado'),M[4].flat().includes('Furriel infectado')]})()")
        chk(r==[True,False,True,True,True],'Portaescudos desde el mapa 1 (al final), Furriel desde el mapa 2 '+str(r))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        r=await ev("CAMP.POZO_M[2][2].includes('Furriel infectado')");chk(r==False,'con ?prueba no salen')
        await ev(PELEA)
        sec='[Portaescudos]';await ev(MESA("[['Portaescudos infectado','Caminante']]"))
        r=await ev("(()=>{const [e,w]=CAMP.C.grupos[0],d=(z,t,p)=>CAMP.danoNuevo(z,5,t,p,false,1);return [d(w,'bala'),d(w,'fuego'),d(w,'bala',true),d(e,'bala'),d(CAMP.C.grupos[1][0],'bala')]})()")
        chk(r==[4,4,5,5,5],'su agrupación recibe 1 menos de todo; perforar lo ignora; él y otras agrupaciones no '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,[e,w]=C.grupos[0],u=CAMP.enPie().find(x=>x.pos===0),f0=u?u.fijo||0:null;await CAMP.golpe(e,99,'bala');return [CAMP.danoNuevo(w,5,'bala',false,false,1),u?(u.fijo||0)-f0:null]})()")
        chk(r[0]==5 and r[1] in (1,None),'al morir se acaba el escudo y el soldado del frente de su sector gana Blindaje 1 '+str(r))
        sec='[Furriel]';await ev(MESA("[['Furriel infectado','Caminante','Rezagado'],['Corredor']]"))
        r=await ev("(()=>{CAMP.furReparte();const v=CAMP.vivos(),con=v.filter(z=>CAMP.cascoZ(z)).map(z=>z.n).sort();return con})()")
        chk(r==['Caminante','Corredor'],'le pone casco a los 2 que más pegan (no a sí mismo) '+str(r))
        r=await ev("(()=>{const c=CAMP.vivos().find(z=>z.n==='Corredor'),f=CAMP.vivos().find(z=>z.n==='Furriel infectado'),a=CAMP.danoNuevo(c,5,'bala',false,false,1),tg=CAMP.tagZ(c);f.supr=1;const b=CAMP.danoNuevo(c,5,'bala',false,false,1);f.supr=0;return [a,/CASCO/.test(tg),b]})()")
        chk(r==[3,True,5],'con casco recibe 2 menos y su carta dice CASCO; suprimido el Furriel, se cae '+str(r))
        r=await ev("(async()=>{const f=CAMP.vivos().find(z=>z.n==='Furriel infectado');await CAMP.golpe(f,99,'bala');const c=CAMP.vivos().find(z=>z.n==='Corredor');return CAMP.danoNuevo(c,5,'bala',false,false,1)})()")
        chk(r==5,'muerto el Furriel, los cascos se caen '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;C.grupos=[[CAMP.zom('Furriel infectado'),CAMP.zom('Bruto')],[CAMP.zom('Caminante')]];const t=CAMP.zom('Caminante');t.hp=t.max=999;C.grupos.push([t]);await CAMP.finRonda();return CAMP.vivos().filter(z=>CAMP.cascoZ(z)).length})()")
        chk(r==2,'reparte solo al empezar cada ronda '+str(r))
        sec='[Bot]';r=await ev("(async()=>{const C=CAMP.C;C.grupos=[[CAMP.zom('Furriel infectado'),CAMP.zom('Portaescudos infectado'),CAMP.zom('Caminante')],[CAMP.zom('Sargento infectado'),CAMP.zom('Corredor')]];CAMP.P.salud=999;for(let i=0;i<10&&CAMP.C&&CAMP.vivos().length;i++){CAMP.enPie().forEach(u=>{u.s.hp=60});for(const z of CAMP.vivos().slice(0,2))await CAMP.golpe(z,4,'bala');if(CAMP.C)await CAMP.finRonda()}return 1})()")
        chk(r==1,'una pelea con los dos corre sin errores')
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
