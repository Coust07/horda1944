// COMBATE CON DADOS · el enemigo que se sale de su carta para atacar (v0.99.194, idea de Raúl, 28-dic: «que los enemigos se salgan de su carta, la mitad, y golpeen así»).
// Voltea a ver a quién le va a pegar, brinca medio cuerpo fuera del marco, ataca y regresa. Usa el MISMO dibujo de su carta partido en piezas (fx/salto/, las saca /home/claude/blender/recorte/figuras.py).
// v0.99.195 · ya no solo zarpazos: cada enemigo trae su propia coreografía (Raúl, 28-dic 16:05: «con enemigos que no usan las garras, para ver cómo se verían los demás ataques de ellos»). Quien no está en FIG ataca como siempre.
// DSALTO.trae(img) va cargando · DSALTO.listo(img,clase de daño) · DSALTO.golpe({id,carta,blanco,capa,img,tp,vel,modo,zumba}) → {pega,fin,boca,propio}: promesas del golpe y del regreso;
// v0.99.196 · los mini jefes viven en dados-salto-jefes.js: se apuntan en FIG y CO con DSALTO.apunta. Para ellos: blancos (varios a la vez), suena(nombre,tono,volumen) y tp 'cura' (sobre sí mismo).
//   modo: 'si', 'falla' o 'para' · zumba() se llama cuando sale el golpe (el sonido) · boca() de dónde sale la bala, en la pantalla · propio: ya trae su marca sobre el blanco
const DSALTO=(()=>{
const DIR='fx/salto/',W=880,H=660;
// n archivo · ci cintura (de ahí se dobla) · mira para dónde ve el dibujo (1 derecha, -1 izquierda; 0 de frente: no se voltea) · pz piezas de atrás para adelante: [nombre, articulación, de quién cuelga, 1 = se corta con la orilla de abajo de su ventana]
// cj caja de cada pieza [x,y,ancho,alto] si el archivo viene recortado · fija lo que se le encima y se queda en su carta cuando sale · fo2 otro fondo · co qué hace según la clase de daño del ataque · ex dibujos aparte que usa su ataque · luz cuánto se aclara al salir (las muy oscuras se perdían en el campo)
const FIG={
'z-corredor.jpg':{n:'corredor',ci:[430,330],mira:0,ca:[498,188],pz:[['cuerpo',null,'',1],['brazo-d',[560,225]],['brazo-i',[372,176]],['cabeza',[498,188]]],co:{'*':'zarpa'}},
'z-perro.jpg':{n:'perro',ci:[230,330],mira:1,pz:[['pata-l',[588,412]],['cuerpo',null,'',1],['pata-n',[440,418]],['boca',[560,262],'cabeza'],['mandibula',[604,292],'cabeza'],['cabeza',[560,262]]],co:{mordida:'muerde'}},
'z-enterrador.png':{n:'enterrador',ci:[400,345],mira:-1,luz:.3,pz:[['cuerpo',null,'',1],['hombro',[346,205]],['brazo',[303,268],'hombro'],['cabeza',[404,188]]],co:{filo:'palazo'}},
'z-francotirador.png':{n:'francotirador',ci:[545,300],mira:-1,luz:.18,pz:[['cuerpo',null,'',1],['fusil']],co:{bala:'dispara',expl:'dispara'}},
'z-corneta.jpg':{n:'corneta',ci:[545,310],mira:-1,luz:.22,ex:['onda'],pz:[['brazo-l',[618,206]],['cuerpo',null,'',1],['brazo',[572,154]],['cabeza',[572,154]]],co:{trueno:'toca'}},
'z-gaseado.jpg':{n:'gaseado',ci:[430,400],mira:0,ca:[384,214],ex:['acido-chorro','acido-gotita-1','acido-gotita-2','acido-mancha-1','acido-mancha-2','acido-vapor'],pz:[['cuerpo',null,'',1],['brazo-i',[326,268]],['brazo-d',[548,246]],['cabeza',[384,214]]],co:{'ácido':'escupe',veneno:'escupe'}}};
const IM={},ACT={},quieto=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}};
let reloj=()=>performance.now();
const src=(f,p)=>p.startsWith('x:')?(p.includes('/')?p.slice(2):DIR+p.slice(2)+'.webp'):DIR+f.n+'-'+p+'.webp',cual=(f,tp)=>f.co[tp]||(tp==='cura'?null:f.co['*']);
function trae(img){const f=FIG[img];if(!f)return null;if(!IM[f.n]){const m=IM[f.n]={ok:0};m.p=Promise.all(['sombra','fondo',...(f.fo2?['fondo2']:[]),...(f.fija?[f.fija]:[]),...f.pz.map(p=>p[0]),...(f.ex||[]).map(x=>'x:'+x)].map(p=>new Promise((si,no)=>{const i=new Image();i.onload=()=>i.decode?i.decode().then(si,si):si();i.onerror=no;i.src=src(f,p);m[p]=i}))).then(()=>{m.ok=1},()=>{delete IM[f.n]})}return IM[f.n].p}
const listo=(img,tp)=>{const f=FIG[img];if(!f||quieto()||(tp&&!cual(f,tp)))return false;if(!IM[f.n]||!IM[f.n].ok){trae(img);return false}return true};
// ---------- curvas ----------
const cl=t=>Math.max(0,Math.min(1,t)),L=(a,b,t)=>a+(b-a)*t,sal=t=>1-Math.pow(1-t,3),ent=t=>t*t*t,io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,reb=t=>1+2.70158*Math.pow(t-1,3)+1.70158*Math.pow(t-1,2),lin=t=>t;
const pista=(T,t)=>{if(t<=T[0][0])return T[0][1];for(let i=1;i<T.length;i++)if(t<=T[i][0])return L(T[i-1][1],T[i][1],(T[i][2]||io)(cl((t-T[i-1][0])/(T[i][0]-T[i-1][0]))));return T[T.length-1][1]};
const gi=(g,x,y)=>{const a=g*Math.PI/180;return [x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]},LIM=(v,m)=>Math.max(-m,Math.min(m,v)),GR=180/Math.PI;
const RAPIDO=v=>v<=1?1:v<=2?1.4:1.8;                    // en RÁPIDO corre más, pero no al doble: se tiene que alcanzar a ver
// giro de una pieza sobre su articulación, en medidas del dibujo: [giro, corre x, corre y, ancho, alto]
const afin=(p,z)=>{const [r,dx,dy,sx,sy]=z,a=(r||0)*Math.PI/180,X=sx==null?1:sx,Y=sy==null?1:sy,A=Math.cos(a)*X,B=Math.sin(a)*X,C=-Math.sin(a)*Y,E=Math.cos(a)*Y,[px,py]=p||[0,0];return [A,B,C,E,px+(dx||0)-A*px-C*py,py+(dy||0)-B*px-E*py]};
const por=(P,Q)=>[P[0]*Q[0]+P[2]*Q[1],P[1]*Q[0]+P[3]*Q[1],P[0]*Q[2]+P[2]*Q[3],P[1]*Q[2]+P[3]*Q[3],P[0]*Q[4]+P[2]*Q[5]+P[4],P[1]*Q[4]+P[3]*Q[5]+P[5]],apl=(M,x,y)=>[M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]],UNO=[1,0,0,1,0,0];
const NS='http://www.w3.org/2000/svg',svg=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
// ================= LAS COREOGRAFÍAS =================
// Reciben C (de qué lado queda el blanco s, qué tan lejos dx dy en anchos de carta/7, etc.) y dicen, en cada momento t (ms a velocidad normal):
//   K(t) la carta: [x,y,giro] · B(t) el cuerpo: [x,y,giro,tamaño] · Z[pieza](t) la pieza: [giro,x,y,ancho,alto] en el sentido del dibujo · C.mx,C.my cuánto se avienta la carta para que «toca» le caiga justo al blanco
//   VE voltea a ver · PEGA el golpe · CASA de regreso · sale cuándo suena · eco la estela de una pieza · monta(S)/extra(t) lo que se dibuja aparte · propio = ya trae su marca
const CO={
// ---------- zarpazo (Corredor) ----------
zarpa(C){const {s,dx,dy,U,k,mo,f,P0}=C,VE=240,ALTO=470,PEGA=570,SUELTA=730,CASA=1230,falta=mo==='falla'?1.7:0,tx=dx-s*5.2-s*falta*.6,ty=dy-5.2-falta,pa=mo==='para';     // el brazo alcanza unos 5.2 a su lado y 5.2 para abajo; lo demás lo pone la carta al aventarse
 const TX=[[0,0],[VE,-s*.35,sal],[VE+110,-s*.7,sal],[PEGA-15,tx,ent],[SUELTA,tx+s*(pa?-1.2:.3),sal],[CASA,0]],TY=[[0,0],[VE,-.2,sal],[VE+110,-.55,sal],[PEGA-15,ty,ent],[SUELTA,ty+(pa?-1.3:.4),sal],[CASA,0]],TR=[[0,0],[VE+110,-s*4,sal],[PEGA-15,s*7,ent],[SUELTA,s*(pa?-3:5),sal],[CASA,0]],
  ES=[[0,1],[VE,1.035,sal],[ALTO,2.15,reb],[PEGA,2.75,ent],[SUELTA,pa?2.45:2.8,sal],[CASA-70,1]],GX=[[0,0],[VE,0],[ALTO,-s*.4,sal],[PEGA,s*3.1,ent],[SUELTA,s*(pa?1.6:3.3),sal],[CASA-70,0]],GY=[[0,0],[VE,0],[ALTO,-1.2,sal],[PEGA,1,ent],[SUELTA,pa?-.6:1.25,sal],[CASA-70,0]],
  Gr=[[0,0],[VE,-s*4,sal],[ALTO,-s*15,sal],[PEGA,s*34,ent],[SUELTA,s*(pa?6:38),sal],[CASA-70,0]],BR=s<0?[[0,0],[VE,14,sal],[ALTO-10,98,sal],[ALTO+20,100],[PEGA+5,-4,ent],[SUELTA,pa?66:-20,sal],[CASA-110,0]]:[[0,0],[VE,-12,sal],[ALTO-10,-118,sal],[ALTO+20,-120],[PEGA+5,-10,ent],[SUELTA,pa?-78:6,sal],[CASA-110,0]],
  B2=[[0,0],[VE,s*4,sal],[ALTO,s*20,sal],[PEGA,-s*22,ent],[SUELTA,-s*28,sal],[CASA-110,0]],
  // la cabeza: primero voltea a ver a quién y ya no lo pierde de vista (la barbilla le apunta a la cara, vaya donde vaya el cuerpo), sin pasarse de lo que da un cuello
  MIRA=[[0,0],[90,0],[VE-20,1,sal],[SUELTA,1],[CASA-60,0]],LC=[[0,17],[ALTO,17],[PEGA,24]],CX=[[0,0],[90,0],[VE-20,s*7,sal],[ALTO,s*5],[PEGA,s*8,ent],[SUELTA,s*9,sal],[CASA-60,0]],CY=[[0,0],[90,0],[VE-20,6,sal],[ALTO,3],[PEGA,11,ent],[SUELTA,12,sal],[CASA-60,0]],CS=[[0,1],[90,1],[VE-20,.945,sal],[ALTO,.955],[PEGA,.97],[SUELTA,.97],[CASA-60,1]],CA=[[0,1],[ALTO,1],[PEGA,.95,ent],[SUELTA,.95],[CASA-60,1]],
  lado=s<0?'brazo-i':'brazo-d',otro=s<0?'brazo-d':'brazo-i';
 return {VE,PEGA,CASA,sale:ALTO-20,propio:1,orden:['cuerpo',otro,lado,'cabeza'],eco:{p:lado,de:ALTO+20,a:PEGA+70},K:t=>[pista(TX,t),pista(TY,t),pista(TR,t)],B:t=>[pista(GX,t),pista(GY,t),pista(Gr,t),pista(ES,t)],
  Z:{[lado]:t=>[pista(BR,t)],[otro]:t=>[pista(B2,t)],cabeza:t=>[C.mira(t,pista(MIRA,t),pista(LC,t),34),pista(CX,t),pista(CY,t),pista(CS,t),pista(CA,t)]},monta:S=>{if(mo==='si')C.garras=garras(S,C)},extra:t=>C.garras&&C.garras(t-PEGA+30)}},
// ---------- mordida (Perro): se agazapa, salta, cierra el hocico y sacude ----------
muerde(C){const {s,mo}=C,fa=mo==='falla',pa=mo==='para',VE=210,AG=400,AIRE=505,PEGA=630,SUELTA=fa?800:960,CASA=fa?1290:1420,va=t=>cl((t-AG)/(PEGA-AG)),jala=t=>mo==='si'&&t>PEGA+20&&t<SUELTA?Math.sin((t-PEGA-20)/(SUELTA-PEGA-20)*Math.PI*4.5)*(1-cl((t-SUELTA+140)/140)*.6):0;
 const e1=t=>{const q=va(t);return q<1?q*q*(1.5-.5*q):t<SUELTA?1:1-io(cl((t-SUELTA)/(CASA-SUELTA)))},TX=[[0,0],[VE,-s*.15,sal],[AG,-s*.75,sal],[PEGA,0,ent],[CASA,0]],TY=[[0,0],[AG,.3,sal],[PEGA,0],[CASA,0]],TR=[[0,0],[AG,-s*3,sal],[AIRE,-s*5,sal],[PEGA,s*7,ent],[SUELTA,s*(pa?-4:6)],[CASA,0]],
  ES=[[0,1],[VE,1.03,sal],[AG,1.16,sal],[AIRE,1.75,sal],[PEGA,2.2,ent],[SUELTA,pa?1.95:2.25,sal],[CASA-80,1]],GX=[[0,0],[AG,-s*.55,sal],[AIRE,s*.3],[PEGA,s*.9,ent],[SUELTA,s*(pa?-.2:1),sal],[CASA-80,0]],GY=[[0,0],[AG,.35,sal],[AIRE,-1.1,sal],[PEGA,-.1,ent],[SUELTA,pa?-1:.05,sal],[CASA-80,0]],Gr=[[0,0],[VE,s*2,sal],[AG,s*7,sal],[AIRE,-s*13,sal],[PEGA,s*20,ent],[SUELTA,s*(pa?-6:22),sal],[CASA-80,0]],
  CB=[[0,0],[80,0],[VE,9,sal],[AG,11],[AIRE,-13,sal],[PEGA-20,-7],[PEGA+30,12,sal],[SUELTA,pa?-14:9],[CASA-60,0]],MD=[[0,0],[VE,-6,sal],[AG,-15,sal],[AIRE,10,sal],[PEGA-25,13],[PEGA+22,fa?-22:-19,ent],[SUELTA-40,fa?-22:pa?6:-17],[SUELTA+70,4,sal],[CASA-60,0]],PN=[[0,0],[AG,9,sal],[AIRE,-52,sal],[PEGA,-40],[SUELTA,-34],[CASA-90,0]],PL=[[0,0],[AG,7,sal],[AIRE,-38,sal],[PEGA,-27],[SUELTA,-22],[CASA-90,0]];
 return {VE,PEGA,CASA,sale:PEGA-60,propio:1,toca:{p:'cabeza',pt:[664,304],t:PEGA+15,a:[-s*.1-(fa?s*.9:0),-1.1-(fa?2.4:0)]},K:t=>{const e=e1(t),j=jala(t);return [pista(TX,t)+C.mx*e+s*j*.28,pista(TY,t)+C.my*e-Math.sin(Math.PI*va(t))*1.5+j*.12,pista(TR,t)]},B:t=>{const j=jala(t);return [pista(GX,t),pista(GY,t),pista(Gr,t)+s*j*3,pista(ES,t)]},
  Z:{cabeza:t=>[pista(CB,t)+jala(t)*9],mandibula:t=>[pista(MD,t)],'pata-n':t=>[pista(PN,t)],'pata-l':t=>[pista(PL,t)]},monta:S=>{if(mo==='si')C.dientes=dientes(S,C)},extra:t=>C.dientes&&C.dientes(t-PEGA,jala(t),SUELTA-PEGA)}},
// ---------- golpe con arma (Enterrador): la levanta por atrás y la deja caer con todo el peso ----------
palazo(C){const {s,mo}=C,VE=220,ALZA=590,PEGA=715,SUELTA=960,CASA=1540,fa=mo==='falla',pa=mo==='para';
 const KX=[[0,0],[VE,-s*.3,sal],[ALZA,-s*1.1,sal],[PEGA,0,ent],[CASA,0]],MT=[[0,0],[ALZA,0],[PEGA,1,ent],[SUELTA,pa?.86:1.02,sal],[CASA,0]],KY=[[0,0],[ALZA,-.9,sal],[PEGA,0,ent],[SUELTA,pa?-1:.15,sal],[CASA,0]],TR=[[0,0],[ALZA,-s*6,sal],[PEGA,s*8,ent],[SUELTA,s*(pa?-3:7),sal],[CASA,0]],
  ES=[[0,1],[VE,1.03,sal],[ALZA,2,reb],[PEGA,2.3,ent],[SUELTA,2.32,sal],[CASA-80,1]],GX=[[0,0],[VE,0],[ALZA,-s*.6,sal],[PEGA,s*2,ent],[SUELTA,s*(pa?.8:2.1),sal],[CASA-80,0]],GY=[[0,0],[VE,0],[ALZA,-1,sal],[PEGA,.9,ent],[SUELTA,pa?-.3:1,sal],[CASA-80,0]],Gr=[[0,0],[VE,-s*3,sal],[ALZA,-s*13,sal],[PEGA,s*22,ent],[SUELTA,s*(pa?4:24),sal],[CASA-80,0]],
  HO=[[0,0],[VE,8,sal],[ALZA,46,sal],[PEGA,4,ent],[SUELTA,pa?30:0,sal],[CASA-120,0]],BR=[[0,0],[VE,-5,sal],[ALZA-40,-28,sal],[ALZA+10,-30],[PEGA+4,-146,ent],[SUELTA,pa?-96:-152,sal],[CASA-120,0]],CB=[[0,0],[80,0],[VE,-9,sal],[ALZA,-4],[PEGA,-8,ent],[SUELTA,-10],[CASA-60,0]];
 return {VE,PEGA,CASA,sale:ALZA-10,eco:{p:'brazo',de:ALZA+25,a:PEGA+60,ms:[20,40],op:[.42,.22]},toca:{p:'brazo',pt:[532,84],t:PEGA+4,a:[-(fa?s*1.3:0),-1-(fa?2.2:0)]},K:t=>{const e=pista(MT,t);return [pista(KX,t)+C.mx*e,pista(KY,t)+C.my*e,pista(TR,t)]},B:t=>[pista(GX,t),pista(GY,t),pista(Gr,t),pista(ES,t)],
  Z:{hombro:t=>[pista(HO,t)],brazo:t=>[pista(BR,t)],cabeza:t=>[pista(CB,t)]},monta:S=>{C.tierra=terrones(S,C,mo==='si'?9:4)},extra:t=>C.tierra&&C.tierra(t-PEGA)}},
// ---------- disparo (Francotirador): se asoma, apunta, brilla la mira y dispara ----------
dispara(C){const {s,mo}=C,VE=210,ASOMA=500,PEGA=900,ENTRA=1290,CASA=1560,MU=[193,551],CU=[404,217];
 const ES=[[0,1],[VE,1.04,sal],[ASOMA,1.9,reb],[PEGA,1.94],[PEGA+45,1.86,sal],[PEGA+230,1.92],[ENTRA,1.92],[CASA-40,1]],GX=[[0,0],[VE,0],[ASOMA,s*.5,sal],[ENTRA,s*.55],[CASA-40,0]],GY=[[0,0],[VE,0],[ASOMA,3.3,sal],[ENTRA,3.35],[CASA-40,0]],KX=[[0,0],[ASOMA,s*.45,sal],[PEGA,s*.45],[PEGA+40,-s*.55,sal],[PEGA+260,s*.2],[CASA,0]],KY=[[0,0],[ASOMA,.15,sal],[PEGA,.15],[PEGA+40,-.25,sal],[PEGA+260,.1],[CASA,0]],PA=[[0,0],[80,0],[VE,.35,sal],[ASOMA+40,.92,sal],[PEGA-170,1],[PEGA,1],[ENTRA,1],[CASA-60,0]],CO_=[[0,0],[PEGA,0],[PEGA+38,1,sal],[PEGA+300,0],[CASA,0]];
 let gr=0;C.dirige=()=>{for(let i=0;i<6;i++){const a=C.pos('fusil',CU,PEGA),b=C.pos('fusil',MU,PEGA),q=C.K(PEGA),x=C.dx*C.U-b[0]-q[0]*C.U,y=(C.dy-.9)*C.U-b[1]-q[1]*C.U,d=(Math.atan2(y,x)-Math.atan2(b[1]-a[1],b[0]-a[0]))*GR;gr=LIM(gr+((d+540)%360-180),42)}};
 return {VE,PEGA,CASA,sale:1e9,boca:['fusil',MU],K:t=>[pista(KX,t),pista(KY,t),0],B:t=>[pista(GX,t),pista(GY,t),gr*pista(PA,t)-s*pista(CO_,t)*4.5,pista(ES,t)],Z:{},monta:S=>{C.brillo=brillo(S,C,'fusil',[343,257])},extra:t=>C.brillo&&C.brillo(t,PEGA-330,PEGA-90)}},
// ---------- toque de corneta: agarra aire, se inclina y le suelta el cornetazo; las ondas viajan hasta el blanco ----------
toca(C){const {s}=C,VE=200,INH=560,SOPLA=690,PEGA=900,FIN=1310,CASA=1800,tr=t=>t>SOPLA&&t<FIN?Math.sin(t*.16)*1.1:0;
 const KX=[[0,0],[INH,-s*.7,sal],[SOPLA,s*1.1,sal],[FIN,s*1.2],[CASA,0]],KY=[[0,0],[INH,-.6,sal],[SOPLA,.7,sal],[FIN,.8],[CASA,0]],TR=[[0,0],[INH,-s*5,sal],[SOPLA,s*7,sal],[FIN,s*7],[CASA,0]],ES=[[0,1],[VE,1.03,sal],[INH,1.95,reb],[SOPLA,2.15,sal],[FIN,2.2],[CASA-80,1]],GX=[[0,0],[VE,0],[INH,-s*.5,sal],[SOPLA,s*1.7,sal],[FIN,s*1.8],[CASA-80,0]],GY=[[0,0],[VE,0],[INH,-.7,sal],[SOPLA,.5,sal],[FIN,.55],[CASA-80,0]],
  Gr=[[0,0],[VE,-s*2,sal],[INH,-s*10,sal],[SOPLA,s*29,sal],[FIN,s*31],[CASA-80,0]],CB=[[0,0],[VE,-6,sal],[INH,5,sal],[SOPLA,-29,sal],[FIN,-31],[CASA-90,0]],BL=[[0,0],[INH,-6,sal],[SOPLA,30,sal],[FIN,32],[CASA-90,0]];
 return {VE,PEGA,CASA,sale:SOPLA-20,K:t=>[pista(KX,t)+tr(t)*.03,pista(KY,t),pista(TR,t)],B:t=>[pista(GX,t),pista(GY,t),pista(Gr,t)+tr(t)*.3,pista(ES,t)],Z:{cabeza:t=>[pista(CB,t)+tr(t)],brazo:t=>[pista(CB,t)+tr(t)],'brazo-l':t=>[pista(BL,t)]},monta:S=>{C.ondas=ondas(S,C,'brazo',[404,70],SOPLA,PEGA-SOPLA,12,42)},extra:t=>C.ondas&&C.ondas(t)}},
// ---------- escupitajo (Gaseado): se hace para atrás, agarra aire y lo echa por el filtro de la máscara ----------
escupe(C){const {s,mo}=C,VE=210,INH=570,ESC=690,PEGA=900,FIN=1040,CASA=1580;
 const KX=[[0,0],[VE,-s*.2,sal],[INH,-s*.8,sal],[ESC,s*1,ent],[FIN,s*1.1],[CASA,0]],KY=[[0,0],[INH,-.7,sal],[ESC,.8,ent],[FIN,.85],[CASA,0]],TR=[[0,0],[INH,-s*5,sal],[ESC,s*8,ent],[FIN,s*7],[CASA,0]],ES=[[0,1],[VE,1.03,sal],[INH,1.8,reb],[ESC,2.15,ent],[FIN,2.18],[CASA-80,1]],GX=[[0,0],[VE,0],[INH,-s*.5,sal],[ESC,s*1.5,ent],[FIN,s*1.6],[CASA-80,0]],GY=[[0,0],[VE,0],[INH,-.9,sal],[ESC,.8,ent],[FIN,.85],[CASA-80,0]],
  Gr=[[0,0],[VE,-s*3,sal],[INH,-s*10,sal],[ESC,s*17,ent],[FIN,s*18],[CASA-80,0]],MI=[[0,0],[80,0],[VE,1,sal],[FIN+120,1],[CASA-60,0]],CY=[[0,0],[VE,4,sal],[INH,-12,sal],[ESC,16,ent],[FIN,12],[CASA-60,0]],CA=[[0,1],[INH,1.03,sal],[ESC,.95,ent],[FIN,.97],[CASA-60,1]],AB=[[0,0],[VE,3,sal],[INH,20,sal],[ESC,-8,ent],[FIN,-6],[CASA-100,0]];
 return {VE,PEGA,CASA,propio:C.o.tp!=='veneno',sale:ESC-30,K:t=>[pista(KX,t),pista(KY,t),pista(TR,t)],B:t=>[pista(GX,t),pista(GY,t),pista(Gr,t),pista(ES,t)],Z:{cabeza:t=>[C.mira(t,pista(MI,t),20,30),0,pista(CY,t),1,pista(CA,t)],'brazo-i':t=>[pista(AB,t)],'brazo-d':t=>[-pista(AB,t)]},monta:S=>{C.chorro=chorro(S,C,'cabeza',[381,272],ESC-10,PEGA-ESC,mo)},extra:t=>C.chorro&&C.chorro(t)}}};
