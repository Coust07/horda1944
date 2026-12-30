// COMBATE CON DADOS · los demás enemigos del mapa 1 se salen de su carta (v0.99.197, Raúl, 28-dic 17:07: «también una vez que todos los enemigos tengan su animación…»).
// Cada ataque trae su propia coreografía, por NOMBRE. El motor es dados-salto.js y los ayudantes (lienzo, tira, almas, penumbra…) salen de dados-salto-jefes.js.
// Las piezas son el MISMO dibujo de su carta: /home/claude/blender/recorte/enemigos.py · lo que traen en la mano: props2.py. Todo en ms a velocidad normal y en U (ancho de su carta / 7).
(()=>{if(typeof DSALTO==='undefined'||!DSALTO._.mueve)return;
const {cl,L,sal,ent,io,reb,lin,pista,gi,LIM,GR,svg,suelta,codo,garras,terrones,dientes,chorro,ondas,punto,entre,mez,lienzo,tira,curva,aro,vuela,clava,penumbra,luz,cimbra,almas,chispas,den,mueve}=DSALTO._;
const PI=Math.PI,sen=Math.sin,cos=Math.cos,abs=Math.abs;
// la caja de cada pieza en el dibujo de 880 de ancho: la escribe enemigos.py y la pone pon.py
const CAJAS={"caminante":{"mano-i":[306,303,49,144],"brazo-i":[304,175,70,184],"cuerpo":[332,118,210,518],"brazo-d":[481,131,105,152],"cabeza":[343,46,103,123]},"aullador":{"mano-i":[184,369,125,124],"brazo-i":[250,229,108,214],"mano-d":[585,342,100,87],"brazo-d":[493,203,115,228],"cuerpo":[218,156,437,474],"cabeza":[328,52,128,136]},"portador":{"cuerpo":[109,154,539,456],"brazo-d":[446,237,285,190],"cabeza":[225,59,181,242]},"enfermera":{"mano-i":[303,277,83,127],"brazo-i":[346,187,49,121],"cuerpo":[345,136,252,505],"cabeza":[342,72,112,118]},"centinela":{"cuerpo":[317,172,346,488],"brazo-i":[197,140,189,216],"cabeza":[368,78,130,153]},"mula":{"pata-t2":[544,321,84,239],"pata-d2":[331,349,77,248],"cola":[669,209,52,259],"cuerpo":[300,83,386,320],"pata-t1":[609,296,85,276],"pata-d1":[397,327,69,289],"cuello":[141,90,260,293]},"monaguillo":{"brazo-i":[303,60,84,172],"manga-i":[301,175,97,115],"cuerpo":[349,166,208,451],"cabeza":[414,99,72,96]},"ciego":{"cuerpo":[385,136,217,492],"fusil":[322,273,67,332],"brazo-i":[309,175,132,137],"cabeza":[389,79,86,101]},"cavador":{"cuerpo":[248,164,397,319],"brazo-d":[557,183,228,312],"brazo-i":[123,277,209,320],"cabeza":[317,91,170,225]},"madre":{"cuerpo":[296,161,424,457],"brazo-d":[645,194,106,311],"cabeza":[497,94,130,156]},"rezagado":{"cuerpo":[207,273,598,222],"brazo-d":[295,353,226,252],"brazo-i":[134,367,158,193],"cabeza":[214,224,172,193]},"ratas":{"rata-c":[155,339,173,139],"rata-d":[566,337,159,127],"rata-a":[252,295,197,280],"rata-b":[419,396,228,219]}};
// ================= AYUDANTES =================
// ondas en arco a tinta: el sonido sale para donde ve la boca (an, en grados), no alrededor de la cabeza
function arco(l,X,Y,r,an,ab,gr,col,op){if(!(op>0)||r<=0)return;const x=l.x,a=(an-ab)/GR,b=(an+ab)/GR;l.usa();x.globalAlpha=op;x.lineCap='round';for(const [c,g] of [['#17120d',gr*2.1],[col,gr],['#fffaf0',gr*.34]]){x.strokeStyle=c;x.lineWidth=g;x.beginPath();x.arc(X,Y,r,a,b);x.stroke()}x.globalAlpha=1}
// una tabla de poses: filas [t, {…}, curva, {curva de un canal}]. x,y,g mueven la carta · bx,by,bg,e el cuerpo (e = tamaño) · m cuánto se avienta a su blanco · lo demás son piezas: giro o [giro,x,y,ancho,alto].
// x, g, bx y bg van «hacia el blanco» (se multiplican por s). Lo que una fila no trae sigue de largo. Empieza y acaba en su lugar. ex = lo que se le suma: k(t) carta, b(t) cuerpo, z{pieza:t=>giro}
const CAN={x:0,y:0,g:0,m:0,bx:0,by:0,bg:0,e:1},V5=v=>Array.isArray(v)?[v[0]||0,v[1]||0,v[2]||0,v[3]==null?1:v[3],v[4]==null?1:v[4]]:[v,0,0,1,1];
const pv=(T,t)=>{const n=T.length-1;if(t<=T[0][0])return T[0][1];for(let i=1;i<=n;i++)if(t<=T[i][0]){const A=T[i-1][1],B=T[i][1],e=(T[i][2]||io)(cl((t-T[i-1][0])/(T[i][0]-T[i-1][0])));return A.map((a,j)=>L(a,B[j],e))}return T[n][1]};
function poses(C,CASA,F,ex){ex=ex||{};const s=C.s,N={};
 F.forEach(([t,o,c,p])=>{for(const k in o){const z=!(k in CAN);(N[k]||(N[k]=[[0,z?V5(0):[CAN[k]]]])).push([t,z?V5(o[k]):[o[k]],p&&p[k]||c||io])}});
 for(const k in N)N[k].push([k==='x'||k==='y'||k==='g'||k==='m'?CASA:k in CAN?CASA-80:CASA-90,k in CAN?[CAN[k]]:V5(0)]);
 const n=(k,t)=>N[k]?pv(N[k],t)[0]:CAN[k],Z={};
 for(const k in N)if(!(k in CAN)){const x=ex.z&&ex.z[k];Z[k]=t=>{const a=pv(N[k],t);return x?[a[0]+x(t),a[1],a[2],a[3],a[4]]:a}}
 for(const k in ex.z||{})if(!Z[k])Z[k]=t=>V5(ex.z[k](t));
 return {K:t=>{const m=n('m',t),q=ex.k?ex.k(t):[0,0,0];return [s*n('x',t)+C.mx*m+q[0],n('y',t)+C.my*m+q[1],s*n('g',t)+(q[2]||0)]},B:t=>{const q=ex.b?ex.b(t):[0,0,0,0];return [s*n('bx',t)+q[0],n('by',t)+q[1],s*n('bg',t)+(q[2]||0),n('e',t)+(q[3]||0)]},Z}}
const sube=(t,a,b,c,d)=>entre(t,a,b)*(1-entre(t,c,d));
// sacudida del que tiene algo entre los dientes
const sacude=(t,a,b,n)=>t>a&&t<b?sen((t-a)/(b-a)*PI*n)*(1-.6*entre(t,b-140,b)):0;
// lo que le pasa al blanco. tumba: lo echan abajo y aguanta el peso · empuja: sale para atrás y regresa · jalado: lo tironean
const tumba=(C,a,b,k)=>{const {s,U}=C;k=k||1;return t=>{const z=reb(entre(t,a,a+130))*(1-reb(entre(t,b,b+260))),w=sen((t-a)*.05)*(1-entre(t,a,a+420));return {transform:`translate(${(s*.5*z+w*.12)*U*k}px,${U*1.25*z*k}px) rotate(${(s*8*z+w*1.2)*k}deg) scale(1,${1-.05*z*k})`}}};
const empuja=(C,a,k)=>{const {s,U}=C;k=k||1;return t=>{const z=sal(entre(t,a,a+80))*(1-io(entre(t,a+150,a+470))),w=sen((t-a)*.045)*(1-entre(t,a,a+420));return {transform:`translate(${s*1.5*z*U*k}px,${U*.7*z*k}px) rotate(${(s*9*z+w*1.6)*k}deg)`}}};
// al que tienen mordido lo tironean con los mismos jalones de la cabeza
const tironea=(C,a,b,j)=>{const q=C.T[0];mueve(q,C,t=>{const z=j(t),e=sal(entre(t,a,a+60))*(1-reb(entre(t,b,b+220)));return {transform:`translate(${(C.s*.25*e+z*.3)*C.U}px,${.35*e*C.U}px) rotate(${C.s*3*e+z*2.2}deg)`}},a,b+240)};
// bolas de polvo que salen de un punto
function polvo(S,C,o){const r=C.azar,U=C.U,Q=Array.from({length:o.n},()=>({p:suelta(S,C,o.im||'polvo'),a:r()*PI*2,v:(.5+r())*(o.v||1),w:U*(o.w||3)*(.6+r()*.7),g:(r()-.5)*120,d:r()*(o.d==null?60:o.d)})),du=o.du||620;
 return (x,y,u)=>Q.forEach(q=>{const z=(u-q.d)/du;if(z<=0||z>=1)return q.p(0,0,0,0,0);const e=sal(z);q.p(x+cos(q.a)*U*3.2*q.v*e*(o.ax||1),y+sen(q.a)*U*1.1*q.v*e-U*1.5*z*(o.su==null?1:o.su),q.w*(.45+.75*e),q.g*z,(o.op||.62)*Math.min(1,z*7)*(1-entre(z,.3,1)))})}
// el estallido de cómic donde pega
const estalla=(S,C)=>{const p=suelta(S,C,'fx/fx-golpe-expl.webp');return (x,y,u,w)=>{if(u<=0||u>=430)return p(0,0,0,0,0);const e=u<110?reb(u/110):1;p(x,y,C.U*(w||7.5)*(.4+.6*e),-10+10*e,1-entre(u,240,430))}};
// mordiditas: dos hileras de puntos con su goteo. L = [{q blanco, x,y en fracciones de su carta, g, e tamaño, t cuándo}]
function mordiditas(S,C,L0){const U=C.U,Q=L0.map(o=>{const w=U*(o.e||2.4),X=svg('svg',{class:'salX salM',viewBox:'-30 -26 60 56'},S);X.style.cssText=`left:${o.q.x+(o.x||0)*o.q.w-w/2}px;top:${o.q.y+(o.y||0)*o.q.h-w*.45}px;width:${w}px;height:${w*56/60}px;transform:rotate(${o.g||0}deg)`;
  [-1,1].forEach(v=>{for(let i=0;i<4;i++){const q=(i-1.5)/1.5,x=q*17,y=v*(8+(1-q*q)*5),a=2.6+(1-abs(q))*1.5,l=a*(1.7+(i*7%3)*.5);svg('path',{class:'salHu',d:`M${x-a} ${y}Q${x-a*.7} ${y-a*1.2} ${x} ${y-a*1.25}Q${x+a*.8} ${y-a*1.1} ${x+a} ${y}Q${x+a*.6} ${y+a} ${x+a*.28} ${y+l}Q${x} ${y+l*1.5} ${x-a*.3} ${y+l}Q${x-a*.7} ${y+a} ${x-a} ${y}Z`},X)}});return {X,t:o.t}});
 return (t,fin)=>Q.forEach(q=>q.X.style.opacity=t<q.t?0:Math.min(1,(t-q.t)/45)*(1-cl((t-fin)/280)))}
// un cuadro de una tira de N dibujos, clavado por un punto
function cuadroT(S,C,n,N,z,px,py){const d=document.createElement('div'),i=C.m['x:'+n].cloneNode(),pr=i.naturalHeight/(i.naturalWidth/N);i.className='';i.style.cssText='position:absolute;left:0;top:0;max-width:none;height:100%;width:'+N*100+'%';d.style.cssText='position:absolute;left:0;top:0;overflow:hidden;opacity:0';d.appendChild(i);S.appendChild(d);
 return (k,x,y,w,g,o,sx,sy)=>{if(!(o>0)){d.style.opacity=0;return}const h=w*pr;d.style.cssText=`position:absolute;left:0;top:0;overflow:hidden;z-index:${z};opacity:${o};width:${w}px;height:${h}px;transform-origin:${px*100}% ${py*100}%;transform:translate(${x-w*px}px,${y-h*py}px) rotate(${g}deg) scale(${sx==null?1:sx},${sy==null?1:sy})`;i.style.transform=`translateX(${-k*100/N}%)`}}
// ratas sueltas por el campo: de lado cuando corren lejos, de frente con la boca abierta cuando se le van encima
const RT={a:1.2,b:1.4,c:1.25,d:1.15},rataS=(S,C,z)=>{const P={};for(const k in RT)P[k]=clava(S,C,'ratas-rata-'+k,z||91,.5,.6);return (c,x,y,e,g,o,sx)=>{for(const k in P)if(k!==c)P[k](0,0,0,0,0);P[c](x,y,C.U*e*RT[c],g,o,sx||1,1)}};
// el ángulo en la pantalla entre dos puntos de una pieza
const ang=(C,p,a,b,t)=>{const A=C.abs(p,a,t),B=C.abs(p,b,t);return Math.atan2(B[1]-A[1],B[0]-A[0])*GR};
// un filo que pasa: la estela de media luna que deja la punta, más angosta y más clara entre más vieja, con su raya de tinta. F(t) da [punta, mango]
function estela(l,F,t,ms){const P=[],n=16;for(let i=0;i<=n;i++){const [a,b]=F(t-ms*i/n),k=.62*Math.pow(1-i/n,.8);P.push([a,[L(a[0],b[0],k),L(a[1],b[1],k)]])}const x=l.x;l.usa();x.lineCap='round';x.lineJoin='round';
 for(let i=0;i<n;i++){const [a,b]=P[i],[c,d]=P[i+1],o=Math.pow(1-i/n,1.5);x.globalAlpha=.72*o;x.fillStyle='#efe6cf';x.beginPath();x.moveTo(...a);x.lineTo(...b);x.lineTo(...d);x.lineTo(...c);x.closePath();x.fill();x.globalAlpha=.9*o;x.strokeStyle='#17120d';x.lineWidth=l.g*(.5+.7*o);x.beginPath();x.moveTo(...a);x.lineTo(...c);x.stroke();x.strokeStyle='#fffaf0';x.lineWidth=l.g*.3;x.beginPath();x.moveTo(...a);x.lineTo(...c);x.stroke()}x.globalAlpha=1}
// un tajo de lado a lado, de A a B: se va abriendo con la punta por delante. z = cuánto lleva (0 a 1), gr = qué tan ancho
function tajo(l,im,A,B,z,o,gr,hot){if(!(z>0)||!(o>0)||!im||!im.naturalWidth)return;const c=l.x,w=Math.hypot(B[0]-A[0],B[1]-A[1]),x=w*Math.min(1,z),e=gr*1.6*(1-cl((z-.97)/.03));l.usa();c.save();c.translate(A[0],A[1]);c.rotate(Math.atan2(B[1]-A[1],B[0]-A[0]));c.globalAlpha=o;c.beginPath();c.moveTo(-gr,-gr*2);c.lineTo(x-e,-gr*2);c.lineTo(x+(z>=1?gr:0),0);c.lineTo(x-e,gr*2);c.lineTo(-gr,gr*2);c.closePath();c.clip();c.drawImage(im,0,-gr/2,w,gr);c.restore();
 // recién hecho, la raya de luz por en medio
 if(hot>0){const g=gr*.11*hot,x0=Math.max(0,x-w*.62);c.save();c.translate(A[0],A[1]);c.rotate(Math.atan2(B[1]-A[1],B[0]-A[0]));c.globalAlpha=Math.min(1,hot*1.3);c.fillStyle='#fff0d8';c.beginPath();c.moveTo(x0,0);c.quadraticCurveTo((x0+x)/2,-g*1.7,x,0);c.quadraticCurveTo((x0+x)/2,g*1.7,x0,0);c.fill();c.restore()}}
const CO={
// ================= CAMINANTE =================
// Manotazo: levanta el brazo por arriba de la cabeza y se lo deja caer
camManotazo(C){const {s,mo}=C,fa=mo==='falla',pa=mo==='para',VE=220,ALZA=560,PEGA=690,SUELTA=850,CASA=1400,
 P=poses(C,CASA,[[VE,{x:-.3,bg:-3,e:1.05,'brazo-d':-14,cabeza:-7},sal],
  [ALZA,{x:-1,y:-.9,g:-5,m:0,bx:-.5,by:-.8,bg:-13,e:2.9,'brazo-d':-126,'brazo-i':-30,'mano-i':-18,cabeza:-9},sal,{e:reb}],
  [PEGA,{x:0,y:0,g:7,m:1,bx:1.3,by:.8,bg:25,e:3.3,'brazo-d':-20,'brazo-i':8,'mano-i':12,cabeza:-15},ent],
  [SUELTA,{y:pa?-1.1:.2,g:pa?-3:6,m:pa?.84:1.02,bg:pa?1:28,'brazo-d':pa?-60:-10,'brazo-i':4},sal]]);
 return {VE,PEGA,CASA,sale:ALZA-10,eco:{p:'brazo-d',de:ALZA+25,a:PEGA+60},toca:{p:'brazo-d',pt:[552,262],t:PEGA+4,a:[fa?-s*1.4:0,-1-(fa?2.2:0)]},...P,extra:t=>{if(mo==='si'&&!C.h&&t>=PEGA-4){C.h=1;mueve(C.T[0],C,empuja(C,PEGA,.7),PEGA,PEGA+500)}}}},
// Mordida podrida: lo agarra con las dos manos y le clava los dientes
camMordida(C){const {s,mo}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=210,ABRE=480,PEGA=640,SUELTA=si?980:800,CASA=SUELTA+500,j=t=>si?sacude(t,PEGA+20,SUELTA,4.5):0,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:-8},sal],
  [ABRE,{x:-.9,y:-.7,g:-4,m:0,bx:-.5,by:-.8,bg:-13,e:2.8,'brazo-d':-58,'brazo-i':-62,'mano-i':-34,cabeza:[-16,-4,-4]},sal,{e:reb}],
  [PEGA,{x:0,y:0,g:6,m:1,bx:.9,by:.4,bg:20,e:3.25,'brazo-d':-4,'brazo-i':-92,'mano-i':-24,cabeza:[13,10,12]},ent],
  [SUELTA,{y:pa?-1:0,g:pa?-4:6,m:pa?.82:1,bg:pa?-3:22,cabeza:pa?-14:[10,8,10]},sal]],{k:t=>[s*j(t)*.28,j(t)*.12,0],b:t=>[0,0,s*j(t)*2.6,0],z:{cabeza:t=>j(t)*8}});
 return {VE,PEGA,CASA,propio:1,sale:PEGA-70,toca:{p:'cabeza',pt:[405,152],t:PEGA+12,a:[-s*.1-(fa?s:0),-1.1-(fa?2.4:0)]},...P,monta:S=>{if(si)C.d=dientes(S,C)},extra:t=>{if(!C.d)return;C.d(t-PEGA,j(t),SUELTA-PEGA);if(!C.h&&t>=PEGA){C.h=1;tironea(C,PEGA,SUELTA,j)}}}},
