// COMBATE CON DADOS · los nuestros se asoman de su carta y disparan (v0.99.199, Raúl, 28-dic 17:28: «si lo calamos con sachesz»). Van dibujados DE ESPALDAS, viendo para donde ven ellos: hacia los muertos.
// La primera imagen la hizo él (29-dic): Grimaldo de espaldas, apuntando. Se parte en cabeza, cuerpo y brazos-con-fusil: /home/claude/blender/recorte/soldados.py y frente.py. El motor es dados-salto.js.
// Lo usa dados.js con apuntaU / tiraU / bajaU: sale y apunta mientras caen los dados, dispara cuando le toca y regresa. Todo en ms a velocidad normal y en U (ancho de su carta / 7).
(()=>{if(typeof DSALTO==='undefined'||!DSALTO._.poses)return;
const {cl,L,sal,ent,io,reb,pista,gi,LIM,GR,suelta,entre,clava,chispas}=DSALTO._;
const PI=Math.PI,sen=Math.sin,cos=Math.cos,abs=Math.abs,NADA=[0,0,0,.001,.001];
const CAJAS={"sanchez":{"brazos":[296.0,98.67,523.33,430.0],"cabeza":[260.67,62.67,236.67,256.0],"cuerpo":[34.0,216.67,370.67,443.33],"frente":[28,39,752,621]}};
// de cada quien: MU la punta del cañón · EJ un punto más atrás en la línea del cañón · EX por dónde bota el casquillo · e qué tan grande sale · kb y kc cuánto gira con el cuerpo y cuánto con los brazos (lo demás del ángulo)
const ARMA={sanchez:{id:'garand',MU:[817,116],EJ:[600,190],EX:[612,176],e:1.9,rb:[-24,10],ra:[-34,18]}};
const CO={
nuestroTiro(C){const {s,o,U}=C,w=ARMA[C.f.n],E=w.e,Ra=o.ra,cad=Ra?Ra.cad:0,DU=Ra?(Ra.n-1)*cad:0,VE=130,ALZA=310,ALTO=480,PEGA=520,REC=590+DU,CALMA=800+DU,BAJA=860+DU,CASA=1330+DU,ya=!!o.ya;
 const deFr=t=>!ya&&t<VE||t>=CASA-190;
 // cuánto apunta ya (0-1), cuánto lo empujó el tiro (0-1) y la respiración mientras espera
 const ap=t=>ya?pista([[ALTO-150,0],[ALTO-20,1,sal],[BAJA,1],[CASA-190,0]],t):pista([[0,0],[VE+20,0],[ALTO-20,1,sal],[BAJA,1],[CASA-190,0]],t),re=t=>Ra?t<PEGA?0:t<PEGA+DU+cad?.34+.46*(1-((t-PEGA)%cad)/cad):.5*(1-entre(t,PEGA+DU+cad,CALMA)):pista([[0,0],[PEGA+8,0],[REC,1,sal],[CALMA,0]],t),bar=t=>Ra&&DU?entre(t,PEGA,PEGA+DU):0,vi=()=>C.tv?sen(C.tv*.0031)*Math.min(1,C.tv/500):0;
 const ES=ya?[[0,E],[BAJA,E],[CASA-190,1.04]]:[[0,1],[VE,1.03,sal],[ALTO-60,E,reb],[BAJA,E],[CASA-190,1.04]],GY=ya?[[0,-.5],[BAJA,-.5],[CASA-190,0]]:[[0,0],[VE,0],[ALTO-60,-.5,sal],[BAJA,-.5],[CASA-190,0]];
 // el fusil sube desde abajo y llega a la cara
 const BA=ya?[[0,0]]:[[0,38],[VE,38],[ALZA,20,sal],[ALTO-30,0,sal]],BF=[[BAJA,0],[CASA-190,34]];
 C.gb=0;C.ga=0;C.gb2=null;C.ga2=null;const d0=o.gr0||[0,0],de2=(t,a,b,to)=>b==null?a:C.tc==null?L(a,b,bar(t)):t<C.tc?L(a,to,entre(t,PEGA,C.tc)):L(to,b,entre(t,C.tc,PEGA+DU)),gB=t=>de2(t,C.gb,C.gb2,w.rb[0]),gA=t=>de2(t,C.ga,C.ga2,w.ra[0]),gira=t=>C.fz?C.fz:C.tc==null||t<C.tc-50||t>CASA-190?1:t>C.tc+50?-1:cos(PI*(t-C.tc+50)/100),fl=t=>C.fl*(gira(t)<0?-1:1),gb=t=>L(ya?d0[0]:0,gB(t),ap(t))*(t>BAJA?ap(t):1),ga=t=>L(ya?d0[1]:0,gA(t),ap(t))*(t>BAJA?ap(t):1);
 // el cañón le apunta a su blanco: el cuerpo se echa para atrás una parte y los brazos ponen lo demás
 C.dirige=()=>{const uno=(dx,dy)=>{for(let i=0;i<10;i++){const FL=C.fl*(C.fz||1);const T=ALTO,a=C.pos('brazos',w.EJ,T),b=C.pos('brazos',w.MU,T),k=C.q.K(T),x=dx*U-b[0]-k[0]*U,y=(dy-.6)*U-b[1]-k[1]*U,d=(Math.atan2(y,x)-Math.atan2(b[1]-a[1],b[0]-a[0]))*GR,g=FL*((d+540)%360-180)*.8;C.gb=Math.max(w.rb[0],Math.min(w.rb[1],C.gb+g*.42));C.ga=Math.max(w.ra[0],Math.min(w.ra[1],C.ga+g*.58))}};C.tc=null;if(Ra&&Ra.a){const r=Ra.a.getBoundingClientRect(),X=(r.left+r.width/2-C.R.left-C.ox)/U,cr=C.dx*X<0&&abs(X)>1;C.fz=cr?-1:1;uno(X,(r.top+r.height/2-C.R.top-C.oy)/U);const g=[C.gb,C.ga];C.gb=C.ga=0;C.fz=1;uno(C.dx,C.dy);[C.gb2,C.ga2]=g;C.tc=cr?PEGA+DU*C.dx/(C.dx-X):null}else{C.fz=1;uno(C.dx,C.dy)}C.fz=0};
 return {VE,PEGA,CASA,BAJA,alto:ALTO,ya:ALTO-150,sale:1e9,boca:['brazos',w.MU],orden:['frente','cabeza','cuerpo','brazos'],
  K:t=>[-s*.22*re(t),.16*re(t),-s*1.3*re(t)],
  gira,B:t=>[-s*.3*re(t)+fl(t)*Math.max(0,-gB(t))*.055*ap(t),pista(GY,t)+.14*re(t)+vi()*.05,fl(t)*(gb(t)-1.5*re(t)),pista(ES,t)],
  Z:{frente:t=>deFr(t)?[0]:NADA,cuerpo:t=>deFr(t)?NADA:[0],
   brazos:t=>deFr(t)?NADA:[ga(t)+pista(BA,t)+(t>BAJA?pista(BF,t):0)-3.6*re(t)+vi()*.7,-13*re(t),6*re(t)],
   cabeza:t=>deFr(t)?NADA:[ga(t)*.62+pista(BA,t)*.3+(t>BAJA?pista(BF,t)*.3:0)-2*re(t)+vi()*.35,-5*re(t),2*re(t)]},
  brillo:t=>Ra?t>=PEGA&&t<PEGA+DU+60?1+.5*(1-((t-PEGA)%cad)/cad):1:t>=PEGA&&t<PEGA+70?1+.75*(1-(t-PEGA)/70):1,
  monta:S=>{C.cs=Ra?Array.from({length:Math.min(Ra.n-1,22)},(_,i)=>({p:suelta(S,C,'casquillo'),v:C.azar(),h:C.azar(),t:PEGA+14+(i+1)*cad})):[];C.ca=suelta(S,C,'casquillo');C.ce=C.azar();C.fg=suelta(S,C,'fx/fx-flash.webp');C.hu=[0,1,2].map(()=>suelta(S,C,'fx/fx-humo.webp'))},
  // el casquillo bota de la recámara, da vueltas y cae
  // el fogonazo va pegado a la boca del cañón aunque el fusil patee, y el humo se queda flotando ahí
  extra:t=>{C.cs.forEach(q=>{const u=(t-q.t)/620;if(u<=0||u>=1||C.o.sin)return q.p(0,0,0,0,0);const [x,y]=C.abs('brazos',w.EX,q.t),z=u*.62;q.p(x-fl(q.t)*U*(1.4+3.4*q.v)*z*3.4,y-U*(9+6*q.h)*z+U*17*z*z,U*1.2,fl(q.t)*(-60-u*(700+500*q.v)),1-entre(u,.8,1))});const f=Ra&&t>=PEGA&&t<PEGA+DU+cad?((t-PEGA)%cad)/Math.max(70,cad):(t-PEGA)/105;if(f>=0&&f<1&&!C.o.sin){const p=C.abs('brazos',w.MU,t),q=C.abs('brazos',w.EJ,t),d=Math.hypot(p[0]-q[0],p[1]-q[1])||1,g=U*(f<.35?4.4:5)*(.75+.35*f);C.fg(p[0]+(p[0]-q[0])/d*g*.2,p[1]+(p[1]-q[1])/d*g*.2,g,Math.atan2(p[1]-q[1],p[0]-q[0])*GR+f*14,f<.55?1:1-(f-.55)/.45)}else C.fg(0,0,0,0,0);
   C.hu.forEach((h,i)=>{const z=(t-PEGA-30-i*45)/760;if(z<=0||z>=1)return h(0,0,0,0,0);const p=C.abs('brazos',w.MU,PEGA+30+i*45);h(p[0]+C.fl*U*(.5+.6*i)*z,p[1]-U*(1.1+1.4*i)*z,U*(1.5+2.3*sal(z)),z*40*(i%2?1:-1),.5*Math.min(1,z*8)*(1-entre(z,.25,1)))});
   const u=(t-PEGA-14)/620;if(u<=0||u>=1||C.o.sin)return C.ca(0,0,0,0,0);const [x,y]=C.abs('brazos',w.EX,PEGA),z=u*.62;C.ca(x-C.fl*U*(1.2+1.6*C.ce)*z*3.2,y-U*(9.5+2*C.ce)*z+U*17*z*z,U*.62,C.fl*(-60-u*980),1-entre(u,.8,1))}}}};
const F=(n,ci,ca,pz,co,ex,mas)=>Object.assign({n,ci,mira:1,ca,pz,co,ex:ex||[],cj:CAJAS[n],vuelta:1,ve:[.027,.021,.946,.67]},mas);
DSALTO.apunta({
'h-fusilero.jpg':F('sanchez',[285,540],[338,262],[['frente'],['cabeza',[338,262]],['cuerpo',null,'',1],['brazos',[346,372]]],{bala:'nuestroTiro'},['casquillo','fx/fx-flash.webp','fx/fx-humo.webp'])
},CO);
DSALTO._.ARMA=ARMA;
})();
