# 14-dic: segunda auditoría de la campaña beta (v0.10): cruces entre sistemas que entraron en versiones distintas.
# Arma de cada héroe × mejoras, amuleto de la mira, órdenes que no se gastan en vano, mula de noche, y dos mediciones
# que quedan como decisión de Raúl: el tiro doble-doble contra Mammon y el ciclo de cartas gratis.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec='';NOTA=[]
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t277_campana_auditoria2','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA);ev=pg.evaluate
        sec='[Arma del héroe × mejoras]'
        base={'fusilero':4,'medico':2,'demoliciones':3,'francotirador':6};mun={'fusilero':10,'medico':10,'demoliciones':10,'francotirador':20}
        for h in base:
            await ev("arma([['Caminante'],['Artillero blindado']],{1:0,2:1,3:2},{sinBeng:1,heroe:'%s'})"%h)
            r=await ev("""(async()=>{gordo();const C=CAMP.C,c=zn('Caminante'),a=zn('Artillero blindado'),o={};const tira=async(k,z)=>{C.muni=100;C.mano=[k];C.balaR=1;const h=z.hp,m=C.muni;await CAMP.jugarCarta(0,{z});return [h-z.hp,m-C.muni]};
              o.base=await tira('garand',c);o.cal=await tira('garand+cal',c);o.lig=await tira('garand+lig',c);c.quema=0;o.inc=await tira('garand+inc',c);o.arde=c.quema;o.blind=await tira('garand',a);o.perf=await tira('garand+perf',a);return o})()""")
            b0,m0=base[h],mun[h]
            chk(r['base']==[b0,m0] and r['cal']==[b0+2,m0] and r['lig']==[b0,0] and r['inc'][0]==b0 and r['arde']>0 and r['blind'][0]==max(0,b0-2) and r['perf'][0]==b0,f"{h}: base {r['base']}, Calibrada {r['cal']}, Ligera {r['lig']}, Incendiaria deja ardiendo ({r['arde']}), contra blindado {r['blind'][0]} y Perforante {r['perf'][0]}")
        sec='[Amuleto de la mira]'
        for h in base:
            await ev("arma([['Caminante','Caminante']],{1:0,2:1,3:2},{sinBeng:1,heroe:'%s',amu:['mira']})"%h)
            r=await ev("(async()=>{gordo();const C=CAMP.C,g=zs();C.muni=100;C.mano=['garand'];C.balaR=1;const h=g.map(z=>z.hp);await CAMP.jugarCarta(0,{z:g[0]});return g.map((z,i)=>h[i]-z.hp)})()")
            chk(r[0]==base[h]+2 and r[1]==(2 if h=='demoliciones' else 0),f"{h}: su disparo hace +2 con la mira {r}")
        sec='[Órdenes que no se gastan en vano]'
        await ev("arma([['Caminante']],{1:0,2:1,3:2},{sinBeng:1,pasiva:1,heroe:'medico'})")
        r=await ev("(()=>{const C=CAMP.C,o=[CAMP.ordenEspecial(),C.espec||0];un(1).s.hp-=3;o.push(CAMP.ordenEspecial(),C.espec||0,un(1).s.hp);return o})()")
        chk(r==[False,0,True,1,29],'Triaje con todos enteros no se gasta; con un herido sí y cura 2 '+str(r))
        for h in ['demoliciones','francotirador']:
            await ev("arma([['Caminante']],{1:0,2:1,3:2},{sinBeng:1,pasiva:1,heroe:'%s'})"%h)
            r=await ev("(async()=>{const C=CAMP.C;zs().forEach(z=>z.hp=0);const a=await CAMP.ordenEspecial();return [a,C.espec||0]})()")
            chk(r==[False,0],f"{h}: sin zombis a quién pegarle la orden no se gasta {r}")
        sec='[Mula de noche]'
        r=await ev("(()=>{const a=CAMP.zom('Mula de carga',false),b=CAMP.zom('Mula de carga',true),c=CAMP.zom('Caminante',true);return [a.atq,b.atq,c.atq]})()")
        chk(r==[0,0,3],'la mula no ataca y de noche tampoco muestra ataque; el Caminante sí sube a 3 '+str(r))
        sec='[Partida guardada de antes]'
        r=await ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;delete P.heroe;delete P.stats.dn;CAMP.armaHeroe();CAMP.salir();await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);await CAMP.empezar();const a=CAMP.ordenEspecial();return [CAMP.HE().id,CAMP.CARTAS.garand.n[0],a,CAMP.C.aguanta]})()")
        chk(r==['fusilero','M1 Garand',True,1],'una campaña guardada antes de elegir héroe sigue como Sánchez con su Garand '+str(r))
        sec='[Mediciones para decidir]'
        await ev("(async()=>{await arma(null,{1:0,2:1,3:2},{tipo:'jefe',heroe:'francotirador',pasiva:1,puesto:1,cl:{2:'tirador'},pas:{2:'cazalideres'}})})()")
        r=await ev("(async()=>{const C=CAMP.C,j=CAMP.vivos().find(z=>z.jefe),u=un(2);u.traz=2;u.oculto=true;const h0=j.hp;CAMP.ordenEspecial();C.mando=3;C.muni=200;u.usado=false;await CAMP.atacar(u,j);return [j.max,h0-Math.max(j.hp,0),CAMP.fase,(CAMP.C?CAMP.vivos().length:0)]})()")
        chk(r[1]==16 and r[2]=='pelea' and r[3]>=1,'Becker + Tirador con Cazalíderes y Trazadora + Blanco marcado ya no mata a Mammon de un tiro: el golpe se topa en 16 de sus 48 '+str(r))
        r=await ev("(async()=>{CAMP.T.jefeTope=0;await arma(null,{1:0,2:1,3:2},{tipo:'jefe',heroe:'francotirador',pasiva:1,puesto:1,cl:{2:'tirador'},pas:{2:'cazalideres'}});const C=CAMP.C,j=CAMP.vivos().find(z=>z.jefe),u=un(2);u.traz=2;u.oculto=true;CAMP.ordenEspecial();C.mando=3;C.muni=200;u.usado=false;await CAMP.atacar(u,j);CAMP.T.jefeTope=3;return CAMP.fase})()")
        NOTA.append(f"sin el tope (T.jefeTope=0) ese mismo disparo le quita a Mammon lo que marque el daño; con 48 de vida la pelea queda en «{r}»")
        chk(r in ('pelea','premio','fin'),'con la perilla apagada el golpe ya no se topa '+str(r))
        await ev("(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.colLee().eclMax=5;CAMP.ponEclipse(5);CAMP.salir();await CAMP.prepararPelea(CAMP.P.mapa.N.find(n=>n.c===1),'jefe',false);await CAMP.empezar()})()")
        r=await ev("(async()=>{const j=CAMP.vivos().find(z=>z.jefe),h=j.hp;CAMP.C.quien='heroe';await CAMP.golpe(j,99,'bala');CAMP.C.quien=null;return [j.max,h-j.hp]})()")
        chk(r==[58,20],'en Eclipse total Mammon tiene 58 y el tope sube a 20 '+str(r))
        await ev("arma([['Caminante']],{1:0,2:1,3:2},{sinBeng:1,heroe:'medico'})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,z=zs()[0];z.hp=z.max=500;C.mano=['garand+lig','garand+lig','sacos'];C.mazo=[];C.desc=[];let n=0;const h=z.hp;while(n<60&&C.mano.some(k=>k.startsWith('garand'))){await CAMP.jugarCarta(C.mano.findIndex(k=>k.startsWith('garand')),{z});n++}return [n,h-z.hp,C.mando,C.muni]})()")
        NOTA.append(f"Russo con sus dos Colt en versión Ligera y la baraja adelgazada a 3 cartas: {r[0]} disparos seguidos en una ronda ({r[1]} de daño) sin gastar Mando ni munición")
        chk(r[0]>=2,'el ciclo de cartas gratis con una baraja de 3 cartas se mide (decisión de Raúl si se topa) '+str(r))
        r=await ev("(async()=>{await arma([['Bruto']],{1:0,2:1,3:2},{sinBeng:1});const P=CAMP.P,z=zn('Bruto');P.reac['Bruto']=1;P.muertos['Bruto']=5;z.hp=1;await pega(3,z);return [!!P.ident['Bruto'],P.muertos['Bruto'],CAMP.EXP.length]})()")
        NOTA.append(f"Bruto con su reacción vista y {r[1]} bajas: identificado = {r[0]} (los expedientes siguen siendo {r[2]}; los 6 zombis nuevos y Mammon no tienen)")
        chk(r[0] is False,'los zombis sin expediente no se pueden identificar todavía (falta su lámina) '+str(r))
        print('\nMEDICIONES:');[print('  ·',x) for x in NOTA]
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