// Se te echa encima: brinca con los brazos por delante y le cae con todo el cuerpo
camEncima(C){const {U}=C,q=C.T[0],VE=220,COGE=520,AIRE=700,PEGA=840,PIE=1330,CASA=1980,f=t=>t>PEGA&&t<PIE?sen((t-PEGA)*.03)*(1-.6*entre(t,PEGA,PIE)):0,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:-6},sal],
  [COGE,{x:-1.2,y:.5,g:-6,m:0,bx:-.6,by:.5,bg:-20,e:2.5,'brazo-d':-64,'brazo-i':-34,cabeza:-12},sal,{e:reb}],
  [AIRE,{y:-3.4,m:.45,bg:16,e:3.1,'brazo-d':-98,'brazo-i':-98,'mano-i':-26,cabeza:6},sal],
  [PEGA,{x:0,y:0,g:9,m:1,bg:60,e:3.3,'brazo-d':-66,'brazo-i':-78,cabeza:-20},ent],
  [PEGA+90,{y:.45,bg:66,'brazo-d':-30},sal],
  [PIE,{y:.1,g:8,m:1,bg:60,'brazo-d':-52,'brazo-i':-70,cabeza:-14}]],{k:t=>[f(t)*.15,0,0],b:t=>[0,0,f(t)*3,0],z:{'brazo-d':t=>f(t)*9,cabeza:t=>-f(t)*7}});
 return {VE,PEGA,CASA,sale:AIRE-120,sones:[[PEGA-6,'g-pesada',.9,1],[PEGA+70,'g-cuerpo',.85,.8]],toca:{p:null,pt:[440,190],t:PEGA+4,a:[0,-.7]},...P,monta:S=>{C.po=polvo(S,C,{n:9,w:2.9,ax:2.1,su:.35,op:.66})},extra:t=>{C.po(q.x,q.y+q.h*.5,t-PEGA);if(!C.h&&t>=PEGA-4){C.h=1;mueve(q,C,tumba(C,PEGA,PIE),PEGA,PIE+300)}}}},
// ================= REZAGADO =================
// los dos se arrastran hasta su blanco: un brazo jala mientras el otro se estira
rezMuerde(C){const {s,mo}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=200,AG=900,PEGA=1010,SUELTA=si?1370:1160,CASA=SUELTA+560,j=t=>si?sacude(t,PEGA+20,SUELTA,4.5):0,
 P=poses(C,CASA,[[VE,{e:1.06,cabeza:8,by:.2},sal],...REPTA(VE),[AG,{m:.84,y:-.2,g:-3,bg:-7,e:2.35,cabeza:17,'brazo-i':22,'brazo-d':8},sal],[PEGA,{m:1,y:0,g:4,bg:7,cabeza:-15,'brazo-i':-6,'brazo-d':14},ent],[SUELTA,{m:pa?.84:1,y:pa?-.8:0,bg:pa?-9:8,cabeza:pa?16:-12},sal]],{k:t=>[s*j(t)*.4,j(t)*.1,0],b:t=>[0,0,s*j(t)*2.2,0],z:{cabeza:t=>-j(t)*7}});
 return {VE,PEGA,CASA,propio:1,sale:PEGA-60,toca:{p:'cabeza',pt:[297,372],t:PEGA+10,a:[-s*.2-(fa?s*1.6:0),2-(fa?.6:0)]},...P,monta:S=>{C.po=polvo(S,C,{n:7,w:2.2,su:.5,d:420,du:520,op:.6});if(si)C.d=dientes(S,C,{y:.69,w:.92})},
  extra:t=>{const p=C.abs(null,[430,500],Math.min(t,PEGA));C.po(p[0],p[1],t-VE-190);if(C.d){C.d(t-PEGA,j(t),SUELTA-PEGA);if(!C.h&&t>=PEGA){C.h=1;const q=C.T[0];mueve(q,C,x=>{const z=j(x),e=sal(entre(x,PEGA,PEGA+60))*(1-reb(entre(x,SUELTA,SUELTA+220)));return {transform:`translate(${-s*(.35*e-z*.3)*C.U}px,${.35*e*C.U}px) rotate(${s*(-4*e+z*2.4)}deg)`}},PEGA,SUELTA+260)}}}}},
rezCuelga(C){const {s,U}=C,q=C.T[0],VE=200,ALZA=930,PEGA=1040,JALA=1200,SUELTA=1720,CASA=2300,w=t=>t>PEGA&&t<SUELTA?sen((t-PEGA)*.017):0,ja=t=>reb(entre(t,PEGA+40,JALA))*(1-reb(entre(t,SUELTA,SUELTA+240)));
 const P=poses(C,CASA,[[VE,{e:1.06,cabeza:8,by:.2},sal],...REPTA(VE),[ALZA,{m:.86,y:.5,g:-3,bg:-4,e:2.3,cabeza:14,'brazo-i':20,'brazo-d':-10},sal],[PEGA,{m:1,y:0,g:0,bg:8,e:2.45,'brazo-i':72,'brazo-d':66,cabeza:20},ent],[SUELTA,{m:1,'brazo-i':76,'brazo-d':70,cabeza:16}],[SUELTA+130,{m:.98,y:.9,'brazo-i':20,'brazo-d':20,cabeza:-8},sal]],{k:t=>[w(t)*.22,1.35*ja(t),w(t)*1.2],b:t=>[0,0,w(t)*2,0],z:{cabeza:t=>w(t)*5}});
 return {VE,PEGA,CASA,sale:ALZA-20,sones:[[JALA-120,'g-cuerpo',.85,.9]],toca:{p:'brazo-i',pt:[166,508],t:PEGA+4,a:[-s*1.9,1]},...P,monta:S=>{C.po=polvo(S,C,{n:7,w:2.2,su:.5,d:420,du:520,op:.6})},
  extra:t=>{const p=C.abs(null,[430,500],Math.min(t,PEGA));C.po(p[0],p[1],t-VE-190);if(!C.h&&t>=PEGA){C.h=1;mueve(q,C,x=>{const z=ja(x);return {transform:`translate(${(w(x)*.22-s*.3*z)*U}px,${1.35*z*U}px) rotate(${-s*6*z+w(x)*2.4}deg)`}},PEGA,SUELTA+300)}}}},
// ================= AULLADOR =================
aulMordida(C){const {s,mo}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=200,ABRE=500,PEGA=640,SUELTA=si?970:800,CASA=SUELTA+500,j=t=>si?sacude(t,PEGA+20,SUELTA,4.5):0,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:8},sal],
  [ABRE,{x:-1,y:-1.1,g:-5,m:0,bx:-.5,by:-.9,bg:-12,e:2.05,'brazo-i':46,'mano-i':16,'brazo-d':-52,'mano-d':-16,cabeza:-18},sal,{e:reb}],
  [PEGA,{x:0,y:0,g:6,m:1,bx:.8,by:.5,bg:22,e:2.4,'brazo-i':-44,'mano-i':-30,'brazo-d':18,'mano-d':34,cabeza:20},ent],
  [SUELTA,{y:pa?-1:0,g:pa?-4:6,m:pa?.82:1,bg:pa?-3:23,cabeza:pa?-14:17,'brazo-d':pa?-30:16},sal]],{k:t=>[s*j(t)*.28,j(t)*.12,0],b:t=>[0,0,s*j(t)*2.6,0],z:{cabeza:t=>j(t)*8}});
 return {VE,PEGA,CASA,propio:1,sale:PEGA-70,toca:{p:'cabeza',pt:[430,152],t:PEGA+12,a:[-s*.1-(fa?s:0),-1.1-(fa?2.4:0)]},...P,monta:S=>{if(si)C.d=dientes(S,C)},extra:t=>{if(!C.d)return;C.d(t-PEGA,j(t),SUELTA-PEGA);if(!C.h&&t>=PEGA){C.h=1;tironea(C,PEGA,SUELTA,j)}}}},
// Aullido: agarra aire hecho bola y lo suelta con los brazos abiertos; las ondas barren a todo el pelotón
aulAullido(C){const {U}=C,VE=200,INH=660,GRITA=810,PEGA=1080,FIN=1780,CASA=2380,tr=t=>t>GRITA&&t<FIN?sen(t*.19)*(1-.4*entre(t,GRITA,FIN)):0,
 P=poses(C,CASA,[[VE,{bg:-2,e:1.05,cabeza:6},sal],[INH,{y:.3,by:1.2,bg:-7,e:2.15,'brazo-i':-22,'mano-i':-20,'brazo-d':24,'mano-d':24,cabeza:20},sal,{e:reb}],[GRITA,{y:-.4,by:-.2,bg:6,e:2.7,'brazo-i':52,'mano-i':22,'brazo-d':-54,'mano-d':-20,cabeza:-20},sal],[FIN,{y:-.3,by:-.1,bg:8,e:2.8,'brazo-i':56,'brazo-d':-58,cabeza:-23}]],{k:t=>[tr(t)*.09,0,0],b:t=>[0,0,tr(t)*.5,0],z:{cabeza:t=>tr(t)*1.7,'brazo-i':t=>tr(t)*2.4,'brazo-d':t=>-tr(t)*2.4}});
 return {VE,PEGA,CASA,sale:1e9,sones:[[GRITA-30,'z-aullido',1,.85],[GRITA+20,'g-psi',.8,.7]],...P,monta:S=>{C.pe=penumbra(S,'10,7,18');C.l=lienzo(S,C,88);C.gl=luz(S,'190,170,235',87)},
  extra:t=>{const l=C.l,p=C.abs('cabeza',[430,152],t),o=sube(t,GRITA-120,GRITA+60,FIN,FIN+320);l.nuevo();C.pe(p[0],p[1]+U*4,U*19,.62*o);C.gl(p[0],p[1],U*(4+sen(t*.05)*.4),.7*o);
   for(let i=0;i<8;i++){const u=(t-GRITA-i*95)/900;if(u>0&&u<1)aro(l,p[0],p[1]+U*3*u,U*(1.2+46*sal(u)),.62,U*.5*(1-u*.65),i%2?'#7f68b4':'#cdbdf0',(1-u)*.95)}
   if(!C.h&&t>=PEGA-60){C.h=1;C.T.forEach(q=>cimbra(q,U,1.25,680))}}}},
