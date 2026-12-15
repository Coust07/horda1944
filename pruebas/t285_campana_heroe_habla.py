# 15-dic: el héroe habla en la campaña. Frases en inglés con subtítulo; las nuevas van por tramos en voz/camp-{héroe}.mp3
# (Russo, Muro y Becker grabados; las de Sánchez salen escritas) y «mata», «retira» y «ve» reutilizan las del juego principal.
import asyncio,sys,re,io,json,subprocess,os
import numpy as np
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__));MZ=os.path.dirname(AQ)
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}";ESP={'orden':2,'cae':3,'alza':2,'pierde':2,'nombre':2,'mal':2,'gana':1}
SR=22050
def pcm(f,a=None,b=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a),'-to',str(b)] if a is not None else [])+['-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.int16).astype(np.float32)/32768
rms=lambda x:float(np.sqrt(np.mean(x**2))) if len(x) else 0
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev('window.juega=window.carta;0');await ev(UT)
        await ev("""window.ult=()=>{const d=CAMP.dicho;return d.length?d[d.length-1]:null};window.globo=()=>{const g=document.querySelector('#cGlobo');if(!g)return null;const r=g.getBoundingClientRect(),h=document.querySelector('#camp [data-id="heroe"]'),q=h?h.getBoundingClientRect():null;return {on:g.classList.contains('on'),lib:g.classList.contains('lib'),nom:g.querySelector('b').textContent,txt:g.querySelector('span').textContent,arriba:q?r.bottom<=q.top+2:null,dentro:r.left>=0&&r.right<=innerWidth&&r.top>=0,letra:parseFloat(getComputedStyle(g.querySelector('span')).fontSize)/Math.min(innerWidth/66.7,innerHeight/37.5)}};
window.tapa=()=>{const g=document.querySelector('#cGlobo');if(!g)return ['sin globo'];const r=g.getBoundingClientRect();return [...document.querySelectorAll('#camp .cBar .msg, #camp .cBar button, #camp .ft.u, #camp .ft.z')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&!(q.right<=r.left||q.left>=r.right||q.bottom<=r.top||q.top>=r.bottom)}).map(e=>e.className.slice(0,24))};
window.baja=async(id)=>{CAMP.C.mesa.forEach(u=>u.fijo=0);CAMP.P.plantel.find(s=>s.id===id).hp=1;CAMP.turbo=true;const R=Math.random;Math.random=()=>0;try{await CAMP.finRonda()}finally{Math.random=R}};0""")
        # ---------------- los datos y los audios ----------------
        sec='[Datos]';D=await ev("({d:CAMP.HE_DICE,t:CAMP.HE_T,v:CAMP.T.voces})")
        chk(D['v']==1 and all({k:len(v) for k,v in D['d'][h].items()}==ESP for h in ('fusilero','medico','demoliciones','francotirador')),'los cuatro héroes tienen sus 14 frases de campaña: 2 de orden, 3 de herido, 2 de levantado, 2 de pérdida, 2 de nombre, 2 de malherido y 1 de victoria')
        chk(all(set(D['t'][h])=={k+str(i+1) for k,n in ESP.items() for i in range(n)} for h in ('fusilero','medico','demoliciones','francotirador')),'los cuatro héroes tienen las 14 grabadas (un tramo por frase)')
        fr=[x for h in D['d'].values() for v in h.values() for l in v for x in l];txt=' | '.join(fr).lower();chk(len(fr)==112 and not re.search(r'\b(dead|hell|died|afterlife|muert[oa]s?|infierno|morimos|purgatorio)\b',txt) and not any('[' in x or ']' in x for x in fr),'ninguna frase dice que están muertos ni dónde están, y ninguna trae etiquetas de actuación a la vista')
        malos=[];tot=0
        for h in ('fusilero','medico','demoliciones','francotirador'):
            f=os.path.join(MZ,'voz','camp-%s.mp3'%h);a=pcm(f);dur=len(a)/SR;tr=sorted(D['t'][h].items(),key=lambda x:x[1][0]);ant=0
            for k,(t0,t1) in tr:
                tot+=1;x=a[int(t0*SR):int(t1*SR)];e=np.array([rms(x[i:i+220]) for i in range(0,max(1,len(x)-220),220)]);v=e[e>0.004]
                p=20*np.log10(np.percentile(v,90)) if len(v) else -99;pico=float(np.abs(x).max()) if len(x) else 0
                if not(t1<=dur+.05 and t0>=ant-.001 and 1.2<=t1-t0<=6.5):malos.append((h,k,'tramo raro',t0,t1))
                if not(-21<=p<=-11):malos.append((h,k,'nivel %.1f'%p))
                if pico>=.999:malos.append((h,k,'satura'))
                if rms(x[:int(.02*SR)])>.012 or rms(x[-int(.03*SR):])>.012:malos.append((h,k,'no empieza o no acaba en silencio'))
                if rms(a[int(ant*SR):int(t0*SR)])>.004 and t0-ant>.05:malos.append((h,k,'ruido entre frases'))
                ant=t1
        chk(tot==56 and not malos,'los 56 tramos del audio final: dentro del archivo, sin encimarse, con voz entre −21 y −11 dB, sin saturar, y empiezan y acaban en silencio '+str(malos[:4]))
        # ---------------- en la pelea ----------------
        A=lambda h,extra='',g="[['Caminante','Caminante']]":"listo(['mun10'],{g:%s,form:%s,grave:1,sinBeng:1,frena:9,heroe:'%s',pasiva:1%s})"%(g,F,h,extra)
        async def limpio():
            await ev("(()=>{CAMP.dicho.length=0;const g=document.querySelector('#cGlobo');if(g)g.classList.remove('on')})()")
        sec='[Orden]';await ev(A('medico'));await ev("CAMP.P.plantel.find(s=>s.id===1).hp=20;CAMP.pintar()");await limpio();await pg.wait_for_timeout(300)
        r0=await ev("CAMP.ordenEspecial()");await pg.wait_for_timeout(350);u=await ev("ult()");g=await ev("globo()")
        chk(r0 is True and u and u['k']=='orden' and u['src']=='voz/camp-medico.mp3' and u['voz'] and g and g['on'] and g['nom']=='RUSSO' and g['arriba'] and g['dentro'] and .95<g['letra']<1.15 and re.search('Triaje|Nadie se mueve',g['txt']),'al dar Triaje, Russo lo grita: suena su tramo y el globo sale en español encima de su ficha: %s'%(g and g['txt']))
        au=await ev("(()=>{const a=[...document.querySelectorAll('audio')];return 0})()")
        await pg.wait_for_timeout(5200);g=await ev("globo()");chk(g and not g['on'],'el globo se quita solo cuando acaba la frase')
        sec='[Soldados]';await ev(A('demoliciones'));await limpio();await ev("baja(1)");await ev("CAMP.turbo=false;CAMP.pintar()");await pg.wait_for_timeout(200)
        chk(await ev("CAMP.dicho.length")==0,'en modo rápido (el bot) no dice nada')
        await ev(A('demoliciones'));await limpio();await ev("(async()=>{CAMP.C.mesa.forEach(u=>u.fijo=0);CAMP.P.plantel.find(s=>s.id===1).hp=1;const R=Math.random;Math.random=()=>.01;try{await CAMP.finRonda()}finally{Math.random=R}})()");await pg.wait_for_timeout(700)
        d=await ev("CAMP.dicho.map(x=>x.k)");u=await ev("CAMP.dicho.find(x=>x.k==='cae')");chk('cae' in d and u['src']=='voz/camp-demoliciones.mp3' and re.search('Hombre caído|nadie se duerme|Bajo la tierra',u['txt']),'cuando un soldado queda herido de gravedad, Muro reacciona: «%s»'%(u and u['txt']))
        tp=await ev("tapa()");g=await ev("globo()");m=await ev("(document.querySelector('#camp .cBar .msg')||{}).textContent||''");chk(tp==[] and g['on'] and g['dentro'] and 'herido de gravedad' in m,'y el globo no tapa el aviso de la barra ni a ningún soldado o zombi '+str(tp))
        await pg.wait_for_timeout(5200);await limpio();await ev("(()=>{window.RR=Math.random;Math.random=()=>.01;CAMP.C.mando=3;CAMP.C.turnoZ=false;CAMP.curar(un(4),un(1))})()");await pg.wait_for_timeout(900);await ev("Math.random=window.RR;0")
        u=await ev("ult()");chk(u and u['k']=='alza' and re.search('checar tarjeta|Arriba',u['txt']),'cuando lo levantan, también: «%s»'%(u and u['txt']))
        await pg.wait_for_timeout(5200);await ev(A('francotirador'));await ev("CAMP.T.grave=0");await limpio();await ev("(async()=>{CAMP.C.mesa.forEach(u=>u.fijo=0);CAMP.P.plantel.find(s=>s.id===1).hp=1;const R=Math.random;Math.random=()=>.01;try{await CAMP.finRonda()}finally{Math.random=R}})()");await pg.wait_for_timeout(900);await ev("CAMP.T.grave=1")
        u=await ev("CAMP.dicho.find(x=>x.k==='pierde')");chk(u and u['src']=='voz/camp-francotirador.mp3' and re.search('ahorita volvía|Tenía el tiro',u['txt']),'cuando un soldado cae de verdad, Becker lo dice bajito: «%s»'%(u and u['txt']))
        sec='[Nombre]';await pg.wait_for_timeout(4800);await ev(A('medico'));await limpio();await ev("(()=>{window.RR=Math.random;Math.random=()=>.01;un(3).pancho=true;CAMP.C.mando=3;CAMP.nombrar(un(3))})()");await pg.wait_for_timeout(1300);await ev("Math.random=window.RR;0")
        u=await ev("ult()");chk(u and u['k']=='nombre' and re.search('Ese es tu nombre|sabes quién eres',u['txt']),'al decirle su nombre a un «Pancho»: «%s»'%(u and u['txt']))
        sec='[Héroe]';await pg.wait_for_timeout(5000);await ev(A('medico',g="[['Caminante']]"));await limpio()
        await ev("(async()=>{const C=CAMP.C,P=CAMP.P;C.mesa.length=0;P.salud=4;zs()[0].atq=1;const R=Math.random;Math.random=()=>.01;try{await CAMP.finRonda()}finally{Math.random=R}})()");await pg.wait_for_timeout(900)
        d=await ev("[CAMP.P.salud,CAMP.dicho.map(x=>x.k).join()]");chk(d[0]==3 and d[1]=='mal','al quedar con un tercio de vida o menos, el héroe lo dice '+str(d))
        await pg.wait_for_timeout(5200);await limpio();await ev("(async()=>{zs()[0].atq=1;const R=Math.random;Math.random=()=>.01;try{await CAMP.finRonda()}finally{Math.random=R}})()");await pg.wait_for_timeout(900)
        d=await ev("[CAMP.P.salud,CAMP.dicho.map(x=>x.k).join()]");chk(d[0]==2 and d[1]=='','y solo una vez por pelea '+str(d))
        sec='[Reusadas]';await ev("listo(['garand','mun10'],{g:[['Caminante','Caminante']],form:%s,heroe:'francotirador',sinBeng:1})"%F);await limpio();await pg.wait_for_timeout(300)
        await ev("(async()=>{const z=zs()[0];z.hp=2;const R=Math.random;Math.random=()=>.01;try{await CAMP.jugarCarta(0,{z})}finally{Math.random=R}})()");await pg.wait_for_timeout(400)
        u=await ev("ult()");chk(u and u['k']=='mata' and re.match(r'voz/francotirador-mata-[1-4]\.mp3$',u['src']) and u['voz'] and len(u['txt'])>3,'al matar con su arma dice una de las que ya tenía grabadas en el juego principal: «%s» (%s)'%(u and u['txt'],u and u['src']))
        await pg.wait_for_timeout(3200);await limpio();await ev("(()=>{CAMP.C&&0;const a=document.querySelector('#camp [data-a=\"retira\"]');a.click()})()");await pg.wait_for_timeout(300);await ev("document.querySelector('#camp [data-a=\"retira2\"]').click()");await pg.wait_for_timeout(500)
        u=await ev("ult()");g=await ev("globo()");chk(u and u['k']=='retira' and re.match(r'voz/francotirador-retira-[1-3]\.mp3$',u['src']) and g and g['on'] and g['lib'] and g['dentro'] and await ev("CAMP.fase")!='pelea','al retirarse también, y el globo se queda abajo a la izquierda ya en el búnker: «%s»'%(u and u['txt']))
        sec='[Sánchez]';await pg.wait_for_timeout(3500);await ev(A('fusilero'));await limpio();await ev("CAMP.ordenEspecial()");await pg.wait_for_timeout(350);u=await ev("ult()");g=await ev("globo()")
        chk(u and u['k']=='orden' and u['src']=='voz/camp-fusilero.mp3' and u['voz'] and g['on'] and g['nom']=='SÁNCHEZ' and re.search('Aguanten|Hombro con hombro',g['txt']),'Sánchez ya dice las suyas con voz: «%s»'%(g and g['txt']))
        l=await ev("CAMP.heLineas('mata').map(x=>x.src)");chk(l==['voz/fusilero-mata-%d.mp3'%i for i in (1,2,3,4)],'y sus frases de matar usan la voz que ya existía')
        sec='[Turnos]';await pg.wait_for_timeout(5200);await ev(A('medico'));await limpio();r=await ev("(()=>{const a=CAMP.heDice('cae'),b=CAMP.heDice('alza'),c=CAMP.heDice('cae');return [a,b,c,CAMP.dicho.map(x=>x.k).join()]})()")
        chk(r[0] is True and r[1] is False and r[2] is False and r[3]=='cae','mientras dice una frase importante no se pisa a sí mismo con otra '+str(r))
        await pg.wait_for_timeout(5200);await limpio();r=await ev("(()=>{const a=CAMP.heDice('alza'),b=CAMP.heDice('pierde');return [a,b,CAMP.dicho.map(x=>x.k).join(),[...document.querySelectorAll('audio')].length]})()");await pg.wait_for_timeout(300)
        g=await ev("globo()");chk(r[0] is True and r[1] is True and r[2]=='alza,pierde' and re.search('Lo tenía|Perdón',g['txt']),'pero una importante (perder a un hombre) sí corta a una menor, y el globo cambia: %s'%g['txt'])
        await pg.wait_for_timeout(5000);await limpio();r=await ev("(()=>{CAMP.T.voces=0;const a=CAMP.heDice('orden');CAMP.T.voces=1;return [a,CAMP.dicho.length]})()");chk(r==[False,0],'con la perilla T.voces en 0 no habla')
        await limpio();r=await ev("(async()=>{const jz={anom:'hurtador',img:'z-hurtador.jpg'};HORDA.lineaDem(jz,'pres',0);await new Promise(r=>setTimeout(r,400));const libre=HORDA.vozLibre(),a=CAMP.heDice('ve',1,9000);return [libre,a,CAMP.dicho.length]})()")
        chk(r[0] is False and r[1] is False and r[2]==0,'mientras habla Mammon, el héroe se espera '+str(r))
        await pg.wait_for_timeout(9000);u=await ev("ult()");chk(u and u['k']=='ve' and u['src']=='voz/medico-ve-hurtador.mp3','y cuando Mammon acaba, le contesta con su frase del juego principal: «%s»'%(u and u['txt']))
        sec='[Inglés]';await ctx.close();ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','en')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate;await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT)
        await ev("listo(['mun10'],{g:[['Caminante']],form:%s,heroe:'demoliciones',pasiva:1,sinBeng:1})"%F);await pg.wait_for_timeout(300);await ev("CAMP.ordenEspecial()");await pg.wait_for_timeout(400)
        g=await ev("(()=>{const g=document.querySelector('#cGlobo');return g?g.querySelector('span').textContent:''})()");chk(re.search('Fire in the hole|Stand back',g),'con el juego en inglés el globo sale en inglés: %s'%g)
        await ctx.close()
        sec='[Celular]';ctx=await b.new_context(viewport=dict(width=844,height=390),has_touch=True);await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate;await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT)
        await ev("window.tapa=()=>{const g=document.querySelector('#cGlobo');const r=g.getBoundingClientRect();return [[...document.querySelectorAll('#camp .cBar .msg, #camp .cBar button, #camp .ft.u, #camp .ft.z')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&!(q.right<=r.left||q.left>=r.right||q.bottom<=r.top||q.top>=r.bottom)}).length,r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,g.classList.contains('on'),g.querySelector('span').textContent]};0")
        await ev("listo(['mun10'],{g:[['Caminante','Caminante','Caminante']],form:%s,heroe:'demoliciones',pasiva:1,sinBeng:1})"%F);await pg.wait_for_timeout(300);await ev("CAMP.heDice('gana')");await pg.wait_for_timeout(350);r=await ev("tapa()")
        chk(r[0]==0 and r[1] and r[2] and 'ladrón' in r[3],'en pantalla de celular acostado, hasta la frase más larga cabe y no tapa la barra, soldados ni zombis '+str(r))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