// ================= LO QUE SE DIBUJA APARTE (sobre el campo, en px desde la esquina de la capa) =================
// tres garras gordas en medio y con punta
function garras(S,C){const {v,R,s}=C,X=svg('svg',{class:'salX',viewBox:'0 0 100 128'},S);X.style.cssText=`left:${v.left-R.left-v.width*.18}px;top:${v.top-R.top-v.height*.1}px;width:${v.width*1.36}px;height:${v.height*1.2}px${s>0?';transform:scaleX(-1)':''}`;
 const Q=[[12,10,40,64,52,116,9],[34,2,60,56,72,112,11],[58,4,80,48,88,96,8]].map(([x0,y0,x1,y1,x2,y2,g])=>svg('path',{d:`M${x0} ${y0}Q${x1+g*.5} ${y1-g*.4} ${x2} ${y2}Q${x1-g*.55} ${y1+g*.45} ${x0} ${y0}Z`},X));
 return t=>{const z=cl(t/70);X.style.opacity=t>0?1-cl((t-250)/330):0;Q.forEach((p,i)=>{const r=cl(z*1.5-i*.22);p.style.transform=`scale(${r})`;p.style.opacity=r>0?1:0})}}
// la mordida: dos hileras de colmillos que se cierran sobre el blanco y, cuando lo suelta, los agujeros
function dientes(S,C){const {v,R,s}=C,X=svg('svg',{class:'salX salM',viewBox:'-60 -50 120 100'},S),w=v.width*1.12;X.style.cssText=`left:${v.left-R.left+v.width/2-w/2}px;top:${v.top-R.top+v.height*.3-w*.42}px;width:${w}px;height:${w*100/120}px`;
 const G=svg('g',{},X),fila=(n,al,sg)=>{const g=svg('g',{},G);for(let i=0;i<n;i++){const q=(i-(n-1)/2)/((n-1)/2),x=q*42,y=-sg*(1-q*q)*13,h=al[i],a=8.2-Math.abs(q)*1.6;svg('path',{d:`M${x-a} ${y}Q${x-a*.5} ${y+sg*h*.55} ${x+q*3} ${y+sg*h}Q${x+a*.7} ${y+sg*h*.5} ${x+a} ${y}Q${x} ${y-sg*5} ${x-a} ${y}Z`},g)}return g},A=fila(6,[15,24,14,14,24,15],1),B=fila(5,[13,21,12,21,13],-1);
 const M=svg('g',{},X);[[6,-9,[3.4,5.6,3,3,5.6,3.4]],[5,13,[3,5,2.8,5,3]]].forEach(([n,y0,T])=>T.forEach((a,i)=>{const q=(i-(n-1)/2)/((n-1)/2),x=q*30,y=y0-(y0<0?1:-1)*(1-q*q)*6+(y0<0?0:-4),l=a*(1.6+(i*7%5)*.55);svg('path',{class:'salHu',d:`M${x-a} ${y}Q${x-a*.7} ${y-a*1.2} ${x} ${y-a*1.25}Q${x+a*.8} ${y-a*1.1} ${x+a} ${y}Q${x+a*.6} ${y+a} ${x+a*.28} ${y+l}Q${x} ${y+l*1.5} ${x-a*.3} ${y+l}Q${x-a*.7} ${y+a} ${x-a} ${y}Z`},M)}));
 return (t,j,su)=>{const z=t<0?cl((t+85)/85):1,ab=L(34,3,ent(z));A.style.transform=`translate(0,${-ab-7}px)`;B.style.transform=`translate(0,${ab+7}px)`;G.style.transform=`rotate(${s*12}deg)`;G.style.opacity=t<-85?0:t<0?Math.min(1,z*1.6):1-cl((t-15)/70);M.style.transform=`rotate(${s*12+(j||0)*6}deg)`;M.style.opacity=t<30?0:1-cl((t-su-230)/260)}}
