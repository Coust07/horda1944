# t339 · v0.99.9 · XP POR MÉRITO (sin tope, barra larga) y HERIDAS POR DÍAS con «Duro de roer».
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:600])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.T.rangos=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=9;C.muni=200;C.mano=[];
 for(let q=0;q<6&&C.cola.length;q++)await CAMP.entra(C.cola.shift());CAMP.vivos().forEach(x=>{x.n='Caminante';x.hp=x.max=40;x.blin=0;x.fondo=0;x.alto=0;x.elite=0;x.jefe=0;x.ocu=0;x.tierra=0});
 P.plantel.forEach(s=>{s.xp=0;s.xpT=0});C.xpG={};CAMP.enPie().forEach(u=>{u.usado=false;u.oculto=false});C.turnoZ=false;return CAMP.enPie().map(u=>u.cl)})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url,prep=True):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
            return await ev(PREP) if prep else None
        NV='http://localhost:8766/index.html?prueba&nueva'
        await abre('http://localhost:8766/index.html?prueba',False)
        r=await ev("({xp:CAMP.T.xp,h:CAMP.T.herida})");chk('sin la base nueva no hay XP ni heridas',not r['xp'] and not r['h'],r)
        cls=await abre(NV)
        r=await ev("({xp:CAMP.T.xp,h:CAMP.T.herida,sube:CAMP.T.xpSube})");chk('base nueva: XP prendido; barra 100/150/220/300',r['xp'] and r['sube']=={'E':100,'D':150,'C':220,'B':300},r)
        # --- bajas: común 10, élite 30, jefe 50, sin tope
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie().find(x=>x.cl==='tirador'),s=u.s,zs=CAMP.vivos();const kill=async(z,tag)=>{z.hp=1;if(tag)z[tag]=1;C.quien=u;await CAMP.golpe(z,5,'bala');C.quien=null};
          await kill(zs[0]);const a=s.xp;await kill(zs[1],'elite');const b=s.xp;await kill(zs[2]);await kill(zs[3]);const c=s.xp;return {a,b,c,n:zs.length,g:C.xpG[s.id]}})()""")
        chk('baja común +10',r['a']==10,r);chk('élite +30',r['b']==40,r);chk('sin tope: 4 bajas en una pelea suman todas',r['c']==60 and r['g']['p'].get('baja')==3 and r['g']['p'].get('elite')==1,r)
        cls=await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie()[0],s=u.s,z=CAMP.vivos()[0];z.hp=1;z.jefe=1;z.max=40;const t=CAMP.T.jefeTope;CAMP.T.jefeTope=0;C.quien=u;await CAMP.golpe(z,5,'bala');C.quien=null;CAMP.T.jefeTope=t;return {xp:s.xp}})()""")
        chk('jefe +50',r['xp']==50,r)
        # --- lo que mata el héroe no le da XP a nadie; el fuego que remata es del último soldado que lo hirió
        cls=await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P,zs=CAMP.vivos(),tot=()=>P.plantel.reduce((a,s)=>a+(s.xp||0),0);zs[0].hp=1;C.quien='heroe';await CAMP.golpe(zs[0],5,'bala');C.quien=null;const h=tot();
          const u=CAMP.enPie()[0];zs[1].hp=10;C.quien=u;await CAMP.golpe(zs[1],3,'bala');C.quien=null;const tr=tot();zs[1].hp=1;C.tick=1;await CAMP.golpe(zs[1],2,'fuego');C.tick=0;const f=u.s.xp;
          zs[2].hp=1;C.tick=1;await CAMP.golpe(zs[2],2,'fuego');C.tick=0;const f2=tot();zs[3].hp=1;await CAMP.golpe(zs[3],5,'expl');return {h,tr,f,f2,fin:tot()}})()""")
        chk('el héroe mata: nadie gana XP',r['h']==0,r);chk('herir sin matar no da XP',r['tr']==0,r)
        chk('el fuego remata: la baja es del último soldado que lo hirió',r['f']==10,r);chk('fuego sobre uno que ningún soldado tocó, o una trampa: nada',r['f2']==10 and r['fin']==10,r)
        # --- apoyo: curar +10, bengala +5 por zombi jalado
        cls=await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,c=CAMP.enPie().find(x=>x.cl==='camillero'),v=CAMP.enPie().find(x=>x!==c);if(!c)return {skip:1};v.s.hp=1;c.usado=false;CAMP.curar(c,v);const a=c.s.xp;c.usado=false;v.s.hp=1;CAMP.curar(c,v);return {a,b:c.s.xp}})()""")
        if not r.get('skip'): chk('curar +10 cada vez, sin tope',r['a']==10 and r['b']==20,r)
        r=await ev("""(async()=>{const C=CAMP.C,u=CAMP.enPie().find(x=>x.cl==='senalero');if(!u)return {skip:1};CAMP.vivos().forEach(z=>{z.prov=0});const x0=u.s.xp||0,n=CAMP.bengC().length;await CAMP.bengala(u);return {d:(u.s.xp||0)-x0,n}})()""")
        if not r.get('skip'): chk('bengala: +5 por cada zombi que jala',r['n']>0 and r['d']==5*r['n'],r)
        # --- al ganar: +10 por salir vivo, +20 el destacado, y los ascensos salen de la barra
        cls=await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P,us=CAMP.enPie(),a=us[0],b=us[1];const R={};a.s.rg='E';a.s.xp=95;b.s.rg='D';b.s.xp=0;C.xpG={};CAMP.xpDa(a,30,'baja');CAMP.xpDa(b,10,'baja');
          const mesa=us.map(u=>u.s.id);CAMP.xpFin(R);const nv=[];CAMP.ascenso(a.s,nv,false);CAMP.ascenso(b.s,nv,false);
          return {a:{rg:a.s.rg,xp:a.s.xp,t:a.s.xpT},b:{rg:b.s.rg,xp:b.s.xp},R:R.xp,nv,otros:us.slice(2).map(u=>u.s.xp)}})()""")
        chk('salir vivo +10 a todos los de la mesa',all(x==10 for x in r['otros']) and r['b']['xp']==20,r)
        chk('el destacado es el que más hizo: +20',r['R'][0]['mvp'] and r['R'][0]['t']==60 and not r['R'][1]['mvp'],r['R'])
        chk('con la barra llena asciende y le sobra lo que pasó (95+60−100=55)',r['a']['rg']=='D' and r['a']['xp']==55,r['a'])
        chk('el que no llenó la barra no asciende',r['b']['rg']=='D' and not any(x[0]!=r['R'][0]['id'] for x in r['nv'] if x[1]=='rg'),r)
        r=await ev("""(()=>{const s=CAMP.sold('Uno','tirador','E');s.xp=260;const nv=[];CAMP.ascenso(s,nv,false);const a=[s.rg,s.xp];const t=CAMP.sold('Dos','tirador','A');t.xp=999;CAMP.ascenso(t,nv,false);const b=t.rg;CAMP.ascenso(t,nv,true);
          const v=CAMP.sold('Tres','tirador','E');const hp0=v.hpMax;v.xp=100;CAMP.ascenso(v,nv,false);return {a,b,c:t.rg,hp:v.hpMax-hp0}})()""")
        chk('varios rangos de un jalón si la barra alcanza (260 → C con 10)',r['a']==['C',10],r);chk('de A a S solo con jefe en la mesa',r['b']=='A' and r['c']=='S',r);chk('al ascender sube la vida',r['hp']==1,r)
        # --- la pelea de verdad: ganar suma, enseña el resumen y la barra
        cls=await abre(NV)
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P,u=CAMP.enPie()[0];for(const z of CAMP.vivos()){z.hp=1;C.quien=u;await CAMP.golpe(z,5,'bala');C.quien=null}C.ola=C.olas.length;await CAMP.reviso();
          {const R=P.premio;R.rec3=null;R.elige3=null;R.botin=null;if(R.recluta)R.recOk=1;P.asc=[]}CAMP.turbo=false;CAMP.pintar();const h=document.querySelector('.xpR');return {fase:CAMP.fase,xp:u.s.xp,xpT:u.s.xpT,res:h?h.innerText:'',R:(P.premio||{}).xp}})()""")
        chk('ganar la pelea llega al premio con el resumen de XP',r['fase']=='premio' and r['R'] and 'XP' in r['res'] and '★' in r['res'],r)
        chk('el que mató a todos es el destacado',r['R'] and r['R'][0]['mvp'] and r['R'][0]['t']>=40,r['R'])
        r=await ev("""(()=>{const s=CAMP.sold('Barra','tirador','E');s.xp=50;const h=CAMP.xpBar(s);s.rg='A';return {h,a:CAMP.xpBar(s),tx:CAMP.xpTxt(Object.assign(s,{rg:'E'}))}})()""")
        chk('la ficha lleva su barra (50 %) y el zoom la cuenta','width:50%' in r['h'] and r['a']=='' and '50 / 100' in r['tx'],r)
        # --- HERIDAS
        cls=await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,C=CAMP.C,T=CAMP.T;T.herida=1;const van=()=>P.van.slice(),us=CAMP.enPie(),a=us[0].s,b=us[1].s,c=us[2].s,rnd=Math.random;const out={};
          P.plantel.forEach(s=>{s.car='fresco';delete s.hdia;s.hp=s.hpMax});P.plantel=P.plantel.filter(s=>s.cl!=='camillero'||P.van.includes(s.id));const cam=P.plantel.find(s=>s.cl==='camillero');if(cam)cam.cl='tirador';
          C.rec={};C.cayoG={};C.rec[a.id]=Math.ceil(a.hpMax/2);C.rec[b.id]=1;
          Math.random=()=>.29;let nv=[];CAMP.herFin(nv);out.mitad={her:a.hdia,dia:P.dia,fuera:!P.van.includes(a.id),b:b.hdia==null,nv:nv.slice()};out.tag=CAMP.herDias(a);out.oc=CAMP.herido(a);
          delete a.hdia;P.van.push(a.id);Math.random=()=>.31;nv=[];CAMP.herFin(nv);out.noSale=a.hdia==null;
          C.rec={};C.cayoG={};C.cayoG[b.id]=1;Math.random=()=>.59;nv=[];CAMP.herFin(nv);out.grave={n:CAMP.herDias(b),fuera:!P.van.includes(b.id)};
          delete b.hdia;P.van.push(b.id);b.car='duro';Math.random=()=>.21;nv=[];CAMP.herFin(nv);out.duro=b.hdia==null;Math.random=()=>.19;nv=[];CAMP.herFin(nv);out.duro2=b.hdia!=null;
          Math.random=rnd;return out})()""")
        chk('recibió la mitad de su vida: 30 % de salir herido, 1 día (vuelve mañana) y sale del pelotón',r['mitad']['her']==r['mitad']['dia'] and r['mitad']['fuera'] and r['mitad']['b'] and r['tag']==1 and r['oc'],r)
        chk('con el dado arriba de 30 % no sale herido',r['noSale'],r)
        chk('cayó herido de gravedad: 60 % y 2 días',r['grave']['n']==2 and r['grave']['fuera'],r)
        chk('«Duro de roer»: el riesgo baja a la tercera parte (60 % → 20 %)',r['duro'] and r['duro2'],r)
        cls=await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,C=CAMP.C,T=CAMP.T;T.herida=1;const us=CAMP.enPie(),rnd=Math.random;P.plantel.forEach(s=>{s.car='fresco';delete s.hdia});
          const cam=P.plantel.find(s=>s.cl==='camillero');C.rec={};C.cayoG={};const a=us.find(u=>u.cl!=='camillero').s;C.cayoG[a.id]=1;Math.random=()=>0;let nv=[];CAMP.herFin(nv);const conCam=CAMP.herDias(a);
          // tope: nunca más de 2 heridos a la vez
          us.forEach(u=>{C.cayoG[u.s.id]=1});nv=[];CAMP.herFin(nv);Math.random=rnd;const her=P.plantel.filter(s=>CAMP.herido(s)).length;
          // el herido no se puede escoger, y al pasar los días vuelve
          const lib0=CAMP.libreS(a);P.dia+=1;const lib1=CAMP.libreS(a);return {hayCam:!!cam,conCam,her,van:P.van.length,lib0,lib1}})()""")
        chk('con un Camillero vivo, la herida de 2 días se queda en 1',(not r['hayCam']) or r['conCam']==1,r)
        chk('nunca más de 2 heridos a la vez',r['her']==2 and r['van']>=3,r)
        chk('el herido no se puede mandar; al otro día ya está libre',(not r['lib0']) and r['lib1'],r)
        cls=await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,T=CAMP.T;T.herida=1;const a=P.plantel[0],b=P.plantel[1],c=P.plantel[2];P.plantel.forEach(s=>{delete s.hdia;s.her=0});
          // el Carnicero le dejó una Herida de 2 a «a»: no por eso queda herido por días; y el herido por días no gana vida al cerrar Heridas
          const m0=a.hpMax;a.hpMax-=2;a.her=2;const o={carn:CAMP.herido(a)};b.hdia=P.dia+1;const mb=b.hpMax;CAMP.herMapa();o.cierra=a.hpMax===m0&&a.her===0;o.bIgual=b.hpMax===mb&&CAMP.herido(b);
          // partida guardada con el error: s.her traía el día. Sin Heridas del Carnicero en la campaña, se pasa a s.hdia y no toca la vida
          delete b.hdia;P.plantel.forEach(s=>{s.her=0});b.her=P.dia+1;c.her=Math.max(0,P.dia-1);P.stats.heridasC=0;delete P.herFix;CAMP.herArregla();o.mig={b:b.hdia===P.dia+1&&b.her===0&&b.hpMax===mb,c:c.hdia==null&&c.her===0,fix:P.herFix};
          // si sí hubo Heridas del Carnicero, no se toca nada (no se puede saber de quién es cada una)
          b.her=3;delete b.hdia;P.stats.heridasC=1;delete P.herFix;CAMP.herArregla();o.amb=b.her===3&&b.hdia==null;return o})()""")
        chk('la Herida del Carnicero no cuenta como herida por días',not r['carn'],r)
        chk('cerrar Heridas devuelve la vida al del Carnicero y no le toca nada al herido por días',r['cierra'] and r['bIgual'],r)
        chk('partida guardada con el error: se corrige sola al abrirla',r['mig']['b'] and r['mig']['c'] and r['mig']['fix']==1,r)
        chk('si hubo Heridas del Carnicero en esa campaña, no se toca nada',r['amb'],r)
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
