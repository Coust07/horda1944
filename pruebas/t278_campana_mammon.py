# 14-dic (noche): Mammon deja de ser un jefe que casi no hace daño. Pega dos veces por ronda a dos soldados distintos,
# cada nombre robado le da +1 de ataque y 1 de coraza (decir el nombre se lo quita), y tiene 48 de vida. Perillas T.jefeDos y T.jefeNom.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t278_campana_mammon','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
# pelea de jefe con Mammon solo (sin escolta ni segunda oleada) y tres Escopeteros al frente, sin blindaje
SOLO="""window.jefe=async(form,o)=>{o=o||{};o.tipo='jefe';o.sinBeng=1;o.cl=o.cl||{1:'escopetero',2:'escopetero',3:'escopetero'};await arma(null,form||{1:0,2:1,3:2},o);const C=CAMP.C;C.grupos=C.grupos.filter(g=>g.some(z=>z.jefe));C.olas=[C.grupos,[]];C.ola=1;C.mesa.forEach(u=>{u.oculto=false;u.fijo=0;u.blind=0});return CAMP.vivos()[0]};
window.M=()=>CAMP.vivos().find(z=>z.jefe);0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await pg.evaluate(ARMA);await pg.evaluate(SOLO);ev=pg.evaluate
        sec='[Números]'
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const a=CAMP.jefeZ(false),n=CAMP.jefeZ(true);CAMP.colLee().eclMax=5;CAMP.ponEclipse(5);const e=CAMP.jefeZ(false);CAMP.ponEclipse(0);return [a.max,a.atq,n.max,n.atq,e.max]})()")
        chk(r==[48,3,48,4,58],'Mammon: 48 de vida y 3 de ataque; de noche pega 4 y no gana vida; en Eclipse total 58 '+str(r))
        sec='[Dos golpes por ronda]'
        await ev("jefe()")
        r=await ev("(async()=>{const a=hp(),h=CAMP.P.salud;await CAMP.finRonda();const b=hp();return [[1,2,3].map(i=>a[i]-b[i]).sort(),h-CAMP.P.salud]})()")
        chk(r==[[0,3,3],0],'pega 3 a dos soldados distintos y al tercero nada '+str(r))
        await ev("jefe({1:1})")
        r=await ev("(async()=>{const a=hp(),h=CAMP.P.salud;await CAMP.finRonda();const b=hp();return [a[1]-b[1],h-CAMP.P.salud]})()")
        chk(r==[3,3],'si solo hay un soldado a la vista, el segundo golpe es para ti '+str(r))
        await ev("jefe()");await ev("CAMP.T.jefeDos=0")
        r=await ev("(async()=>{const a=hp();await CAMP.finRonda();const b=hp();CAMP.T.jefeDos=1;return [1,2,3].map(i=>a[i]-b[i]).sort()})()")
        chk(r==[0,0,3],'con la perilla T.jefeDos apagada vuelve a pegar una sola vez '+str(r))
        sec='[Los nombres robados]'
        await ev("jefe()")
        r=await ev("(async()=>{const C=CAMP.C,m=M(),o=[CAMP.robados()];un(1).pancho=true;un(2).pancho=true;o.push(CAMP.robados());const h0=m.hp;C.quien='heroe';await CAMP.golpe(m,6,'bala');o.push(h0-m.hp);CAMP.nombrar(un(1));C.mando=3;const h1=m.hp;C.quien='heroe';await CAMP.golpe(m,6,'bala');C.quien=null;o.push(CAMP.robados(),h1-m.hp);return o})()")
        chk(r==[0,2,4,1,5],'con 2 nombres guardados un golpe de 6 le hace 4; dices un nombre y le hace 5 '+str(r))
        await ev("jefe()")
        r=await ev("(async()=>{const C=CAMP.C;un(3).pancho=true;const a=hp();await CAMP.finRonda();const b=hp();return [1,2,3].map(i=>a[i]-b[i]).sort()})()")
        chk(r==[0,4,4] or r==[0,4,4][::-1],'con un nombre guardado pega 4 y 4 en vez de 3 y 3 '+str(r))
        await ev("jefe()");await ev("CAMP.T.jefeNom=0")
        r=await ev("(async()=>{const C=CAMP.C,m=M();un(1).pancho=true;un(2).pancho=true;const h0=m.hp;C.quien='heroe';await CAMP.golpe(m,6,'bala');C.quien=null;const d=h0-m.hp;un(1).pancho=false;un(2).pancho=false;un(3).pancho=true;const a=hp();await CAMP.finRonda();const b=hp();CAMP.T.jefeNom=1;return [d,[1,2,3].map(i=>a[i]-b[i]).sort()]})()")
        chk(r==[6,[0,3,3]],'con la perilla T.jefeNom apagada los nombres no le dan nada '+str(r))
        sec='[Tope y coraza juntos]'
        await ev("jefe()")
        r=await ev("(async()=>{const C=CAMP.C,m=M();un(1).pancho=true;const h0=m.hp;C.quien='heroe';await CAMP.golpe(m,99,'bala');C.quien=null;return [m.max,h0-m.hp]})()")
        chk(r==[48,16],'el tope por golpe es un tercio de 48: 16, también con nombres guardados '+str(r))
        sec='[Lo que se ve]'
        await ev("jefe()")
        r=await ev("(()=>{const m=M(),am=CAMP.amenazas(),o=[Object.values(am.m).filter(a=>a.d===3).length,Object.values(am.m).filter(a=>a.q).length,am.heroe];un(1).pancho=true;un(2).pancho=true;CAMP.turbo=false;CAMP.pintar();const e=document.querySelector('#camp .ft.z.jefe');o.push(e?e.querySelector('.bd.atq').textContent:'?',e?/(NOMBRES|NAMES) 2/.test(e.textContent):false);CAMP.turbo=true;return o})()")
        chk(r[0]>=1 and r[2]==0 and r[3]=='5' and r[4] is True,'el aviso de lo que viene cuenta su segundo golpe, y su ficha enseña el ataque subido y «NOMBRES 2» '+str(r))
        sec='[Bot]'
        r=await ev("(async()=>{const o=[];for(let i=0;i<6;i++){CAMP.turbo=true;CAMP.T.puesto=1;CAMP.T.pasiva=1;CAMP.T.frena=2;CAMP.nueva();const x=await CAMP.auto(1800);o.push(x.fin)}return o})()")
        chk(len(r)==6 and all(r),'6 campañas del bot terminan sin errores con el Mammon nuevo '+str(r))
        print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