// terrones de la pala
function terrones(S,C,n){const X=svg('svg',{class:'salX salM salA',viewBox:`0 0 ${C.R.width} ${C.R.height}`},S),Q=[],r=C.azar,U=C.U;X.style.cssText='left:0;top:0;width:100%;height:100%';
 for(let i=0;i<n;i++){const w=U*(.2+r()*r()*.75),V=6+Math.floor(r()*3);let d='';for(let j=0;j<V;j++){const a=j/V*Math.PI*2+r()*.5,q=w*(.72+r()*.5);d+=(j?'L':'M')+(Math.cos(a)*q).toFixed(1)+' '+(Math.sin(a)*q*.82).toFixed(1)}const a=(-158+136*r())/GR,v=(8+r()*13)*U/1000,e=svg('path',{class:i%3?'salTi':'salTi salTc',d:d+'Z'},X);e.style.strokeWidth=U*.09;Q.push({e,vx:Math.cos(a)*v,vy:Math.sin(a)*v*1.25,g:(r()-.5)*1100,d:r()*25})}
 return t=>{const [x,y]=C.punta||(C.punta=C.abs('brazo',[532,84],C.q.PEGA+4));Q.forEach(q=>{const u=t-q.d,o=u<=0?0:1-cl((u-340)/200);q.e.style.opacity=o;if(o)q.e.setAttribute('transform',`translate(${x+q.vx*u} ${y+q.vy*u+.0000215*U*u*u}) rotate(${q.g*u/1000})`)})}}
