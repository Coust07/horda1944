# 16-dic: HOMENAJE. En el cuartel, un muro con la placa de identificación de cada caído. Tocas una: se acerca y lees el nombre;
# la tocas otra vez y se voltea: rango, edad (generada sola), familia, peleas y cómo cayó. Perilla T.homenaje (0 con ?prueba).
# La letra es monoespaciada y en relieve, como la de las placas de verdad (Share Tech Mono).
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);ev=pg.evaluate
        await ev("localStorage.removeItem('nmd1944_campana');CAMP.T.elige5=0");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev("window.CLIC=q=>{const e=document.querySelector(q);if(!e)return false;e.click();return true};window.ABRE=()=>{CAMP.fase='bunker';CAMP.pintar();CLIC('[data-a=cuartel]')};0")
        r=await ev("(()=>{const t0=CAMP.T.homenaje;CAMP.T.cuartel=1;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;ABRE();const a=!!document.querySelector('[data-a=cuTab][data-id2=hom]');CLIC('[data-a=cuX]');return [t0,a]})()")
        chk(r==[0,False],'con ?prueba el Homenaje viene apagado y el cuartel no trae esa pestaña '+str(r))
        r=await ev("""(()=>{Object.assign(CAMP.T,{homenaje:1,cuMus:1,tipos:1});ABRE();const t=document.querySelector('[data-a=cuTab][data-id2=hom]');const tx=t.textContent;t.click();return [tx,document.querySelectorAll('.cPl').length,!!document.querySelector('.cHomN'),CAMP.CU_MUS,CAMP.CU.dice==null]})()""")
        chk(r[0]=='HOMENAJE' and r[1]==0 and r[2],'sin caídos, el muro está vacío y lo dice '+str(r[:3]))
        chk(r[3]=='homenaje' and r[4],'al entrar suena su música y ahí nadie habla '+str(r[3:]))
        r=await ev("""(()=>{CLIC('[data-a=cuX]');const P=CAMP.P;CAMP.turbo=true;[['Novak','mortero','D'],['Murphy','bar','B'],['Tanner','cirujano','C']].forEach((a,i)=>{const s=CAMP.sold(...a);s.caido=1;s.hp=0;s.cayoDia=5-i;s.cayoPor='El Buzo';s.pel=4;P.plantel.push(s)});CAMP.turbo=false;ABRE();const t=document.querySelector('[data-a=cuTab][data-id2=hom]'),tx=t.textContent;t.click();return [tx,[...document.querySelectorAll('.cPl b')].map(e=>e.textContent)]})()""")
        chk(r[0]=='HOMENAJE · 3' and r[1]==['Tanner','Murphy','Novak'],'una placa por caído, en el orden en que cayeron, y la pestaña los cuenta '+str(r))
        r=await ev("""(()=>{document.querySelectorAll('.cPl')[1].click();const g=document.querySelector('.cPlG'),f=document.querySelector('.cPlF').textContent,v0=g.classList.contains('vta');g.click();const g2=document.querySelector('.cPlG'),bk=[...document.querySelectorAll('.cPlB p')].map(p=>p.textContent);return [f.startsWith('MURPHY'),/^MURPHY3[0-9]{7} T4[23] 4[34] (O|A|B|AB)[CP]?$/.test(f),v0,g2===g,g2.classList.contains('vta'),bk]})()""")
        chk(r[0] and r[1] and r[2] is False,'al tocarla se acerca y se lee como las reales de 1944: nombre, número, tétanos y sangre, religión '+str(r[:3]))
        chk(r[3] and r[4],'al tocarla otra vez se voltea, sin volver a dibujar la pantalla')
        bk=' | '.join(r[5])
        chk('RANGOB' in bk and 'EDAD' in bk and 'FAMILIAAmetralladores · BAR' in bk and 'PELEAS4' in bk and 'CAYÓdía 4 · ante El Buzo' in bk,'al dorso, grabados como en la medalla de Raúl (16-dic): rango, edad, familia · tipo, peleas y cómo cayó '+bk)
        r=await ev("""(()=>{const P=CAMP.P,L=P.plantel.filter(s=>s.caido),a=L.map(s=>CAMP.edadDe(s)),b=L.map(s=>CAMP.edadDe(s));const m=[];for(let i=0;i<200;i++)m.push(CAMP.edadDe({id:i+1,nom:'N'+i,rg:'EDCBAS'[i%6]}));CLIC('.cHomV');return [a,b,Math.min(...m),Math.max(...m),!!document.querySelector('.cHomV'),L.every(s=>s.edad>0)]})()""")
        chk(r[0]==r[1] and r[5] and 18<=r[2] and r[3]<=46,'la edad se genera sola una vez, se queda guardada y cae entre 18 y 46 '+str(r[:4]))
        chk(r[4] is False,'tocando fuera la placa vuelve al muro')
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(x=>x.nom==='Tanner');CLIC('[data-a=cuTab][data-id2=hom]');document.querySelectorAll('.cPl')[0].click();const bk=[...document.querySelectorAll('.cPlB p')].map(p=>p.textContent).join('|');CLIC('.cHomV');CLIC('[data-a=cuTab][data-id2=enf]');const m=CAMP.CU_MUS;CLIC('[data-a=cuX]');return [bk,m]})()""")
        chk('PUESTOCirujano' in r[0] and r[1]=='enfermeria','el personal del búnker también tiene su placa; al cambiar de pestaña vuelve la música de esa sala '+str(r))
        r=await ev("""(()=>{const a=CAMP.placaDe({id:7,nom:'Grimaldo Sánchez'}),b=CAMP.placaDe({id:7,nom:'Grimaldo Sánchez'}),c=CAMP.placaDe({id:8,nom:'Grimaldo Sánchez'});return [a.nom,JSON.stringify(a)===JSON.stringify(b),a.dat!==c.dat]})()""")
        chk(r==['GRIMALDO SANCHEZ',True,True],'el nombre va sin acentos y el número es siempre el mismo para ese soldado y distinto del de otro '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
