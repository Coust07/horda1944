# 17-dic: armas del juego base que faltaban y legendarias (etapa 41). Raúl: «se creativo también con las armas legendarias,
# esas armas se encontrarán en los caminos ocultos y te las darán los jefes ocultos».
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
PELEA="""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';
 const j=P.mapa.N.find(x=>x.t==='combate')||P.mapa.N.find(x=>x.t!=='ini');await CAMP.prepararPelea(j,'combate',false);await CAMP.empezar();P.salud=99;CAMP.enPie().forEach(u=>{u.s.hp=60;u.s.hpMax=60});return 1})()"""
def MESA(L): return "(()=>{const C=CAMP.C;C.ola=C.olas.length;const t=CAMP.zom('Caminante');t.hp=t.max=999;C.grupos=%s.map(g=>g.map(n=>{const z=CAMP.zom(n);return z})).concat([[t]]);C.muni=300;CAMP.pintar();return 1})()"%L
# juega la carta k (la mete a la mano) contra el zombi [gi][zi]
def JUEGA(k,gi=0,zi=0,pre=''): return "(async()=>{const C=CAMP.C;%s;C.mano.push('%s');const i=C.mano.length-1,z=C.grupos[%d]&&C.grupos[%d][%d];const m0=C.muni,h=C.mano.length;await CAMP.jugarCarta(i,z?{z}:null);return {muni:m0-C.muni,mano:CAMP.C.mano.length-h,hp:CAMP.C.grupos.flat().map(z=>[z.n,z.hp,z.max,z.supr||0,z.quema||0])}})()"%(pre,k,gi,gi,zi)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        sec='[Dónde salen]';await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(800);await ev("document.querySelector('#mBeta').click()");await pg.wait_for_timeout(400)
        r=await ev("(()=>{const P=CAMP.PREMIOS;return [CAMP.CARTAS_T3.every(k=>P.includes(k)),CAMP.ARMA_LEG.some(k=>P.includes(k)),CAMP.CARTAS_T3.length,CAMP.ARMA_LEG.length]})()")
        chk(r==[True,False,13,6],'las 13 normales en tienda y botín; las 6 legendarias no '+str(r))
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const o=[];for(let i=0;i<5;i++){CAMP.SEC_FN.alijo();o.push(CAMP.modal.cartas[0])}return o.every(k=>CAMP.ARMA_LEG.includes(k))})()")
        chk(r,'el alijo de un camino oculto siempre ofrece una legendaria')
        r=await ev("(()=>{const P=CAMP.P;P.mazo.push(...CAMP.ARMA_LEG);return CAMP.legLibre()})()")
        chk(r is None,'no se repiten: si ya las tienes todas, no hay más')
        r=await ev("(()=>[...CAMP.CARTAS_T3,...CAMP.ARMA_LEG].filter(k=>!CAMP.CARTAS[k]||!CAMP.CARTAS[k+'+cal']||!CAMP.CARTAS[k].img))()")
        chk(r==[],'todas tienen arte y sus mejoras (+) '+str(r))
        r=await ev("Promise.all([...CAMP.CARTAS_T3,...CAMP.ARMA_LEG].map(k=>new Promise(res=>{const i=new Image();i.onload=()=>res(1);i.onerror=()=>res(k);i.src=CAMP.CARTAS[k].img})))")
        chk(all(x==1 for x in r),'el arte carga '+str([x for x in r if x!=1]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        r=await ev("CAMP.PREMIOS.includes('colt')");chk(r==False,'con ?prueba no cambian los premios')
        await ev("CAMP.T.legend=1");await ev(PELEA)
        sec='[Normales]'
        await ev(MESA("[['Caminante','Caminante']]"));r=await ev(JUEGA('colt'));chk(r['muni']==10 and r['hp'][0][1]==r['hp'][0][2]-3,'Colt: 3 de bala y 10 de munición '+str(r['hp'][0]))
        await ev(MESA("[['Caminante']]"));r=await ev("(async()=>{const u=CAMP.enPie().find(x=>!x.pancho);u.usado=true;C=CAMP.C;C.mano.push('coltm');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});return CAMP.enPie().filter(x=>x.usado).length})()")
        chk(r==0,'Colt de mando: el soldado que ya actuó vuelve a estar listo '+str(r))
        await ev(MESA("[['Caminante'],['Bruto']]"));r=await ev(JUEGA('revolver'))
        hp=r['hp'];chk(hp[0][1]==hp[0][2]-3 and (hp[1][2]-hp[1][1]==2 or hp[2][2]-hp[2][1]==2),'Revólver: 3 y rebota 2 a otro '+str(hp))
        await ev(MESA("[['Rezagado'],['Bruto']]"));r=await ev(JUEGA('revolver'));hp=r['hp']
        chk(any(x[2]-x[1]==3 for x in hp if x[0]!='Rezagado'),'si el primero muere, el rebote hace 3 '+str(hp))
        await ev(MESA("[['Caminante']]"));r=await ev("(async()=>{const C=CAMP.C,u=CAMP.enPie().find(x=>x.cl==='tirador'||(CAMP.famDe&&CAMP.famDe(x.cl)==='tirador'));const t=u||CAMP.enPie().find(x=>!x.pancho);t.cl='tirador';t.oculto=false;C.grupos[0][0].hp=5;C.mano.push('kar98k');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});return t.oculto})()")
        chk(r==True,'Kar 98k: si mata, el Tirador descubierto se oculta otra vez')
        await ev(MESA("[['Caminante']]"));r=await ev(JUEGA('carabina'));chk(r['muni']==5 and r['hp'][0][2]-r['hp'][0][1]==4,'Carabina: 4 por 5 de munición '+str(r['muni']))
        await ev(MESA("[['Bruto']]"));r=await ev(JUEGA('bar18'));chk(r['hp'][0][3]>=1,'BAR: deja suprimido')
        await ev(MESA("[['Caminante','Caminante','Caminante']]"));r=await ev(JUEGA('browning'));hp=r['hp'][:3]
        chk(r['muni']==30 and all(x[2]-x[1]==2 and x[3]>=1 for x in hp),'Browning: 2 a toda la agrupación, suprimida, 30 de munición '+str(hp))
        await ev(MESA("[['Bruto','Caminante']]"));r=await ev(JUEGA('escopeta'));hp=r['hp']
        chk(hp[0][2]-hp[0][1]==3 and hp[1][2]-hp[1][1]==3,'Escopeta: 3 y 3 a dos de la agrupación '+str(hp[:2]))
        await ev(MESA("[['Bruto']]"));r=await ev(JUEGA('escopeta'));chk(r['hp'][0][2]-r['hp'][0][1]==5,'sola: 5')
        await ev(MESA("[['Bruto']]"));r=await ev("(async()=>{const C=CAMP.C;C.ithR=0;C.mano.push('ithaca');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});const a=C.mano.includes('ithaca');await CAMP.jugarCarta(C.mano.lastIndexOf('ithaca'),{z:C.grupos[0][0]});return [a,C.mano.includes('ithaca')]})()")
        chk(r==[True,False],'Ithaca: la primera vez vuelve a la mano, la segunda no '+str(r))
        await ev(MESA("[['Caminante','Caminante']]"));r=await ev(JUEGA('m2'));hp=r['hp'][:2]
        chk(all(x[2]-x[1]==2 and x[4]>=2 for x in hp),'Lanzallamas: 2 de fuego a la agrupación y arden 2 rondas '+str(hp))
        await ev(MESA("[['Bruto']]"));r=await ev("(async()=>{const C=CAMP.C,z=C.grupos[0][0];z.hp=z.max-1;const h=z.hp;C.mano.push('hacha');await CAMP.jugarCarta(C.mano.length-1,{z});return h-z.hp})()")
        chk(r==6,'Hacha: +3 si ya está herido '+str(r))
        await ev(MESA("[['Caminante']]"));r=await ev("(async()=>{const C=CAMP.C,z=C.grupos[0][0];z.hp=2;C.mano.push('hacha');await CAMP.jugarCarta(C.mano.length-1,{z});return C.mano.includes('hacha')})()")
        chk(r,'si mata, vuelve a la mano')
        await ev(MESA("[['Bruto','Caminante','Caminante']]"));r=await ev(JUEGA('m3'));chk(r['hp'][0][2]-r['hp'][0][1]==5,'Subfusil M3: 2 +1 por cada uno de la agrupación (3) '+str(r['hp'][0]))
        await ev(MESA("[['Bruto']]"));r=await ev(JUEGA('luger',pre="C.mando0=3;C.mando=2"));chk(r['hp'][0][2]-r['hp'][0][1]==6,'Luger: el doble si ya gastaste Mando '+str(r['hp'][0]))
        sec='[Legendarias]'
        await ev(MESA("[['Rezagado','Rezagado','Bruto']]"));r=await ev(JUEGA('motosierra'));hp=r['hp'][:3]
        chk([x[0] for x in hp].count('Rezagado')==0 and hp[0][0]=='Bruto' and hp[0][2]-hp[0][1]==6,'Motosierra: sigue con el siguiente mientras mate '+str(hp))
        await ev(MESA("[['Zapador infectado','Camillero infectado']]"));r=await ev("(async()=>{const C=CAMP.C,P=CAMP.P;P.salud=50;C.heroCob=0;C.grupos[0].forEach(z=>z.hp=3);C.mano.push('katana');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});await CAMP.finRonda();return [P.salud,CAMP.vivos().filter(z=>z.n!=='Caminante').length]})()")
        chk(r[0]>=50-4 and r[1]==0,'Katana: el Zapador no explota y el Camillero no se levanta '+str(r))
        await ev(MESA("[['Bruto','Bruto'],['Bruto']]"));r=await ev(JUEGA('mg42'));hp=r['hp'];dt=sum(x[2]-x[1] for x in hp)
        chk(r['muni']==40 and 15<=dt<=25,'MG 42: 5 tiros de 3 (más blanco fijo al repetir), 40 de munición '+str(dt))
        await ev(MESA("[['Artillero blindado','Bruto']]"));r=await ev(JUEGA('boys'));hp=r['hp']
        chk(hp[0][0]=='Bruto' and hp[0][2]-hp[0][1]>0,'Antitanque: ignora el blindaje y lo que sobra pasa al siguiente '+str(hp[:2]))
        await ev(MESA("[['Bruto']]"));r=await ev("(async()=>{const C=CAMP.C,t=CAMP.enPie().find(x=>!x.pancho);t.cl='tirador';t.oculto=false;C.humoR=0;C.mano.push('mosin');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});return [t.oculto,C.humoR,C.grupos[0][0].max-C.grupos[0][0].hp]})()")
        chk(r==[True,1,10],'Mosin: 10, los Tiradores se ocultan y nadie se te cuela '+str(r))
        await ev(MESA("[['Rezagado','Rezagado']]"));r=await ev("(async()=>{const C=CAMP.C,h=C.mano.length;C.mano.push('viuda');await CAMP.jugarCarta(C.mano.length-1,{z:C.grupos[0][0]});return C.mano.length-h})()")
        chk(r==2,'La Viuda: si mata a los dos, robas 2 '+str(r))
        sec='[Jefe oculto]'
        r=await ev("(async()=>{const P=CAMP.P;P.mazo=P.mazo.filter(k=>!CAMP.ARMA_LEG.includes(k));const C=CAMP.C;C.jo='payaso';C.grupos=[];C.olas=[];C.ola=0;await CAMP.ganar();const L=P.premio&&P.premio.leg;const R=P.premio;R.nuevos=[];R.botin=null;R.cartas=null;return [L,P.mazo.includes(L),/legendaria/.test(CAMP.pPremio())||'paso']})()")
        chk(r[0] in ['motosierra','katana','mg42','boys','mosin','viuda'] and r[1] and r[2] in (True,'paso'),'al vencer a un jefe oculto te deja una legendaria en tu mazo '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
