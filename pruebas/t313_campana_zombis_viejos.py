# 17-dic: los zombis del juego base que faltaban en la campaña (etapa 39). Raúl: «hay que agregar esos que no están con sus habilidades».
# Con ?prueba T.viejos vale 0 y los pozos no cambian.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
NUEVOS=['Zapador infectado','Saqueador infectado','Desmembrado','Sargento infectado','Experimento fugado','Adiestrador','Camillero infectado','Alambrado','Centinela','Bruto','Médico infectado','Artillero blindado','Tanquista infectado','Paracaidista infectado']
PELEA="""(async()=>{const T=CAMP.T;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';
 const j=P.mapa.N.find(x=>x.t==='combate')||P.mapa.N.find(x=>x.t!=='ini');await CAMP.prepararPelea(j,'combate',false);await CAMP.empezar();P.salud=99;CAMP.enPie().forEach(u=>{u.s.hp=60;u.s.hpMax=60});return 1})()"""
# pone en la mesa las agrupaciones que quieras (más un tanque de 999 para que la pelea no se acabe)
def MESA(L): return "(()=>{const C=CAMP.C;C.ola=C.olas.length;const t=CAMP.zom('Caminante');t.hp=t.max=999;C.grupos=CAMP.grupos(%s).concat([[t]]);CAMP.pintar();return C.grupos.map(g=>g.map(z=>z.n))})()"%L
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        sec='[Pozos]'
        await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(800);await ev("document.querySelector('#mBeta').click()");await pg.wait_for_timeout(400)
        r=await ev("(()=>{const M=CAMP.POZO_M,t=[1,2].flatMap(m=>[0,1,2].flatMap(i=>M[m][i]));return [%s].filter(n=>!t.includes(n))})()"%','.join("'%s'"%n for n in NUEVOS))
        chk(r==[],'los 14 que faltaban ya salen en los mapas 1 y 2 '+str(r))
        r=await ev("(()=>{const M=CAMP.POZO_M;return [3,4,5].every(n=>['Centinela','Zapador infectado','Experimento fugado'].every(x=>M[n].flat().includes(x)))})()")
        chk(r,'y en los mapas 3 a 5')
        r=await ev("(()=>%s.filter(n=>{const z=CAMP.zom(n);return !z.img||!(z.x&&z.x[0])}))()"%str(NUEVOS))
        chk(r==[],'todos tienen arte y su texto de habilidad '+str(r))
        r=await ev("Promise.all(%s.map(n=>new Promise(res=>{const i=new Image();i.onload=()=>res(1);i.onerror=()=>res(n);i.src=CAMP.zom(n).img})))"%str(NUEVOS))
        chk(all(x==1 for x in r),'el arte carga '+str([x for x in r if x!=1]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        r=await ev("(()=>{const M=CAMP.POZO_M;return M[1][2].includes('Centinela')||M[2][2].includes('Centinela')})()")
        chk(r==False,'con ?prueba los pozos no cambian')
        await ev(PELEA)
        sec='[Zapador]';await ev(MESA("['Zapador infectado','Caminante','Caminante']"))
        r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P;C.heroCob=0;P.salud=50;const g=C.grupos[0],zp=g[0],h=g.slice(1).map(z=>z.hp);await CAMP.golpe(zp,99,'bala');return [P.salud,g.slice(1).map((z,i)=>h[i]-z.hp)]})()")
        chk(r==[47,[3,3]],'al morir: 3 a ti y 3 a cada uno de su agrupación '+str(r))
        sec='[Saqueador]';await ev(MESA("['Saqueador infectado']"))
        r=await ev("(async()=>{const C=CAMP.C;C.muni=100;const z=C.grupos[0][0];await CAMP.finRonda();const a=[CAMP.C.muni,z.botin];await CAMP.golpe(z,99,'bala');return a.concat([CAMP.C.muni])})()")
        chk(r==[90,10,100],'al atacar roba 10 de munición; si lo matas la recuperas '+str(r))
        sec='[Desmembrado]';await ev(MESA("['Desmembrado','Desmembrado','Desmembrado']"))
        r=await ev("(async()=>{const C=CAMP.C;C.menos=0;await CAMP.finRonda();return [CAMP.C.mano.length,CAMP.T.mano]})()")
        chk(r[0]==r[1]-2,'con 3 vivos la mano trae 2 menos (tope 2) '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;C.grupos[0].forEach(z=>z.hp=0);C.menos=0;await CAMP.finRonda();return [CAMP.C.mano.length,CAMP.T.mano]})()")
        chk(r[0]==r[1],'muertos, la mano vuelve a su tamaño '+str(r))
        sec='[Blindaje]';await ev(MESA("['Sargento infectado','Centinela']"))
        r=await ev("(()=>{const [s,c]=CAMP.C.grupos[0];return [CAMP.danoNuevo(s,5,'bala',false,false,1),CAMP.danoNuevo(s,5,'fuego',false,false,1),CAMP.danoNuevo(s,5,'bala',true,false,1),CAMP.danoNuevo(c,5,'expl',false,false,1)]})()")
        chk(r==[4,4,5,3],'Sargento 1 menos a todo (perforar lo ignora); Centinela 2 menos '+str(r))
        sec='[Vigía]';await ev(MESA("['Centinela','Caminante']"))
        r=await ev("(()=>{const [c,w]=CAMP.C.grupos[0];w.supr=1;const a=CAMP.prevGolpe(w,4,'bala',false,false);c.hp=0;const b=CAMP.prevGolpe(w,4,'bala',false,false);return [a,b]})()")
        chk(r==[4,6],'con el Centinela vivo no hay +2 de blanco fijo; muerto, sí '+str(r))
        sec='[Experimento]';await ev(MESA("['Experimento fugado']"))
        r=await ev("(async()=>{const C=CAMP.C,z=C.grupos[0][0];await CAMP.golpe(z,5,'bala');const a=z.max-z.hp;await CAMP.finRonda();const b=z.max-z.hp;await CAMP.finRonda();return [a,b,z.max-z.hp]})()")
        chk(r[0]>0 and r[1]==r[0] and r[2]==0,'herido esta ronda no se cura; una ronda sin daño y vuelve completo '+str(r))
        sec='[Adiestrador]';await ev(MESA("['Adiestrador','Caminante']"))
        r=await ev("(async()=>{const C=CAMP.C,g=C.grupos[0],w=g[1],m0=w.max;CAMP.llegan([g]);const ns=g.map(z=>z.n),m1=w.max,a1=CAMP.atqZ?CAMP.atqZ(w):null;await CAMP.golpe(g[0],999,'bala');return [ns,m1-m0,w.max-m0]})()")
        chk(r[0]==['Adiestrador','Caminante','Perro infectado'] and r[1]==2 and r[2]==0,'suelta un Perro y da +2 de salud a su agrupación; al morir se les quita '+str(r))
        sec='[Camillero]';await ev(MESA("['Camillero infectado']"))
        r=await ev("(async()=>{const C=CAMP.C,g=C.grupos[0],[a,b]=g;await CAMP.golpe(a,999,'bala');const n1=CAMP.grupoDe(b).length;await CAMP.finRonda();return [g.length,n1,a.hp,CAMP.grupoDe(b)&&CAMP.grupoDe(b).includes(a)]})()")
        chk(r[0]==2 and r[1]==1 and r[2]==4 and r[3],'sale en pareja; si cae uno solo, el otro lo levanta con 4 '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,g=CAMP.vivos().filter(z=>z.n==='Camillero infectado');for(const z of g)await CAMP.golpe(z,999,'bala');await CAMP.finRonda();return CAMP.vivos().filter(z=>z.n==='Camillero infectado').length})()")
        chk(r==0,'si caen los dos en la misma ronda, nadie se levanta '+str(r))
        sec='[Alambrado]';await ev(MESA("['Alambrado']"))
        r=await ev("(async()=>{const C=CAMP.C,z=C.grupos[0][0],u=CAMP.enPie()[0],h=u.s.hp;C.quien=u;await CAMP.golpe(z,2,'filo');const a=h-u.s.hp;await CAMP.golpe(z,2,'bala');const b=h-u.s.hp;C.quien=null;return [a,b]})()")
        chk(r==[2,2],'un golpe de filo le devuelve 2 a quien pegó; una bala no '+str(r))
        sec='[Bot]'
        r=await ev("(async()=>{CAMP.turbo=true;const C=CAMP.C;C.grupos=CAMP.grupos(%s);C.ola=C.olas.length;CAMP.P.salud=999;for(let i=0;i<12&&CAMP.C&&CAMP.vivos().length;i++){CAMP.enPie().forEach(u=>{u.s.hp=60});for(const z of CAMP.vivos().slice(0,2))await CAMP.golpe(z,4,i%%2?'filo':'bala');if(CAMP.C)await CAMP.finRonda()}return 1})()"%str(NUEVOS))
        chk(r==1,'una pelea con los 14 juntos corre sin errores')
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
