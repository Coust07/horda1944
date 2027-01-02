// COMBATE CON DADOS · los nuestros se salen de su carta: Grimaldo dispara su Garand (v0.99.199, Raúl, 28-dic 17:28: «si lo calamos con sachesz»); Miller, Russo y El Viejo su Colt, El Viejo también pega con su pala y Grimaldo con la bayoneta (v0.99.208, 30-dic). Van dibujados DE ESPALDAS, viendo para donde ven ellos: hacia los muertos.
// Las imágenes las hizo él (29 y 30-dic): cada quien de espaldas, con su arma. Se parten en cabeza, cuerpo y brazos-con-arma (la corredera de la Colt y la antena de Miller van sueltas; con la pala, los brazos van en dos partes y doblan el codo): /home/claude/blender/recorte/soldados.py y frente.py. El motor es dados-salto.js.
// Lo usa dados.js con apuntaU / tiraU / bajaU: sale y apunta mientras caen los dados, dispara cuando le toca y regresa. Todo en ms a velocidad normal y en U (ancho de su carta / 7).
(()=>{if(typeof DSALTO==='undefined'||!DSALTO._.poses)return;
const {cl,L,sal,ent,io,reb,pista,gi,LIM,GR,suelta,entre,clava,chispas,codo,poses,lienzo,estela,polvo,mueve,terrones}=DSALTO._;
const PI=Math.PI,sen=Math.sin,cos=Math.cos,abs=Math.abs,NADA=[0,0,0,.001,.001];
const CAJAS={"sanchez":{"brazos":[296.0,98.67,523.33,430.0],"cabeza":[260.67,62.67,236.67,256.0],"cuerpo":[34.0,216.67,370.67,443.33],"frente":[28,39,752,621],"bayoneta":[773.5,127.02,132.0,24.67]},"miller":{"antena":[188.67,154.67,22.0,134.0],"antena2":[184.67,45.33,15.33,121.33],"corredera":[586.67,122.67,120.67,66.0],"brazos":[370.0,122.67,337.33,299.33],"cabeza":[284.67,70.0,195.33,225.33],"cuerpo":[148.67,222.67,312.0,437.33],"frente":[185,0,446,660]},"russo":{"corredera":[602.67,124.0,141.33,69.33],"brazos":[336.67,124.0,407.33,356.0],"cabeza":[260.67,62.0,236.67,255.33],"cuerpo":[73.33,222.67,366.0,437.33],"frente":[258,42,409,618]},"viejo":{"corredera":[622.67,122.67,134.67,68.0],"brazos":[324.0,122.67,433.33,366.0],"cabeza":[271.33,70.0,196.0,248.67],"cuerpo":[34.0,214.67,375.33,445.33],"frente":[155,42,523,588]},"viejopala":{"manga-c":[310.0,300.0,228.0,258.67],"ante-c":[478.0,363.33,102.0,157.33],"manga-l":[359.33,252.0,124.67,112.67],"ante-l":[430.67,226.67,176.67,108.67],"pala":[480.0,29.33,345.33,404.0],"cabeza":[271.33,70.0,196.0,248.67],"cuerpo":[34.0,214.67,370.67,445.33],"frente":[155,42,523,588]}};
// de cada quien: MU la punta del cañón · EJ un punto más atrás en la línea del cañón · EX por dónde bota el casquillo · e qué tan grande sale · BA la punta de su bayoneta, BE hasta dónde le entra y BG dónde se atora en el cañón · rb y ra hasta dónde gira con el cuerpo y con los brazos (lo demás del ángulo) · co para dónde corre la corredera (solo las pistolas)
const ARMA={sanchez:{id:'garand',MU:[817,116],EJ:[600,190],EX:[612,176],BA:[891,103],BE:[842,121],BG:[802,135],e:1.9,rb:[-24,10],ra:[-34,18]},
miller:{id:'colt',co:[-.949,.314],MU:[704,137],EJ:[604,170],EX:[643,149],e:1.9,rb:[-24,10],ra:[-34,18]},
russo:{id:'colt',co:[-.944,.331],MU:[741,141],EJ:[641,175.5],EX:[668,156],e:1.9,rb:[-24,10],ra:[-34,18]},
viejo:{id:'colt',co:[-.9415,.337],MU:[754,138],EJ:[654,173.7],EX:[688,151],e:1.9,rb:[-24,10],ra:[-34,18]}};
// la pala de El Viejo, en su dibujo: S E M hombro, codo y muñeca del brazo de cerca; s e m los del otro · P de dónde se mueve la pala · F el centro de la hoja, F1 y F2 de dónde a dónde barre
const VP={S:[356,392],E:[503,497],M:[545,402],s:[392,312],e:[466,297],m:[573,262],P:[569,352],F:[758,100],F1:[706,152],F2:[812,40]};
// sus tres golpes. gua en guardia · at hasta dónde se echa para atrás · pe con qué pose pega · sig hasta dónde sigue de largo · fa cuando falla: [giro, x, y] de la pala · cu lo que gira el cuerpo · salta le brinca encima
const PALAS={base:{gua:[-58,-23,-30],at:[-98,-57,-30],pe:[14,-7,10],sig:[60,-64,60],fa:[84,-80,66],cu:[-12,8,15],echa:95,cae:115,traba:46,queda:110,alto:.9,ton:1},
lado:{gua:[-58,-23,-30],at:[-126,-72,-28],pe:[6,-2,6],sig:[92,-84,68],fa:[112,-88,66],cu:[-20,10,22],echa:210,cae:125,traba:64,queda:140,alto:.7,ton:.86},
cab:{gua:[-58,-23,-30],at:[-96,-26,-82],pe:[34,-30,34],sig:[56,-60,58],fa:[78,-74,64],cu:[-16,14,20],echa:330,cae:105,traba:80,queda:170,alto:4.6,ton:.78,salta:1}};
const estallido=(S,C)=>{const p=clava(S,C,'fx/fx-golpe-expl.webp',-1,.5,.5);return (x,y,u,w)=>{if(u<=0||u>=430)return p(0,0,0,0,0);const e=u<110?reb(u/110):1;p(x,y,C.U*(w||7)*(.4+.6*e),-10+10*e,1-entre(u,240,430))}};
const PUNO={miller:[628,262],russo:[665,266]};
const CO={
nuestroTiro(C){const {s,o,U}=C,w=ARMA[C.f.n],E=w.e,Ra=o.ra,cad=Ra?Ra.cad:0,DU=Ra?(Ra.n-1)*cad:0,VE=130,ALZA=310,ALTO=480,PEGA=520,REC=590+DU,CALMA=800+DU,BAJA=860+DU,CASA=1330+DU,ya=!!o.ya,pi=w.co?1:0,q0=pi?.5:1,tirado=t=>t<PEGA?-1:Ra&&t<PEGA+DU+cad?(t-PEGA)%cad:t-PEGA-DU,cr=t=>{const u=tirado(t);return u<0?0:u<16?u/16:u<46?1:u<96?1-(u-46)/50:0},
  // lo que baila la antena: al salir, al llegar y con cada patada; mientras apunta se va calmando
  BAI=[[VE,ya?0:9,1],[ALTO-70,ya?0:-8,1],[PEGA,-6.5,0],[BAJA,5,0]],baila=t=>BAI.reduce((a,[e,k,h])=>{const u=t-e+(h&&t>=ALTO?C.tv||0:0);return u<=0||t<e?a:a+k*Math.exp(-u/240)*sen(u*.034)},0);
 const deFr=t=>!ya&&t<VE||t>=CASA-190;
 // cuánto apunta ya (0-1), cuánto lo empujó el tiro (0-1) y la respiración mientras espera
 const ap=t=>ya?pista([[ALTO-150,0],[ALTO-20,1,sal],[BAJA,1],[CASA-190,0]],t):pista([[0,0],[VE+20,0],[ALTO-20,1,sal],[BAJA,1],[CASA-190,0]],t),re=t=>Ra?t<PEGA?0:t<PEGA+DU+cad?.34+.46*(1-((t-PEGA)%cad)/cad):.5*(1-entre(t,PEGA+DU+cad,CALMA)):pista([[0,0],[PEGA+8,0],[REC,1,sal],[CALMA,0]],t),bar=t=>Ra&&DU?entre(t,PEGA,PEGA+DU):0,vi=()=>C.tv?sen(C.tv*.0031)*Math.min(1,C.tv/500):0;
 const ES=ya?[[0,E],[BAJA,E],[CASA-190,1.04]]:[[0,1],[VE,1.03,sal],[ALTO-60,E,reb],[BAJA,E],[CASA-190,1.04]],GY=ya?[[0,-.5],[BAJA,-.5],[CASA-190,0]]:[[0,0],[VE,0],[ALTO-60,-.5,sal],[BAJA,-.5],[CASA-190,0]];
 // el fusil sube desde abajo y llega a la cara
 const BA=ya?[[0,0]]:[[0,38],[VE,38],[ALZA,20,sal],[ALTO-30,0,sal]],BF=[[BAJA,0],[CASA-190,34]];
 C.gb=0;C.ga=0;C.gb2=null;C.ga2=null;const d0=o.gr0||[0,0],de2=(t,a,b,to)=>b==null?a:C.tc==null?L(a,b,bar(t)):t<C.tc?L(a,to,entre(t,PEGA,C.tc)):L(to,b,entre(t,C.tc,PEGA+DU)),gB=t=>de2(t,C.gb,C.gb2,w.rb[0]),gA=t=>de2(t,C.ga,C.ga2,w.ra[0]),gira=t=>C.fz?C.fz:C.tc==null||t<C.tc-50||t>CASA-190?1:t>C.tc+50?-1:cos(PI*(t-C.tc+50)/100),fl=t=>C.fl*(gira(t)<0?-1:1),gb=t=>L(ya?d0[0]:0,gB(t),ap(t))*(t>BAJA?ap(t):1),ga=t=>L(ya?d0[1]:0,gA(t),ap(t))*(t>BAJA?ap(t):1);
 // el cañón le apunta a su blanco: el cuerpo se echa para atrás una parte y los brazos ponen lo demás
 C.dirige=()=>{const uno=(dx,dy)=>{for(let i=0;i<10;i++){const FL=C.fl*(C.fz||1);const T=ALTO,a=C.pos('brazos',w.EJ,T),b=C.pos('brazos',w.MU,T),k=C.q.K(T),x=dx*U-b[0]-k[0]*U,y=(dy-.6)*U-b[1]-k[1]*U,d=(Math.atan2(y,x)-Math.atan2(b[1]-a[1],b[0]-a[0]))*GR,g=FL*((d+540)%360-180)*.8;C.gb=Math.max(w.rb[0],Math.min(w.rb[1],C.gb+g*.42));C.ga=Math.max(w.ra[0],Math.min(w.ra[1],C.ga+g*.58))}};C.tc=null;if(Ra&&Ra.a){const r=Ra.a.getBoundingClientRect(),X=(r.left+r.width/2-C.R.left-C.ox)/U,cr=C.dx*X<0&&abs(X)>1;C.fz=cr?-1:1;uno(X,(r.top+r.height/2-C.R.top-C.oy)/U);const g=[C.gb,C.ga];C.gb=C.ga=0;C.fz=1;uno(C.dx,C.dy);[C.gb2,C.ga2]=g;C.tc=cr?PEGA+DU*C.dx/(C.dx-X):null}else{C.fz=1;uno(C.dx,C.dy)}C.fz=0};
 return {VE,PEGA,CASA,BAJA,alto:ALTO,ya:ALTO-150,sale:1e9,boca:['brazos',w.MU],orden:C.f.pz.map(p=>p[0]),
  K:t=>[-s*.22*q0*re(t),.16*q0*re(t),-s*1.3*q0*re(t)],
  gira,B:t=>[-s*.3*q0*re(t)+fl(t)*Math.max(0,-gB(t))*.055*ap(t),pista(GY,t)+.14*q0*re(t)+vi()*.05,fl(t)*(gb(t)-1.5*q0*re(t)),pista(ES,t)],
  Z:{frente:t=>deFr(t)?[0]:NADA,cuerpo:t=>deFr(t)?NADA:[0],
   brazos:t=>deFr(t)?NADA:[ga(t)+pista(BA,t)+(t>BAJA?pista(BF,t):0)-(pi?8.5:3.6)*re(t)+vi()*.7,-(pi?7:13)*re(t),(pi?1:6)*re(t)],
   ...(pi?{corredera:t=>deFr(t)?NADA:[0,w.co[0]*17*cr(t),w.co[1]*17*cr(t)]}:null),...(C.f.n==='miller'?{antena:t=>deFr(t)?NADA:[baila(t)+vi()*.6],antena2:t=>deFr(t)?NADA:[baila(t-26)*1.5+vi()*.9]}:null),
   cabeza:t=>deFr(t)?NADA:[ga(t)*.62+pista(BA,t)*.3+(t>BAJA?pista(BF,t)*.3:0)-2*re(t)+vi()*.35,-5*re(t),2*re(t)]},
  brillo:t=>Ra?t>=PEGA&&t<PEGA+DU+60?1+.5*(1-((t-PEGA)%cad)/cad):1:t>=PEGA&&t<PEGA+70?1+.75*(1-(t-PEGA)/70):1,
  monta:S=>{C.cs=Ra?Array.from({length:Math.min(Ra.n-1,22)},(_,i)=>({p:suelta(S,C,'casquillo'),v:C.azar(),h:C.azar(),t:PEGA+14+(i+1)*cad})):[];C.ca=suelta(S,C,'casquillo');C.ce=C.azar();C.fg=suelta(S,C,'fx/fx-flash.webp');C.hu=[0,1,2].map(()=>suelta(S,C,'fx/fx-humo.webp'))},
  // el casquillo bota de la recámara, da vueltas y cae
  // el fogonazo va pegado a la boca del cañón aunque el fusil patee, y el humo se queda flotando ahí
  extra:t=>{C.cs.forEach(q=>{const u=(t-q.t)/620;if(u<=0||u>=1||C.o.sin)return q.p(0,0,0,0,0);const [x,y]=C.abs('brazos',w.EX,q.t),z=u*.62;q.p(x-fl(q.t)*U*(1.4+3.4*q.v)*z*3.4,y-U*(9+6*q.h)*z+U*17*z*z,U*(pi?.85:1.2),fl(q.t)*(-60-u*(700+500*q.v)),1-entre(u,.8,1))});const f=Ra&&t>=PEGA&&t<PEGA+DU+cad?((t-PEGA)%cad)/Math.max(70,cad):(t-PEGA)/105;if(f>=0&&f<1&&!C.o.sin){const p=C.abs('brazos',w.MU,t),q=C.abs('brazos',w.EJ,t),d=Math.hypot(p[0]-q[0],p[1]-q[1])||1,g=U*(f<.35?4.4:5)*(.75+.35*f)*(pi?.8:1);C.fg(p[0]+(p[0]-q[0])/d*g*.2,p[1]+(p[1]-q[1])/d*g*.2,g,Math.atan2(p[1]-q[1],p[0]-q[0])*GR+f*14,f<.55?1:1-(f-.55)/.45)}else C.fg(0,0,0,0,0);
   C.hu.forEach((h,i)=>{const z=(t-PEGA-30-i*45)/760;if(z<=0||z>=1)return h(0,0,0,0,0);const p=C.abs('brazos',w.MU,PEGA+30+i*45);h(p[0]+C.fl*U*(.5+.6*i)*z,p[1]-U*(1.1+1.4*i)*z,U*(1.5+2.3*sal(z))*(pi?.75:1),z*40*(i%2?1:-1),.5*Math.min(1,z*8)*(1-entre(z,.25,1)))});
   const u=(t-PEGA-14)/620;if(u<=0||u>=1||C.o.sin)return C.ca(0,0,0,0,0);const [x,y]=C.abs('brazos',w.EX,PEGA),z=u*.62;C.ca(x-C.fl*U*(1.2+1.6*C.ce)*z*3.2,y-U*(9.5+2*C.ce)*z+U*17*z*z,U*(pi?.48:.62),C.fl*(-60-u*980),1-entre(u,.8,1))}}},
// ---- El Viejo con su pala (v0.99.208). La pala es la que manda: se dice dónde anda y los dos brazos la siguen doblando el codo; los guantes van pegados al mango
nuestraPala(C){const {s,o,U,mo}=C,k=PALAS[o.tipo]||PALAS.base,ya=!!o.ya,fa=mo==='falla',pa=mo==='para',VE=130,ALZA=320,ALTO=480,ECHA=ALTO+k.echa,PEGA=ECHA+k.cae,TRA=mo==='si'?k.traba:0,SIG=PEGA+TRA+90,BAJA=SIG+k.queda,CASA=BAJA+560,E=1.9,m0=ya?.8:0,H=(C.T[0]?C.T[0].h:C.ch)/U,deFr=t=>!ya&&t<VE||t>=CASA-190,vi=()=>C.tv?sen(C.tv*.0031)*Math.min(1,C.tv/500):0;
 const BAJ=[50,-62,66],GUA=k.gua,EN={pala:GUA,m:m0,x:0,g:0,bx:0,by:-.5,bg:-5,e:E,cabeza:-8},fin=fa?k.fa:pa?[-44,-14,-24]:k.sig,ex={k:t=>[0,-k.alto*sen(PI*Math.pow(entre(t,k.salta?ALTO+60:ECHA-20,PEGA),k.salta?.8:1)),0],b:()=>[0,vi()*.06,0],z:{pala:()=>vi()*1.7,cabeza:()=>vi()*.5}};
 const P=poses(C,CASA,[...(ya?[[ALTO-150,{pala:k.sig,m:1,bx:.6,by:-.1,bg:k.cu[2],e:E+.12,cabeza:14}]]:[[VE,{pala:BAJ,e:1.03,by:0,cabeza:12}],[ALZA,{pala:[-14,-10,2],e:1.55,by:-.4,cabeza:0},sal]]),
  [ALTO-10,EN,sal,ya?null:{e:reb}],[ALTO,EN],
  [ECHA,{pala:k.at,m:k.salta?.72:m0-.02,x:k.salta?0:-.9,g:-3,by:-.7,bg:k.cu[0],bx:-.4,e:E+.06,cabeza:-13},sal],
  [PEGA,{pala:k.pe,m:1,x:0,g:4,bx:.6,by:-.1,bg:k.cu[1],e:E+.2,cabeza:7},ent],
  ...(TRA?[[PEGA+TRA,{pala:k.pe.map((v,i)=>v+(k.sig[i]-v)*.07),bg:k.cu[1]+1.2,x:.12,cabeza:8},io]]:[]),
  [SIG,{pala:fin,m:pa?.9:1,x:fa?.7:pa?-.5:.35,g:fa?8:pa?-3:4,bg:fa?k.cu[2]+7:pa?-6:k.cu[2],by:fa?.3:0,cabeza:fa?18:pa?-6:13},sal],
  [BAJA,{pala:fin.map((v,i)=>v*.94),m:pa?.88:1}],[CASA-190,{pala:BAJ,m:.13,x:0,g:0,bg:3,bx:0,by:0,e:1.04,cabeza:10}]],ex);
 // lo mandaron de regreso sin pegar: de donde esté se mete a su carta
 const Q=poses(C,CASA,[[BAJA,{pala:GUA,m:m0,by:-.5,bg:-5,e:E,cabeza:-8}],[CASA-190,{pala:BAJ,m:m0*.13,bg:3,by:0,e:1.04,cabeza:10}]]),W=()=>C.sin?Q:P,Z={frente:t=>deFr(t)?[0]:NADA,cuerpo:t=>deFr(t)?NADA:[0],cabeza:t=>deFr(t)?NADA:W().Z.cabeza(t)};
 const brazo=(A,B,M,n)=>t=>{if(deFr(t))return NADA;const p=W().Z.pala(t),[x,y]=gi(p[0],M[0]-VP.P[0],M[1]-VP.P[1]);return [codo(A,B,M,[VP.P[0]+p[1]+x,VP.P[1]+p[2]+y],1)[n]]};
 Z.pala=t=>deFr(t)?NADA:W().Z.pala(t);Z['manga-c']=brazo(VP.S,VP.E,VP.M,0);Z['ante-c']=brazo(VP.S,VP.E,VP.M,1);Z['manga-l']=brazo(VP.s,VP.e,VP.m,0);Z['ante-l']=brazo(VP.s,VP.e,VP.m,1);
 return {VE,PEGA,CASA,BAJA,arriba:1,alto:ALTO,ya:ALTO-150,sale:1e9,orden:C.f.pz.map(p=>p[0]),K:t=>W().K(t),B:t=>W().B(t),Z,propio:1,
  toca:fa?{p:'pala',pt:VP.F2,t:SIG,a:[-s*1.1,H*.5+.1]}:{p:'pala',pt:VP.F,t:PEGA,a:[-s*.2,k.salta?-H*.34:-.6]},   // si falla, el otro se hace para atrás y la pala se entierra a sus pies
  sones:[[ECHA+k.cae*.35,'g-aire',k.ton,1],...(o.mudo||mo!=='si'?[]:[[PEGA-4,o.son||'arma-hacha',1,1],[PEGA+6,'g-hueso',1.08,.7]]),...(fa?[[SIG-12,'g-cuerpo',1.15,.9]]:[])],
  eco:{p:'pala',de:ECHA+20,a:SIG-20,ms:[14,28,44],op:[.40,.25,.13]},
  monta:S=>{C.l=lienzo(S,C,92);C.l.g=U*.16;C.po=polvo(S,C,{n:fa?7:4,w:2.6,v:.9,op:.6});if(fa)C.te=terrones(S,C,14);if(mo==='si'&&!o.mudo)C.es=estallido(S,C)},
  extra:t=>{const l=C.l;l.nuevo();if(C.sin){C.po(0,0,-1);if(C.es)C.es(0,0,-1);return}const F=u=>[C.abs('pala',VP.F2,u),C.abs('pala',VP.F1,u)];if(t>ECHA+30&&t<SIG+40)estela(l,u=>F(Math.max(ECHA+20,Math.min(u,PEGA+2))),Math.min(t,PEGA+Math.max(0,t-PEGA)*.5),78);
   const c=C.pp||(C.pp=C.abs('pala',VP.F,PEGA)),u=t-PEGA;if(C.es)C.es(c[0],c[1],u,6.6);
   if(mo==='si'&&!o.mudo)chispas(l,C,c[0],c[1],u,{n:8,du:260,v:1.6,g0:20,c:['#fff0c4','#ffd27a','#e8dcc0']});if(pa)chispas(l,C,c[0],c[1],u,{n:18,du:360,v:1.9,g0:40,c:['#fffaf0','#ffe28a','#ffb84d']});
   const f=C.pf||(C.pf=fa?C.abs('pala',VP.F2,SIG):[C.T[0]?C.T[0].x:c[0],C.T[0]?C.T[0].t+C.T[0].h:c[1]]);C.po(f[0],f[1],fa?t-SIG+30:mo==='si'?u-20:-1);if(fa){C.punta=f;C.te(t-SIG+14);if(!C.hh&&t>=PEGA-70){C.hh=1;if(C.T[0])mueve(C.T[0],C,esquiva(C,PEGA-70,1.1),PEGA-70,PEGA+480)}}}}},
// ---- Grimaldo con la bayoneta (v0.99.208): sale apuntándole con ella, se hace para atrás, se la mete hasta adentro y la saca de un jalón. pica = su golpe de siempre · cala = «Bayoneta calada», con más vuelo
nuestraEstocada(C){const {s,o,U,mo}=C,w=ARMA[C.f.n],cala=o.tipo==='cala',si=mo==='si',fa=mo==='falla',pa=mo==='para',ya=!!o.ya,VE=130,ALZA=310,ALTO=480,ECHA=ALTO+(cala?215:125),PEGA=ECHA+(cala?86:74),QUE=PEGA+(si?cala?190:120:fa?90:70),SACA=QUE+105,BAJA=SACA+30,CASA=BAJA+500,E=1.8,GB=-19.8,deFr=t=>!ya&&t<VE||t>=CASA-190,vi=()=>C.tv?sen(C.tv*.0031)*Math.min(1,C.tv/500):0;
 const AP=ya?[[0,1]]:[[0,0],[VE+20,0],[ALTO-20,1,sal]],ap=t=>t>BAJA?1-entre(t,BAJA,CASA-190):pista(AP,t),BA=ya?[[0,0]]:[[0,38],[VE,38],[ALZA,20,sal],[ALTO-30,0,sal]],BF=[[BAJA,0],[CASA-190,34]];
 // M cuánto se avienta · DD qué tan atrás de donde pega · LL cuánto estira los brazos · GG cuánto se inclina · HH cuánto le entró
 const M=[[ALTO,0],[ECHA,1,io],[BAJA,1],[CASA,0]],DD=[[0,0],[ALTO,1.3,sal],[ECHA,cala?5.6:3.8,io],[PEGA,0,ent],[QUE,si?-.25:.2],[SACA,cala?3.6:2.6,sal],[CASA-190,0]],LL=[[0,0],[ALTO,-12],[ECHA,-46,sal],[PEGA,34,ent],[QUE,36],[SACA,-40,sal],[CASA-190,0]],GG=[[0,0],[ALTO,-1],[ECHA,cala?-10:-6,sal],[PEGA,cala?11:8,ent],[QUE,cala?12:9],[SACA,-5,sal],[CASA-190,0]],HH=si?[[PEGA-24,0],[PEGA,1],[QUE,1],[QUE+55,0]]:[[0,0]],
  ES=ya?[[0,E],[ECHA,E+.05],[PEGA,E+.2,ent],[BAJA,E+.05],[CASA-190,1.04]]:[[0,1],[VE,1.03,sal],[ALTO-60,E,reb],[ECHA,E+.05],[PEGA,E+.2,ent],[BAJA,E+.05],[CASA-190,1.04]],GY=ya?[[0,-.5],[BAJA,-.5],[CASA-190,0]]:[[0,0],[VE,0],[ALTO-60,-.5,sal],[BAJA,-.5],[CASA-190,0]];
 // C.sin: lo mandaron de regreso sin pegar: de donde esté se mete a su carta
 const no=()=>C.sin,fu=t=>1-entre(t,BAJA,CASA-190),m=t=>no()?0:pista(M,t),d=t=>no()?1.3*fu(t):pista(DD,t),l=t=>no()?-12*fu(t):pista(LL,t),g=t=>no()?0:pista(GG,t),h=t=>no()?0:pista(HH,t),re=t=>pa&&!no()?pista([[PEGA,0],[PEGA+45,1,sal],[SACA,.35],[BAJA,0]],t):0,
  ga=t=>(C.ga||0)*ap(t)-g(t)+pista(BA,t)+(t>BAJA?pista(BF,t):0)-17*re(t)+vi()*.7;
 C.gb=C.ga=0;C.ux=s;C.uy=0;
 C.dirige=()=>{for(let i=0;i<10;i++){const a=C.pos('brazos',w.EJ,ALTO),b=C.pos('brazos',w.MU,ALTO),k=C.q.K(ALTO),x=C.dx*U-b[0]-k[0]*U,y=(C.dy-.4)*U-b[1]-k[1]*U,e=(Math.atan2(y,x)-Math.atan2(b[1]-a[1],b[0]-a[0]))*GR,v=C.fl*((e+540)%360-180)*.8;C.gb=Math.max(w.rb[0],Math.min(w.rb[1],C.gb+v*.42));C.ga=Math.max(w.ra[0],Math.min(w.ra[1],C.ga+v*.58))}
  const a=C.pos('brazos',w.EJ,PEGA),b=C.pos('brazos',w.MU,PEGA),n=Math.hypot(b[0]-a[0],b[1]-a[1])||1;C.ux=(b[0]-a[0])/n;C.uy=(b[1]-a[1])/n};
 return {VE,PEGA,CASA,BAJA,arriba:1,alto:ALTO,ya:ALTO-150,sale:1e9,orden:C.f.pz.map(p=>p[0]),propio:1,
  K:t=>[C.mx*m(t)-C.ux*d(t),C.my*m(t)-C.uy*d(t),s*g(t)*.35],B:t=>[C.fl*Math.max(0,-C.gb)*.055*ap(t),pista(GY,t)+vi()*.05,C.fl*(C.gb*ap(t)+g(t)),pista(ES,t)],
  Z:{frente:t=>deFr(t)?[0]:NADA,cuerpo:t=>deFr(t)?NADA:[0],cabeza:t=>deFr(t)?NADA:[ga(t)*.5+pista(BA,t)*.2+vi()*.35,l(t)*.12,0],
   brazos:t=>{if(deFr(t))return NADA;const a=ga(t),r=(a-18.8)/GR;return [a,cos(r)*l(t),sen(r)*l(t)]},bayoneta:t=>deFr(t)?NADA:[GB,0,0,1-.56*h(t),1]},
  toca:{p:'brazos',pt:si?w.BE:w.BA,t:PEGA,a:[-s*.1,-.4]},
  sones:[[ECHA+6,'arma-bayoneta',cala?.94:1,.9],...(o.mudo||!si?[]:[[PEGA,'z-carne',1,.9]])],
  eco:{p:'brazos',de:ECHA+20,a:PEGA+30,ms:[14,28],op:[.30,.15]},
  monta:S=>{C.l=lienzo(S,C,92);if(si&&!o.mudo)C.es=estallido(S,C)},
  extra:t=>{const n=C.l;n.nuevo();if(no()){if(C.es)C.es(0,0,-1);return}const c=C.pp||(C.pp=C.abs('brazos',si?w.BE:w.BA,PEGA)),u=t-PEGA;if(C.es)C.es(c[0],c[1],u,4.2);
   if(pa)chispas(n,C,c[0],c[1],u,{n:18,du:360,v:1.9,g0:40,c:['#fffaf0','#ffe28a','#ffb84d']});
   if(fa&&!C.hh&&t>=PEGA-60){C.hh=1;if(C.T[0])mueve(C.T[0],C,esquiva(C,PEGA-60,1.2),PEGA-60,PEGA+470)}}}},
// ---- Miller y Russo a puño (v0.99.218): salen con la Colt en las dos manos, la levantan y la dejan caer con la cacha. PU = la cacha
nuestroPuno(C){const {s,o,U,mo}=C,PU=PUNO[C.f.n],si=mo==='si',fa=mo==='falla',pa=mo==='para',ya=!!o.ya,VE=130,ALZA=310,ALTO=470,ECHA=ALTO+165,PEGA=ECHA+88,QUE=PEGA+(si?58:0),SIG=QUE+(pa?80:96),BAJA=SIG+(si?90:150),CASA=BAJA+500,E=1.85,deFr=t=>!ya&&t<VE||t>=CASA-190,vi=()=>C.tv?sen(C.tv*.0031)*Math.min(1,C.tv/500):0;
 const BA=ya?[[0,0]]:[[0,38],[VE,38],[ALZA,14,sal],[ALTO-30,0,sal]],BF=[[BAJA,0],[CASA-190,34]];
 // M cuánto se avienta hacia él · RB cuánto giran los brazos · GG cuánto se inclina
 const M=[[ALTO,0],[ECHA,.1,io],[PEGA,1,ent],[SIG,1],[CASA-190,0]],RB=[[0,0],[ALTO,-16,sal],[ECHA,-63,sal],[PEGA,15,ent],[QUE,17],[SIG,si?31:pa?-30:50,sal],[BAJA,si?24:pa?-18:38],[CASA-190,0]],GG=[[0,0],[ALTO,-3],[ECHA,-12,sal],[PEGA,14,ent],[QUE,15],[SIG,si?18:pa?-4:25,sal],[BAJA,si?12:fa?17:0],[CASA-190,0]],
  ES=ya?[[0,E],[ECHA,E+.04],[PEGA,E+.22,ent],[BAJA,E+.04],[CASA-190,1.04]]:[[0,1],[VE,1.03,sal],[ALTO-60,E,reb],[ECHA,E+.04],[PEGA,E+.22,ent],[BAJA,E+.04],[CASA-190,1.04]],GY=ya?[[0,-.5],[BAJA,-.5],[CASA-190,0]]:[[0,0],[VE,0],[ALTO-60,-.5,sal],[ECHA,-.9,sal],[PEGA,-.1,ent],[BAJA,-.4],[CASA-190,0]];
 // C.sin: lo mandaron de regreso sin pegar: de donde esté se mete a su carta
 const no=()=>C.sin,fu=t=>1-entre(t,BAJA,CASA-190),m=t=>no()?0:pista(M,t),g=t=>no()?0:pista(GG,t),b=t=>(no()?-16*fu(t):pista(RB,t))+pista(BA,t)+(t>BAJA?pista(BF,t):0)+vi()*.8,
  // la antena de Miller: se va para atrás al tomar vuelo y se azota al pegar
  ant=t=>[[VE,ya?0:9],[ECHA,-9],[PEGA,15],[SIG,-7]].reduce((a,[e,k])=>{const u=t-e;return u<=0?a:a+k*Math.exp(-u/240)*sen(u*.034)},0);
 return {VE,PEGA,CASA,BAJA,arriba:1,alto:ALTO,ya:ALTO-150,sale:1e9,orden:C.f.pz.map(p=>p[0]),propio:1,
  K:t=>[C.mx*m(t),C.my*m(t),s*g(t)*.35],B:t=>[0,pista(GY,t)+vi()*.05,C.fl*g(t),pista(ES,t)],
  Z:{frente:t=>deFr(t)?[0]:NADA,cuerpo:t=>deFr(t)?NADA:[0],cabeza:t=>deFr(t)?NADA:[b(t)*.16+vi()*.35],brazos:t=>deFr(t)?NADA:[b(t)],corredera:t=>deFr(t)?NADA:[0],...(C.f.n==='miller'?{antena:t=>deFr(t)?NADA:[ant(t)+vi()*.6],antena2:t=>deFr(t)?NADA:[ant(t-26)*1.5+vi()*.9]}:null)},
  toca:{p:'brazos',pt:PU,t:PEGA,a:[-s*.25,-.9]},
  sones:[[ECHA+24,'g-aire',1.18,.9],...(o.mudo||!si?[]:[[PEGA-4,'g-golpe',1,1],[PEGA+8,'g-hueso',1.15,.55]])],
  eco:{p:'brazos',de:ECHA+18,a:SIG-16,ms:[14,28,42],op:[.34,.2,.1]},
  monta:S=>{C.l=lienzo(S,C,92);C.l.g=U*.16;if(si&&!o.mudo)C.es=estallido(S,C)},
  extra:t=>{const l=C.l;l.nuevo();if(no()){if(C.es)C.es(0,0,-1);return}const c=C.pp||(C.pp=C.abs('brazos',PU,PEGA)),u=t-PEGA;if(C.es)C.es(c[0],c[1],u,5.4);
   if(si&&!o.mudo)chispas(l,C,c[0],c[1],u,{n:6,du:240,v:1.5,g0:20,c:['#fff0c4','#ffd27a','#e8dcc0']});if(pa)chispas(l,C,c[0],c[1],u,{n:18,du:360,v:1.9,g0:40,c:['#fffaf0','#ffe28a','#ffb84d']});
   if(fa&&!C.hh&&t>=PEGA-60){C.hh=1;if(C.T[0])mueve(C.T[0],C,esquiva(C,PEGA-60,1.2),PEGA-60,PEGA+470)}}}}
};
// el otro se hace a un lado
const esquiva=(C,a,k)=>x=>{const z=sal(entre(x,a,a+110))*(1-io(entre(x,a+260,a+530)));return {transform:`translate(${C.s*k*z*C.U}px,${-1.3*z*C.U}px) rotate(${C.s*4*z}deg) scale(${1-.035*z})`}};
const F=(n,ci,ca,pz,co,ex,mas)=>Object.assign({n,ci,mira:1,ca,pz,co,ex:ex||[],cj:CAJAS[n],vuelta:1,ve:[.027,.021,.946,.67]},mas);
DSALTO.apunta({
'h-fusilero.jpg':F('sanchez',[285,540],[338,262],[['frente'],['cabeza',[338,262]],['cuerpo',null,'',1],['bayoneta',[802,135],'brazos'],['brazos',[346,372]]],{bala:'nuestroTiro',filo:'nuestraEstocada'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp'],{nada:['bayoneta']}),
's-radio.jpg':F('miller',[300,545],[352,250],[['frente'],['antena2',[194.5,162],'antena'],['antena',[199,284]],['cabeza',[352,250]],['cuerpo',null,'',1],['brazos',[404,362]],['corredera',null,'brazos']],{bala:'nuestroTiro'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp']),
's-radio.jpg#puno':F('miller',[300,545],[352,250],[['frente'],['antena2',[194.5,162],'antena'],['antena',[199,284]],['cabeza',[352,250]],['cuerpo',null,'',1],['brazos',[404,362]],['corredera',null,'brazos']],{filo:'nuestroPuno'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp']),
'h-medico.jpg':F('russo',[285,545],[334,268],[['frente'],['cabeza',[334,268]],['cuerpo',null,'',1],['brazos',[374,392]],['corredera',null,'brazos']],{bala:'nuestroTiro'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp']),
'h-medico.jpg#puno':F('russo',[285,545],[334,268],[['frente'],['cabeza',[334,268]],['cuerpo',null,'',1],['brazos',[374,392]],['corredera',null,'brazos']],{filo:'nuestroPuno'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp']),
'ret/s-zapador-h3.jpg':F('viejo',[285,545],[334,268],[['frente'],['cabeza',[334,268]],['cuerpo',null,'',1],['brazos',[358,392]],['corredera',null,'brazos']],{bala:'nuestroTiro'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp','fx/fx-golpe-expl.webp']),
'ret/s-zapador-h3.jpg#pala':F('viejopala',[285,545],[334,268],[['frente'],['ante-l',VP.e,'manga-l'],['manga-l',VP.s],['cabeza',[334,268]],['cuerpo',null,'',1],['ante-c',VP.E,'manga-c'],['pala',VP.P],['manga-c',VP.S]],{filo:'nuestraPala'},['polvo','fx/fx-golpe-expl.webp'],{de:'viejo'})
},CO);
DSALTO._.ARMA=ARMA;DSALTO._.PALAS=PALAS;
})();