// el brillo de la mira
function brillo(S,C,pz,pt){const X=svg('svg',{class:'salX salM salA',viewBox:'-50 -50 100 100'},S),w=C.U*2.9;svg('path',{d:'M0 -48C1 -9 9 -1 48 0C9 1 1 9 0 48C-1 9 -9 1 -48 0C-9 -1 -1 -9 0 -48Z'},X).setAttribute('class','salLu');X.style.width=X.style.height=w+'px';return (t,a,b)=>{const z=cl((t-a)/(b-a));if(z<=0||z>=1){X.style.opacity=0;return}const [x,y]=C.abs(pz,pt,t),e=Math.sin(z*Math.PI);X.style.opacity=1;X.style.left=x-w/2+'px';X.style.top=y-w/2+'px';X.style.transform=`rotate(${z*50}deg) scale(${e})`}}
// una imagen suelta que se mueve por el campo: pon(x,y,ancho,giro,opacidad)
function suelta(S,C,n){const i=C.m['x:'+n].cloneNode(),pr=i.naturalHeight/i.naturalWidth;i.className='salT';S.appendChild(i);return (x,y,w,g,o,al)=>{if(!(o>0)){i.style.opacity=0;return}const h=w*pr*(al||1);i.style.cssText=`opacity:${o};width:${w}px;height:${h}px;transform:translate(${x-w/2}px,${y-h/2}px) rotate(${g||0}deg)`}}
// ondas de sonido: salen de la boca de la corneta una tras otra, crecen y revientan en el blanco, que se cimbra
function ondas(S,C,pz,pt,t0,du,n,cada){const co=document.createElement('div');co.className='salCo';S.appendChild(co);const Q=Array.from({length:n},()=>suelta(S,C,'onda')),B=C.meta(),t1=t0+(n-1)*cada+du,fa=C.mo==='falla',pa=C.mo==='para';let cim=fa||pa?1:0;
 // si falla, pasan de lado; si se la paran, rebotan antes de tocarlo
 if(fa){B[0]+=C.s*C.U*5;B[1]-=C.U*1.2}
 return t=>{if(!cim&&t>=t0+du){cim=1;try{C.o.blanco.animate(Array.from({length:15},(_,i)=>({transform:i===14?'none':`translate(${(i%2?1:-1)*C.U*.16*(1-i/16)}px,${(i%3-1)*C.U*.07}px) rotate(${(i%2?1:-1)*1.1*(1-i/16)}deg)`})),{duration:(n-1)*cada+140})}catch(e){}}
  Q.forEach((p,i)=>{const z=(t-t0-i*cada)/du;if(z<=0||z>=1.12)return p(0,0,0,0,0);const A=C.abs(pz,pt,Math.min(t,t0+i*cada+40)),a=Math.atan2(B[1]-A[1],B[0]-A[0]),e=pa?(z<.74?z:.74-(z-.74)*.55):Math.min(z,1.1)*.98,w=C.U*L(.95,4.7,Math.pow(e,.85)),d=w*.44,fz=pa?.74:fa?.72:.9;p(L(A[0],B[0],e)-Math.cos(a)*d,L(A[1],B[1],e)-Math.sin(a)*d,w,a*GR,z<.08?z/.08:z>fz?1-cl((z-fz)/(1.12-fz)):1)});
  // el cono de aire que empuja
  if(t<=t0||t>=t1)co.style.opacity=0;else{const A=C.abs(pz,pt,t),x=B[0]-A[0],y=B[1]-A[1],h=C.U*7.4,l=Math.hypot(x,y)*Math.min(pa?.76:1,(t-t0)/du);co.style.cssText=`opacity:${cl((t1-t)/150)};width:${l}px;height:${h}px;transform:translate(${A[0]}px,${A[1]-h/2}px) rotate(${Math.atan2(y,x)*GR}deg)`}}}
