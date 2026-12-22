# t390 · v0.99.99 · BETA 2 · NUEVO COMBATE: acciones al azar de la olla, con el pelotón clásico en rango S. Corre contra /tmp/sitio en :8766
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:500])
LIB=r"""
window.esp=ms=>new Promise(r=>setTimeout(r,ms));
// una pelea limpia: zs = nombres; todos con 60 de vida y sin ataque, salvo que se diga
window.PONK=async(o={})=>{CAMP.turbo=true;CAMP.T.azar=0;CAMP.T.puesto=0;if(CAMP.C)CAMP.arFin(0);CAMP.arena();const A=CAMP.ARN.cfg;A.pk=1;A.tab=o.foe?'jefes':'zombis';if(o.foe)A.foe=o.foe;A.zs=o.zs||['Caminante','Caminante','Caminante'];CAMP.arVa();for(let i=0;i<300&&!(CAMP.C&&CAMP.fase==='pelea'&&!CAMP.C.turnoZ);i++)await esp(5);await esp(20);
 const C=CAMP.C;window.Z=C.grupos.flat().concat(C.olas.slice(C.ola).flat(2)).filter((z,i,L)=>L.indexOf(z)===i);if(!o.crudo){C.olas=[C.grupos];C.ola=1;C.grupos=(o.gr||[[0,1],[2]]).map(g=>g.map(i=>Z[i]).filter(Boolean));C.olas=[C.grupos];Z.forEach(z=>{z.hp=z.max=o.hp||60;z.atq=o.atq||0;z.fondo=z.alto=z.ocu=z.tierra=0;z.elite=0;z.prov=0});C.tr=[];CAMP.P.ident={}}
 C.mesa.forEach(u=>{u.blind=0;u.fijo=0;u.s.hp=u.s.hpMax=12;u.pk={mv:u.pk?u.pk.mv:CAMP.pkE(u).mv,us:{}};u.pk.us=new Proxy({},{get:(t,k)=>k in t?t[k]:9,set:(t,k,v)=>(t[k]=v,true)})});return C};
window.U=cl=>CAMP.C.mesa.find(u=>u.cl===cl);window.V=()=>Z.map(z=>z.max-z.hp);
window.USA=async(cl,k,...L)=>{const u=U(cl);u.usado=false;return await CAMP.pkUsa(u,k,L)};window.G=i=>CAMP.C.grupos[i];window.FIN=()=>CAMP.finRonda();1"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();c=await b.new_context(viewport=dict(width=1280,height=720));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and E.append(m.text[:300]))
        await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await pg.evaluate(LIB)
        async def j(js,o='{}'):
            try:return await pg.evaluate("(async()=>{const C=await PONK("+o+"),P=CAMP.P;"+js+"})()")
            except Exception as e:return 'ERROR '+str(e)[:300]
        async def t(n,js,q,o='{}'):
            r=await j(js,o);chk(n,r==q,r)
        # --- la entrada
        await t('los 5 del pelotón clásico, rango S, en su puesto y desde la ronda 1',"return [C.mesa.slice().sort((a,b)=>a.pos-b.pos).map(u=>u.cl),C.mesa.every(u=>u.s.rg==='S'),C.mesa.every(u=>u.s.hpMax>=12),C.muni>=60]",[['zapador','escopetero','senalero','tirador','camillero'],True,True,True])
        await t('cada quien trae 2 comunes, 1 fuerte y 1 final',"return C.mesa.map(u=>CAMP.pkE(u).mv.map(k=>CAMP.PK[k].lv).join('')).join()",'ccfx,ccfx,ccfx,ccfx,ccfx')
        r=await pg.evaluate("(()=>{CAMP.arena();CAMP.ARN.cfg.tab='jefes';CAMP.ARN.cfg.foe={t:'jefe',m:1,nv:1};const B=CAMP.pkBolsa();B.b={};const v={};let rep=0,n=0;for(let i=0;i<10;i++){CAMP.pkTira();for(const c in B.mv)B.mv[c].filter(k=>CAMP.PK[k].lv==='c').forEach(k=>{n++;if(v[k]&&n<=0)rep++;v[k]=(v[k]||0)+1})}const com=CAMP.PK_TODAS().filter(k=>CAMP.PK[k].lv==='c');return [com.length,com.filter(k=>v[k]).length,Math.max(...Object.values(v))]})()");chk('la olla no repite: en 10 batallas salen todas las comunes',r[0]==r[1] and r[2]<=2,r)
        await t('las que solo sirven contra jefes no salen contra la horda',"let n=0;for(let i=0;i<40;i++){CAMP.pkTira();n+=Object.values(CAMP.pkBolsa().mv).flat().filter(k=>['c_exor','c_orac','c_nombre','s_jefe','s_mapa'].includes(k)).length}return n",0)
        # --- usos y munición
        await t('una acción gasta su uso, su munición y su turno',"const u=U('tirador');u.pk.us={t_perf:3};u.pk.mv=['t_perf'];const m=C.muni;await CAMP.pkUsa(u,'t_perf',[Z[0]]);return [u.pk.us.t_perf,m-C.muni,u.usado,V()]",[2,20,True,[6,0,0]])
        await t('sin usos no deja',"const u=U('tirador');u.pk.us={t_perf:0};const r=await CAMP.pkUsa(u,'t_perf',[Z[0]]);return [r,V()[0],u.usado]",[False,0,False])
        await t('sin munición no deja, y la pistola sí',"C.muni=0;const a=await USA('tirador','t_perf',Z[0]),b=await USA('tirador','b_pist',Z[0]);return [a,b,V()[0]]",[False,True,2])
        # --- tirador
        for n,js,q in [
          ('Disparo apuntado 7',"await USA('tirador','b_disp',Z[0]);return V()",[7,0,0]),
          ('Herida que sangra 4',"await USA('tirador','t_herida',Z[0]);return [V()[0],Z[0].sang>0]",[4,True]),
          ('Vigilancia: 7 al primero que ataque',"Z.forEach(z=>z.atq=2);await USA('tirador','t_vigila');await FIN();return V()",[7,0,0]),
          ('Respira hondo: el doble',"await USA('tirador','t_respira');await FIN();await USA('tirador','b_disp',Z[0]);return V()[0]",14),
          ('Marcar blanco: +1 de todos',"await USA('tirador','t_marca',Z[0]);const a=V()[0];await USA('escopetero','b_esc',Z[0]);return V()[0]-a",7),
          ('Doble tiro',"await USA('tirador','t_doble',Z[0],Z[1]);return V()",[4,4,0]),
          ('Bala que atraviesa',"await USA('tirador','t_atrav',Z[0]);return V()",[5,5,0]),
          ('Ejecutar: 0 al sano, 12 al herido',"await USA('tirador','t_ejec',Z[0]);const a=V()[0];Z[0].hp=30;await USA('tirador','t_ejec',Z[0]);return [a,Z[0].hp]",[0,18]),
          ('Cazador: mata y sigue',"Z[0].hp=5;Z[1].hp=20;await USA('tirador','t_cazador',Z[0]);return [Z[0].hp<=0,Z[1].hp]",[True,16]),
          ('Zona de muerte: 4 al que ataque desde ahí',"Z[0].atq=Z[1].atq=1;await USA('tirador','t_zona',G(0));await FIN();return V()",[4,4,0]),
          ('Uno por uno: tres de 6 y agotado',"C.muni=100;await USA('tirador','t_uno',Z[0],Z[1],Z[2]);const a=V();await FIN();return [a,U('tirador').usado]",[[6,6,6],True]),
          ('Bala con nombre: 20 y sin munición después',"await USA('tirador','t_nombre',Z[0]);await FIN();return [V()[0],C.muni]",[20,0]),
          ('Fantasma: nadie lo ataca y pega 2 más',"await USA('tirador','t_fant');const u=U('tirador');return [CAMP.danoVer(u).d,CAMP.blancos(Z[0],0).includes(u),u.oculto]",[9,False,True]),
          ('Punta hueca: 9 sin blindaje',"await USA('tirador','t_hueca',Z[0]);return V()[0]",9),
          ('Distracción: la agrupación cambia de blanco',"await USA('tirador','t_distr',G(0),U('zapador'));return CAMP.blancos(Z[0],0).map(u=>u.cl)",['zapador']),
          ('Ojo de dios: 12 después',"await USA('tirador','t_ojo');await FIN();await USA('tirador','b_disp',Z[0]);return V()[0]",13),
          # --- escopetero
          ('Subfusil 3 y 3',"await USA('escopetero','e_subf',Z[0],Z[0]);return V()",[6,0,0]),
          ('Perdigón ancho',"await USA('escopetero','e_ancho',G(0));return V()",[2,2,0]),
          ('Culatazo: no ataca',"Z[0].atq=3;await USA('escopetero','e_culat',Z[0]);const h=C.mesa.reduce((a,u)=>a+u.s.hp,0),s=P.salud;await FIN();return [V()[0],h-C.mesa.reduce((a,u)=>a+u.s.hp,0),s-P.salud]",[2,0,0]),
          ('Recarga rápida +20',"const m=C.muni;await USA('escopetero','e_recar',Z[0]);return [C.muni-m,V()[0]]",[20,3]),
          ('Doble cañón: 10 y recarga',"await USA('escopetero','e_doblec',Z[0]);await FIN();return [V()[0],U('escopetero').usado]",[10,True]),
          ('A quemarropa: le regresa el golpe',"Z[0].atq=3;await USA('escopetero','e_quema',Z[0]);return [V()[0],U('escopetero').s.hp]",[9,9]),
          ('Grito de carga: +2 y −1, sin gastar turno',"const u=U('zapador');await USA('escopetero','e_grito');return [U('escopetero').usado,CAMP.pkMas(u),CAMP.pkMas(U('tirador'))]",[False,2,0]),
          ('Último cartucho: 15 y sin munición',"await USA('escopetero','e_ultimo',Z[0]);return [V()[0],C.muni]",[15,0]),
          ('Furia: +3 y se cura al matar',"const u=U('escopetero');u.s.hp=5;await USA('escopetero','e_furia');Z[0].hp=5;await USA('escopetero','b_esc',Z[0]);await USA('escopetero','b_esc',Z[1]);return [u.s.hp,V()[1],CAMP.mover(u,0)]",[6,9,False]),
          ('Tapón: los que se cuelan van por él',"await USA('escopetero','e_tapon');return [CAMP.pkVa(Z[2])]",[None]),
          ('Patada: cambia de agrupación',"await USA('escopetero','e_patada',Z[0],G(1));return [V()[0],C.grupos.map(g=>g.length)]",[1,[1,2]]),
          ('Cara a cara: 6 y luego +2',"await USA('escopetero','e_duelo',Z[0]);const a=V()[0];await USA('escopetero','b_esc',Z[0]);const r=await USA('escopetero','b_esc',Z[1]);return [a,V()[0]-a,r,V()[1]]",[6,8,False,0]),
          # --- zapador
          ('Más sacos: hasta 2',"const v=U('escopetero');await USA('zapador','z_sacos',v);await USA('zapador','z_sacos',v);return [CAMP.blindDe(v),CAMP.pkUno(U('zapador'),CAMP.PK.z_sacos,'u',{u:v},[])[1]]",[2,'Ya tiene 2 sacos de más.']),
          ('Alambre: 2 y se atora',"Z[0].atq=4;Z[1].atq=0;await USA('zapador','z_alam',G(0));await FIN();return [V()[0],V()[1]]",[2,0]),
          ('Escudo de trinchera: él recibe, con Blindaje 2',"Z.forEach(z=>z.atq=0);Z[2].atq=5;const v=U('escopetero'),u=U('zapador');C.pkVa=[{u:v,ids:null,h:99}];await USA('zapador','z_escudo',v);await FIN();return [12-v.s.hp,12-u.s.hp]",[0,3]),
          ('Palazo 6 y sin Blindaje',"const u=U('zapador');u.blind=3;await USA('zapador','z_palazo',Z[0]);return [V()[0],CAMP.blindDe(u)]",[6,0]),
          ('Trampa: cambia de puesto y revienta',"Z[2].atq=2;await USA('zapador','z_tramp',3);const v=C.mesa.find(x=>x.pos===0);C.pkVa=[{u:v,ids:null,h:99}];await FIN();return [U('zapador').pos,v.cl,V()[0]]",[3,'tirador',6]),
          ('Bangalore 4 a todos',"await USA('zapador','z_bang',G(0));return V()",[4,4,0]),
          ('Fortín: el frente +1',"await USA('zapador','z_fortin');return C.mesa.slice().sort((a,b)=>a.pos-b.pos).map(u=>CAMP.blindDe(u))",[1,1,1,0,0]),
          ('Volar el puente: 10 y él recibe 2',"await USA('zapador','z_puente',G(0));return [V(),U('zapador').s.hp]",[[10,10,0],10]),
          ('Muralla: nadie se cuela',"const cs=CAMP.blancos(Z[2],1);await USA('zapador','z_mural');return [CAMP.seCuela(Z[2],cs,9),CAMP.blindDe(U('zapador'))]",[False,1]),
          ('Lodazal: no atacan',"Z[0].atq=Z[1].atq=4;await USA('zapador','z_lodo',G(0));const s=P.salud;await FIN();return [C.mesa.every(u=>u.s.hp===12),s-P.salud]",[True,0]),
          ('Refugio: nadie lo ataca',"await USA('zapador','z_refug',U('escopetero'));return [CAMP.blancos(Z[0],0).includes(U('escopetero')),U('escopetero').usado]",[False,True]),
          ('Pozo de tirador: +1 y +1',"await USA('zapador','z_pozo',3);const u=U('tirador');return [CAMP.blindDe(u),CAMP.danoVer(u).d]",[1,8]),
          ('Detonación: el doble',"U('zapador').mina=1;await USA('zapador','z_detona');return V().reduce((a,b)=>a+b)",10),
          # --- camillero
          ('Curar 3',"const v=U('zapador');v.s.hp=5;await USA('camillero','b_cura',v);return v.s.hp",8),
          ('Torniquete: 1 y no gasta turno',"const v=U('zapador');v.s.hp=5;v.sangra=2;await USA('camillero','c_torni',v);return [v.s.hp,v.sangra,U('camillero').usado]",[6,0,False]),
          ('Agua bendita: a toda la fila',"C.mesa.forEach(u=>u.s.hp=5);await USA('camillero','c_agua',U('zapador'));return C.mesa.slice().sort((a,b)=>a.pos-b.pos).map(u=>u.s.hp)",[7,7,7,5,5]),
          ('Adrenalina: +2 y −1',"const v=U('tirador');await USA('camillero','c_adren',v);return [CAMP.danoVer(v).d,v.s.hp]",[9,11]),
          ('Plasma: 5 por 2 de Mando',"const v=U('tirador');v.s.hp=2;C.mando=3;await USA('camillero','c_plasma',v);return [v.s.hp,C.mando]",[7,1]),
          ('Morfina: se queda en 1',"Z[2].atq=30;const v=U('escopetero');C.pkVa=[{u:v,ids:null,h:99}];await USA('camillero','c_morf',v);await FIN();return v.s.hp",1),
          ('¡Otra vez!: repite, pero solo lo de siempre',"const v=U('tirador');v.usado=true;await USA('camillero','c_otra',v);const a=CAMP.pkNo(v,'t_perf'),r=await CAMP.pkUsa(v,'b_disp',[Z[0]]);return [a,r,V()[0]]",['Solo puede repetir su ataque de siempre.',True,7]),
          ('Himno: +1 y Blindaje 1 a todos',"await USA('camillero','c_himno');return [C.mesa.map(u=>CAMP.pkMas(u)),C.mesa.map(u=>CAMP.blindDe(u))]",[[1]*5,[1]*5]),
          ('Suero: 1 por ronda, 3 rondas',"const v=U('tirador');v.s.hp=2;await USA('camillero','c_suero',v);for(let i=0;i<4;i++)await FIN();return v.s.hp",5),
          ('Transfusión: 4',"const v=U('tirador');v.s.hp=2;await USA('camillero','c_trans',v);return [v.s.hp,U('camillero').s.hp]",[6,8]),
          ('Milagro',"C.mesa.forEach(u=>u.s.hp=3);await USA('camillero','c_milag');return C.mesa.every(u=>u.s.hp===12)",True),
          # --- señalero
          ('Señalar: +1 de todos',"await USA('senalero','b_senal',Z[0]);await USA('escopetero','b_esc',Z[0]);return V()[0]",7),
          ('Radio: 2 cartas',"C.mano=[];C.mazo=['garand','garand','garand'];await USA('senalero','s_radio');return C.mano.length",2),
          ('Coordenadas: el de área +2, una vez',"await USA('senalero','s_coord',G(0));await USA('zapador','z_bang',G(0));const a=V();await USA('zapador','z_bang',G(0));return [a,V()]",[[6,6,0],[10,10,0]]),
          ('Clave: la próxima gratis',"await USA('senalero','s_clave');C.mano=['garand','granada'];C.mando=3;await CAMP.jugarCarta(1,{z:Z[0]});return C.mando",3),
          ('Apoyo aéreo: 6 al empezar la siguiente',"await USA('senalero','s_aereo',G(0));const a=V();await FIN();return [a,V()]",[[0,0,0],[6,6,0]]),
          ('Humo rojo: cae ya',"await USA('senalero','s_aereo',G(0));await USA('senalero','s_humo');return V()",[6,6,0]),
          ('¡Por aquí!: todos van por él',"await USA('senalero','s_aqui');return [CAMP.blancos(Z[0],0).map(u=>u.cl),CAMP.blancos(Z[2],1).map(u=>u.cl)]",[['senalero'],['senalero']]),
          ('Todos conmigo +2',"await USA('senalero','s_todos');return CAMP.danoVer(U('tirador')).d",9),
          ('Cielo rojo: Blindaje 3 y +2',"await USA('senalero','s_cielo');await USA('escopetero','b_esc',Z[0]);return [CAMP.blindDe(U('senalero')),V()[0]]",[3,8]),
          ('Bengala de pánico: se pegan entre ellos',"Z.forEach(z=>z.atq=3);await USA('senalero','s_beng2');await USA('senalero','s_panico');return V()",[3,3,3]),
          ('Mensajero: devuelve la más fuerte',"const v=U('tirador');v.pk={mv:['t_perf','t_nombre'],us:{t_perf:2,t_nombre:0}};await USA('senalero','s_mensa',v);return v.pk.us",{'t_perf':2,'t_nombre':1}),
          ('Repartir órdenes: la misma carta para dos',"const a=U('tirador'),b=U('escopetero');a.usado=b.usado=true;C.mano=['aliento'];C.mando=3;await USA('senalero','s_repar');await CAMP.jugarCarta(0,{u:a});await CAMP.jugarCarta(0,{u:b});return [a.usado,b.usado,C.mano.length,C.mando]",[False,False,0,1]),
        ]:
            await t(n,js,q)
        # lo que enseña al apuntar es lo que pega, en todas las que hacen daño a uno o a una agrupación
        r=await j("const mal=[];for(const k in CAMP.PK){const m=CAMP.PK[k],ps=m.o;if(m.d==null||!['z','g'].includes(m.o)||m.si)continue;const C=await PONK({zs:['Caminante','Centinela','Caminante'],gr:[[0,1],[2]]});C.muni=200;for(const i of [0,1]){C.muni=200;P.ident={};Z.forEach(z=>{z.hp=z.max=60;z.pkMa=0});const u=U(m.cl==='*'?'tirador':m.cl);if(u.pos>2&&m.cl!=='tirador')continue;u.usado=false;u.pkOu=0;if(CAMP.pkUno(u,m,m.o,{z:Z[i]},[])[0]==null)continue;C.pkS={k,i:C.mesa.indexOf(u),L:[]};const v=CAMP.pkPrev(Z[i]);C.pkS=null;await CAMP.pkUsa(u,k,m.o==='g'?[C.grupos.find(g=>g.includes(Z[i]))]:[Z[i]]);const h=60-Z[i].hp;if(v&&v.d!==h)mal.push([k,i,v.d,h])}}return mal");chk('el número al apuntar es el que pega',r==[],r)
        # --- la campaña y el combate de siempre siguen igual
        r=await pg.evaluate("(async()=>{if(CAMP.C)CAMP.arFin(0);CAMP.arena();const A=CAMP.ARN.cfg;A.pk=0;A.tab='zombis';A.zs=['Caminante'];CAMP.arVa();for(let i=0;i<300&&!(CAMP.C&&CAMP.fase==='pelea'&&!CAMP.C.turnoZ);i++)await esp(5);return [!!CAMP.C.pk,CAMP.C.muni]})()");chk('en el combate de siempre no hay nada de esto',r==[False,0],r)
        chk('sin errores',not E,E[:3]);await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