// Llamado de caza: aúlla al cielo y señala al que va a atacar
aulCaza(C){const {U}=C,q=C.T[0],VE=170,INH=470,GRITA=590,PEGA=900,FIN=1050,CASA=1560,tr=t=>t>GRITA&&t<FIN?sen(t*.19):0,
 P=poses(C,CASA,[[VE,{e:1.05,cabeza:6},sal],[INH,{by:1,bg:4,e:1.95,'brazo-i':-18,'brazo-d':20,cabeza:18},sal,{e:reb}],[GRITA,{y:-.5,by:-.8,bg:-8,e:2.4,'brazo-i':38,'mano-i':14,'brazo-d':-44,'mano-d':-16,cabeza:-23},sal],[FIN,{y:-.4,by:-.8,bg:-9,e:2.45,'brazo-i':42,'brazo-d':-48,cabeza:-24}]],{k:t=>[tr(t)*.07,0,0],z:{cabeza:t=>tr(t)*1.6}});
 return {VE,PEGA,CASA,sale:1e9,sones:[[GRITA-30,'z-aullido',1.12,.8]],...P,monta:S=>{C.l=lienzo(S,C,88);C.gl=luz(S,'214,60,40',43)},
  extra:t=>{const l=C.l,p=C.abs('cabeza',[430,152],t);l.nuevo();for(let i=0;i<6;i++){const u=(t-GRITA-i*78)/560;if(u>0&&u<1)arco(l,p[0],p[1],L(U*1.6,Math.hypot(q.x-p[0],q.y-p[1])*.96,u),Math.atan2(q.y-p[1],q.x-p[0])*GR,17-5*u,U*.5*(1-u*.4),i%2?'#c0702f':'#f3d196',(1-entre(u,.7,1))*Math.min(1,u*6)*.95)}
   C.gl(q.x,q.y,U*8,.5*sube(t,PEGA-170,PEGA,PEGA+160,PEGA+460));if(!C.h&&t>=PEGA-150){C.h=1;mueve(q,C,x=>{const z=sube(x,PEGA-150,PEGA-20,PEGA+140,PEGA+400);return {transform:`translate(${sen(x*.09)*z*U*.12}px,${-z*U*.5}px) scale(${1+.07*z})`,filter:`brightness(${1+.35*z}) saturate(${1+.5*z})`}},PEGA-150,PEGA+400)}}}},
// ================= PORTADOR =================
porManotazo(C){const {s,mo,U}=C,fa=mo==='falla',pa=mo==='para',VE=230,ALZA=630,PEGA=780,SUELTA=970,CASA=1560,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-2,e:1.05,'brazo-d':-10,cabeza:-6},sal],
  [ALZA,{x:-1,y:-.8,g:-5,m:0,bx:-.5,by:-.4,bg:-11,e:2.05,'brazo-d':-92,cabeza:-11},sal,{e:reb}],
  [PEGA,{x:0,y:0,g:7,m:1,bx:1.2,by:.9,bg:18,e:2.35,'brazo-d':28,cabeza:12},ent],
  [SUELTA,{y:pa?-1.2:.25,g:pa?-3:6,m:pa?.84:1.02,bg:pa?-2:20,'brazo-d':pa?-40:36,cabeza:10},sal]]);
 return {VE,PEGA,CASA,sale:ALZA-10,sones:mo==='si'?[[PEGA+20,'g-cuerpo',.7,.8]]:[],eco:{p:'brazo-d',de:ALZA+25,a:PEGA+60},toca:{p:'brazo-d',pt:[706,300],t:PEGA+4,a:[fa?-s*1.4:0,-1-(fa?2.2:0)]},...P,monta:S=>{C.l=lienzo(S,C,92);C.ma=suelta(S,C,'acido-mancha-1')},
  extra:t=>{const q=C.T[0],u=t-PEGA;C.l.nuevo();if(mo!=='si')return;chispas(C.l,C,q.x,q.y-U,u,{n:22,du:620,v:1.1,r0:1.2,g0:15,c:['#9be24e','#5fae34','#d2f79a']});C.ma(q.x,q.y-U*.6+U*.001*Math.max(0,u-140),u>0?U*6*(.4+.6*reb(cl(u/110))):0,20,u>0?.95*(1-entre(u,420,760)):0);if(!C.h&&u>=-4){C.h=1;mueve(q,C,empuja(C,PEGA,1.1),PEGA,PEGA+500)}}}},
// Vómito: dos arcadas que le inflan la panza y lo suelta sobre dos
porVomito(C){const {U}=C,VE=220,A1=470,A2=690,ECHA=880,PEGA=1090,FIN=1330,CASA=1960,ar=t=>sen(entre(t,A1-130,A1+130)*PI)+1.35*sen(entre(t,A2-140,A2+140)*PI),
 P=poses(C,CASA,[[VE,{x:-.2,bg:-2,e:1.05,cabeza:-6},sal],[A1-60,{y:-.2,bx:-.3,bg:-6,e:1.95,'brazo-d':14,cabeza:-4},sal,{e:reb}],[A2+70,{x:-.8,y:-.5,g:-5,bx:-.5,by:-.6,bg:-12,e:2.1,'brazo-d':26,cabeza:-14}],[ECHA,{x:.9,y:.7,g:7,bx:1.3,by:.6,bg:15,e:2.35,'brazo-d':-26,cabeza:17},ent],[FIN,{x:1,y:.8,g:6,bg:17,e:2.35,'brazo-d':-22,cabeza:18}]],{b:t=>[0,-ar(t)*.25,C.s*ar(t)*-2,ar(t)*.17],z:{cabeza:t=>ar(t)*7+(t>ECHA&&t<FIN?sen(t*.09)*1.6:0)}});
 return {VE,PEGA,CASA,propio:2,sale:1e9,sones:[[A1-60,'g-cuerpo',.6,.6],[A2-60,'g-cuerpo',.52,.8],[ECHA-20,'g-acido',.75,1]],...P,
  monta:S=>{C.ch=C.T.map((q,i)=>chorro(S,C,'cabeza',[346,221],ECHA-10+i*70,PEGA-ECHA,'si',[q.x,q.y-q.h*.1],2.1))},extra:t=>{C.ch.forEach(f=>f(t));if(!C.h&&t>=PEGA-4){C.h=1;C.T.forEach(q=>cimbra(q,U,.9,480))}}}},
// ================= ENFERMERA =================
// Jeringa sucia: la alza como puñal, se la clava y le empuja el émbolo hasta el fondo
enfJeringa(C){const {s,mo,U}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=210,ALZA=580,PEGA=710,SUELTA=si?1180:860,CASA=SUELTA+560,q=C.T[0],GJ=pista0([[VE,-s*14],[ALZA,s*26,sal],[PEGA,-s*32,ent],[SUELTA,-s*(pa?4:32)],[CASA-300,-s*20]]),W=1.5,LG=W*520/120*.60,
 HA=punto([[0,...EN.M],[VE,300,372,sal],[ALZA,322,70,sal],[ALZA+30,320,66],[PEGA,206,262,ent],[SUELTA,pa?250:206,pa?150:262,sal],[CASA-90,...EN.M]]),br=EN.br(HA),
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:-6},sal],[ALZA,{x:-1,y:-.8,g:-5,m:0,bx:-.4,by:-.6,bg:-11,e:2.8,cabeza:12},sal,{e:reb}],[PEGA,{x:0,y:0,g:6,m:1,bx:1,by:.6,bg:19,e:3.15,cabeza:-12},ent],[SUELTA,{y:pa?-1:.1,g:pa?-3:6,m:pa?.84:1,bg:pa?1:20},sal]],{b:t=>[0,0,si&&t>PEGA+60&&t<SUELTA-60?s*sen((t-PEGA)*.03)*.8:0,0],z:{'brazo-i':t=>br(t)[0],'mano-i':t=>br(t)[1]}});
 return {VE,PEGA,CASA,sale:ALZA-10,sones:si?[[PEGA-4,'g-filo',1.35,.7],[PEGA+110,'g-veneno',1,.7]]:[],toca:{p:'mano-i',pt:EN.M,t:PEGA+4,a:[-s*(LG*sen(32/GR)+(fa?1.5:0)),-LG*cos(32/GR)-.7-(fa?2:0)]},eco:{p:'mano-i',de:ALZA+25,a:PEGA+40},...P,monta:S=>{C.j=cuadroT(S,C,'jeringa',5,92,.5,.40);C.gl=luz(S,'150,220,80',90)},
  extra:t=>{const h=C.abs('mano-i',EN.M,t),o=sube(t,VE+40,VE+170,CASA-300,CASA-170),k=si?Math.floor(4.99*entre(t,PEGA+70,PEGA+380)):0;C.j(k,h[0],h[1],U*W*Math.min(1,C.q.B(t)[3]/2.7),GJ(t),o);C.gl(q.x,q.y-U,U*5.5,si?.6*sube(t,PEGA+90,PEGA+380,SUELTA+40,SUELTA+460):0);
   if(si&&!C.h&&t>=PEGA-4){C.h=1;mueve(q,C,x=>{const z=sal(entre(x,PEGA,PEGA+60))*(1-reb(entre(x,SUELTA,SUELTA+240))),w=sen((x-PEGA)*.06)*sube(x,PEGA+60,PEGA+160,SUELTA-60,SUELTA+60);return {transform:`translate(${(s*.3*z+w*.14)*U}px,${.35*z*U}px) rotate(${s*4*z+w*1.4}deg)`,filter:`hue-rotate(${18*z}deg) saturate(${1+.5*z})`}},PEGA,SUELTA+280)}}}},
// Doble dosis: avienta dos jeringas de un jalón; se quedan clavadas, se vacían solas y lo dejan tieso
enfDosis(C){const {s,U}=C,q=C.T[0],VE=210,ALZA=560,LANZA=690,PEGA=860,VACIA=1220,CAE=1720,CASA=2200,
 HA=punto([[0,...EN.M],[VE,300,372,sal],[ALZA,352,62,sal],[LANZA,206,176,ent],[LANZA+160,214,262,sal],[CASA-90,...EN.M]]),br=EN.br(HA),B=[[q.x-s*q.w*.2,q.y-q.h*.2,LANZA-10,PEGA],[q.x+s*q.w*.17,q.y+q.h*.04,LANZA+16,PEGA+60]],
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:-6},sal],[ALZA,{x:-.9,y:-.8,g:-5,bx:-.4,by:-.6,bg:-13,e:2.75,cabeza:11},sal,{e:reb}],[LANZA,{x:.9,y:.4,g:6,bx:1.1,by:.4,bg:19,e:3,cabeza:-11},ent],[CAE-300,{x:.7,y:.3,g:5,bg:15,e:2.95,cabeza:-8}]],{z:{'brazo-i':t=>br(t)[0],'mano-i':t=>br(t)[1]}});
 return {VE,PEGA,CASA,sale:LANZA-30,sones:[[PEGA-4,'g-filo',1.5,.7],[PEGA+56,'g-filo',1.65,.7],[PEGA+170,'g-veneno',.9,.8]],eco:{p:'mano-i',de:ALZA+25,a:LANZA+50},...P,monta:S=>{C.j=B.map(()=>cuadroT(S,C,'jeringa',5,92,.5,1));C.l=lienzo(S,C,90);C.gl=luz(S,'150,220,80',89)},
  extra:t=>{const l=C.l;l.nuevo();C.gl(q.x,q.y,U*6.5,.65*sube(t,PEGA+100,VACIA,CAE,CAE+320));
   B.forEach(([x,y,t0,t1],i)=>{const h=C.abs('mano-i',EN.M,Math.min(t,t0)),v=i?1:-1,w=U*1.45,o=t<VE+40?0:entre(t,VE+40,VE+170),k=Math.floor(4.99*entre(t,t1+70,VACIA+i*60));
    if(t<t0){const g=s*pista([[VE,14],[ALZA,40,sal],[LANZA,-38,ent]],t)*-1+v*11,p=gi(g,0,U*2.6);return C.j[i](0,h[0]+p[0],h[1]+p[1],w*Math.min(1,C.q.B(t)[3]/2.6),g,o)}
    const a=Math.atan2(y-h[1],x-h[0])*GR-90,p0=gi(a,0,U*2.6),A=[h[0]+p0[0],h[1]+p0[1]];
    if(t<t1){const e=entre(t,t0,t1),p=[L(A[0],x,e),L(A[1],y,e)-sen(e*PI)*U*.8],c=l.x;l.usa();for(let n=1;n<7;n++){const d=Math.max(0,e-n*.05),z=[L(A[0],x,d),L(A[1],y,d)-sen(d*PI)*U*.8];c.globalAlpha=.4*(1-n/7);c.fillStyle='#e9efe0';c.beginPath();c.arc(z[0]-cos((a+90)/GR)*U*2,z[1]-sen((a+90)/GR)*U*2,U*.26*(1-n/9),0,7);c.fill()}c.globalAlpha=1;return C.j[i](0,p[0],p[1],w,a,1)}
    const u=t-t1,f=t-CAE-i*50;if(f>0)return C.j[i](4,x+v*f*U*.0035,y+f*f*U*.000045-f*U*.004,w,a+v*f*.35,1-entre(f,180,420));C.j[i](k,x,y,w,a+sen(u*.07)*15*Math.exp(-u/130),1)});
   if(!C.h&&t>=PEGA-4){C.h=1;mueve(q,C,x=>{const z=entre(x,PEGA+80,VACIA)*(1-io(entre(x,CAE,CAE+300))),w=sen(x*.12)*z,b=sen((x-PEGA)*.05)*Math.exp(-(x-PEGA)/160);return {transform:`translate(${(w*.09+s*b*.35)*U}px,${b*.2*U}px) rotate(${w*.7+s*b*3}deg)`,filter:`hue-rotate(${34*z}deg) saturate(${1+.7*z}) brightness(${1-.12*z})`}},PEGA,CAE+320)}}}},