// el chorro de ácido: una tira de cuadros dibujada como un solo cuerpo de líquido, con su vapor y la mancha en el blanco. Si es veneno (Nube de cloro), solo el vapor
const CHO={W:660,H:190,N:20,x:8,y:106.4,l:620,v:8.6};
function chorro(S,C,pz,pt,t0,du,mo){const r=C.azar,U=C.U,B=C.meta(),fa=mo==='falla',pa=mo==='para',nu=C.o.tp==='veneno';if(fa){B[0]+=C.s*U*3.6;B[1]-=U*1.4}if(pa)B[1]-=U*1.6;
 const Va=Array.from({length:nu?16:7},(_,i)=>({p:suelta(S,C,'acido-vapor'),d:i*(nu?26:34)+r()*20,v:du*(nu?1.5:1.25)*(.85+r()*.4),a:(r()-.5)*U*(nu?4.6:1.6),b:(r()-.5)*U*(nu?3.4:1.2),w:U*(nu?3.4+r()*2.6:1.7+r()*1.6),g:(r()-.5)*160,f:nu?1:.55+r()*.35,o:nu?.6:.42})),
  M=nu?null:suelta(S,C,'acido-mancha-'+(1+Math.floor(r()*2))),mg=(r()-.5)*50,
  Sa=nu?[]:Array.from({length:12},(_,i)=>{const a=r()*Math.PI*2,v=U*(5+r()*8)/1000;return {p:suelta(S,C,'acido-gotita-'+(1+i%2)),vx:Math.cos(a)*v,vy:Math.sin(a)*v-U*.005,w:U*(.35+r()*.6)}});
 let J=null,JI;if(!nu){J=document.createElement('div');J.className='salJ';JI=C.m['x:acido-chorro'].cloneNode();JI.className='';J.appendChild(JI);S.appendChild(J)}
 return t=>{const boca=d=>C.abs(pz,pt,Math.min(t,t0+d)),u=t-t0-du;
  Va.forEach(q=>{const z=(t-t0-q.d)/q.v;if(z<=0||z>=1.5)return q.p(0,0,0,0,0);const A=boca(q.d),e=Math.min(1,sal(cl(z/1.35)))*q.f;q.p(L(A[0],B[0]+q.a,e),L(A[1],B[1]+q.b,e)-U*.7*z,q.w*(.28+.72*Math.min(1,z)),q.g*z,q.o*Math.min(1,z*5)*(1-cl((z-.75)/.75)))});
  if(J){const k=Math.floor((t-t0)/du*CHO.v);if(k<0||k>=CHO.N)J.style.opacity=0;else{const A=boca(du*2),dx=B[0]-A[0],dy=B[1]-A[1],e=Math.hypot(dx,dy)/CHO.l,g=Math.max(e*.9,Math.min(e*1.9,U*4.6/CHO.H));J.style.cssText=`opacity:1;transform-origin:${CHO.x}px ${CHO.y}px;transform:translate(${A[0]-CHO.x}px,${A[1]-CHO.y}px) rotate(${Math.atan2(dy,dx)*GR}deg) scale(${e},${dx<0?-g:g})`;JI.style.transform=`translateY(${-k*CHO.H}px)`}}
  if(M){if(u<=0)M(0,0,0,0,0);else{const e=(.3+.7*reb(cl(u/110)))*(pa?.5:fa?.62:1);M(B[0],B[1]+U*.0011*Math.max(0,u-120),U*6.4*e,mg,1-cl((u-360)/330))}}
  Sa.forEach(q=>{if(u<=0||u>620)return q.p(0,0,0,0,0);q.p(B[0]+q.vx*u,B[1]+q.vy*u+U*.0000215*u*u,q.w,u*.4,1-cl((u-380)/220))})}}
