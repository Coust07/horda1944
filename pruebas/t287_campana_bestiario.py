# 15-dic · beta 0.15 · tanda 1 del bestiario: Ratas de trinchera, El Portero, Encadenados, Dinamitero, El Buzo,
# El Reflector, Capellán infectado y La Interferencia. Cada uno con su regla, su contrarresto y lo que se anuncia al apuntar.
import asyncio,sys,re,io,os
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
NUEVOS=['Ratas de trinchera','El Portero','Encadenados','Dinamitero','El Buzo','El Reflector','Capellán infectado','La Interferencia']
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);window.idx=id=>CAMP.C.mesa.indexOf(un(id));
window.prev=(id,z)=>CAMP.prevAtq({t:'u',i:idx(id)},z).d;window.quieta=z=>{z.atq=0};
window.golpea=async(id,z)=>{const p=prev(id,z);const real=await pega(id,z);return [p,real]};
window.suma=L=>L.reduce((t,x,i)=>t+(i?parseInt(String(x[0]).replace('−','-').replace('+','')):+x[0]),0);0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev('window.juega=window.carta;0');await ev(UT);await ev(MAS)
        A=lambda g,extra='':"listo([],{g:%s,form:%s,sinBeng:1,turbo:1%s})"%(g,F,extra)
        # ---------------- los datos ----------------
        sec='[Datos]';r=await ev("(()=>{const N=%s,Z=CAMP.Z_EXTRA,K=CAMP.ZC;return [N.every(n=>Z[n]&&Z[n].en&&Z[n].vida>0&&(/^data:image\\/svg\\+xml,/.test(Z[n].img)&&!/[()'\"]/.test(Z[n].img)||/\\.(png|jpg)$/.test(Z[n].img))&&K[n]&&K[n].x.length===2),CAMP.EXP.length,N.every(n=>CAMP.EXP_N[n]&&CAMP.EXP_N[n].sin&&CAMP.EXP_N[n].nt.length===3&&CAMP.REGLA[n]),CAMP.POZO_N.map(x=>x.length),CAMP.T.bestia]})()"%NUEVOS)
        chk(r==[True,22,True,[2,5,6],1],'los 8 tienen nombre en dos idiomas, ficha provisional que no rompe el CSS, reacción escrita, expediente y regla para identificarlos '+str(r))
        r=await ev("(()=>{const N=new Set(%s),cuenta=()=>{let n=0;for(let i=0;i<80;i++)for(const c of [1,3,5])CAMP.genOlas('combate',c,false).flat(2).forEach(z=>{if(N.has(z.n))n++});return n};CAMP.T.bestia=1;const a=cuenta();CAMP.T.bestia=0;const b=cuenta();CAMP.T.bestia=1;return [a>100,b]})()"%NUEVOS)
        chk(r==[True,0],'salen en las oleadas normales, y con la perilla T.bestia en 0 no sale ninguno '+str(r))
        r=await ev("(()=>{const g=CAMP.grupos(['Encadenados','Caminante'],false)[0];return [g.map(z=>z.n),g[0].cad===g[1],g[1].cad===g[0],!g[2].cad,CAMP.zom('El Buzo',false).hp,CAMP.zom('El Buzo',false).atq]})()")
        chk(r==[['Encadenados','Encadenados','Caminante'],True,True,True,14,3],'los Encadenados salen de dos en dos, unidos entre sí y juntos en la agrupación '+str(r))
        # ---------------- Ratas de trinchera ----------------
        sec='[Ratas]';await ev(A("[['Ratas de trinchera','Caminante','Caminante']]",",cl:{5:'granadero'}"))
        r=await ev("(async()=>{const z=zn('Ratas de trinchera');const a=await golpea(3,z),b=await golpea(2,z);const p5=prev(5,z),h=z.hp;await pega(5,z);return [a,b,p5,h-z.hp]})()")
        chk(r[0]==[1,1] and r[1]==[1,1],'la escopeta (6) y el rifle (7) le quitan 1 al enjambre, y eso es lo que se anuncia al apuntar '+str(r[:2]))
        chk(r[2]==4 and r[3]==4,'la granada del Granadero le pega completo (4) '+str(r[2:]))
        await ev(A("[['Ratas de trinchera','Caminante']]"));r=await ev("(async()=>{const z=zn('Ratas de trinchera'),h=z.hp;await juega('molotov',{z});const a=[h-z.hp,z.quema>0];const h2=z.hp;zs().forEach(quieta);un(1).fijo=0;z.atq=2;await ronda(.01);return a.concat([h2-z.hp,un(1).sangra>0,!!CAMP.P.reac['Ratas de trinchera']])})()")
        chk(r==[2,True,2,True,True],'la molotov le pega 2 y el fuego le sigue quitando 2 por ronda; su mordida deja sangrando '+str(r))
        # ---------------- El Portero ----------------
        sec='[Portero]';await ev(A("[['El Portero','Caminante','Caminante']]"))
        r=await ev("(async()=>{const p=zn('El Portero'),c=zn('Caminante');const a=await golpea(2,c),b=await golpea(2,p),d=await golpea(5,c);const h=c.hp;await juega('granada',{z:c});const e=h-c.hp;p.hp=1;await pega(3,p);const f=await golpea(2,c);return [a,b,d,e,p.hp<=0,f]})()")
        chk(r[0]==[5,5] and r[1]==[7,7],'con el Portero vivo, el rifle (7) le hace 5 al Caminante de su agrupación y 7 al Portero mismo '+str(r[:2]))
        chk(r[2]==[4,4] and r[3]==4,'la pala (filo, 3 más su rango) y la granada (explosión) no pasan por la puerta: pegan completo '+str(r[2:4]))
        chk(r[4] and r[5]==[7,7],'muerto el Portero, las balas vuelven a pegar completo '+str(r[5]))
        # ---------------- Encadenados ----------------
        sec='[Encadenados]';await ev(A("[['Encadenados','Encadenados','Caminante']]"))
        r=await ev("(async()=>{const [a,b]=zs().filter(z=>z.n==='Encadenados'),c=zn('Caminante');a.cad=b;b.cad=a;const t1=await golpea(2,a),hb=60-b.hp;const C=CAMP.C;un(3).usado=false;C.mando=3;const ha=a.hp,hb0=b.hp;await CAMP.atacar(un(3),a,{otro:b});const sp=[ha-a.hp,hb0-b.hp];un(3).usado=false;C.mando=3;const ha2=a.hp,hc=c.hp;await CAMP.atacar(un(3),a,{otro:c});const sp2=[ha2-a.hp,hc-c.hp];const ha3=a.hp,hb3=b.hp;await juega('granada',{z:a});const gr=[ha3-a.hp,hb3-b.hp];b.hp=1;un(3).usado=false;C.mando=3;await CAMP.atacar(un(3),b);const t2=await golpea(2,a);return [t1,hb,sp,sp2,gr,b.hp<=0,t2]})()")
        chk(r[0]==[4,4] and r[1]==0,'un tiro de 7 a uno solo hace la mitad (4) y al otro no le pasa nada; así se anuncia '+str(r[:2]))
        chk(r[2]==[3,2],'la escopeta de Dupree (5) apuntada entre los dos les da 3 y 2, sin perder nada '+str(r[2]))
        chk(r[3]==[2,2],'repartida entre uno de ellos y un Caminante, al encadenado le tocaban 3 y solo le entran 2 '+str(r[3]))
        chk(r[4]==[4,4],'la granada les pega 4 a cada uno '+str(r[4]))
        chk(r[5] and r[6]==[7,7],'muerto uno, el otro queda suelto y recibe completo '+str(r[6]))
        # ---------------- Dinamitero ----------------
        sec='[Dinamitero]';await ev(A("[['Dinamitero','Caminante','Caminante']]"))
        r=await ev("(async()=>{const d=zn('Dinamitero');d.hp=5;const cs=zs().filter(z=>z.n==='Caminante');await pega(2,d);return [d.hp<=0,cs.map(c=>60-c.hp),!!CAMP.P.ident['Dinamitero'],!!CAMP.P.reac['Dinamitero']]})()")
        chk(r==[True,[3,3],True,True],'si lo matas antes de que le toque, revienta entre los suyos: 3 a cada uno de su agrupación (y queda identificado) '+str(r))
        await ev(A("[['Dinamitero'],['Caminante']]"));r=await ev("(async()=>{const d=zn('Dinamitero');quieta(zn('Caminante'));un(2).oculto=false;const am=CAMP.amenazas().m;const a=[am[1]&&am[1].d,am[3]&&am[3].d,am[2]&&am[2].d];const dif=await ronda(.01);return [a,dif,zs().some(z=>z.n==='Dinamitero'),CAMP.fase]})()")
        chk(r[0]==[3,1,2] and r[1]=={'1':3,'3':1,'2':2},'en su turno explota: 5 al que alcanza (Miller, con Blindaje 2, recibe 3) y 2 a los de al lado (Dupree, con sacos, 1); las fichas ya lo avisaban '+str(r[:2]))
        chk(r[2] is False and r[3]=='pelea','y muere en la explosión '+str(r[2:]))
        await ev(A("[['Dinamitero'],['Caminante']]"));r=await ev("(async()=>{const d=zn('Dinamitero');quieta(zn('Caminante'));d.supr=1;const am=CAMP.amenazas().m;const dif=await ronda(.01);return [Object.values(am).reduce((t,a)=>t+a.d,0),dif,zs().some(z=>z.n==='Dinamitero'),d.supr]})()")
        chk(r==[0,{},True,0],'suprimido no explota: esa ronda no hace nada y sigue vivo '+str(r))
        # ---------------- El Buzo ----------------
        sec='[Buzo]';await ev(A("[['El Buzo','Caminante']]"))
        r=await ev("(async()=>{const z=zn('El Buzo');const a=await golpea(2,z),b=await golpea(3,z),c=await golpea(5,z);z.quema=2;zs().forEach(quieta);const h=z.hp;await ronda(.01);return [a,b,c,h-z.hp,await golpea(2,zn('Caminante'))]})()")
        chk(r[0]==[3,3] and r[1]==[3,3] and r[2]==[3,3],'ningún golpe le quita más de 3: ni el rifle (7) ni la escopeta (6) '+str(r[:3]))
        chk(r[3]==2 and r[4]==[7,7],'el fuego sí le va quitando ronda tras ronda, y a los demás el rifle les pega normal '+str(r[3:]))
        # ---------------- El Reflector ----------------
        sec='[Reflector]';await ev(A("[['El Reflector','Caminante','Caminante']]"))
        r=await ev("(async()=>{const C=CAMP.C,l=zn('El Reflector'),cs=zs().filter(z=>z.n==='Caminante');const o0=un(2).oculto;await pega(3,cs[0]);const o1=un(2).oculto;const dv=CAMP.danoVer(un(2)).d,sm=suma(CAMP.porqueD(un(2))),g=await golpea(2,cs[0]);const fr=CAMP.danoVer(un(3)).d;cs[1].hp=3;await pega(2,cs[1]);const o2=un(2).oculto;l.hp=1;await pega(3,l);cs[0].hp=3;await pega(2,cs[0]);return [o0,o1,dv,sm,g,fr,o2,l.hp<=0,un(2).oculto,CAMP.danoVer(un(2)).d]})()")
        chk(r[0] is False and r[1] is False,'con el Reflector en la mesa, el Tirador no está oculto desde que entra '+str(r[:2]))
        chk(r[2]==6 and r[3]==6 and r[4]==[6,6] and r[5]==5,'desde atrás su rifle hace 1 menos (6 en la moneda, en el porqué y en el golpe); el Escopetero, al frente, pega lo suyo '+str(r[2:6]))
        chk(r[6] is False,'con el Reflector prendido, ni matando se vuelve a ocultar')
        chk(r[7] and r[8] is True and r[9]==7,'apagado el Reflector, Tiro limpio vuelve a servir y el rifle regresa a 7 '+str(r[7:]))
        # ---------------- Capellán infectado ----------------
        sec='[Capellán]';await ev(A("[['Capellán infectado','Caminante'],['Caminante']]",",cl:{5:'ametrallador'}"))
        r=await ev("(async()=>{const C=CAMP.C,cp=zn('Capellán infectado'),cs=zs().filter(z=>z!==cp),c1=cs[0],c2=cs[1];C.grupos=[[cp,c1],[c2]];const h=c1.hp;await juega('molotov',{z:c1});const a=[h-c1.hp,c1.quema,cp.quema];await pega(5,c1);a.push(c1.supr,cp.supr);C.mando=3;await juega('molotov',{z:c2});a.push(c2.quema>0);cp.hp=1;await pega(2,cp);C.mando=3;await juega('molotov',{z:c1});a.push(cp.hp<=0,c1.quema>0);return a})()")
        chk(r[:5]==[2,0,0,0,0],'en su agrupación la molotov pega pero nadie se queda ardiendo, y la ráfaga no los deja suprimidos '+str(r[:5]))
        chk(r[5:]==[True,True,True],'otra agrupación sí arde, y muerto el Capellán la suya también '+str(r[5:]))
        # ---------------- La Interferencia ----------------
        sec='[Interferencia]';await ev(A("[['La Interferencia'],['Caminante']]"))
        r=await ev("(async()=>{const C=CAMP.C,j=zn('La Interferencia');zs().forEach(quieta);await ronda(.01);const a=[C.mando,C.jam,CAMP.ZC['La Interferencia'].err];j.hp=1;await pega(2,j);await ronda(.01);return a.concat([j.hp<=0,C.mando,C.jam])})()")
        chk(r==[2,1,1,True,3,0],'mientras vive empiezas la ronda con 2 de Mando; al morir vuelven los 3. La bengala no lo atrae '+str(r))
        await ev("listo([],{g:[['La Interferencia','Dinamitero','Encadenados'],['Encadenados']],form:%s,sinBeng:1})"%F);await ev("(async()=>{const e=zs().filter(z=>z.n==='Encadenados');e[0].cad=e[1];e[1].cad=e[0];zs().forEach(quieta);await CAMP.finRonda()})()");await pg.wait_for_timeout(2600)
        r=await ev("(()=>{const t=s=>[...document.querySelectorAll('#camp .ft.z')].filter(e=>e.querySelector('b').textContent===s).map(e=>[(e.querySelector('.cin')||{}).textContent||'',/^url\\(\"?data:image\\/svg/.test(getComputedStyle(e).backgroundImage)]);return [t('Encadenados'),t('La Interferencia'),(document.querySelector('#camp [data-id=\"mando\"] .jm')||{}).textContent,CAMP.C.mando]})()")
        chk(r[0]==[['CADENA',True],['CADENA',True]] and r[1]==[['',True]] and r[2]=='−1 INTERFERENCIA' and r[3]==2,'en pantalla: ficha provisional dibujada, banda «CADENA» y el aviso «−1 INTERFERENCIA» junto al Mando '+str(r))
        await ev("listo([],{g:[['Dinamitero','Caminante']],form:%s,sinBeng:1})"%F);await pg.wait_for_timeout(300);r=await ev("[...document.querySelectorAll('#camp .ft.z .cin')].map(e=>e.textContent)");chk(r==['EXPLOTA'],'el Dinamitero trae su banda «EXPLOTA» '+str(r))
        # ---------------- expediente sin lámina ----------------
        sec='[Expediente]';e0=await ev("CAMP.etapa('Dinamitero')");await ev("(async()=>{const d=zn('Dinamitero');d.hp=1;CAMP.turbo=true;await pega(2,d);CAMP.turbo=false;CAMP.pintar()})()");await pg.wait_for_timeout(300)
        r=await ev("[CAMP.etapa('Dinamitero'),CAMP.etapa('El Buzo')]");chk(e0==1 and r==[4,0],'los expedientes se llenan como los demás: visto al llegar, identificado al ganarle con su contrarresto '+str([e0,r]))
        bt=await ev("!!document.querySelector('#camp [data-a=\"xpo\"]')")
        if not bt:await ev("(()=>{CAMP.C.grupos=[];CAMP.C.olas=[[],[]]})()")
        r=await ev("(async()=>{const q=s=>document.querySelector('#camp '+s);let b=q('[data-a=\"xpo\"]');if(!b){CAMP.regresar&&CAMP.regresar(true);await new Promise(r=>setTimeout(r,400));b=q('[data-a=\"xpo\"]')}if(!b)return 'sin botón';b.click();await new Promise(r=>setTimeout(r,300));const ts=[...document.querySelectorAll('#camp .xpT')];const i=ts.findIndex(t=>/Dinamitero/.test(t.textContent));const img=i>=0&&ts[i].querySelector('.xm.xs');const res=[ts.length,i,!!img&&/data:image\\/svg/.test(img.style.backgroundImage)];ts[i].click();await new Promise(r=>setTimeout(r,300));const h=q('.xpHoja');res.push(h?h.textContent:'',h?/data:image\\/svg/.test(h.style.backgroundImage):false);return res})()")
        chk(isinstance(r,list) and r[0]==22 and r[1]==17 and r[2] and 'Dinamitero' in r[3] and 'EXPLOTA' in r[3] and 'Suprimido no explota' in r[3] and 'IDENTIFICADO' in r[3] and r[4],'la lista tiene 22 expedientes y el del Dinamitero abre su hoja con la ficha provisional y sus tres notas '+str(r if not isinstance(r,list) else [r[0],r[1],r[2],r[3][:90],r[4]]))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