// Vuelve a la camilla: le inyecta la tierra y el muerto se levanta
enfLevanta(C){const {U}=C,VE=200,ALZA=560,PEGA0=700,PEGA=1160,CASA=1720,
 HA=punto([[0,...EN.M],[VE,300,372,sal],[ALZA,316,72,sal],[PEGA0,232,356,ent],[PEGA+60,232,356],[CASA-90,...EN.M]]),br=EN.br(HA),
 P=poses(C,CASA,[[VE,{bg:-3,e:1.05,cabeza:-6},sal],[ALZA,{y:-.6,bx:-.3,by:-.6,bg:-9,e:2.7,cabeza:12},sal,{e:reb}],[PEGA0,{y:.5,bx:.7,by:1.6,bg:21,e:3,cabeza:-13},ent],[PEGA+60,{y:.5,bg:21,e:3}]],{b:t=>[0,0,t>PEGA0+60&&t<PEGA?sen(t*.04)*.7:0,0],z:{'brazo-i':t=>br(t)[0],'mano-i':t=>br(t)[1]}});
 return {VE,PEGA,CASA,sale:ALZA-10,sones:[[PEGA0-4,'g-filo',1.2,.6],[PEGA0+120,'g-necro',1.1,.8]],...P,monta:S=>{C.j=cuadroT(S,C,'jeringa',5,92,.5,.40);C.l=lienzo(S,C,86);C.gl=luz(S,'150,220,80',87);C.va=Array.from({length:7},()=>suelta(S,C,'acido-vapor'))},
  extra:t=>{const h=C.abs('mano-i',EN.M,t),o=sube(t,VE+40,VE+170,CASA-300,CASA-170),W=1.5*U*Math.min(1,C.q.B(t)[3]/2.6),g=C.s*pista([[VE,-10],[ALZA,14,sal],[PEGA0,-9,ent],[CASA,-6]],t),p=gi(g,0,W*520/120*.6),N=[h[0]+p[0],h[1]+p[1]];C.j(Math.floor(4.99*entre(t,PEGA0+70,PEGA0+360)),h[0],h[1],W,g,o);
   const f=sube(t,PEGA0+60,PEGA0+300,PEGA+120,CASA-60);C.l.nuevo();for(let i=0;i<3;i++){const u=(t-PEGA0-60-i*170)/560;if(u>0&&u<1)aro(C.l,N[0],N[1],U*(.5+5.5*sal(u)),.3,U*.34*(1-u*.6),'#a6dc5a',(1-u)*.9)}C.gl(N[0],N[1],U*5.4,.85*f);
   C.va.forEach((v,i)=>{const z=(t-PEGA0-130-i*75)/760;if(z<=0||z>=1)return v(0,0,0,0,0);v(N[0]+(i%2?1:-1)*U*(1+i*.45)*z,N[1]-U*5.4*sal(z),U*(1.6+2.6*z),i*60,.6*Math.min(1,z*6)*(1-entre(z,.5,1)))})}}},
// Vendaje: le avienta la venda a uno de los suyos, se le enreda y lo cierra
enfVenda(C){const {s,U}=C,q=C.T[0],yo=q.e===C.o.carta,VE=200,ALZA=520,LANZA=640,LIA=yo?700:860,PEGA=1220,CASA=1880,
 HA=punto([[0,...EN.M],[VE,300,372,sal],[ALZA,330,70,sal],[LANZA,204,190,ent],[PEGA,214,214],[CASA-90,...EN.M]]),br=EN.br(HA),ld=C.ox<q.x?-1:1,
 P=poses(C,CASA,[[VE,{bg:-3,e:1.05,cabeza:-6},sal],[ALZA,{x:-.4,y:-.6,bx:-.3,by:-.6,bg:-9,e:2.7,cabeza:11},sal,{e:reb}],[LANZA,{x:.4,y:.1,bx:.6,by:.2,bg:12,e:2.9,cabeza:-8},ent],[PEGA,{x:.3,bg:9,e:2.9}]],{z:{'brazo-i':t=>br(t)[0]+sen(t*.03)*2*sube(t,LANZA,LANZA+60,PEGA-60,PEGA),'mano-i':t=>br(t)[1]}});
 return {VE,PEGA,CASA,sale:LANZA-20,sones:[[LIA,'g-aire',1.3,.6],[PEGA-10,'g-necro',1.35,.6]],...P,monta:S=>{C.l=lienzo(S,C,91);C.r=clava(S,C,'venda-rollo',92,.5,.5);C.gl=luz(S,'170,226,150',90)},
  extra:t=>{const l=C.l,im=C.m['x:venda'],G=U*1.2;l.nuevo();const op=1-entre(t,PEGA+120,PEGA+420);C.gl(q.x,q.y,U*7,.8*sube(t,PEGA-60,PEGA+60,PEGA+260,PEGA+640));if(t<VE+60||!(op>0))return C.r(0,0,0,0,0);
   const h=C.abs('mano-i',EN.M,t),v=3.1*entre(t,LIA,PEGA-40),D=[q.x+ld*q.w*.53,q.y-q.h*.2],e=yo?1:entre(t,LANZA,LIA),pt=mez(h,D,e);l.x.globalAlpha=op;
   if(!yo&&t>LANZA)tira(l,im,curva(h,[(h[0]+pt[0])/2,(h[1]+pt[1])/2+U*(2.4*(1-.6*e)+sen(t*.02)*.5)-sen(e*PI)*U*3],pt,22),G*.8,t*.05);
   let fin=pt;for(let i=0;i<3;i++){const p=cl(v-i);if(p<=0)continue;const cy=q.y+(i-1)*q.h*.2+q.h*.02,rx=q.w*.54,ry=U*.7,n=24,m=Math.max(1,Math.round(n*p)),Q=[];for(let j=0;j<=m;j++){const a=PI*j/n,x=ld*rx*cos(a);Q.push([q.x+x,cy+ry*sen(a)-x*ld*.12])}tira(l,im,Q,G,i*61);fin=Q[Q.length-1]}
   l.x.globalAlpha=1;C.r(fin[0],fin[1],U*1.7*(1-.5*entre(t,LIA,PEGA)),t*1.1,t<PEGA-20?Math.min(1,(t-VE-60)/90):0)}}},
// ================= CENTINELA =================
cenBayoneta(C){const {s,mo,U}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=220,ALZA=590,PEGA=710,SUELTA=900,CASA=1480,LB=3.5,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,cabeza:-6},sal],[ALZA,{x:-1,y:-.7,g:-5,m:0,bx:-.6,by:-.5,bg:-13,e:1.95,'brazo-i':30,cabeza:-10},sal,{e:reb}],[PEGA,{x:0,y:0,g:6,m:1,bx:1.3,by:.6,bg:17,e:2.25,'brazo-i':-84,cabeza:12},ent],[SUELTA,{y:pa?-1:.1,g:pa?-3:6,m:pa?.84:1,bg:pa?0:18,'brazo-i':pa?-40:-86},sal]]),HB=[222,176];
 return {VE,PEGA,CASA,sale:ALZA-10,sones:si?[[PEGA-2,'g-filo',.95,.9]]:[],toca:{p:'brazo-i',pt:HB,t:PEGA+4,a:[-s*(.80*LB+(fa?1.5:0)),-.60*LB-.4-(fa?2:0)]},eco:{p:'brazo-i',de:ALZA+25,a:PEGA+40},...P,monta:S=>{C.b=[34,17,0].map((re,i)=>({re,o:[.18,.36,1][i],p:clava(S,C,'bayoneta',90+i,.5,.16)}))},
  extra:t=>{C.b.forEach(b=>{const u=t-b.re,h=C.abs('brazo-i',HB,u),g=ang(C,'brazo-i',[268,246],HB,u)-90;b.p(h[0],h[1],U*1.02*Math.min(1,C.q.B(u)[3]/2),g,b.re?(t>ALZA+20&&t<PEGA+30?b.o:0):sube(t,VE+60,VE+190,CASA-300,CASA-170))});if(si&&!C.h&&t>=PEGA-4){C.h=1;mueve(C.T[0],C,empuja(C,PEGA,.8),PEGA,PEGA+500)}}}},
// ================= MULA =================
// Coz: se le voltea, planta las manos y le suelta las dos patas de atrás
mulCoz(C){const {s,mo}=C,fa=mo==='falla',pa=mo==='para',VE=240,JUNTA=600,PEGA=720,SUELTA=850,CASA=1480,
 P=poses(C,CASA,[[VE,{x:-.2,e:1.05,cuello:9,cola:-12},sal],[JUNTA,{x:-1.1,y:-1.7,g:-4,m:0,bx:-.4,by:-.8,bg:-17,e:2.15,'pata-t1':34,'pata-t2':40,'pata-d1':-10,'pata-d2':-6,cuello:-10,cola:-34},sal,{e:reb}],[PEGA,{x:0,y:0,g:6,m:1,bx:.6,by:.2,bg:24,e:2.55,'pata-t1':-78,'pata-t2':-66,'pata-d1':12,'pata-d2':20,cuello:-10,cola:-52},ent],[SUELTA,{y:pa?-1.1:.1,g:pa?-3:6,m:pa?.86:1.02,bg:pa?6:25,'pata-t1':pa?-40:-82,'pata-t2':pa?-30:-70},sal],[SUELTA+220,{'pata-t1':18,'pata-t2':22,cola:-10,cuello:6}]]);
 return {VE,PEGA,CASA,sale:JUNTA-10,sones:mo==='si'?[[PEGA-2,'g-pesada',1.05,1],[PEGA+30,'g-hueso',.9,.7]]:[],toca:{p:'pata-t1',pt:[668,560],t:PEGA+4,a:[-s*(.3+(fa?1.6:0)),-.9-(fa?1.9:0)]},eco:[{p:'pata-t1',de:JUNTA+20,a:PEGA+50,ms:[16,32],op:[.42,.24]},{p:'pata-t2',de:JUNTA+20,a:PEGA+50,ms:[18,34],op:[.36,.2]}],...P,
  extra:t=>{if(mo==='si'&&!C.h&&t>=PEGA-4){C.h=1;mueve(C.T[0],C,empuja(C,PEGA,1.7),PEGA,PEGA+500)}}}},
// Estampida: rasca la tierra, brinca al borde de la fila y la cruza al galope por encima de todos
mulEstampida(C){const {s,U}=C,VE=230,RASCA=640,SALE=860,ENTRA=1100,CRUZA=640,FIN=ENTRA+CRUZA,CASA=FIN+680,X=C.T.map(q=>q.x),x0=Math.min(...X),x1=Math.max(...X),y0=C.T.reduce((a,q)=>a+q.y,0)/C.T.length,E=2.1,of=C.rel([470,470],[0,0,0,E],C.fl),kk=(x,y)=>[(x-C.ox-of[0])/U,(y-C.oy-of[1])/U],ini=s>0?x0-U*10:x1+U*10,fin=s>0?x1+U*10:x0-U*10,A=kk(ini,y0+U*1.6),Z=kk(fin,y0+U*1.6),
 gal=t=>sube(t,SALE,ENTRA-60,FIN,FIN+200),fi=t=>(t-SALE)/150*PI,ras=t=>t>VE&&t<RASCA?Math.max(0,sen((t-VE)/(RASCA-VE)*PI*3-.4)):0,hit=C.T.map(q=>ENTRA+CRUZA*(q.x-ini)/(fin-ini));
 return {VE,PEGA:Math.max(...hit)+40,CASA,propio:2,sale:1e9,sones:[[VE+60,'g-cuerpo',1.3,.4],[VE+250,'g-cuerpo',1.25,.45],[SALE-30,'g-aire',.7,.8],...hit.flatMap(h=>[[h-4,'g-pesada',1,.95],[h+60,'g-hueso',1,.5]])].sort((a,b)=>a[0]-b[0]),
  K:t=>{if(t<SALE)return [pista([[0,0],[VE,-s*.2,sal],[RASCA,-s*.7],[SALE,-s*1.3,sal]],t),pista([[0,0],[VE,0],[RASCA,.2],[SALE,.6,sal]],t),0];if(t<ENTRA){const e=io(entre(t,SALE,ENTRA));return [L(-s*1.3,A[0],e),L(.6,A[1],e)-sen(e*PI)*3.4,0]}if(t<FIN)return [L(A[0],Z[0],entre(t,ENTRA,FIN)),A[1]-abs(sen(fi(t)*.5))*.9,0];const e=io(entre(t,FIN,CASA));return [L(Z[0],0,e),L(A[1],0,e)-sen(e*PI)*4,0]},
  B:t=>[0,0,s*(pista([[VE,0],[RASCA,7,sal],[SALE,-9],[ENTRA,0],[CASA-80,0]],t)+sen(fi(t))*5*gal(t)),pista([[0,1],[VE,1.05,sal],[RASCA,1.7,reb],[SALE,1.85],[ENTRA,E],[FIN,E],[CASA-80,1]],t)],
  Z:{'pata-d1':t=>[ras(t)*34+sen(fi(t))*38*gal(t)],'pata-d2':t=>[sen(fi(t)+.8)*36*gal(t)],'pata-t1':t=>[sen(fi(t)+PI)*34*gal(t)],'pata-t2':t=>[sen(fi(t)+PI+.8)*34*gal(t)],cuello:t=>[pista([[VE,6],[RASCA,-15,sal],[SALE,8],[ENTRA,-9],[FIN,-9],[CASA-90,0]],t)*entre(t,0,VE)+sen(fi(t)+.6)*8*gal(t)],cola:t=>[-30*gal(t)+sen(t*.03)*8*gal(t)]},
  monta:S=>{C.po=Array.from({length:12},(_,i)=>({t:ENTRA-40+i*62,f:polvo(S,C,{n:3,w:3.3,d:30,du:520,v:.6})}));C.ra=polvo(S,C,{n:6,w:2,d:360,du:420});C.ex=C.T.map(()=>estalla(S,C))},
  extra:t=>{const p=C.abs(null,[430,600],Math.min(t,RASCA));C.ra(p[0],p[1],t-VE-60);C.po.forEach(o=>{if(!o.p&&t>=o.t)o.p=C.abs(null,[600,590],o.t);if(o.p)o.f(o.p[0],o.p[1],t-o.t)});
   C.T.forEach((q,i)=>{C.ex[i](q.x,q.y-U*.6,t-hit[i],8);if(!q.h1&&t>=hit[i]-10){q.h1=1;const a=hit[i];mueve(q,C,x=>{const z=sen(entre(x,a,a+330)*PI),w=sen((x-a)*.03)*(1-entre(x,a+300,a+620))*entre(x,a+300,a+330);return {transform:`translate(${s*z*U*1.1}px,${-z*U*1.9}px) rotate(${s*(z*17+w*4)}deg)`}},a,a+640)}})}}},