// ================= EL MOTOR =================
function golpe(o){const f=FIG[o.img],m=IM[f.n];if(ACT[o.id])ACT[o.id].corta();
 const P=o.capa,R=P.getBoundingClientRect(),c=o.carta.getBoundingClientRect(),v=o.blanco.getBoundingClientRect(),cw=c.width,ch=c.height,U=cw/7,V=RAPIDO(o.vel||1),mo=o.modo||'si';
 const dx=(v.left+v.width/2-c.left-cw/2)/U,dy=(v.top+v.height/2-c.top-ch/2)/U,s=f.mira&&Math.abs(dx)<1.6?f.mira:dx>.6?1:-1,vira=!!f.mira&&f.mira!==s;
 const S=document.createElement('div');S.className='salC';P.appendChild(S);
 const K=o.carta.cloneNode(true);K.classList.remove('gol','tu','ap','am','v1','no');K.classList.add('salK');K.removeAttribute('data-id');K.removeAttribute('data-dd');K.querySelectorAll('[data-dd]').forEach(e=>e.removeAttribute('data-dd'));S.appendChild(K);
 const oc=o.carta.animate([{opacity:0},{opacity:0}],{duration:60000,fill:'both'});          // la carta de verdad se esconde sin tocar su estilo: pinta() la puede redibujar mientras
 const wi=cw*.92,hi=ch*.58,k=Math.max(hi/H,wi/W),aw=W*k,ah=H*k,ax=(wi-aw)/2,ay=(hi-ah)*.22,yb=ch*.605,ox=c.left-R.left+cw/2,oy=c.top-R.top+ch/2;
 const fo=K.querySelector('.fo'),vivo=o.carta.querySelector('.fo'),fase=e=>{try{return e.getAnimations()[0].currentTime}catch(_){return null}};fo.style.backgroundImage=`url(${src(f,'fondo')})`;
 // ---- la coreografía y sus cuentas
 let q=null;const PZ={};f.pz.forEach(p=>PZ[p[0]]=p);
 const Fl=t=>{if(!vira)return 1;const a=pista([[0,1],[70,1],[190,-1]],t);return t<q.CASA/2?(Math.abs(a)<.06?.06*(a<0?-1:1):a):pista([[0,-1],[q.CASA-250,-1],[q.CASA-120,1]],t)};
 const cv=t=>(Fl(t)-1)*(f.ci[0]-W/2)*k;                 // al voltearse, la cintura queda del otro lado de la ventana
 const mz=(n,t)=>{const p=PZ[n],z=q.Z[n],M=z?afin(p[1],z(t)):UNO;return p[2]?por(mz(p[2],t),M):M};
 const pos=(n,pt,t)=>{const x=n?apl(mz(n,t),pt[0],pt[1]):pt,[gx,gy,gr,es]=q.B(t);let [X,Y]=gi(gr,(x[0]-f.ci[0])*k*Fl(t)*es,(x[1]-f.ci[1])*k*es);return gi(q.K(t)[2],X+ax+cw*.04+f.ci[0]*k+cv(t)+gx*U-cw/2,Y+ay+ch*.03+f.ci[1]*k+gy*U-ch/2)};
 const abs=(n,pt,t)=>{const p=pos(n,pt,t),j=q.K(t);return [ox+p[0]+j[0]*U,oy+p[1]+j[1]*U]};let se=(o.id||1)*7919%9973||7;
 const caja=e=>{const q=e.getBoundingClientRect();return {e,x:q.left-R.left+q.width/2,y:q.top-R.top+q.height/2,l:q.left-R.left,t:q.top-R.top,w:q.width,h:q.height}};
 const C={o,f,m,s,dx,dy,U,k,cw,ch,mo,v,R,ox,oy,arte:(x,y)=>[c.left-R.left+cw*.04+ax+x*k,c.top-R.top+ch*.03+ay+y*k],T:(o.blancos||[o.blanco]).filter(Boolean).map(caja),mx:0,my:0,pos,abs,K:t=>q.K(t),azar:()=>{se=(se*48271)%2147483647;return se/2147483647},meta:()=>[v.left-R.left+v.width/2,v.top-R.top+v.height*.4],
  // cuánto hay que girarle la cabeza en su cuello para que vea a la cara de su blanco en el momento t (w = qué tanto, m = tope en la pantalla, u = lo que da el cuello)
  mira:(t,w,m,u)=>{if(!w)return 0;const h=pos(null,[f.ca[0],f.ca[1]-58],t),j=q.K(t),a=dx*U-h[0]-j[0]*U,b=(dy-1.7)*U-h[1]-j[1]*U;return w*LIM(LIM(Math.atan2(-a,Math.max(b,U))*GR,m)-q.B(t)[2]-j[2],u)}};
 q=C.q=CO[cual(f,o.tp)](C);if(C.dirige)C.dirige();if(q.toca){const p=pos(q.toca.p,q.toca.pt,q.toca.t),j=q.K(q.toca.t);C.mx=dx+q.toca.a[0]-p[0]/U-j[0];C.my=dy+q.toca.a[1]-p[1]/U-j[1]}
 // ---- las capas
 const F=document.createElement('div');F.className='salF';K.appendChild(F);
 const capa=(p,op)=>{const w=document.createElement('div'),y=document.createElement('div'),b=document.createElement('div'),i=m[p].cloneNode();w.className='salW';y.className='salY';b.className='salB';y.style.cssText=`left:${ax}px;top:${ay}px;width:${aw}px;height:${ah}px;transform-origin:${f.ci[0]/W*100}% ${f.ci[1]/H*100}%`;i.style.transformOrigin='0 0';if(f.cj&&f.cj[p]){const q=f.cj[p];i.style.cssText+=`;left:${q[0]*k}px;top:${q[1]*k}px;width:${q[2]*k}px;height:${q[3]*k}px;transform-origin:${-q[0]*k}px ${-q[1]*k}px`}y.appendChild(i);b.appendChild(y);w.appendChild(b);F.appendChild(w);if(op!=null)w.style.opacity=op;return {w,b,y,i,n:p,re:0,corta:PZ[p]?PZ[p][3]:1}};
 const so=capa('sombra',0),TO=[so],EC=[],ES=[].concat(q.eco||[]);(q.orden||f.pz.map(p=>p[0])).forEach(n=>{const c=ES.find(c=>c.p===n);if(c)(c.ms||[26,48]).slice().reverse().forEach((ms,i)=>{const g=capa(n,0);g.re=ms;g.c=c;g.op=(c.op||[.34,.18]).slice().reverse()[i];EC.push(g);TO.push(g)});TO.push(capa(n))});
 // lo que en el dibujo va encima de él y no es suyo: se queda en su carta y se quita de enfrente cuando sale
 const fi=f.fija?capa(f.fija):null;if(q.fo2)fo.style.backgroundImage=`url(${src(f,'fondo2')})`;
 {const t=fase(vivo);[fo,...TO.concat(fi||[]).map(q=>q.b)].forEach(e=>{try{const a=e.getAnimations()[0];if(a&&t!=null)a.currentTime=t}catch(_){}})}
 if(q.monta)q.monta(S);
 let vivoA=1,pego=0,sono=0,siP,siF;const pega=new Promise(r=>siP=r),fin=new Promise(r=>siF=r),t0=reloj();
 const cuadro=t=>{const [tx,ty,tr]=q.K(t),es0=q.B(t)[3],n=cl((es0-1)/.5);K.style.transform=`translate(${tx*U}px,${ty*U}px) rotate(${tr}deg)`;
  // dentro de la carta no se sale de su ventana; al brincar solo se le tapan las piernas con la parte de abajo
  const M=1600*n,a=cw*.04*(1-n)-M,b=cw-cw*.04*(1-n)+M,y=ch*.03*(1-n)-M,ab=`polygon(${a}px ${y}px,${b}px ${y}px,${b}px ${yb+M}px,${cw*.97}px ${yb+M}px,${cw*.97}px ${yb}px,${cw*.03}px ${yb}px,${cw*.03}px ${yb+M}px,${a}px ${yb+M}px)`,li=n<.03?`polygon(${cw*.04}px ${ch*.03}px,${cw*.96}px ${ch*.03}px,${cw*.96}px ${yb}px,${cw*.04}px ${yb}px)`:'none';
  TO.forEach(g=>{const u=t-g.re,[gx,gy,gr,es]=q.B(u);g.y.style.transform=`translate(${gx*U+cv(u)}px,${gy*U}px) rotate(${gr}deg) scale(${Fl(u)*es},${es})`;if(PZ[g.n]){const z=mz(g.n,u);g.i.style.transform=`matrix(${z[0]},${z[1]},${z[2]},${z[3]},${z[4]*k},${z[5]*k})`}g.w.style.clipPath=g.corta?ab:g.re?'none':li});
  so.w.style.opacity=n*.9;if(f.luz)F.style.filter=n>.02?`brightness(${1+f.luz*n})`:'';EC.forEach(g=>g.w.style.opacity=t>g.c.de&&t<g.c.a?g.op:0);if(fi){fi.w.style.clipPath=`polygon(${cw*.04}px ${ch*.03}px,${cw*.96}px ${ch*.03}px,${cw*.96}px ${yb}px,${cw*.04}px ${yb}px)`;fi.w.style.opacity=1-cl((es0-1.04)/.3)}if(q.extra)q.extra(t)};
 const acaba=()=>{if(!vivoA)return;vivoA=0;if(ACT[o.id]===yo)delete ACT[o.id];if(!pego){pego=1;siP()}S.remove();oc.cancel();siF()},yo={corta:acaba,cuadro};ACT[o.id]=yo;
 cuadro(0);const paso=()=>{if(!vivoA)return;if(!S.isConnected)return acaba();const t=(reloj()-t0)*V;
  // si cae a medio golpe (un contratiro), la figura se va con su carta
  if(!o.carta.isConnected||o.carta.classList.contains('sale')){if(!yo.cae){yo.cae=reloj();if(!pego){pego=1;siP()}}const q=cl((reloj()-yo.cae)/260);S.style.opacity=1-q;if(q>=1)return acaba()}
  if(!sono&&t>=(q.sale==null?q.PEGA-130:q.sale)){sono=1;if(o.zumba)try{o.zumba()}catch(e){}}if(q.sones&&o.suena)while(q.sones.length&&t>=q.sones[0][0]){const a=q.sones.shift();try{o.suena(a[1],a[2],a[3])}catch(e){}}if(t>=q.PEGA&&!pego){pego=1;siP()}if(t>=q.CASA)return acaba();cuadro(t);requestAnimationFrame(paso)};requestAnimationFrame(paso);
 return {pega,fin,propio:!!q.propio,boca:()=>{if(!q.boca)return null;const p=abs(q.boca[0],q.boca[1],q.PEGA);return {x:p[0]+R.left,y:p[1]+R.top}},PEGA:q.PEGA/V,CASA:q.CASA/V}}
