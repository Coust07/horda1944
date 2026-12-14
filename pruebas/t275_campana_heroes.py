# 14-dic: campaña beta v0.9. Los 4 héroes en la campaña: se elige en el búnker, cada uno con su vida, su arma, su pasiva y su orden especial.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t275_campana_heroes','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate
        sec='[Elegir héroe]'
        r=await ev("(()=>{CAMP.turbo=true;CAMP.T.pasiva=1;CAMP.nueva();const o=[CAMP.P.heroe,CAMP.P.saludMax,CAMP.CARTAS.garand.n[0]];for(const h of ['medico','demoliciones','francotirador','fusilero']){CAMP.ponHeroe(h);const g=CAMP.CARTAS.garand,c=CAMP.CARTAS['garand+cal'],l=CAMP.CARTAS['garand+lig'];o.push(CAMP.P.heroe+' '+CAMP.P.salud+'/'+CAMP.P.saludMax+' '+g.n[0]+' '+g.img+' d'+g.d+' m'+g.mun+' | '+c.n[0]+' d'+c.d+' | lig m'+l.mun)}return o})()")
        chk(r==['fusilero',12,'M1 Garand','medico 10/10 Colt M1911 c-colt.jpg d2 m10 | Colt M1911 + d4 | lig m0','demoliciones 14/14 Escopeta M1897 c-escopeta.jpg d3 m10 | Escopeta M1897 + d5 | lig m0','francotirador 10/10 Springfield M1903 c-springfield.jpg d6 m20 | Springfield M1903 + d8 | lig m0','fusilero 12/12 M1 Garand c-garand.jpg d4 m10 | M1 Garand + d6 | lig m0'],'cada héroe trae su vida y su arma con sus números; las mejoras de arma se recalculan '+str(r))
        r=await ev("(()=>{CAMP.nueva();const a=CAMP.ponHeroe('nadie');CAMP.ponHeroe('medico');CAMP.salir();const b=CAMP.ponHeroe('fusilero');return [a,b,CAMP.P.heroe,CAMP.CARTAS.garand.n[0]]})()")
        chk(r==[False,False,'medico','Colt M1911'],'solo se cambia en el búnker antes de la primera salida '+str(r))
        r=await ev("(()=>{CAMP.turbo=false;CAMP.nueva();CAMP.ponHeroe('francotirador');CAMP.nueva();const o=[CAMP.P.heroe,CAMP.P.saludMax,CAMP.CARTAS.garand.n[0]];CAMP.ponHeroe('fusilero');CAMP.turbo=true;return o})()")
        chk(r==['francotirador',10,'Springfield M1903'],'la campaña siguiente empieza con el último héroe que elegiste '+str(r))
        sec='[Sánchez]'
        await ev("arma([['Caminante','Caminante','Caminante']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1})")
        r=await ev("(()=>{const C=CAMP.C,a=CAMP.ordenEspecial();return [a,C.aguanta,un(1).blind,CAMP.ordenEspecial()]})()")
        chk(r==[True,1,2,False],'¡Aguanten!: frenan a uno más y todos ganan Blindaje 2, una vez por pelea '+str(r))
        sec='[Russo, médico]'
        await ev("arma([['Mula de carga']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'medico'})")
        r=await ev("(async()=>{const C=CAMP.C,o=[];un(1).s.hp=10;un(2).s.hp=25;C.ronda=0;await CAMP.nuevaRonda();o.push(un(1).s.hp,un(2).s.hp);await CAMP.nuevaRonda();o.push(un(1).s.hp,un(2).s.hp);un(1).s.hp=30;un(2).s.hp=30;await CAMP.nuevaRonda();o.push(un(1).s.hp);return o})()")
        chk(r==[10,25,11,25,30],'pasiva: desde la ronda 2 el más herido recupera 1 por ronda; sano no pasa de su tope '+str(r))
        r=await ev("(()=>{const o=[];un(1).s.hp=10;un(2).s.hp=29;un(3).s.hp=30;const h=CAMP.P.salud;o.push(CAMP.ordenEspecial());o.push(un(1).s.hp,un(2).s.hp,un(3).s.hp,CAMP.P.salud-h,CAMP.ordenEspecial());return o})()")
        chk(r==[True,12,30,30,0,False],'Triaje: +2 a todos los soldados en la mesa sin pasar del tope; una vez por pelea '+str(r))
        await ev("arma([['Mula de carga']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1})")
        r=await ev("(async()=>{un(1).s.hp=10;await CAMP.nuevaRonda();return un(1).s.hp})()")
        chk(r==10,'con otro héroe nadie se cura solo '+str(r))
        await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'medico',natural:1})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,c=zn('Caminante'),o=[];C.mano=['garand','mun10'];C.mazo=['sacos','aliento'];C.muni=30;await CAMP.jugarCarta(0,{z:c});o.push(c.max-c.hp,C.mano.length,C.muni);return o})()")
        chk(r==[2,2,20],'su Colt hace 2 de bala y roba 1 carta '+str(r))
        sec='[Muro, demoliciones]'
        base=[]
        for h in ['fusilero','demoliciones']:
            await ev("arma([['Caminante','Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,cl:{1:'granadero'},heroe:'%s'})"%h)
            base.append(await ev("(async()=>{gordo();const C=CAMP.C,o=[],z=zs().filter(z=>z.n==='Caminante'),s=zn('Soldado infectado');o.push(await pega(1,z[0]));let a=z[1].hp;await carta('granada',{z:z[0]});o.push(a-z[1].hp);a=z[1].hp;await carta('molotov',{z:z[0]});o.push(a-z[1].hp);o.push(await pega(2,s));return o})()"))
        a,m=base
        chk(m[0]==a[0]+1 and m[1]==a[1]+1,'pasiva: las explosiones hacen +1, la granada del Granadero y la tuya '+str([a,m]))
        chk(m[2]==a[2] and m[3]==a[3],'el fuego y las balas quedan igual '+str([a[2:],m[2:]]))
        await ev("arma([['Caminante','Caminante','Caminante'],['Soldado infectado','Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'demoliciones'})")
        r=await ev("(async()=>{gordo();const G=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length);const a=await CAMP.ordenEspecial();return [a,G.map(g=>g.length),G.map(g=>g.map(z=>z.max-z.hp)),await CAMP.ordenEspecial()]})()")
        chk(r==[True,[3,2],[[5,5,5],[0,0]],False],'Carga: 4 de explosión (+1 de su pasiva) a la agrupación más numerosa; a la otra nada; una vez por pelea '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'demoliciones'})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,G=C.grupos.slice().sort((a,b)=>b.length-a.length),g=G[0],o=[];g[1].hp=50;C.muni=30;await carta('garand',{z:g[0]});o.push(g.map(z=>z.max-z.hp).join(','),G[1].map(z=>z.max-z.hp).join(','));await carta('garand',{z:G[1][0]});o.push(G[1].map(z=>z.max-z.hp).join(','));return o})()")
        chk(r==['3,12,0','0','3'],'su Escopeta hace 3 al zombi y 2 al más débil de su agrupación (ese ya traía 10 de daño); si está solo, nada más '+str(r))
        await ev("arma([['Caminante','Caminante','Caminante']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'demoliciones'})")
        r=await ev("(async()=>{CAMP.C.ola=CAMP.C.olas.length;zs().forEach(z=>z.hp=3);await CAMP.ordenEspecial();return [CAMP.fase,CAMP.C?CAMP.vivos().length:0]})()")
        chk(r[1]==0 and r[0]!='pelea','si la Carga mata a todos, la pelea se gana ahí mismo '+str(r))
        sec='[Becker, francotirador]'
        base=[]
        for h in ['fusilero','francotirador']:
            await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'%s'})"%h)
            base.append(await ev("(async()=>{gordo();const C=CAMP.C,o=[],c=zn('Caminante'),s=zn('Soldado infectado');o.push(await pega(3,c));o.push(await pega(3,c));C.balaR=0;C.muni=50;let a=c.hp;await carta('garand',{z:c});o.push(a-c.hp);a=c.hp;await carta('garand',{z:c});o.push(a-c.hp);return o})()"))
        a,f=base
        chk(f[0]==a[0]+2 and f[1]==a[1],'pasiva: el primer disparo de bala de la ronda hace +2, el segundo ya no '+str([a,f]))
        chk(a[2:]==[4,4] and f[2:]==[8,6],'también cuenta tu propio disparo: Springfield 6, y 8 con el +2 '+str([a[2:],f[2:]]))
        await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'francotirador'})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,c=zn('Caminante'),o=[];C.muni=15;C.mano=['garand'];await CAMP.jugarCarta(0,{z:c});o.push(C.mano.length,C.muni,c.max-c.hp);C.muni=20;await CAMP.jugarCarta(0,{z:c});o.push(C.mano.length,C.muni);return o})()")
        chk(r==[1,15,0,0,0],'el Springfield pide 20 de munición: con 15 no dispara ni se gasta '+str(r))
        await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'francotirador',cl:{1:'granadero'}})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,o=[],c=zn('Caminante');await pega(1,c);o.push(C.balaR||0);return o})()")
        chk(r==[0],'una granada no gasta el +2 '+str(r))
        await ev("arma([['Caminante'],['Soldado infectado']],{1:0,2:1,3:2},{pasiva:1,sinBeng:1,heroe:'francotirador'})")
        r=await ev("(async()=>{gordo();const C=CAMP.C,o=[],c=zn('Caminante'),s=zn('Soldado infectado');c.hp=c.max=90;const n0=await pega(3,s);const n1=await pega(3,s);o.push(CAMP.ordenEspecial(),c.doble||0,s.doble||0);const d=await pega(3,c);o.push(d===n1*2);const e=await pega(3,s);o.push(e===n1);await CAMP.finRonda();o.push(c.doble||0,CAMP.ordenEspecial());return o})()")
        chk(r==[True,1,0,True,True,0,False],'Blanco marcado: el zombi con más vida recibe el doble esta ronda y solo esta; una vez por pelea '+str(r))
        sec='[Pantallas]'
        await ev("localStorage.removeItem('nmd1944_campana');localStorage.setItem('horda1944_idioma','es')");await pg.reload();await pg.wait_for_timeout(900);await pg.evaluate(ARMA);await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev("(()=>{CAMP.turbo=false;CAMP.T.pasiva=1;CAMP.nueva();CAMP.ponHeroe('fusilero');CAMP.pintar()})()");await pg.wait_for_timeout(300)
        await pg.click('#camp .cHeroe .ret');await pg.wait_for_timeout(250)
        r=await ev("[document.querySelectorAll('#camp .hFila').length,document.querySelectorAll('#camp .hFila.on').length,document.querySelector('#camp .hFila.on b').innerText,CAMP.P.heroe]")
        chk(r[:2]==[4,1] and 'Sánchez' in r[2] and r[3]=='fusilero','en el búnker tocas el retrato y salen los 4 héroes, con el tuyo marcado '+str(r))
        await pg.click('#camp .hFila[data-i="1"]');await pg.wait_for_timeout(250)
        r=await ev("[CAMP.P.heroe,document.querySelector('#camp .cHeroe .ret').style.backgroundImage.includes('h-medico'),document.querySelector('#camp .cHeroe').innerText.includes('TRIAJE'),document.querySelectorAll('#camp .hFila').length,CAMP.P.salud]")
        chk(r==['medico',True,True,0,10],'tocas a Russo y queda elegido: cambian su foto, su orden y su vida, y la lista se cierra '+str(r))
        cajas=[]
        for w,h in [(667,375),(844,390),(1280,720)]:
            await pg.set_viewport_size(dict(width=w,height=h));await pg.wait_for_timeout(200);await pg.click('#camp .cHeroe .ret');await pg.wait_for_timeout(250)
            cajas.append(await ev("(()=>{const c=document.querySelector('#camp .cModal .caja'),r=c.getBoundingClientRect(),f=[...document.querySelectorAll('#camp .hFila')].map(e=>e.getBoundingClientRect());return [r.top>=0&&r.bottom<=innerHeight+1,c.scrollHeight<=c.clientHeight+2,f.every(x=>x.width>150)]})()"))
            await pg.mouse.click(4,4);await pg.wait_for_timeout(200)
        await pg.set_viewport_size(dict(width=844,height=390));await pg.wait_for_timeout(200)
        chk(all(c[0] and c[2] for c in cajas),'la lista cabe en pantalla en teléfono, teléfono grande y PC '+str(cajas))
        await pg.click('#camp .cHeroe .ret');await pg.wait_for_timeout(200);await pg.click('#camp .hFila[data-i="3"]');await pg.wait_for_timeout(200)
        r=await ev("[CAMP.P.heroe,CAMP.CARTAS.garand.n[0]]");chk(r==['francotirador','Springfield M1903'],'y puedes cambiar otra vez antes de salir '+str(r))
        await ev("(()=>{CAMP.ponHeroe('demoliciones')})()")
        await ev("(async()=>{CAMP.turbo=true;CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;C.olas=[[['Caminante','Caminante','Caminante'].map(n=>CAMP.zom(n,false))],[]];C.grupos=C.olas[0];await CAMP.empezar();while(C.cola.length)await CAMP.entra(C.cola.shift());CAMP.vivos().forEach(z=>{z.hp=z.max=40;z.prov=0});CAMP.turbo=false;CAMP.pintar()})()");await pg.wait_for_timeout(400)
        r=await ev("[CAMP.fase,(document.querySelector('#camp .ft.h b')||{}).innerText]")
        chk(r[0]=='pelea' and 'Muro' in (r[1] or '').title(),'en la pelea tu ficha lleva el nombre del héroe '+str(r))
        await pg.click('#camp .ft.h');await pg.wait_for_timeout(300)
        t=await ev("(document.querySelector('#camp [data-a=espec]')||{}).innerText")
        chk(t=='CARGA','al tocarte sale su orden especial con su nombre '+str(t))
        await pg.click('#camp [data-a=espec]');await pg.wait_for_timeout(2600)
        r=await ev("[CAMP.C.espec,CAMP.vivos().map(z=>z.max-z.hp),CAMP.ocupado]")
        chk(r[0]==1 and r[1]==[5,5,5] and not r[2],'el botón lanza la Carga con su animación y no deja la pantalla trabada '+str(r))
        sec='[Bot]'
        r=await ev("(async()=>{const o={};for(const h of ['fusilero','medico','demoliciones','francotirador']){o[h]=[];for(let i=0;i<4;i++){CAMP.turbo=true;CAMP.T.puesto=1;CAMP.T.pasiva=1;CAMP.T.frena=2;CAMP.nueva();CAMP.ponHeroe(h);const x=await CAMP.auto(1600);o[h].push(x.fin)}}return o})()")
        chk(all(len(v)==4 and all(v) for v in r.values()),'16 campañas del bot, 4 por héroe, terminan sin errores '+str(r))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