// ================= MONAGUILLO =================
// Campanazo: agarra vuelo y suelta el campanazo; la onda llega hasta el blanco
monCampanazo(C){const {s}=C,VE=200,ALZA=560,SUENA=690,PEGA=900,FIN=1180,CASA=1640,vi=t=>t>SUENA&&t<FIN+120?cos((t-SUENA)*.027)*Math.exp(-(t-SUENA)/240):0,
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,'manga-i':4,'brazo-i':8,cabeza:-6},sal],[ALZA,{x:-.8,y:-.6,g:-5,bx:-.4,by:-.6,bg:-12,e:2.6,'manga-i':16,'brazo-i':40,cabeza:10},sal,{e:reb}],[SUENA,{x:1,y:.5,g:6,bx:1.3,by:.4,bg:17,e:3,'manga-i':-34,'brazo-i':-64,cabeza:-14},ent],[FIN,{x:1,y:.5,g:5,bg:16,e:3,'manga-i':-26,'brazo-i':-34,cabeza:-12}]],{z:{'brazo-i':t=>-vi(t)*30,cabeza:t=>vi(t)*4}});
 return {VE,PEGA,CASA,sale:1e9,sones:[[ALZA+40,'g-aire',1.1,.5],[SUENA-10,'jefe-campana',2.1,.75],[SUENA+190,'jefe-campana',2.25,.4]],eco:{p:'brazo-i',de:ALZA+25,a:SUENA+50},...P,monta:S=>{C.on=ondas(S,C,'brazo-i',[362,80],SUENA,PEGA-SUENA,9,44);C.l=lienzo(S,C,89)},
  extra:t=>{C.on(t);C.l.nuevo();const p=C.abs('brazo-i',[362,80],t);[0,150].forEach((d,i)=>{const u=(t-SUENA-d)/360;if(u>0&&u<1)aro(C.l,p[0],p[1],C.U*(.8+4.4*sal(u)),1,C.U*.4*(1-u*.7),i?'#d9a441':'#f6dd9a',(1-u))})}}},
// Campanilla de misa: la toca tres veces, quedito; a cada toque la condena se le cierra más
monCampanilla(C){const {U}=C,q=C.T[0],VE=220,SUBE=580,N=[700,1000,1300],PEGA=1560,FIN=1720,CASA=2300,vi=t=>{let v=0;N.forEach(a=>{if(t>a-110&&t<a+290)v+=t<a?-sen((t-a+110)/110*PI)*.6:cos((t-a)*.026)*Math.exp(-(t-a)/130)});return v},
 P=poses(C,CASA,[[VE,{bg:-2,e:1.05,'manga-i':3,cabeza:-5},sal],[SUBE,{y:-.4,bx:.2,by:-.5,bg:-3,e:2.8,'manga-i':7,'brazo-i':-6,cabeza:8},sal,{e:reb}],[N[2]+60,{y:-.3,bg:3,e:2.95,'manga-i':2,'brazo-i':-8,cabeza:-4}],[PEGA,{x:.4,y:.1,bg:9,e:3,'manga-i':-14,'brazo-i':-26,cabeza:-12},sal],[FIN,{bg:9,e:3,'manga-i':-14,'brazo-i':-26}]],{z:{'brazo-i':t=>vi(t)*24,cabeza:t=>vi(t)*2}});
 return {VE,PEGA,CASA,sale:1e9,sones:[...N.map((a,i)=>[a-6,'jefe-campana',2.75-i*.12,.5+i*.12]),[PEGA-20,'g-necro',.85,1]],...P,monta:S=>{C.pe=penumbra(S,'9,5,14');C.l=lienzo(S,C,88);C.gl=luz(S,'126,66,176',90);C.al=almas(S,C,{im:'alma-morada',n:5,t0:N[2]+40,cada:26,du:210,w:3,ab:.7,z:92,de:()=>C.abs('brazo-i',[362,80],N[2]+60),a:()=>[q.x,q.y-U*.6]})},
  extra:t=>{const l=C.l,p=C.abs('brazo-i',[362,80],t);l.nuevo();C.pe(L(p[0],q.x,.5),L(p[1],q.y,.55),U*14,.72*sube(t,SUBE-160,SUBE+160,FIN,CASA-240));
   N.forEach((a,i)=>{const u=(t-a)/620;if(u>0&&u<1)aro(l,p[0],p[1],U*(.6+7*sal(u)),1,U*.34*(1-u*.7),'#c8a7ec',(1-u)*.9);const v=(t-a-60)/430,f=i<2?1-entre(t,N[i+1]-40,N[i+1]+120):1-entre(t,PEGA,PEGA+160);if(v>0&&f>0)aro(l,q.x,q.y,U*L(13,7.4-i*1.6,sal(cl(v))),1.22,U*(.34+.1*i),i%2?'#a077d6':'#7a4fb4',Math.min(1,v*3)*f*.95)});
   C.al(t);C.gl(q.x,q.y-U*.4,U*(5+3*entre(t,PEGA,PEGA+120)),.9*sube(t,PEGA-30,PEGA+50,PEGA+240,PEGA+640));if(!C.h&&t>=PEGA-4){C.h=1;cimbra(q,U,1.2,520)}}}},
// Bendición torcida: la alza, la toca dos veces y lo verde le baja al suyo
monBendicion(C){const {U}=C,q=C.T[0],yo=q.e===C.o.carta,VE=190,SUBE=520,N=[640,900],PEGA=1260,FIN=1400,CASA=1920,vi=t=>{let v=0;N.forEach(a=>{if(t>a-110&&t<a+290)v+=t<a?-sen((t-a+110)/110*PI)*.6:cos((t-a)*.026)*Math.exp(-(t-a)/130)});return v},
 P=poses(C,CASA,[[VE,{bg:-2,e:1.05,'manga-i':3,cabeza:-5},sal],[SUBE,{y:-.4,by:-.7,bg:-4,e:2.75,'manga-i':12,'brazo-i':2,cabeza:12},sal,{e:reb}],[FIN,{y:-.3,by:-.7,bg:-2,e:2.8,'manga-i':10,cabeza:8}]],{z:{'brazo-i':t=>vi(t)*24,cabeza:t=>vi(t)*2}});
 return {VE,PEGA,CASA,sale:1e9,sones:[...N.map((a,i)=>[a-6,'jefe-campana',2.9+i*.15,.5]),[PEGA-20,'g-necro',1.3,.6]],...P,monta:S=>{C.l=lienzo(S,C,88);C.g0=luz(S,'160,224,150',89);C.gl=luz(S,'160,224,150',90);C.al=almas(S,C,{n:9,t0:N[0]+40,cada:46,du:420,w:2.3,z:92,de:z=>C.abs('brazo-i',[362,80],Math.min(PEGA,N[0]+40+z.i*46)),a:t=>yo?C.abs(null,[450,300],t):[q.x,q.y]})},
  extra:t=>{const l=C.l,p=C.abs('brazo-i',[362,80],t);l.nuevo();N.forEach(a=>{const u=(t-a)/560;if(u>0&&u<1)aro(l,p[0],p[1],U*(.6+5.5*sal(u)),1,U*.34*(1-u*.7),'#b7e3a0',(1-u)*.9)});C.g0(p[0],p[1],U*3.4,.7*sube(t,SUBE-60,N[0],N[1]+200,FIN+200));C.al(t);C.gl(q.x,q.y,U*7,.85*sube(t,PEGA-60,PEGA+60,PEGA+240,PEGA+600))}}},
// ================= CAVADOR =================
cavZarpa(C){const {s,mo}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=210,ALZA=540,PEGA=660,SUELTA=830,CASA=1380,a=s>0?'brazo-d':'brazo-i',b=s>0?'brazo-i':'brazo-d',w=[[0,0],[80,0],[VE,1,sal],[SUELTA,1],[CASA-60,0]],
 P=poses(C,CASA,[[VE,{x:-.2,bg:-3,e:1.05,[a]:-s*12},sal],[ALZA,{x:-.9,y:-.7,g:-5,m:0,bx:-.5,by:-.9,bg:-13,e:1.75,[a]:-s*112,[b]:s*16},sal,{e:reb}],[PEGA,{x:0,y:0,g:7,m:1,bx:1,by:.5,bg:20,e:2,[a]:s*14,[b]:-s*24},ent],[SUELTA,{y:pa?-1.1:.2,g:pa?-3:6,m:pa?.84:1.02,bg:pa?0:22,[a]:pa?-s*52:s*24},sal]],{z:{cabeza:t=>C.mira(t,pista(w,t),22,28)}});
 return {VE,PEGA,CASA,propio:1,sale:ALZA-20,sones:si?[[PEGA-2,'g-zarpa',.9,.9]]:[],eco:{p:a,de:ALZA+20,a:PEGA+60},toca:{p:a,pt:s>0?[742,440]:[212,556],t:PEGA+4,a:[fa?-s*1.5:0,-.4-(fa?2.2:0)]},...P,monta:S=>{if(si)C.g=garras(S,C);C.te=terrones(S,C,9);C.punta=C.abs(null,[450,470],ALZA-160)},extra:t=>{C.te(t-ALZA+190);if(C.g)C.g(t-PEGA+30);if(si&&!C.h&&t>=PEGA-4){C.h=1;mueve(C.T[0],C,empuja(C,PEGA,.7),PEGA,PEGA+500)}}}},
// Lo jala bajo tierra: se clava en el suelo, la tierra se levanta hasta su blanco, le salen las dos manos a los lados y se lo lleva para abajo
cavJala(C){const {s,U}=C,q=C.T[0],VE=200,CAVA=560,HUNDE=820,VA=700,PEGA=1200,TAPA=1760,SALE=2020,CASA=2440,ra=t=>t>VE&&t<HUNDE?sen((t-VE)*.03):0,
 P=poses(C,CASA,[[VE,{bg:0,e:1.05},sal],[VE+190,{y:-.4,by:-1,e:1.6,cabeza:-6},sal,{e:reb}],[CAVA,{y:.3,by:.6,e:1.55,cabeza:10}],[HUNDE,{y:.2,by:7.5,e:1.01,cabeza:14},ent,{e:sal}],[SALE,{y:0,by:7.5,e:1.01}]],{k:t=>[ra(t)*.12,0,0],z:{'brazo-d':t=>ra(t)*-34,'brazo-i':t=>ra(t)*-34}});
 const ma=[['brazo-d',(735-557)/228,(452-183)/312,-143,.53],['brazo-i',(214-123)/209,(548-277)/320,150,-.53]];
 return {VE,PEGA,CASA,propio:1,hunde:t=>t>CAVA-120,sale:1e9,sones:[[VE+120,'g-cuerpo',1.1,.5],[CAVA-60,'g-pesada',1.1,.6],[VA+120,'g-hueso',.7,.7],[PEGA-70,'g-pesada',.8,1],[PEGA+150,'g-cuerpo',.8,.8]],...P,
  monta:S=>{C.punta=[C.ox,C.oy+C.ch*.1];C.t1=terrones(S,C,18);C.t0=(()=>{const g=C.punta;C.punta=[C.ox,C.oy-C.ch*.02];return terrones(S,C,12)})();C.gr=Array.from({length:9},()=>clava(S,C,'monton',86,.5,1));C.mz=clava(S,C,'monton',85,.5,1);C.ma=ma.map(([n,x,y])=>clava(S,C,n,87,x,y));C.ca=clava(S,C,'cabeza',89,.5,.9);C.mo=clava(S,C,'monton',90,.5,1);C.po=polvo(S,C,{n:7,w:2.7,ax:2,su:.4,op:.5});C.t2=null},
  extra:t=>{const A=[C.ox,C.oy+C.ch*.5],B=[q.x,q.t+q.h];C.punta=[C.ox,C.oy-C.ch*.02];C.t0(t-CAVA+170);
   C.gr.forEach((g,i)=>{const e=(i+1)/10,T=VA+i*42,u=t-T;if(u<=0||u>640)return g(0,0,0,0,0);const p=mez(A,B,e);g(p[0]+(i%2?1:-1)*U*.5,p[1]+U*.4,U*(2.8+(i*37%5)*.4),0,1-entre(u,380,640),1,.95*reb(cl(u/120))*(1-entre(u,240,640)*.6))});
   const e=reb(entre(t,PEGA-30,PEGA+130))*(1-io(entre(t,TAPA,TAPA+230)));C.mz(q.x,B[1]+U*.35,U*9.6,0,e>0?1:0,-1,e*.8);C.mo(q.x,B[1]+U*1.05,U*10.6,0,e>0?1:0,1,Math.max(0,e));
   const ti=t>PEGA&&t<TAPA?(sen((t-PEGA)*.034)*.5+.5)*.55:0,r=reb(entre(t,PEGA-110,PEGA+60))*(1-io(entre(t,TAPA-20,TAPA+210)));
   C.ma.forEach((m,i)=>{const [n,,,g,x]=ma[i];m(q.x+x*q.w*1.08,q.y+q.h*.06+(1-r)*U*8+ti*U,C.f.cj[n][2]*C.k*2.15,g+(i?-1:1)*(1-r)*26,r>.02?1:0)});
   const c=reb(entre(t,PEGA+70,PEGA+250))*(1-io(entre(t,TAPA-60,TAPA+150)));C.ca(q.x+s*U*.3,B[1]+U*(-1.7+(1-c)*6)+ti*U*.6,C.f.cj.cabeza[2]*C.k*2.3,sen(t*.02)*5,c>.02?1:0);C.po(q.x,B[1],t-PEGA+40);
   C.punta=[q.x,q.y+q.h*.42];C.t1(t-PEGA+30);if(!C.h&&t>=PEGA-40){C.h=1;mueve(q,C,HUNDIDO(C,PEGA,TAPA,1.9),PEGA-40,TAPA+300)}}}},
// Se entierra: escarba con las dos manos y se mete; la tierra se cierra encima
cavEntierra(C){const {U}=C,VE=180,PEGA=900,SALE=1340,CASA=1820,ra=t=>t>VE&&t<PEGA?sen((t-VE)*.034):0,
 P=poses(C,CASA,[[VE,{e:1.05},sal],[VE+200,{y:-.4,by:-1,e:1.7,cabeza:-7},sal,{e:reb}],[620,{y:.3,by:.8,e:1.6,cabeza:12}],[PEGA,{y:.2,by:7.6,e:1.01,cabeza:14},ent,{e:sal}],[SALE,{y:0,by:7.6,e:1.01}]],{k:t=>[ra(t)*.14,0,0],z:{'brazo-d':t=>ra(t)*-36,'brazo-i':t=>ra(t)*-36}});
 return {VE,PEGA,CASA,hunde:t=>t>500,sale:1e9,sones:[[VE+130,'g-cuerpo',1.15,.5],[VE+330,'g-cuerpo',1.05,.6],[PEGA-160,'g-pesada',1,.8]],...P,monta:S=>{C.punta=[C.ox,C.oy-C.ch*.02];C.a=terrones(S,C,12);C.b=terrones(S,C,16);C.po=polvo(S,C,{n:10,w:3,ax:1.2});C.mo=clava(S,C,'monton',92,.5,1)},extra:t=>{C.a(t-VE-170);C.b(t-620);C.po(C.ox,C.oy+C.ch*.04,t-760);const e=reb(entre(t,PEGA-120,PEGA+60))*(1-io(entre(t,SALE,SALE+260)));C.mo(C.ox,C.oy+C.ch*.115,U*6.7,0,e>.01?1:0,1,Math.max(0,e)*.95)}}},