// codo o rodilla: dónde poner hombro y codo para que la mano llegue a un punto (todo en medidas del dibujo) · d de qué lado dobla el codo · regresa [giro del hombro, giro del codo]
const codo=(S,E,M,P,d)=>{const a0=Math.atan2(E[1]-S[1],E[0]-S[0]),b0=Math.atan2(M[1]-E[1],M[0]-E[0]),l1=Math.hypot(E[0]-S[0],E[1]-S[1]),l2=Math.hypot(M[0]-E[0],M[1]-E[1]),x=P[0]-S[0],y=P[1]-S[1],h=Math.max(Math.abs(l1-l2)+1,Math.min(l1+l2-1,Math.hypot(x,y))),t=Math.atan2(y,x),A=Math.acos(Math.max(-1,Math.min(1,(l1*l1+h*h-l2*l2)/(2*l1*h)))),u=t+(d||1)*A,ex=l1*Math.cos(u),ey=l1*Math.sin(u),w=Math.atan2(h*Math.sin(t)-ey,h*Math.cos(t)-ex),N=g=>((g*GR+540)%360+360)%360-180;return [N(u-a0),N(w-b0-(u-a0))]};
const apunta=(figs,cos)=>{Object.assign(FIG,figs);Object.assign(CO,cos)};
return {trae,listo,golpe,FIG,CO,ACT,apunta,_:{DIR,cl,L,sal,ent,io,reb,lin,pista,gi,LIM,GR,svg,suelta,codo,garras,terrones},get reloj(){return reloj},set reloj(f){reloj=f}}})();
