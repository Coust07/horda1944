# t336 · v0.99.6 · con la fatiga y el carácter apagados (base nueva sin administración) los eventos no hablan de fatiga:
# lo que bajaba fatiga cura, lo que la subía quita 1 de vida, y el texto lo dice. En la base anterior todo sigue igual.
import asyncio
from playwright.async_api import async_playwright
OK=0;MAL=0
def chk(n,c,x=''):
    global OK,MAL
    if c:OK+=1
    else:MAL+=1;print('MAL',n,x)
JS="""(()=>{CAMP.abrir();CAMP.nueva();const P=CAMP.P,s=P.plantel[0],out={fat:CAMP.T.fatiga,car:CAMP.T.caracter,malos:[],n:0};
 const c={s,v:P.plantel[1]};for(const k in CAMP.EV2){const E=CAMP.EV2[k],L=[];try{L.push(CAMP.evSin(E.x(c)))}catch(e){}
  E.o.forEach(o=>{try{L.push(CAMP.evSin(typeof o.d==='function'?o.d(c):o.d))}catch(e){}});
  L.forEach(p=>{(p||[]).forEach(t=>{out.n++;if(/fatiga|fatigue|carácter malo|bad character/i.test(t))out.malos.push(k+': '+t)})})}
 out.ej=CAMP.evSin(['Tú pierdes 2 de salud. Su fatiga baja a cero.','You lose 2 health. Their fatigue drops to zero.']);
 out.des=CAMP.evSin(['Se une con rango oculto. La mitad de las veces trae un carácter malo.','Joins with a hidden rank. Half the time he brings a bad character.']);
 s.hp=1;s.hpMax=8;s.fat=0;CAMP.evFat(s,null);out.cero=s.hp;CAMP.evFat(s,-1);out.tramo=s.hp;CAMP.evFat(s,1);out.sube=s.hp;s.hp=1;CAMP.evFat(s,1);out.min=s.hp;s.hp=7;CAMP.evFat(s,null);out.tope=s.hp;out.fatS=s.fat||0;
 // el evento de verdad en pantalla
 P.ev='nodormir';P.evD={s:s.id,ops:CAMP.EV2.nodormir.o.map((_,i)=>i)};CAMP.evPinta();CAMP.pintar();out.html=(document.querySelector('.bot3')||{}).innerText||'';return out})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1500)
        r=await pg.evaluate(JS)
        chk('nueva: fatiga apagada',r['fat']==0 and r['car']==0,r)
        chk('se revisaron textos',r['n']>60,r['n'])
        chk('ningún texto de evento habla de fatiga ni de carácter',not r['malos'],r['malos'][:4])
        chk('texto es',r['ej'][0]=='Tú pierdes 2 de salud. Se cura 3.',r['ej'])
        chk('texto en',r['ej'][1]=='You lose 2 health. They heal 3.',r['ej'])
        chk('desertor sin carácter',r['des'][0]=='Se une con rango oculto.' and r['des'][1]=='Joins with a hidden rank.',r['des'])
        chk('a cero = cura 3',r['cero']==4,r['cero']);chk('un tramo = cura 2',r['tramo']==6,r['tramo'])
        chk('subir = pierde 1',r['sube']==5,r['sube']);chk('nunca mata',r['min']==1,r['min']);chk('no pasa de la vida máxima',r['tope']==8,r['tope'])
        chk('no toca la fatiga',r['fatS']==0,r['fatS'])
        h=r['html'].lower();chk('en pantalla dice curar',('cura' in h or 'heal' in h) and 'fatig' not in h,r['html'][:200])
        pg2=await b.new_page();pg2.on('pageerror',lambda e:errs.append(str(e)[:200]))
        await pg2.goto('http://localhost:8766/index.html?prueba');await pg2.wait_for_timeout(1500)
        v=await pg2.evaluate("""(()=>{CAMP.abrir();CAMP.nueva();CAMP.T.fatiga=1;CAMP.T.caracter=1;const s=CAMP.P.plantel[0];s.hp=1;s.fat=6;CAMP.evFat(s,-1);return {fat:CAMP.T.fatiga,ej:CAMP.evSin(['Su fatiga baja a cero.','Fatigue drops to zero.']),hp:s.hp,f:s.fat}})()""")
        chk('con fatiga encendida',bool(v['fat']),v)
        chk('con fatiga: texto intacto',v['ej'][0]=='Su fatiga baja a cero.',v['ej'])
        chk('con fatiga: baja fatiga, no cura',v['hp']==1 and v['f']==3,v)
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(OK,'OK,',MAL,'MAL')
asyncio.run(main())