// ================= MADRE DE RATAS =================
// Mordida: estira el brazo y de la manga le brinca una rata a la cara
madRata(C){const {s,mo,U}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',q=C.T[0],VE=210,ALZA=560,LANZA=640,PEGA=840,SUELTA=si?1210:900,CASA=SUELTA+620,j=t=>si?sacude(t,PEGA+20,SUELTA,5):0,HM=[692,462],
 P=poses(C,CASA,[[VE,{bg:-2,e:1.05,cabeza:s*-3},sal],[ALZA,{x:-.5,y:-.4,g:-3,bx:-.4,by:-.4,bg:-7,e:1.8,'brazo-d':s>0?-38:26,cabeza:s*5},sal,{e:reb}],[LANZA+40,{x:.5,y:.2,g:4,bx:.7,by:.2,bg:7,e:2,'brazo-d':s>0?-96:74,cabeza:s*-6},ent],[SUELTA,{x:.4,bg:6,e:2,'brazo-d':s>0?-88:68}]]);
 const T=[q.x-(fa?s*U*3.4:0),q.y-U*(fa?2.6:1.2)];
 return {VE,PEGA,CASA,propio:1,sale:LANZA-20,sones:[[LANZA-10,'zv-ratas-ataca-1',1.05,.8],...(si?[[PEGA-2,'g-mordida',1.2,.9]]:[])],...P,monta:S=>{C.r=rataS(S,C,92);if(si)C.d=dientes(S,C,{w:.66,y:.40,x:.5+s*.08})},
  extra:t=>{const A=C.abs('brazo-d',HM,Math.min(t,PEGA));if(C.d){C.d(t-PEGA,j(t),SUELTA-PEGA);if(!C.h&&t>=PEGA){C.h=1;tironea(C,PEGA,SUELTA,j)}}const c=s>0?'b':'a';if(t<LANZA)return C.r(c,...C.abs('brazo-d',HM,t),1.5*entre(t,ALZA-60,LANZA),-s*20,t>ALZA-60?1:0);
   if(t<PEGA){const e=entre(t,LANZA,PEGA);return C.r(c,L(A[0],T[0],e),L(A[1],T[1],e)-sen(e*PI)*U*3.2,L(1.5,2.9,e),s*L(-24,30,e),1)}
   const f=t-SUELTA;if(f<0&&si)return C.r(c,T[0]+s*j(t)*U*.3,T[1]+j(t)*U*.1,2.9,s*(20+j(t)*13),1);const g=si?f:t-PEGA,e=cl(g/480),D=[T[0]-s*U*3.2,q.t+q.h+U*.4],E=C.abs(null,[560,560],CASA);if(g<220){const z=g/220;return C.r(c,L(T[0],D[0],z),L(T[1],D[1],z)-sen(z*PI)*U*(pa?4:1.6),L(2.9,2.2,z),s*L(20,pa?300:0,z),1)}const z=cl((g-220)/360);C.r(E[0]<D[0]?'c':'d',L(D[0],E[0],z),L(D[1],E[1],z)-abs(sen(z*PI*4))*U*.5,L(2.2,1.4,z),sen(z*PI*8)*7,1-entre(z,.85,1))}}},
// Alfombra de ratas: abre los brazos y le salen de abajo del abrigo; corren por todo el campo hasta los de atrás
madAlfombra(C){const {s,U}=C,VE=210,ALZA=600,SENALA=740,PEGA=1330,FIN=1800,CASA=2360,n=Math.max(12,C.T.length*7),r=C.azar,O=[C.ox,C.oy+C.ch*.40],
 R=Array.from({length:n},(_,i)=>{const q=C.T[i%C.T.length],t0=SENALA-90+i*22+r()*30,B=[q.x+(r()-.5)*q.w*.95,q.y+(r()-.35)*q.h*.72];return {q,t0,t1:Math.min(PEGA+200,t0+430+r()*110),A:[O[0]+(r()-.5)*U*3,O[1]+r()*U],B,b:(r()-.5)*U*5,e:1.7+r()*.8,s0:r()*9,g:(r()-.5)*50}}),
 P=poses(C,CASA,[[VE,{e:1.05,cabeza:-3},sal],[ALZA,{y:-.6,by:-.9,bg:-5,e:2,'brazo-d':-112,cabeza:6},sal,{e:reb}],[SENALA,{y:.3,by:.3,bg:7,e:2.15,'brazo-d':s>0?-66:58,cabeza:-6},ent],[FIN-200,{y:.2,bg:6,e:2.1,'brazo-d':s>0?-70:62}]],{b:t=>[0,0,t>SENALA&&t<PEGA?sen(t*.05)*.6:0,0]});
 return {VE,PEGA,CASA,propio:2,sale:SENALA-60,sones:[[SENALA-60,'zv-ratas-ataca-2',1,.9],[PEGA-200,'zv-ratas-ataca-3',1.1,.8],[PEGA-10,'g-mordida',1.15,.9],[PEGA+140,'g-mordida',1.3,.6]],...P,
  monta:S=>{C.r=R.map(()=>rataS(S,C,91));C.po=polvo(S,C,{n:8,w:2.4,ax:1.4,d:300});C.mm=mordiditas(S,C,C.T.flatMap((q,i)=>[[-.2,-.18,-20],[.2,.05,24],[-.06,.24,6]].map(([x,y,g],k)=>({q,x,y,g,e:2.5,t:PEGA+40+k*90+i*30}))))},
  extra:t=>{C.po(O[0],O[1]+U,t-SENALA+60);C.mm(t,FIN+80);RATAS(C,R,t,FIN);if(!C.h&&t>=PEGA-40){C.h=1;C.T.forEach(q=>mueve(q,C,x=>{const w=sen(x*.09+q.x)*sube(x,PEGA-40,PEGA+60,FIN-60,FIN+160);return {transform:`translate(${w*U*.16}px,${U*.25*sube(x,PEGA-40,PEGA+60,FIN,FIN+160)}px) rotate(${w*1.5}deg)`}},PEGA-40,FIN+200))}}}},
// Se le trepan todas: la señala y le suben por toda la carta hasta que lo doblan
madTrepan(C){const {s,U}=C,q=C.T[0],VE=210,ALZA=560,SENALA=690,PEGA=1240,FIN=1880,CASA=2420,r=C.azar,O=[C.ox,C.oy+C.ch*.40],LU=[[-.5,.30],[.5,.36],[-.52,-.05],[.52,.02],[-.18,.38],[.2,.16],[-.24,.02],[.1,-.18],[-.34,-.34],[.38,-.32],[.02,-.46]],
 R=LU.map(([x,y],i)=>{const t0=SENALA-60+i*36;return {q,t0,t1:t0+430+i*14,A:[O[0]+(r()-.5)*U*3,O[1]+r()*U],B:[q.x+x*q.w,q.y+y*q.h],por:[q.x+(x<0?-1:1)*q.w*(.35+r()*.3),q.t+q.h*1.02],b:(r()-.5)*U*4,e:1.8+r()*.7,s0:r()*9,g:(x<0?1:-1)*(14+r()*30)}}),
 P=poses(C,CASA,[[VE,{e:1.05,cabeza:-3},sal],[ALZA,{x:-.4,y:-.5,g:-3,bx:-.3,by:-.6,bg:-7,e:1.95,'brazo-d':s>0?-30:30,cabeza:6},sal,{e:reb}],[SENALA,{x:.6,y:.2,g:4,bx:.6,by:.2,bg:8,e:2.15,'brazo-d':s>0?-74:66,cabeza:-6},ent],[FIN-160,{x:.5,bg:7,e:2.1,'brazo-d':s>0?-78:70}]]);
 return {VE,PEGA,CASA,propio:1,sale:SENALA-40,sones:[[SENALA-40,'zv-ratas-ataca-4',1,.9],[PEGA-120,'zv-ratas-ataca-1',1.15,.8],[PEGA-10,'g-mordida',1.1,1],[PEGA+200,'g-mordida',1.3,.7]],...P,
  monta:S=>{C.r=R.map(()=>rataS(S,C,91));C.po=polvo(S,C,{n:8,w:2.4,ax:1.4,d:300});C.mm=mordiditas(S,C,[[-.26,-.2,-24],[.24,.0,20],[-.1,.2,8],[.18,.3,-12]].map(([x,y,g],k)=>({q,x,y,g,e:2.6,t:PEGA+60+k*110})))},
  extra:t=>{C.po(O[0],O[1]+U,t-SENALA+60);C.mm(t,FIN+90);const z=entre(t,PEGA-260,PEGA+80)*(1-reb(entre(t,FIN,FIN+240))),w=sen(t*.028)*z;RATAS(C,R,t,FIN,[w*U*.3+s*z*U*.2,z*U*1.1]);if(!C.h&&t>=PEGA-260){C.h=1;mueve(q,C,x=>{const z=entre(x,PEGA-260,PEGA+80)*(1-reb(entre(x,FIN,FIN+240))),w=sen(x*.028)*z;return {transform:`translate(${w*U*.3+s*z*U*.2}px,${z*U*1.1}px) rotate(${w*4.5+s*z*3}deg)`}},PEGA-260,FIN+260)}}}},
// ================= RATAS DE TRINCHERA =================
// Mil mordidas: una tras otra le brincan, muerden y se regresan
ratMil(C){const {s,mo,U}=C,si=mo==='si',fa=mo==='falla',q=C.T[0],VE=190,PEGA=720,CASA=1560,LU=[['rata-b',430,.16,-.12,340],['rata-a',500,-.18,.04,360],['rata-d',610,.05,.26,360],['rata-c',690,-.08,-.3,330]];
 return RATCO(C,{VE,PEGA,CASA,propio:1,LU:LU.map(([n,t0,x,y,q0],i)=>({n,q,t0,x:x+(fa?-s*.75:0),y:y-(fa?.25:0),ida:210,q0:si?q0:mo==='para'?C.o.como?Math.max(0,PEGA-t0-210):0:60,reb:mo==='para'})),sones:[[VE+140,'zv-ratas-ataca-1',1,.8],...(si?[[PEGA-80,'g-mordida',1.2,.8],[PEGA+20,'g-mordida',1.35,.7],[PEGA+120,'g-mordida',1.1,.7]]:[])],mu:si?1:0})},
// Por todos lados: cada una agarra a uno distinto de la fila
ratTodos(C){const VE=190,PEGA=800,CASA=1720,T=C.T,N=['rata-c','rata-a','rata-b','rata-d'],o=T.map((q,i)=>i).sort((a,b)=>T[a].x-T[b].x);
 return RATCO(C,{VE,PEGA,CASA,propio:2,LU:N.map((n,i)=>{const q=T[o[T.length===1?0:Math.round(i*(T.length-1)/3)]];return {n,q,t0:430+(i*37%4)*55,x:(i%2?.12:-.12),y:(i%3-1)*.16-.04,ida:270,q0:420}}),sones:[[VE+140,'zv-ratas-ataca-3',1,.9],[PEGA-60,'g-mordida',1.2,.9],[PEGA+70,'g-mordida',1.35,.7]],mu:1})},
// Se meten en la ropa: le suben, se le meten y se ven los bultos moviéndose por abajo
ratRopa(C){const {s,U}=C,q=C.T[0],VE=190,ENTRA=900,PEGA=1080,SALE=1720,CASA=2360,N=[['rata-c',430,-.5,.12],['rata-a',490,-.14,-.44],['rata-b',560,.2,-.40],['rata-d',620,.5,.16]],bu=(i,t)=>{const a=t*.006+i*1.7;return [q.x+sen(a*1.3+i)*q.w*.30,q.y+sen(a+i*2)*q.h*.26]};
 const z=RATCO(C,{VE,PEGA,CASA,propio:1,LU:N.map(([n,t0,x,y])=>({n,q,t0,x,y,ida:260,q0:SALE-t0-260,mete:[ENTRA,SALE]})),sones:[[VE+140,'zv-ratas-ataca-2',1,.9],[PEGA-20,'g-mordida',1.1,.9],[PEGA+190,'g-mordida',1.3,.7],[PEGA+400,'g-mordida',1.2,.6],[SALE-20,'zv-ratas-ataca-4',1.15,.7]],mu:2}),m0=z.monta,e0=z.extra;
 z.monta=S=>{m0(S);C.lb=lienzo(S,C,91)};z.extra=t=>{e0(t);C.lb.nuevo();N.forEach((_,i)=>{const o=sube(t,ENTRA+i*30,ENTRA+90+i*30,SALE-60,SALE+20),p=bu(i,t),h=bu(i,t+24);BULTO(C,p,Math.atan2(h[1]-p[1],h[0]-p[0]),U*(1.25+(i%2)*.3)*(1+sen(t*.05+i)*.06),t+i*300,o)})};
 const mu=x=>{const z=sube(x,ENTRA-60,PEGA,SALE,SALE+220),w=sen(x*.075)*z;return {transform:`translate(${w*U*.22}px,${sen(x*.05)*z*U*.12}px) rotate(${w*2.2}deg) scale(${1+.02*sen(x*.04)*z})`}},e1=z.extra;z.extra=t=>{e1(t);if(!C.h9&&t>=ENTRA-60){C.h9=1;mueve(q,C,mu,ENTRA-60,SALE+240)}};return z},
// ================= CENTINELA CIEGO =================
// Lanzazo a ciegas: voltea para los lados oyendo, le da la vuelta al fusil y se avienta con la bayoneta por delante
cieLanza(C){const {s,mo,U}=C,si=mo==='si',fa=mo==='falla',pa=mo==='para',VE=360,ALZA=700,PEGA=820,SUELTA=si?1040:980,CASA=1640,FU=fusilC([[0,0,0],[VE,-8,.1],[ALZA,-58,1,sal],[PEGA,-126,1,ent],[SUELTA,pa?-96:-126,1],[CASA-360,-60,.8],[CASA-90,0,0]]),
 P=poses(C,CASA,[[130,{cabeza:-13,e:1.03},sal],[VE,{x:-.1,bg:-2,e:1.05,cabeza:11}],[ALZA,{x:-1.1,y:-.6,g:-5,m:0,bx:-.6,by:-.5,bg:-12,e:2.6,'brazo-i':-58,cabeza:-6},sal,{e:reb}],[PEGA,{x:0,y:0,g:6,m:1,bx:1.5,by:.6,bg:17,e:3,'brazo-i':10,cabeza:-12},ent],[SUELTA,{y:pa?-1:.1,g:pa?-3:6,m:pa?.82:1,bg:pa?0:18},sal]]);P.Z.fusil=FU;
 return {VE:300,PEGA,CASA,sale:ALZA-10,sones:si?[[PEGA-2,'g-filo',.85,1]]:[],toca:{p:'fusil',pt:PUNTA,t:PEGA+4,a:[-s*(.1+(fa?1.6:0)),-.7-(fa?1.9:0)]},eco:{p:'fusil',de:ALZA+25,a:PEGA+40},...P,monta:S=>{C.b=bayoC(S,C);C.l=lienzo(S,C,89)},extra:t=>{C.l.nuevo();C.b(t,sube(t,VE+80,VE+200,CASA-420,CASA-300));if(si&&!C.h&&t>=PEGA-4){C.h=1;mueve(C.T[0],C,empuja(C,PEGA,.9),PEGA,PEGA+500)}}}},
// Barre con la lanza: la agarra de la orilla y pasa el filo por toda la fila. v0.99.207: deja un solo tajo que cruza a todos (antes, un zarpazo en cada uno)
cieBarre(C){const {s,U}=C,VE=360,ALZA=780,BARRE=900,FIN=1230,CASA=1980,X=C.T.map(q=>q.x),x0=Math.min(...X),x1=Math.max(...X),y0=C.T.reduce((a,q)=>a+q.y,0)/C.T.length,E=2.9,of=C.rel([440,300],[0,0,0,E],C.fl),solo=x1-x0<2,a=(s>0?x0:x1)-s*U*(solo?4.5:2),b=(s>0?x1:x0)+s*U*(solo?7.5:1.5),kx=x=>(x-C.ox-of[0])/U*s,ky=(y0-U*7.2-C.oy-of[1])/U,
  FU=fusilC([[0,0,0],[VE,-8,.1],[ALZA,-224,1,sal],[BARRE,-232,1],[FIN,-118,1,io],[CASA-420,-50,.7],[CASA-90,0,0]]),hit=C.T.map(q=>L(BARRE,FIN,.12+.76*(x1-x0>1?(s>0?q.x-x0:x1-q.x)/(x1-x0):.5))),
 P=poses(C,CASA,[[130,{cabeza:-13,e:1.03},sal],[VE,{x:-.1,bg:-2,e:1.05,cabeza:11}],[ALZA,{x:kx(a),y:ky,g:-4,bg:-18,e:E,'brazo-i':-40,cabeza:8},sal,{e:reb}],[BARRE,{x:kx(a),y:ky,bg:-22}],[FIN,{x:kx(b),y:ky,g:5,bg:20,e:E,'brazo-i':14,cabeza:-12},io],[FIN+110,{x:kx(b),y:ky,bg:22}]]);P.Z.fusil=FU;
 return {VE:300,PEGA:Math.max(...hit)+50,CASA,propio:2,sale:BARRE-20,sones:hit.map(h=>[h-4,'g-filo',.95,.85]).sort((a,b)=>a[0]-b[0]),...P,monta:S=>{C.l=lienzo(S,C,90);C.l.g=U*.3;C.b=bayoC(S,C);C.l2=lienzo(S,C,1);const h0=Math.min(...C.T.map(q=>q.t)),h1=Math.max(...C.T.map(q=>q.t+q.h)),w=C.T[0].w,A=[(s>0?x0:x1)-s*w*.62,L(h0,h1,.36)],B=[(s>0?x1:x0)+s*w*.62,L(h0,h1,.60)],Z=[[BARRE+20,0],...C.T.map((q,i)=>[hit[i]+14,cl(Math.abs(q.x-A[0])/Math.abs(B[0]-A[0]))]).sort((a,b)=>a[0]-b[0]),[FIN+30,1]];C.tl=t=>{const u=t-FIN;if(t>BARRE+20&&u<680)tajo(C.l2,C.m['x:fx/est/tajo-largo.webp'],A,B,pista(Z.map(([a,b])=>[a,b,lin]),t),1-entre(u,300,680),U*3.3,1-entre(u,-40,150))}},
  extra:t=>{C.l.nuevo();C.l2.nuevo();C.tl(t);if(t>BARRE+70&&t<FIN+130)estela(C.l,u=>{const w=Math.max(BARRE+50,Math.min(u,FIN+20));return [C.abs('fusil',PUNTA,w),C.abs('fusil',[341,330],w)]},t,130);C.b(t,sube(t,VE+80,VE+200,CASA-420,CASA-300));
   C.T.forEach((q,i)=>{const u=t-hit[i];if(!q.h1&&u>=-6){q.h1=1;mueve(q,C,empuja(C,hit[i],.9),hit[i],hit[i]+500)}})}}},
// ================= ENTERRADOR (lo que le faltaba) =================
// Tierra a los ojos: clava la pala, agarra vuelo y les avienta la paletada en la cara
entTierra(C){const {U}=C,VE=210,CLAVA=560,ALZA=720,AVIENTA=830,PEGA=1010,FIN=1500,CASA=2020,PT=[532,84],
 P=poses(C,CASA,[[VE,{x:-.2,e:1.05,hombro:8,brazo:-5,cabeza:-9},sal],[CLAVA-140,{y:-.6,by:-.6,bg:-8,e:1.95,hombro:34,brazo:-40,cabeza:-4},sal,{e:reb}],[CLAVA,{x:.3,y:.5,g:3,bx:.4,by:1,bg:18,e:2.15,hombro:0,brazo:-158,cabeza:-10},ent],[ALZA,{x:-.6,y:.2,g:-3,bx:-.4,by:.6,bg:6,hombro:-6,brazo:-168}],[AVIENTA,{x:.8,y:-.5,g:5,bx:1,by:-.5,bg:14,e:2.3,hombro:44,brazo:-104,cabeza:-12},ent],[FIN,{x:.7,y:-.3,g:4,bg:12,e:2.25,hombro:40,brazo:-96}]]);
 return {VE,PEGA,CASA,propio:2,sale:ALZA+30,sones:[[CLAVA-4,'g-pesada',1.25,.7],[AVIENTA-10,'g-aire',.8,.8],[PEGA-10,'g-cuerpo',1.2,.8]],eco:{p:'brazo',de:ALZA+30,a:AVIENTA+60,ms:[20,40],op:[.42,.22]},...P,
  monta:S=>{C.punta=null;C.t0=(p=>{const f=terrones(S,C,8);return t=>{C.punta=p();f(t)}})(()=>C.abs('brazo',PT,CLAVA));C.te=C.T.map(q=>TIERRA(S,C,()=>C.abs('brazo',PT,AVIENTA),q,AVIENTA-14,PEGA));C.mt=C.T.map((q,i)=>suelta(S,C,'tierra-mancha'));C.po=C.T.map(()=>polvo(S,C,{n:9,w:4,ax:1.1,d:90,du:820,op:.9}))},
  extra:t=>{C.t0(t-CLAVA);C.te.forEach(f=>f(t));C.T.forEach((q,i)=>{const u=t-PEGA-i*24;C.po[i](q.x,q.y-U*.6,u);C.mt[i](q.x,q.y-q.h*.12+U*.0011*Math.max(0,u-160),u>0?U*7*(.4+.6*reb(cl(u/110))):0,i*70-20,u>0?.95*(1-entre(u,430,760)):0);if(!q.h1&&u>=-4){q.h1=1;mueve(q,C,empuja(C,PEGA,.6),PEGA,PEGA+480)}})}}},
// Medio enterrado: le da de plano en la cabeza y lo clava en la tierra hasta la mitad; luego se la aplana
entMedio(C){const {s,U}=C,q=C.T[0],VE=220,ALZA=620,PEGA=750,OTRA=1030,DOS=1160,TAPA=1760,CASA=2300,B=q.t+q.h,
 P=poses(C,CASA,[[VE,{x:-.3,e:1.05,hombro:8,brazo:-5,cabeza:-9},sal],[ALZA,{x:-1.1,y:-1,g:-6,m:0,bx:-.6,by:-1,bg:-14,e:2.05,hombro:48,brazo:-30,cabeza:-4},sal,{e:reb}],[PEGA,{x:0,y:0,g:8,m:1,bx:2,by:.9,bg:22,e:2.35,hombro:4,brazo:-146,cabeza:-8},ent],[PEGA+110,{y:1.2,m:1,bg:24},sal],[OTRA,{y:-1.4,m:.9,bg:6,hombro:36,brazo:-96}],[DOS,{y:1.5,m:1,bg:25,hombro:2,brazo:-148},ent],[TAPA-240,{y:1.4,m:1,bg:24,hombro:4,brazo:-146}]]);
 return {VE,PEGA,CASA,sale:ALZA-10,sones:[[PEGA-2,'g-pesada',.85,1],[PEGA+20,'g-hueso',.8,.9],[DOS-2,'g-pesada',1,.9]],eco:{p:'brazo',de:ALZA+25,a:PEGA+60,ms:[20,40],op:[.42,.22]},toca:{p:'brazo',pt:[532,84],t:PEGA+4,a:[0,-3.1]},...P,
  monta:S=>{C.mz=clava(S,C,'monton',85,.5,1);C.mo=clava(S,C,'monton',88,.5,1);C.punta=[q.x,B-U*2];C.te=terrones(S,C,16);C.t2=terrones(S,C,10);C.po=polvo(S,C,{n:10,w:3.4,ax:1.7})},
  extra:t=>{const e=reb(entre(t,PEGA,PEGA+150))*(1+.12*entre(t,DOS,DOS+60))*(1-io(entre(t,TAPA,TAPA+230)));C.mz(q.x,B+U*.35,U*9.6,0,e>.01?1:0,-1,e*.8);C.mo(q.x,B+U*1.05,U*10.6,0,e>.01?1:0,1,Math.max(0,e));C.te(t-PEGA);C.t2(t-DOS);C.po(q.x,B,t-PEGA);if(!C.h&&t>=PEGA-4){C.h=1;const f=HUNDIDO(C,PEGA,TAPA,2.1,DOS);mueve(q,C,f,PEGA,TAPA+300)}}}},
// ================= CORNETA (lo que le faltaba) =================
// A la carga: toca para arriba y los suyos se le vienen
corCarga(C){const {U}=C,VE=190,INH=500,SOPLA=620,PEGA=960,FIN=1230,CASA=1720,tr=t=>t>SOPLA&&t<FIN?sen(t*.16)*1.1:0,
 P=poses(C,CASA,[[VE,{bg:-2,e:1.04,cabeza:-6},sal],[INH,{y:.2,by:.2,bg:5,e:1.95,cabeza:-8,brazo:-8,'brazo-l':-6},sal,{e:reb}],[SOPLA,{y:-.4,by:.2,bg:-6,e:2.25,cabeza:4,brazo:4,'brazo-l':-14},sal],[FIN,{y:-.4,by:.2,bg:-7,e:2.3,cabeza:5,brazo:5,'brazo-l':-15}]],{k:t=>[tr(t)*.03,0,0],z:{cabeza:t=>tr(t),brazo:t=>tr(t)}});
 return {VE,PEGA,CASA,sale:SOPLA-20,...P,monta:S=>{C.l=lienzo(S,C,88)},extra:t=>{const l=C.l,p=C.abs('brazo',[404,70],t);l.nuevo();for(let i=0;i<8;i++){const u=(t-SOPLA-i*74)/760;if(u>0&&u<1)aro(l,p[0],p[1]+U*3*u,U*(.8+26*sal(u)),.6,U*.44*(1-u*.6),i%2?'#a8743a':'#f2d8a0',(1-u)*.95)}}}}
};
// ================= PIEZAS COMPARTIDAS =================
function REPTA(VE){return [[VE+170,{m:.03,by:.6,e:1.85,'brazo-i':30,'brazo-d':-8,cabeza:12},sal,{e:reb}],[VE+360,{m:.45,by:.25,bg:3,'brazo-i':-26,'brazo-d':24,cabeza:4},sal],[VE+430,{m:.47,by:.55}],[VE+620,{m:.86,by:.25,bg:-1,e:2.2,'brazo-i':30,'brazo-d':-18,cabeza:8},sal]]}
function pista0(T){return t=>t<=T[0][0]?T[0][1]:pista(T,t)}
// el brazo de la enfermera: hombro, codo y mano
const EN={S:[376,208],E:[368,294],M:[318,392],br(HA){let ut=NaN,v;return t=>{if(t!==ut){ut=t;v=codo(EN.S,EN.E,EN.M,HA(t),-1)}return v}}};
// el fusil del ciego: en el dibujo lo trae de bastón, agarrado de la boca. Para atacar lo corre en la mano hasta agarrarlo de la garganta y lo gira. F = [t, giro total, qué tanto lo corrió, curva]
const PIV=[339,276],GAR=[357,476],PUNTA=[331,170];
function fusilC(F){const a=F.map(q=>[q[0],q[1],q[3]]),b=F.map(q=>[q[0],q[2],q[3]]);return function(t){const g=pista(a,t),u=pista(b,t),G=[(GAR[0]-PIV[0])*u,(GAR[1]-PIV[1])*u],[x,y]=gi(g,G[0],G[1]);return [g,-x,-y]}}
// la bayoneta calada en la boca del fusil, con su estela
function bayoC(S,C){const p=clava(S,C,'bayoneta',90,.5,.13);return (t,o)=>{const h=C.abs('fusil',[340,286],t),g=ang(C,'fusil',[344,330],[340,286],t)-90;p(h[0],h[1],C.k*C.q.B(t)[3]*34,g,o)}}
// el que se hunde en la tierra hasta la mitad y luego se zafa
function HUNDIDO(C,a,b,k,dos){const {s,U}=C;return t=>{const z=reb(entre(t,a,a+140))*(1-reb(entre(t,b,b+260))),d=dos?.55*reb(entre(t,dos,dos+120))*(1-entre(t,b,b+120)):0,w=t>a+140&&t<b?sen((t-a)*.022):0;return {transform:`translateY(${(k*z+d)*U+w*U*.14}px) rotate(${s*2.4*z+w*1.5}deg)`}}}
// la paletada: terrones que vuelan de la pala a la cara
function TIERRA(S,C,de,q,t0,t1){const X=svg('svg',{class:'salX salM salA',viewBox:`0 0 ${C.R.width} ${C.R.height}`},S),r=C.azar,U=C.U,Q=[];X.style.cssText='left:0;top:0;width:100%;height:100%';for(let i=0;i<17;i++){const w=U*(.22+r()*r()*.8),V=6+Math.floor(r()*3);let d='';for(let j=0;j<V;j++){const a=j/V*PI*2+r()*.5,g=w*(.72+r()*.5);d+=(j?'L':'M')+(cos(a)*g).toFixed(1)+' '+(sen(a)*g*.82).toFixed(1)}const e=svg('path',{class:i%3?'salTi':'salTi salTc',d:d+'Z'},X);e.style.strokeWidth=U*.09;Q.push({e,x:(r()-.5)*q.w*.9,y:(r()-.6)*q.h*.55,a:U*(1.5+r()*3),d:r()*60,v:.85+r()*.4,g:(r()-.5)*900,bx:(r()-.5)*U*6,by:-r()*U*4})}let A;
 return t=>{if(t>=t0&&!A)A=de();Q.forEach(p=>{const u=(t-t0-p.d)/((t1-t0)*p.v);if(!A||u<=0||u>=2.1){p.e.style.opacity=0;return}p.e.style.opacity=u>1.5?1-(u-1.5)/.6:1;const B=[q.x+p.x,q.y+p.y],v=u-1,x=u<1?L(A[0],B[0],u):B[0]+p.bx*v,y=u<1?L(A[1],B[1],u)-sen(u*PI)*p.a:B[1]+p.by*v+U*7*v*v;p.e.setAttribute('transform',`translate(${x} ${y}) rotate(${p.g*u})`)})}}
// la rata que anda por abajo de la tela: un bulto con su luz y su sombra, y la cola de fuera
function BULTO(C,p,a,w,t,o){if(!(o>0))return;const l=C.lb,x=l.x,h=w*.66;l.usa();x.save();x.globalAlpha=o;x.translate(p[0],p[1]);x.lineCap='round';
 const co=()=>{x.beginPath();x.moveTo(-w*.8*cos(a),-w*.8*sen(a));for(let j=1;j<=9;j++){const d=w*(.8+j*.17),v=sen(j*.75-t*.02)*w*.13*j/5;x.lineTo(-d*cos(a)-v*sen(a),-d*sen(a)+v*cos(a))}};co();x.strokeStyle='#17100c';x.lineWidth=w*.24;x.stroke();co();x.strokeStyle='#b0746a';x.lineWidth=w*.12;x.stroke();
 x.rotate(a);const g=(cx,cy,r,c)=>{const q=x.createRadialGradient(cx,cy,0,cx,cy,r);c.forEach(([k,v])=>q.addColorStop(k,v));return q};x.scale(1,h/w);x.fillStyle=g(w*.1,w*.22,w*1.35,[[0,'rgba(12,8,6,.62)'],[.62,'rgba(12,8,6,.42)'],[1,'rgba(12,8,6,0)']]);x.beginPath();x.arc(w*.1,w*.22,w*1.35,0,7);x.fill();x.fillStyle=g(0,0,w,[[0,'rgba(120,108,82,.55)'],[.8,'rgba(84,74,54,.45)'],[1,'rgba(60,52,38,0)']]);x.beginPath();x.arc(0,0,w,0,7);x.fill();x.fillStyle=g(-w*.12,-w*.42,w*.7,[[0,'rgba(255,244,214,.62)'],[1,'rgba(255,244,214,0)']]);x.beginPath();x.arc(-w*.12,-w*.42,w*.7,0,7);x.fill();
 x.strokeStyle='rgba(20,14,10,.24)';x.lineWidth=w*.06;for(const k of [-.45,0,.42]){x.beginPath();x.moveTo(w*k,-w*.72);x.quadraticCurveTo(w*(k+.16),0,w*(k-.04),w*.74);x.stroke()}x.restore()}
// las ratas que corren: salen de A, llegan a B, muerden hasta FIN y se van corriendo para abajo. mv = lo que se mueve la carta con ellas encima
function RATAS(C,R,t,FIN,mv){const U=C.U;R.forEach((r,i)=>{const p=C.r[i],n=5;if(t<r.t0)return p('a',0,0,0,0,0);mv=mv||[0,0];
 if(t<r.t1){const z=entre(t,r.t0,r.t1),V=r.por,e=z,X=V?(e<.72?L(r.A[0],V[0],e/.72):L(V[0],r.B[0],(e-.72)/.28)):L(r.A[0],r.B[0],e),Y=V?(e<.72?L(r.A[1],V[1],e/.72):L(V[1],r.B[1]+mv[1],(e-.72)/.28)):L(r.A[1],r.B[1],e),dx=(V&&e<.72?V[0]:r.B[0])-r.A[0],x=X+sen(e*PI)*r.b,y=Y-abs(sen(z*PI*n+r.s0))*U*.55;return p(abs(dx)>U*9?(dx>0?'d':'c'):dx+r.b*.3>0?'b':'a',x,y,r.e*L(.6,1,Math.min(1,z*3)),sen(z*PI*n*2+r.s0)*8+(V&&e>.72?(r.g>0?-50:50)*.6:0),Math.min(1,z*8))}
 const f=t-FIN-i*14;if(f<0){const w=sen(t*.045+r.s0*3);return p(r.g>0?'b':'a',r.B[0]+mv[0]+w*U*.12,r.B[1]+mv[1]+sen(t*.06+r.s0)*U*.1,r.e*1.06,r.g*.6+w*9,1)}
 const z=cl(f/420),d=(r.B[0]>r.q.x?1:-1);p(d>0?'d':'c',r.B[0]+d*U*9*z,L(r.B[1],r.q.t+r.q.h+U*1.4,Math.min(1,z*2.2))-abs(sen(z*PI*4))*U*.5,r.e,d*L(24,0,z)+sen(z*PI*8)*7,1-entre(z,.6,1))})}
// la bola de ratas de la carta: cada una es una pieza; brinca hasta su lugar en el blanco, muerde (o se mete) y regresa a la carta
function RATCO(C,o){const {U}=C,PV={'rata-a':[350,480],'rata-b':[548,500],'rata-c':[245,405],'rata-d':[645,400]},Z={},E=1.07;
 o.LU.forEach((r,i)=>{const P=PV[r.n],t1=r.t0+r.ida,t2=t1+r.q0,t3=Math.min(o.CASA-120,t2+330),TA=r.n==='rata-c'||r.n==='rata-d'?2.5:1.95;
  Z[r.n]=t=>{if(t<=r.t0-170||t>=t3)return [t<o.VE?0:sen(t*.03+i*2)*2.2*sube(t,o.VE,o.VE+80,o.CASA-260,o.CASA-120)];if(t<r.t0){const e=entre(t,r.t0-170,r.t0);return [sen(e*PI)*(i%2?7:-7),0,sen(e*PI)*14,1+.05*sen(e*PI),1-.12*sen(e*PI)]}
   const B=[r.q.x+r.x*r.q.w,r.q.y+r.y*r.q.h],D=den(C,t,B),dx=D[0]-P[0],dy=D[1]-P[1],vu=(e,al)=>-sen(e*PI)*al*U/(C.k*E);
   if(t<t1){const e=entre(t,r.t0,t1),g=(dx>0?1:-1)*L(-24,26,e);return [g,dx*e,dy*e+vu(e,3.4),L(1,TA,sal(e)),L(1,TA,sal(e))]}
   if(t<t2){const u=t-t1,w=sen(u*.06+i)*(r.mete?.5:1);let k=1;if(r.mete)k=1-io(entre(t,r.mete[0]-60+i*30,r.mete[0]+60+i*30))+io(entre(t,r.mete[1]-60,r.mete[1]+40));const c=[r.q.x,r.q.y+r.q.h*.02],h=r.mete?den(C,t,mez(B,c,.35*(1-k))):D;return [(dx>0?20:-20)+w*12,h[0]-P[0]+w*9,h[1]-P[1]+sen(u*.08)*7,TA*Math.max(.001,k),TA*Math.max(.001,k)]}
   const e=entre(t,t2,t3),g=r.reb?360*(dx>0?-1:1)*(1-e):(dx>0?-18:18)*sen(e*PI);return [g,dx*(1-e),dy*(1-e)+vu(e,r.reb?6:3),L(TA,1,e),L(TA,1,e)]}});
 const MO=o.LU.map((r,k)=>({q:r.q,x:LIM(r.x+(r.x>0?.02:-.02),.26),y:LIM(r.y+.02,.3),g:k*47%60-30,e:2.7,t:r.mete?r.mete[0]+160+k*110:r.t0+r.ida+30}));
 return {VE:o.VE,PEGA:o.PEGA,CASA:o.CASA,propio:o.propio,sale:o.VE+230,sones:o.sones,K:t=>[sen(t*.07)*.06*sube(t,o.VE,o.VE+60,o.PEGA,o.PEGA+200),0,0],B:t=>[0,0,0,pista([[0,1],[o.VE,E,sal],[o.CASA-140,E],[o.CASA-20,1]],t)],Z,
  monta:S=>{if(o.mu)C.mm=mordiditas(S,C,MO)},extra:t=>{if(C.mm)C.mm(t,o.CASA-560);if(o.mu===1)C.T.forEach(q=>{if(!q.h1&&t>=o.PEGA-150){q.h1=1;mueve(q,C,x=>{const z=sube(x,o.PEGA-150,o.PEGA-60,o.PEGA+260,o.PEGA+460),w=sen(x*.085+q.x)*z;return {transform:`translate(${w*U*.2}px,${sen(x*.06)*z*U*.1}px) rotate(${w*1.9}deg)`}},o.PEGA-150,o.PEGA+480)}})}}}
// ================= SE APUNTAN =================
const F=(n,ci,mira,ca,pz,co,ex,mas)=>Object.assign({n,ci,mira,ca,pz,co,ex:ex||[],cj:CAJAS[n]},mas),RX=['ratas-rata-a','ratas-rata-b','ratas-rata-c','ratas-rata-d'];
DSALTO.apunta({
'z-caminante.jpg':F('caminante',[440,330],1,[404,168],[['mano-i',[330,318],'brazo-i'],['brazo-i',[352,200]],['cuerpo',null,'',1],['brazo-d',[500,162]],['cabeza',[404,168]]],{Manotazo:'camManotazo','Mordida podrida':'camMordida','Se te echa encima':'camEncima'},['polvo']),
'z-rezagado.jpg':F('rezagado',[420,440],-1,[322,392],[['cuerpo',null,'',1],['brazo-d',[446,392]],['brazo-i',[240,408]],['cabeza',[322,392]]],{'Mordida al tobillo':'rezMuerde','Se te cuelga de la pierna':'rezCuelga'},['polvo']),
'z-aullador.jpg':F('aullador',[440,420],1,[404,190],[['mano-i',[288,386],'brazo-i'],['brazo-i',[334,262]],['mano-d',[596,372],'brazo-d'],['brazo-d',[508,246]],['cuerpo',null,'',1],['cabeza',[404,190]]],{Mordida:'aulMordida',Aullido:'aulAullido','Llamado de caza':'aulCaza'}),
'z-portador.jpg':F('portador',[330,470],1,[322,250],[['cuerpo',null,'',1],['brazo-d',[474,286]],['cabeza',[322,250]]],{'Manotazo hinchado':'porManotazo','Vómito':'porVomito'},['acido-chorro','acido-gotita-1','acido-gotita-2','acido-mancha-1','acido-mancha-2','acido-vapor'],{luz:.42}),
'z-enfermera.jpg':F('enfermera',[440,330],-1,[412,172],[['mano-i',[368,294],'brazo-i'],['brazo-i',[376,208]],['cuerpo',null,'',1],['cabeza',[412,172]]],{'Jeringa sucia':'enfJeringa','Doble dosis':'enfDosis','Vuelve a la camilla':'enfLevanta',Vendaje:'enfVenda'},['jeringa','venda','venda-rollo','acido-vapor']),
'z-centinela.jpg':F('centinela',[430,430],-1,[434,228],[['cuerpo',null,'',1],['brazo-i',[364,276]],['cabeza',[434,228]]],{'Bayoneta oxidada':'cenBayoneta'},['bayoneta']),
'z-mula.jpg':F('mula',[520,470],-1,[386,204],[['pata-t2',[594,352]],['pata-d2',[368,382]],['cola',[684,232]],['cuerpo',null,'',1],['pata-t1',[652,326]],['pata-d1',[428,352]],['cuello',[386,204]]],{Coz:'mulCoz',Estampida:'mulEstampida'},['polvo','fx/fx-golpe-expl.webp'],{mi:{Coz:1}}),
'z-monaguillo.png':F('monaguillo',[440,380],-1,[448,184],[['brazo-i',[326,222],'manga-i'],['manga-i',[384,212]],['cuerpo',null,'',1],['cabeza',[448,184]]],{Campanazo:'monCampanazo','Campanilla de misa':'monCampanilla','Bendición torcida':'monBendicion'},['onda','alma','alma-morada']),
'z-cavador.png':F('cavador',[430,430],0,[426,298],[['cuerpo',null,'',1],['brazo-d',[578,246]],['brazo-i',[290,336]],['cabeza',[426,298]]],{Zarpa:'cavZarpa','Lo jala bajo tierra':'cavJala','Se entierra':'cavEntierra'},['monton','polvo']),
'z-madre-ratas.png':F('madre',[570,420],0,[562,238],[['cuerpo',null,'',1],['brazo-d',[686,240]],['cabeza',[562,238]]],{Mordida:'madRata','Alfombra de ratas':'madAlfombra','Se le trepan todas':'madTrepan'},['polvo',...RX]),
'z-ratas.png':F('ratas',[450,440],0,null,[['rata-c',[245,405]],['rata-d',[645,400]],['rata-a',[350,480]],['rata-b',[548,500]]],{'Mil mordidas':'ratMil','Se meten en la ropa':'ratRopa','Por todos lados':'ratTodos'}),
'z-centinela-ciego.png':F('ciego',[500,360],-1,[454,180],[['cuerpo',null,'',1],['fusil',PIV,'brazo-i'],['brazo-i',[418,206]],['cabeza',[454,180]]],{'Lanzazo a ciegas':'cieLanza','Barre con la lanza':'cieBarre'},['bayoneta','fx/imp/imp-tajo-1.webp','fx/imp/imp-tajo-2.webp','fx/est/tajo-largo.webp'],{luz:.12})
},CO);
// lo usa también dados-salto-tropa2.js
Object.assign(DSALTO._,{poses,V5,sube,sacude,tumba,empuja,tironea,polvo,estalla,mordiditas,cuadroT,ang,estela,arco});
// al Enterrador y a la Corneta, que ya se salían, se les suman los ataques que les faltaban
{const e=DSALTO.FIG['z-enterrador.png'],c=DSALTO.FIG['z-corneta.jpg'];Object.assign(e.co,{'Tierra a los ojos':'entTierra','Medio enterrado':'entMedio'});e.ex=[...(e.ex||[]),'polvo','monton','tierra-mancha'];Object.assign(c.co,{'A la carga':'corCarga'})}
})();
