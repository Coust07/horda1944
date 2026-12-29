// COMBATE CON DADOS · cómo cae cada quien (v0.99.203, Raúl, 29-dic 08:36: «si empieza», puntos 1 y 6 de la auditoría de animaciones).
// Antes todos se desvanecían igual. Ahora depende de con qué lo mataron: bala = se va de espaldas · filo = la carta se parte en dos · golpe = sale dando la vuelta · granada = vuela en pedazos ·
// fuego = se quema desde la orilla · agua bendita = se deshace en luz y se le va el alma · veneno y ácido = se derrite · desangrado = se vence solo. El crítico de bala le vuela la cabeza.
// A su modo: las ratas se desbandan · la Barricada se desarma · el Susurrador se vuelve humo · el Portador revienta · el Zapador vuela siempre.
// Los élites pesan más y los mini jefes primero se resisten. Los nuestros se doblan, se les cae el casco (a El Viejo, la pala) y hasta entonces se apagan; al levantarlos se enderezan y el casco les vuelve.
// Usa el motor de dados-salto.js (golpe con muere:1 y co:'mu…'). Solo es dibujo: nunca espera nadie a que acabe. DMUE.mata(o) · DMUE.tumba(o) · DMUE.para(o) · DMUE.trae() baja sus piezas
const DMUE=(()=>{if(typeof DSALTO==='undefined'||!DSALTO._.poses||!DSALTO._.lienzo)return null;
const {cl,L,sal,ent,io,reb,pista,GR,DIR,entre,clava,suelta,penumbra,gi}=DSALTO._;
// polvo del costalazo: sale por los dos lados y por atrás de la carta. Con o.im (humo, vapor) sale en bola y por enfrente. p(tiempo, x, y)
function polvo(S,C,o){const r=C.azar,U=C.U,du=o.du||620,Q=Array.from({length:o.n},(_,i)=>({p:clava(S,C,o.im||'polvo',o.im?o.z:3,.5,.5),a:r()*PI*2,h:i%2?1:-1,v:(.5+r())*(o.v||1),w:U*(o.w||3)*(.6+r()*.7),g:(r()-.5)*120,d:r()*(o.d==null?60:o.d),x:r()}));
 return (t,x,y)=>Q.forEach(q=>{const z=(t-q.d)/du;if(z<=0||z>=1)return q.p(0,0,0,0,0);const e=sal(z),f=Math.min(1,z*7)*(1-entre(z,.3,1));if(o.im)q.p(x+cos(q.a)*U*3.2*q.v*e,y+sen(q.a)*U*1.1*q.v*e-U*1.5*z,q.w*(.45+.75*e),q.g*z,.62*f);else q.p(x+q.h*(C.cw*(.22+.24*q.x)+U*2.5*q.v*e),y-U*(.2+.9*q.x*e),q.w*(.5+.7*e),q.g*z,.78*f,1,.8)})}
const PI=Math.PI,sen=Math.sin,cos=Math.cos,abs=Math.abs,NADA=[0,0,0,.001,.001],TIE=[1,2,3,4,6,8];
// ---------- lo que se baja una vez y sirve para todas ----------
const SA='fx/imp/imp-gota.webp',CH='fx/imp/imp-mancha.webp',SP='fx/imp/imp-salpicadura.webp',HU='fx/fx-humo.webp',HO='fx/imp/imp-hollin-1.webp',
 PZ=[SA,CH,SP,HU,HO,'fx/fx-golpe-expl.webp','fx/fx-flash.webp','fx/fx-lengua-1.webp','fx/fx-lengua-2.webp','fx/fx-lengua-3.webp',...TIE.map(i=>`fx/fx-tierra-${i}.webp`),'polvo','quema','quema-b','casco-us','zapador-pala','mam-diente','acido-mancha-1','acido-mancha-2','acido-gotita-1','acido-gotita-2','acido-vapor'],MU={};
let ok=0,pide=null;
const trae=()=>pide||(pide=Promise.all(PZ.map(p=>new Promise((si,no)=>{const i=new Image();i.onload=()=>i.decode?i.decode().then(si,si):si();i.onerror=no;i.src=p.includes('/')?p:DIR+p+'.webp';MU['x:'+p]=i}))).then(()=>{ok=1},()=>{pide=null}));
const quieto=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}},sabe=()=>{if(!ok)trae();return !!ok&&!quieto()};
// las piezas que se pintan muchas veces, ya chiquitas
const CHI={},chica=(k,w)=>{const q=k+w;if(CHI[q])return CHI[q];const i=MU['x:'+k],c=document.createElement('canvas');c.width=w;c.height=Math.round(w*i.naturalHeight/i.naturalWidth);c.getContext('2d').drawImage(i,0,0,c.width,c.height);return CHI[q]=c};
// ---------- lienzo chico, nada más alrededor de la carta ----------
function lienzoC(S,C,z){const U=C.U,d=Math.min(2,window.devicePixelRatio||1),x0=Math.max(0,C.ox-12*U),y0=Math.max(0,C.oy-C.ch/2-11*U),x1=Math.min(C.R.width,C.ox+12*U),y1=Math.min(C.R.height,C.oy+C.ch/2+6*U),c=document.createElement('canvas');
 c.className='salL';c.width=Math.max(1,Math.round((x1-x0)*d));c.height=Math.max(1,Math.round((y1-y0)*d));c.style.cssText=`left:${x0}px;top:${y0}px;width:${x1-x0}px;height:${y1-y0}px;z-index:${z}`;S.appendChild(c);const x=c.getContext('2d');let suc=0;
 return {x,c,nuevo(){x.setTransform(1,0,0,1,0,0);if(suc)x.clearRect(0,0,c.width,c.height);suc=0;x.setTransform(d,0,0,d,-x0*d,-y0*d);return x},usa(){suc=1}}}
// ---------- lo que sale volando: cae, rebota y se queda quieto. En U y segundos; s = dónde está el piso ----------
const cae=(p,ms)=>{const G=p.G||95;let t=ms/1000,x=p.x,y=p.y,vx=p.vx,vy=p.vy,a=p.a||0,w=p.w||0;
 for(let i=0;i<3;i++){const h=Math.max(0,p.s-y),tc=(-vy+Math.sqrt(vy*vy+2*G*h))/G;if(t<tc)return [x+vx*t,y+vy*t+G*t*t/2,a+w*t,i];
  x+=vx*tc;y=p.s;a+=w*tc;t-=tc;vy=-(vy+G*tc)*(p.r==null?.32:p.r);vx*=.5;w*=.4;if(abs(vy)<4)break}
 const q=(1-Math.exp(-t*7))/7;return [x+vx*q,p.s,a+w*q,3]};
// sangre que salta de un punto (x,y en px). o: n, v fuerza, an hacia dónde (grados, 0 = derecha), ab qué tanto se abre, t0, du cada cuánto sale la última
function sangre(C,x,y,o){const r=C.azar,U=C.U,b=C.oy+C.ch/2;return Array.from({length:o.n},()=>{const a=((o.an==null?-90:o.an)+(r()-.5)*(o.ab||140))/GR,v=(o.v||16)*(.35+r()*.85);return {x:x/U,y:y/U,vx:cos(a)*v,vy:sen(a)*v,s:b/U+(-1.6+r()*3),d:(o.w||.62)*(.35+r()*r()*1.5),t0:(o.t0||0)+r()*(o.du||40),r:0,k:.6+r()*.9}})}
function gotea(l,C,Q,t,o1,o2){const c=l.x,U=C.U,i=chica(SA,64),m=chica(CH,96),fo=1-entre(t,o1,o2);if(fo<=0)return;for(const q of Q){const u=t-q.t0;if(u<=0)continue;const [x,y,,n]=cae(q,u);l.usa();
  if(n>0){const e=Math.min(1,.5+(u%997)/300),w=q.d*U*2.1*q.k*e;c.globalAlpha=fo*.95;c.drawImage(m,x*U-w/2,y*U-w*.2,w,w*.4)}
  else{const vx=q.vx,vy=q.vy+95*u/1000,g=Math.atan2(vy,vx),es=1+Math.min(.9,Math.hypot(vx,vy)/30),w=q.d*U;c.globalAlpha=fo;c.save();c.translate(x*U,y*U);c.rotate(g);c.drawImage(i,-w*es/2,-w/2/Math.sqrt(es),w*es,w/Math.sqrt(es));c.restore()}}c.globalAlpha=1}
// terrones, dientes, astillas: imágenes chicas que caen y se quedan
function tira(C,k,x,y,o){const r=C.azar,U=C.U,b=C.oy+C.ch/2;return Array.from({length:o.n},()=>{const a=((o.an==null?-90:o.an)+(r()-.5)*(o.ab||150))/GR,v=(o.v||14)*(.5+r()*.8),q=Array.isArray(k)?k[Math.floor(r()*k.length)]:k;return {x:x/U+(r()-.5)*(o.dx||0),y:y/U,vx:cos(a)*v,vy:sen(a)*v,a:r()*360,w:(r()-.5)*1500,s:b/U+(-1.4+r()*2.4),i:chica(q,72),d:(o.w||.8)*(.55+r()*.9),t0:(o.t0||0)+r()*(o.du||30)}})}
function rueda(l,C,Q,t,o1,o2){const c=l.x,U=C.U,fo=1-entre(t,o1,o2);if(fo<=0)return;for(const q of Q){const u=t-q.t0;if(u<=0)continue;const [x,y,a]=cae(q,u),w=q.d*U,h=w*q.i.height/q.i.width;l.usa();c.globalAlpha=fo;c.save();c.translate(x*U,y*U);c.rotate(a/GR);c.drawImage(q.i,-w/2,-h/2,w,h);c.restore()}c.globalAlpha=1}
// ---------- la carta ----------
const quita=(K,q)=>K.querySelectorAll(q).forEach(e=>e.remove());
// otra copia de la carta como estaba, con su dibujo completo (para partirla, romperla o derretirla)
function foto(C,limpia){const K=C.o.carta.cloneNode(true);K.className=C.kk.className.replace(' salK','');K.removeAttribute('data-id');K.removeAttribute('data-dd');K.querySelectorAll('[data-dd],[data-tip]').forEach(e=>{e.removeAttribute('data-dd');e.removeAttribute('data-tip')});const i=K.querySelector('.pg i');if(i)i.style.width='0%';const v=K.querySelector('.vi');if(v)v.textContent='0';
 if(limpia)quita(K,'.es,.hb,.pc,.dl,.rv,.mu');K.style.animation='none';K.querySelectorAll('.fo').forEach(e=>e.style.animation='none');return K}
// el piso de abajo: la sombra y el charco
function piso(S,C){const e=document.createElement('div'),U=C.U;e.className='salSo';S.insertBefore(e,S.firstChild);return (x,y,w,h,o)=>{e.style.cssText=o>0?`opacity:${o};width:${w}px;height:${h}px;transform:translate(${x-w/2}px,${y-h/2}px)`:'opacity:0'}}
const charco=(S,C,k)=>{const p=clava(S,C,k||CH,1,.5,.5);return (x,y,w,o,g)=>p(x,y,w,g||0,o,1,.4)};
// con el cañonazo o el golpe la carta se prende de blanco un instante
const brinco=(C,t,FL)=>{const z=t<FL?1:1-entre(t,FL,FL+90);return z>0?`brightness(${1+1.5*z}) saturate(${1-.7*z})`:''};
// el muñeco: la cabeza se va con el golpe, los brazos se abren y lo que cuelga lo sigue. F = {cab,bra,col} en grados
const flojo=(C,F)=>{const f=C.f,Z={},r=C.azar;f.pz.forEach(([n,p,pa])=>{if((f.nada||[]).includes(n)||n==='cuerpo'||!p)return;const k=.7+r()*.55,l=p[0]<f.ci[0]?1:-1;
  Z[n]=/cabeza|cuello/.test(n)?t=>[F.cab(t)*k]:pa?t=>[l*F.col(t)*k]:/brazo|manga|hombro|alto|bulto/.test(n)?t=>[l*F.bra(t)*k]:t=>[l*F.col(t)*.4*k]});return Z};
const tres=(C,g,d)=>g?`${d?` translateY(${d.toFixed(1)}px)`:''} perspective(${(C.ch*5).toFixed(0)}px) rotateX(${g.toFixed(2)}deg)${d?` translateY(${(-d).toFixed(1)}px)`:''}`:'';   // d = qué tan abajo del centro está la bisagra
// para qué lado lo avienta: si le llegó de frente, para cualquiera de los dos. m = lo menos que se va de lado
// su número y su barra de vida en la copia que se anima
const vida=(C,n,p)=>{const v=C.kk.querySelector('.vi'),i=C.kk.querySelector('.pg i');if(v)v.textContent=n;if(i)i.style.width=100*p+'%'};
const lado=(C,m)=>{const h=C.o.h,s=abs(h)<.15?(C.azar()<.5?-1:1):h<0?-1:1;return s*Math.max(m,abs(h))};
const junta=(...L)=>L.flat().sort((a,b)=>a[0]-b[0]);
// ================= LAS MUERTES =================
// h = para dónde lo avienta el golpe (-1 a 1) · gr escopeta · cri crítico · rg 0 común, 1 élite, 2 mini jefe
const CO={
// ---------- de bala: la carta se va de espaldas con sus hoyos. Con escopeta sale aventada; con un crítico le vuela la cabeza ----------
muBala(C){const {U,o}=C,h=lado(C,.5),gr=o.gr?1:0,FL=55,SALE=200,PISO=gr?450:470,REB=PISO+120,QUI=PISO+230,APAGA=PISO+520,CASA=PISO+900,ca=o.cri&&C.f.pz.find(p=>/^(cabeza|cuello)$/.test(p[0])),b=C.oy+C.ch/2;
 const X=[[0,0],[FL,0],[FL+90,h*(gr?1.5:.7),sal],[PISO,h*(gr?2.6:1.3)],[QUI,h*(gr?2.8:1.45),sal]],Y=[[0,0],[FL,0],[FL+150,gr?-2:-.7,sal],[PISO,gr?-1.5:-.5,ent],[REB,gr?-1.75:-.62,sal],[QUI,gr?-1.5:-.5,ent]],R=[[0,0],[FL,0],[FL+110,h*(gr?8:5),sal],[PISO,h*(gr?15:9)],[QUI,h*(gr?13:8)]],
  RX=[[0,0],[FL,0],[FL+90,-5,sal],[SALE+40,5],[PISO,60,ent],[REB,50,sal],[QUI,58,ent]],ES=[[0,1],[FL,1],[SALE,gr?1.8:1.66,reb],[PISO,1.42],[QUI,1.3,sal]],GX=[[0,0],[FL,0],[SALE,h*1.5,sal],[QUI,h*.8]],GY=[[0,0],[FL,0],[SALE,-1.7,sal],[PISO,-.4],[QUI,-.1]],Gr=[[0,0],[FL,0],[SALE,h*23,sal],[QUI,h*11]],
  CB=[[0,0],[FL,0],[FL+70,h*42,sal],[PISO,h*20],[QUI,h*30]],BR=[[0,0],[FL,0],[SALE,72,sal],[PISO,46],[QUI,64,sal]],CL=[[0,0],[SALE,30,sal],[PISO,-14],[QUI,12]],Z=flojo(C,{cab:t=>pista(CB,t),bra:t=>pista(BR,t),col:t=>pista(CL,t)});
 const TH=150,zc=ca&&Z[ca[0]];if(ca)Z[ca[0]]=t=>t<TH?zc(t):NADA;                       // el crítico: la cabeza se va con el tirón y a los 150 ms ya no regresa
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:junta(ca?[[FL,'g-hueso',.9,.9]]:[],[[PISO-12,'g-cuerpo',.98,gr?1:.9],[REB+90,'g-cuerpo',1.2,.35]]),K:t=>[pista(X,t),pista(Y,t),pista(R,t)],T3:t=>tres(C,pista(RX,t)),B:t=>[pista(GX,t),pista(GY,t),pista(Gr,t),pista(ES,t)],Z,
  monta:S=>{C.kk.style.transformOrigin='50% 97%';C.so=piso(S,C);C.ch0=charco(S,C);C.l=lienzoC(S,C,92);const x=C.ox+h*U,y=C.oy-U*1.6;C.sa=sangre(C,x,y,{n:gr?26:ca?24:15,v:gr?26:20,an:-90+h*62,ab:gr?120:95,t0:FL,du:gr?60:90});if(ca){const p=[ca[1][0],ca[1][1]-46],j=C.f.cj&&C.f.cj[ca[0]]||[0,0,880,660],[hx,hy]=C.abs(ca[0],p,TH);C.pc=clava(S,C,ca[0],91,(p[0]-j[0])/j[2],(p[1]-j[1])/j[3]);C.a0=C.q.B(TH)[2]+zc(TH)[0];C.cz={x:hx/U,y:hy/U,vx:h*13,vy:-19,s:b/U+.4,w:(h<0?-1:1)*640,G:104};C.cw0=j[2]*C.k*C.q.B(TH)[3];C.sa.push(...sangre(C,hx,hy+U*.8,{n:20,v:25,an:-90+h*30,ab:70,t0:TH-10,du:260}))}C.pol=polvo(S,C,{n:gr?9:7,z:90,w:gr?3.6:3,du:620})},
  extra:t=>{const v=1-entre(t,APAGA,CASA-150),z=entre(t,PISO,APAGA);C.kk.style.opacity=v;C.kk.style.filter=brinco(C,t,FL)||(z>0?`brightness(${1-.5*z}) saturate(${1-.45*z})`:'');C.l.nuevo();
   const x=C.ox+pista(X,t)*U,g=entre(t,PISO,CASA-260);C.so(x,b-U*.3,C.cw*(1.05+.25*entre(t,FL,PISO)),U*2.2,.5*v*entre(t,FL+60,PISO));C.ch0(x-h*U*.2,b-U*1.5,U*(gr?9.5:8)*(.25+.75*sal(g)),g>0?1-entre(t,CASA-240,CASA):0,h*20);
   gotea(C.l,C,C.sa,t,CASA-320,CASA);if(C.pc){const u=t-TH;if(u>=0){const [a,c,g2]=cae(C.cz,u);C.pc(a*U,c*U,C.cw0,C.a0+g2,1-entre(t,CASA-330,CASA-60))}}
   C.pol&&C.pol(t-PISO+10,x,b-U*1.2)}}},
// ---------- de filo: un tajo de esquina a esquina y la mitad de arriba se resbala ----------
muFilo(C){const {U}=C,d=lado(C,1),FL=70,RES=130,CAEA=420,PISO=590,CAEB=360,PISB=690,APAGA=1020,CASA=1420,m0=19*d,b=C.oy+C.ch/2,ph=Math.atan2(C.ch*.38,C.cw)*d;
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:[[8,'g-filo',.8,1],[RES,'z-carne',1,.7],[PISO-10,'g-cuerpo',1.05,.8],[PISB-10,'g-cuerpo',.92,.85]],K:()=>[0,0,0],B:()=>[0,0,0,1],Z:{},
  monta:S=>{C.so=piso(S,C);C.ch0=charco(S,C);const y0=44-m0,y1=44+m0,mk=(P,z)=>{const e=foto(C);e.style.zIndex=z;e.style.clipPath=`polygon(${P})`;e.style.transformOrigin='50% 97%';const w=document.createElement('i');w.className='salCr';w.style.cssText=`transform:rotate(${ph}rad)`;e.appendChild(w);S.appendChild(e);e.style.visibility='hidden';return e};
   const Y=x=>44+(x-50)/50*m0;C.hA=mk(`-40% -60%,140% -60%,140% ${Y(140)}%,-40% ${Y(-40)}%`,30);C.hB=mk(`-40% ${Y(-40)}%,140% ${Y(140)}%,140% 140%,-40% 140%`,29);C.l=lienzoC(S,C,92);
   C.sa=[];for(let i=0;i<7;i++){const q=-.42+.84*i/6;C.sa.push(...sangre(C,C.ox+q*C.cw,C.oy-C.ch*.06+q*C.cw*Math.tan(ph),{n:5,v:19,an:-90-d*18,ab:75,t0:FL+i*9,du:210}))}C.pol=polvo(S,C,{n:7,z:90,w:3,du:600})},
  extra:t=>{const p=t>=FL;if(p&&!C.pa){C.pa=1;C.kk.style.visibility='hidden';C.hA.style.visibility=C.hB.style.visibility='visible'}const v=1-entre(t,APAGA,CASA-130),z=entre(t,PISO,APAGA+100),os=z>0?`brightness(${1-.45*z}) saturate(${1-.4*z})`:'';
   C.kk.style.filter=brinco(C,t,FL);
   // la de arriba se resbala por el corte y se voltea; la de abajo aguanta y luego se vence
   const e=entre(t,RES,CAEA),r=e*e*2.9*U+entre(t,FL,RES)*U*.18,f=entre(t,CAEA-60,PISO),q=entre(t,PISO,PISO+130),bo=sen(q*PI)*.5*U,dx=cos(ph)*r*d+d*f*1.9*U,dy=abs(sen(ph))*r+f*f*2.6*U-bo;
   C.hA.style.transform=`translate(${dx}px,${dy}px) rotate(${d*(e*5+f*24)}deg)${tres(C,f*f*46)}`;C.hA.style.filter=os;C.hA.style.opacity=v;
   const g=entre(t,CAEB,PISB),k=g*g,q2=entre(t,PISB,PISB+140);C.hB.style.transform=`translate(${-d*.35*U*e}px,0) rotate(${-d*4*e}deg)${tres(C,-3*e+k*61-sen(q2*PI)*7)}`;C.hB.style.filter=os;C.hB.style.opacity=v;
   C.l.nuevo();const c=C.l.x;
   // el tajo
   const w=entre(t,0,55),fu=1-entre(t,FL+20,FL+190);if(fu>0&&w>0){const l=C.cw*.98,cx=C.ox,cy=C.oy-C.ch*.06,ux=cos(ph)*d,uy=sen(ph)*d,a=-l,z1=-l+2*l*w;C.l.usa();c.save();c.translate(cx,cy);c.globalAlpha=fu;for(const [co,g1] of [['#17110c',.62],['#fff8e6',.36]]){c.fillStyle=co;c.beginPath();c.moveTo(ux*a,uy*a);const mx=(a+z1)/2,n=U*g1*(1.2-.5*w);c.quadraticCurveTo(ux*mx-uy*n,uy*mx+ux*n,ux*z1,uy*z1);c.quadraticCurveTo(ux*mx+uy*n,uy*mx-ux*n,ux*a,uy*a);c.fill()}c.restore()}
   const g3=entre(t,PISB-60,CASA-300);C.so(C.ox,b-U*.3,C.cw*1.2,U*2.2,.45*v*k);C.ch0(C.ox+d*U*.6,b-U*.7,U*10*(.25+.75*sal(g3)),g3>0?1-entre(t,CASA-220,CASA):0,d*14);gotea(C.l,C,C.sa,t,CASA-320,CASA);C.pol&&C.pol(t-PISO,C.ox+d*3.6*U,b+U*.4)}}},
// ---------- de un golpe: sale dando la vuelta, cae de lado y rebota. Escupe dientes ----------
muGolpe(C){const {U}=C,h=lado(C,1),FL=80,PISO=500,DOS=690,QUI=820,APAGA=1010,CASA=1400,b=C.oy+C.ch/2;
 const X=[[0,0],[FL,0],[PISO,h*4],[DOS,h*4.9],[QUI,h*5.05,sal]],Y=t=>t<FL?0:t<PISO?-sen(entre(t,FL,PISO)*PI)*4.2+1.9*entre(t,FL,PISO):1.9-sen(entre(t,PISO,DOS)*PI)*.6,R=[[0,0],[FL,0],[PISO,h*376,q=>1-Math.pow(1-q,1.5)],[DOS,h*383],[QUI,h*380,sal]],RX=[[0,0],[PISO-170,0],[PISO,58,ent],[PISO+95,47,sal],[DOS,59,ent]],ES=[[0,1],[FL,1],[190,1.4,reb],[PISO,1.3],[QUI,1.2]],
  Z=flojo(C,{cab:t=>h*pista([[0,0],[FL,0],[150,46,sal],[PISO,-12],[DOS,20],[QUI,14]],t),bra:t=>pista([[0,0],[FL,0],[190,-58,sal],[PISO,70],[DOS,38],[QUI,50]],t),col:t=>pista([[0,0],[190,-26],[PISO,30],[QUI,8]],t)});
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:[[FL-20,'g-hueso',1,.8],[PISO-12,'g-cuerpo',.95,1],[DOS-8,'g-cuerpo',1.12,.5]],K:t=>[pista(X,t),Y(t),pista(R,t)],T3:t=>tres(C,pista(RX,t)),B:t=>[h*pista([[0,0],[FL,0],[190,.9,sal],[QUI,.3]],t),pista([[0,0],[FL,0],[190,-.9,sal],[QUI,-.2]],t),h*pista([[0,0],[FL,0],[190,15,sal],[PISO,-6],[QUI,3]],t),pista(ES,t)],Z,
  monta:S=>{C.so=piso(S,C);C.ch0=charco(S,C);C.es=clava(S,C,'fx/fx-golpe-expl.webp',28,.5,.5);C.l=lienzoC(S,C,92);const x=C.ox+h*U,y=C.oy-U*2;C.sa=sangre(C,x,y,{n:11,v:18,an:h>0?-35:-145,ab:70,t0:FL,du:40});C.di=tira(C,'mam-diente',x,y,{n:3,v:19,an:h>0?-50:-130,ab:50,w:.62,t0:FL,du:20});C.pol=polvo(S,C,{n:7,z:90,w:3,du:600})},
  extra:t=>{const v=1-entre(t,APAGA,CASA-130),z=entre(t,PISO,APAGA+80);C.kk.style.opacity=v;C.kk.style.filter=brinco(C,t,FL)||(z>0?`brightness(${1-.45*z}) saturate(${1-.4*z})`:'');C.l.nuevo();const u=t-FL+45,x=C.ox+pista(X,t)*U;
   C.es(C.ox-h*U*.8,C.oy-U*1.4,U*9.5*(.4+.6*reb(cl(u/110))),-12+u*.02,u>0&&u<330?1-entre(u,150,330):0);C.so(x,b+U*1,C.cw*1.25,U*2,.4*v*entre(t,PISO-160,PISO));const g=entre(t,QUI-60,CASA-240);C.ch0(x+h*U*2.6,b+U*.7,U*4.8*(.3+.7*sal(g)),g>0?1-entre(t,CASA-220,CASA):0,20);
   gotea(C.l,C,C.sa,t,CASA-320,CASA);rueda(C.l,C,C.di,t,CASA-320,CASA);C.pol&&C.pol(t-PISO,x,b+U*1.1)}}},
// ---------- con una explosión: la carta se hace pedazos y salen volando la cabeza, los brazos y el cuerpo ----------
muExpl(C){const {U,o}=C,ve=o.verde,ma=o.madera,FL=ve?90:35,CASA=1480,APAGA=1120,b=C.oy+C.ch/2,r=C.azar,PV={},f=C.f,ti=(f.pz.length&&!ma),EX=1.42;
 // cada pieza del dibujo con su propio vuelo
 if(ti)f.pz.forEach(([n,p,pa])=>{if((f.nada||[]).includes(n)||pa)return;const q=p||f.ci,cb=/cabeza|cuello/.test(n),cu=n==='cuerpo',l=q[0]<f.ci[0]?-1:1;PV[n]={x:0,y:0,vx:cb?(r()-.5)*16:cu?(r()-.5)*7:l*(9+r()*10),vy:cb?-33-r()*7:cu?-16-r()*5:-20-r()*10,w:cu?(r()-.5)*260:(r()<.5?-1:1)*(420+r()*520),s:(b-C.arte(q[0],q[1])[1])/U+(cu?-1.2:-.4+r()*1.8),G:88,r:.26}});
 const Z={};f.pz.forEach(([n,p,pa])=>{if((f.nada||[]).includes(n))Z[n]=()=>NADA;else if(PV[n])Z[n]=t=>{const u=t-FL;if(u<=0)return [0];const [x,y,a]=cae(PV[n],u);return [a,x*U/C.k/EX,y*U/C.k/EX]}});
 const ES=[[0,1],[FL,1],[FL+110,EX,sal]];if(ti)C.kk.style.zIndex=31;
 return {VE:1,PEGA:1,CASA,sale:1e9,libre:1,sones:junta([[FL,'z-carne-pesada',1,.8]],ma?[[FL,'g-metralla',.8,.8],[430,'g-cuerpo',.8,.8]]:[[520,'g-cuerpo',1,.8],[690,'g-cuerpo',1.2,.45]],ve?[[FL,'g-acido',.85,1]]:[]),K:()=>[0,0,0],B:t=>[0,0,0,pista(ES,t)],Z,
  monta:S=>{C.so=piso(S,C);C.ho=charco(S,C,HO);C.ch0=charco(S,C,ve?'acido-mancha-1':CH);C.cu=C.kk;
   // los pedazos de la carta: abanico de nueve desde donde tronó, los más grandes otra vez a la mitad
   const cx=50+(r()-.5)*16,cy=56+(r()-.5)*14,n=8,An=[];let a0=r()*360;for(let i=0;i<n;i++)An.push(a0+360*(i+(r()-.5)*.55)/n);const bo=(a,k)=>{const x=cos(a/GR)*k,y=sen(a/GR)*k/1.3;return [cx+x,cy+y]},P=[];
   for(let i=0;i<n;i++){const a=An[i],c=i<n-1?An[i+1]:An[0]+360,A=bo(a,120),B=bo((a+c)/2,130),D=bo(c,120),k=.4+r()*.16,A1=[L(cx,A[0],k),L(cy,A[1],k)],D1=[L(cx,D[0],k),L(cy,D[1],k)];if(i%2)P.push([(a+c)/2,.8,[[cx,cy],A,B,D]]);else{P.push([(a+c)/2,.42,[[cx,cy],A1,D1]]);P.push([(a+c)/2,1,[A1,A,B,D,D1]])}}
   C.pe=P.map(([a,k,G])=>{const e=foto(C,k<.9);e.style.clipPath=`polygon(${G.map(p=>p[0].toFixed(1)+'% '+p[1].toFixed(1)+'%')})`;const mx=cl((cx+cos(a/GR)*38*k)/100),my=cl((cy+sen(a/GR)*34*k)/100);e.style.transformOrigin=`${mx*100}% ${my*100}%`;e.style.zIndex=ma?31:27;e.style.visibility='hidden';S.appendChild(e);const v=(ma?11:19)*(.7+r()*.6);return {e,q:{x:0,y:0,vx:cos(a/GR)*v*(ma?.7:1),vy:sen(a/GR)*v*.7-(ma?7:15)-r()*6,w:(r()-.5)*(ma?300:900),s:(1-my)*C.ch/U+(-1.2+r()*2.2),G:90,r:.28}}});
   C.l=lienzoC(S,C,92);const v=ma?0:ve?10:26;C.sa=v?sangre(C,C.ox,C.oy,{n:v,v:27,ab:300,t0:FL,du:60,w:.72}):[];C.ti=tira(C,ma?TIE.map(i=>`fx/fx-tierra-${i}.webp`):ve?['acido-gotita-1','acido-gotita-2']:TIE.map(i=>`fx/fx-tierra-${i}.webp`),C.ox,C.oy+U,{n:ma?12:ve?26:9,v:ve?27:22,ab:240,w:ve?.95:.85,t0:FL,du:50});
   if(ti&&f.cj&&f.cj.cuerpo){const y=C.kk.querySelector('.salF');[...y.querySelectorAll('img')].forEach(i=>{if(/-cuerpo\.webp$/.test(i.src))i.style.clipPath='polygon(0 0,100% 0,100% 84%,93% 92%,86% 83%,78% 95%,69% 86%,61% 97%,52% 85%,44% 94%,35% 86%,27% 96%,18% 84%,9% 93%,0 85%)'})}
   C.va=ve?polvo(S,C,{n:12,z:93,w:5.4,du:1050,im:'acido-vapor',v:1.7}):null;C.pol=polvo(S,C,{n:ma?14:8,z:90,w:ma?4.6:3.4,du:ma?900:700,v:ma?1.5:1})},
  extra:t=>{const p=t>=FL;if(p&&!C.pa){C.pa=1;C.pe.forEach(q=>q.e.style.visibility='visible');[...C.kk.children].forEach(e=>{if(!e.classList.contains('salF')||!ti)e.style.visibility='hidden'})}C.kk.style.filter=brinco(C,t,FL);const v=1-entre(t,APAGA,CASA-60);
   if(p){C.pe.forEach(({e,q})=>{const [x,y,a]=cae(q,t-FL);e.style.transform=`translate(${x*U}px,${y*U}px) rotate(${a}deg)`;e.style.opacity=v;e.style.filter=ve?'':`brightness(${1-.4*entre(t,FL,FL+160)})`});C.kk.style.opacity=v}
   C.l.nuevo();C.so(C.ox,b,C.cw*1.5,U*2.4,p?.35*v:0);if(!ma&&!ve)C.ho(C.ox,b-U*.6,U*12,p?.9*(1-entre(t,CASA-260,CASA)):0,0);const g=entre(t,FL+40,CASA-420);if(!ma)C.ch0(C.ox,b-U*.2,U*(ve?11:9)*(.3+.7*sal(g)),g>0?1-entre(t,CASA-240,CASA):0,10);
   gotea(C.l,C,C.sa,t,CASA-300,CASA);rueda(C.l,C,C.ti,t,CASA-300,CASA);if(C.va)C.va(t-FL,C.ox,C.oy);C.pol&&C.pol(t-(ma?380:470),C.ox,b)}}},
// ---------- quemado: prende por abajo, manotea, se hace negro y la carta se va comiendo desde la orilla ----------
muFuego(C){const {U,o}=C,luz=o.tp==='sagrado',hum=o.humo,FL=luz?60:40,Q0=luz?170:hum?120:230,Q1=luz?980:hum?860:1120,CASA=luz?1420:1520,b=C.oy+C.ch/2,r=C.azar,W=C.cw*1.32,H=C.ch*1.26,X0=C.ox-C.cw*.66,Y0=C.oy-C.ch*.64;
 const M=t=>luz||hum?0:sen(t*.045)*(1-entre(t,520,760)),KK=t=>[M(t)*.16,luz?-.5*entre(t,FL,CASA):0,M(t)*1.4],ES=[[0,1],[FL,1],[260,1.4,reb],[700,1.3],[CASA,1.2]],Z=flojo(C,{cab:t=>luz?0:(sen(t*.03)*16+8)*entre(t,FL,200)*(1-entre(t,600,900)),bra:t=>luz?0:(74+sen(t*.041)*40)*entre(t,FL,220)*(1-.4*entre(t,600,900)),col:t=>luz?0:sen(t*.037)*34*entre(t,FL,220)});
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:luz?[[FL,'rezo',1.25,.5]]:hum?[[FL,'g-psi',.7,.6]]:[[FL,'e-arde',1,.9],[Q1-120,'g-cuerpo',.8,.45]],K:KK,B:t=>luz||hum?[0,0,0,1]:[M(t)*.35,pista([[0,0],[FL,0],[260,-1,sal],[800,-.2]],t),M(t)*4,pista(ES,t)],Z:luz||hum?{}:Z,
  monta:S=>{C.so=piso(S,C);C.ho=charco(S,C,HO);
   // la carta va adentro de una ventana que se va comiendo la quemadura (quema.webp: 6x4 cuadros)
   const w=document.createElement('div'),e=document.createElement('div');w.className='salQm';e.className='salQb';for(const q of [w,e])q.style.cssText=`left:${X0}px;top:${Y0}px;width:${W}px;height:${H}px`;C.k0=-1;S.insertBefore(w,C.kk);w.appendChild(C.kk);C.kk.style.left=C.ox-C.cw/2-X0+'px';C.kk.style.top=C.oy-C.ch/2-Y0+'px';S.appendChild(e);C.w=w;C.e=e;e.style.clipPath=`inset(${C.ch*.135}px ${C.cw*.155}px ${C.ch*.115}px ${C.cw*.155}px round ${U*.3}px)`;if(luz){e.style.filter='brightness(2.1) saturate(.4) hue-rotate(12deg)';e.style.mixBlendMode='screen'}if(hum)e.style.filter='brightness(.12)';   // la orilla prendida nada más se ve sobre la carta
   if(luz){// el alma: el mismo dibujo en blanco, que se va para arriba
    const F=C.kk.querySelector('.salF');if(C.f.pz.length&&F){const G=document.createElement('div');G.className='ddC salAl';G.style.cssText=C.kk.style.cssText+`;left:${C.ox-C.cw/2}px;top:${C.oy-C.ch/2}px;z-index:93;opacity:0`;const f=F.cloneNode(true);f.querySelectorAll('.salW').forEach((q,i)=>{if(!i)q.style.opacity=0});G.appendChild(f);S.appendChild(G);C.al=G}
   }else if(!hum)C.fu=[-.36,-.02,.33,-.46,-.14,.18,.45].map((x,i)=>{const n=S.children.length,p=clava(S,C,`fx/fx-lengua-${1+i%3}.webp`,i<3?26:93,.5,.92);S.children[n].classList.add('salFu');return {p,x,i,k:(i<3?1.25:.62)*(.85+r()*.35),d:r()*160}});
   C.l=lienzoC(S,C,94);C.br=Array.from({length:luz?24:hum?0:32},()=>({x:C.ox+(r()-.5)*C.cw*1.05,y:b-r()*C.ch*.9,t0:Q0-60+r()*(Q1-Q0),vx:(r()-.5)*3.4,vy:-(luz?5:7)-r()*8,w:(luz?.27:.2)*(.6+r()),f:r()*7,c:r()<.55,du:520+r()*420}));
   C.hu=polvo(S,C,{n:hum?13:luz?0:9,z:hum?91:2,w:hum?5:4.4,du:hum?1000:1250,im:HU,v:hum?.9:1.2,d:hum?60:420})},
  extra:t=>{const N=24,z=entre(t,Q0,Q1),k=Math.min(N-1,Math.floor(z*N)-1);if(k!==C.k0){C.k0=k;const p=`${(k%6)*20}% ${Math.floor(k/6)*100/3}%`;if(k<0){C.w.classList.remove('on');C.e.style.opacity=0}else{C.w.classList.add('on');C.w.style.webkitMaskPosition=C.w.style.maskPosition=C.e.style.backgroundPosition=p;C.e.style.opacity=1}}
   if(z>=1){C.w.style.visibility='hidden';C.e.style.opacity=0}const q=KK(t);C.e.style.transform=`translate(${q[0]*U}px,${q[1]*U}px) rotate(${q[2]}deg)`;
   C.kk.style.filter=brinco(C,t,FL)||(luz?`brightness(${1+1.6*entre(t,FL,Q0+240)}) saturate(${1-.7*entre(t,FL,Q0+240)}) sepia(${.5*entre(t,FL,Q0+240)})`:`brightness(${1-(hum?.75:.62)*entre(t,140,560)}) saturate(${1-.5*entre(t,140,560)})`);
   C.l.nuevo();const c=C.l.x,v=1-entre(t,CASA-240,CASA);C.so(C.ox,b,C.cw*1.1,U*1.8,.35*(1-z));if(!luz)C.ho(C.ox,b-U*.2,U*9,entre(t,Q0+100,Q0+500)*.85*v,0);
   if(C.fu)C.fu.forEach(f=>{const u=t-f.d*.5,g=entre(u,20,240)*(1-entre(u,Q1-260+f.d,Q1+40+f.d)),y=b+U*.25-C.ch*(f.i<3?.5:.34)*cl(z*1.2-.1);f.p(C.ox+f.x*C.cw+sen(u*.011+f.i)*U*.2,y,U*(2.3+1.1*g)*f.k*(g>0?1:0),sen(u*.02+f.i)*6,g>0?Math.min(1,g*1.6):0,Math.floor(u/140)%2?1:-1,(.55+.6*g)*(1+.13*sen(u*.036+f.i*2)))});
   if(C.al){const u=entre(t,Q0-40,CASA-60);C.al.style.opacity=.85*entre(t,Q0-40,Q0+160)*(1-entre(t,CASA-420,CASA-60));C.al.style.transform=`translate(${sen(t*.006)*U*.35}px,${-sal(u)*U*5.4}px) scale(${1+.12*u})`}
   // brasas y ceniza; en la luz, destellos
   for(const f of C.br){const u=t-f.t0;if(u<=0||u>f.du)continue;const a=1-entre(u,f.du*.55,f.du),x=f.x+f.vx*U*u/1000+sen(u*.008+f.f)*U*.5,y=f.y+f.vy*U*u/1000,w=f.w*U;C.l.usa();c.globalAlpha=a;if(luz){const e=w*(1.2+.8*sen(u*.02+f.f));c.fillStyle='#fff6d2';c.beginPath();c.moveTo(x,y-e*2);c.quadraticCurveTo(x,y,x+e*1.3,y);c.quadraticCurveTo(x,y,x,y+e*2);c.quadraticCurveTo(x,y,x-e*1.3,y);c.quadraticCurveTo(x,y,x,y-e*2);c.fill()}else{c.save();c.translate(x,y);c.rotate(u*.01+f.f);c.fillStyle='#160d08';c.fillRect(-w*.8,-w*.62,w*1.6,w*1.24);c.fillStyle=f.c?'#ff9a3c':'#ffd98a';if(f.c||u<240)c.fillRect(-w*.42,-w*.3,w*.84,w*.6);c.restore()}}c.globalAlpha=1;
   if(C.hu)C.hu(t-(hum?Q0-60:Q0+40),C.ox,hum?C.oy:C.oy-C.ch*(.3+.3*z))}}},
// ---------- veneno y ácido: se derrite en tiras, cada una a su paso, y queda el charco ----------
muDerrite(C){const {U}=C,FL=50,T0=110,T1=1010,CASA=1480,b=C.oy+C.ch/2,r=C.azar,N=17,D=[],f1=r()*6,f2=r()*6;for(let i=0;i<N;i++)D.push(cl(.5+.32*sen(i*.62+f1)+.2*sen(i*1.45+f2)+(r()-.5)*.16));
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:[[FL,'g-acido',.9,.9],[620,'g-acido',.7,.5]],K:t=>[sen(t*.05)*.1*(1-entre(t,200,400)),0,0],B:()=>[0,0,0,1],Z:{},
  monta:S=>{C.so=piso(S,C);C.ch0=charco(S,C,'acido-mancha-1');const V=document.createElement('div');V.className='salDe';V.style.cssText=`height:${b+U*.25}px`;S.appendChild(V);C.V=V;C.ti=D.map((d,i)=>{const e=foto(C,1);const a=i?i/N*100:-30,z=i<N-1?100-(i+1)/N*100:-30;e.style.clipPath=`inset(-30% ${z-.25}% -30% ${a-.25}%)`;e.style.visibility='hidden';V.appendChild(e);return {e,d}});
   C.l=lienzoC(S,C,93);C.go=Array.from({length:22},()=>({x:(r()-.5)*C.cw*1.05,t0:T0+r()*760,v:.5+r(),w:.4+r()*.7}));C.bu=Array.from({length:9},()=>({x:(r()-.5)*U*7,y:(r()-.5)*U*1.6,t0:300+r()*760,w:.5+r()*.8}));C.va=polvo(S,C,{n:9,z:92,w:4.4,du:1150,im:'acido-vapor',v:.8,d:420})},
  extra:t=>{if(t>=FL&&!C.pa){C.pa=1;C.kk.style.visibility='hidden';C.ti.forEach(q=>q.e.style.visibility='visible')}C.kk.style.filter=brinco(C,t,FL);const ve=entre(t,FL,420);
   C.ti.forEach(({e,d},i)=>{const u=entre(t,T0+d*330,T1-120+d*170),y=u*u*(3-2*u)*C.ch*1.06;e.style.transform=`translate(${sen(t*.007+i*.5)*U*.14*entre(t,T0,400)}px,${y}px) scale(1,${1+.24*sen(u*PI)})`;e.style.filter=`sepia(${ve*.85}) hue-rotate(${ve*46}deg) saturate(${1+ve*1.5}) brightness(${1-.3*ve})`});
   C.l.nuevo();const c=C.l.x,g1=chica('acido-gotita-1',48),v=1-entre(t,CASA-280,CASA);
   for(const g of C.go){const u=t-g.t0;if(u<=0||u>420)continue;const w=g.w*U,y=b-C.ch*(.1+.75*(1-entre(g.t0,T0,900)))+u*u*.000042*U*g.v*4;if(y>b+U*.4)continue;C.l.usa();c.globalAlpha=1;c.drawImage(g1,C.ox+g.x-w/2,y-w*.8,w,w*1.6)}
   C.so(C.ox,b,C.cw*1.2,U*2,.35*v);const p=entre(t,T0+80,T1);C.ch0(C.ox,b-U*.1,U*12*(.2+.8*sal(p)),p>0?v:0,8);
   for(const g of C.bu){const u=t-g.t0;if(u<=0||u>360)continue;const e=u<240?sal(u/240):1.25,w=g.w*U*e;C.l.usa();c.globalAlpha=(u<240?1:1-(u-240)/120)*v;c.strokeStyle='#16210a';c.lineWidth=U*.11;c.fillStyle=u<240?'#a9d13c':'transparent';c.beginPath();c.ellipse(C.ox+g.x,b+g.y*.4-w*.3,w*.6,w*.5,0,0,7);if(u<240)c.fill();c.stroke();if(u<240){c.fillStyle='#f2ffc2';c.beginPath();c.ellipse(C.ox+g.x-w*.18,b+g.y*.4-w*.45,w*.13,w*.09,0,0,7);c.fill()}}c.globalAlpha=1;
   C.va(t-140,C.ox,b-U*2)}}},
// ---------- desangrado (y lo que no trae otra): se le va la fuerza, agacha la cabeza y se vence despacio ----------
muVence(C){const {U}=C,h=lado(C,1),FL=40,VEN=430,PISO=820,REB=930,CASA=1560,APAGA=1200,b=C.oy+C.ch/2;
 const Y=[[0,0],[FL,0],[VEN,.55],[PISO,.1,ent],[REB,-.05,sal],[REB+100,.1]],R=[[0,0],[VEN,h*5],[PISO,h*17,ent],[REB+60,h*15]],RX=[[0,0],[VEN,-6],[PISO,60,ent],[REB,53,sal],[REB+100,58,ent]],Z=flojo(C,{cab:t=>h*pista([[0,0],[VEN,30],[PISO,16],[REB+60,28]],t),bra:t=>pista([[0,0],[VEN,-14],[PISO,38],[REB+60,48]],t),col:t=>pista([[0,0],[VEN,-10],[PISO,22]],t)});
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:[[FL,'e-sangra',.9,.6],[PISO-12,'g-cuerpo',.9,.85]],K:t=>[h*pista([[0,0],[VEN,.3],[PISO,1.2]],t),pista(Y,t),pista(R,t)],T3:t=>tres(C,pista(RX,t)),B:t=>[h*pista([[0,0],[VEN,.5],[PISO,.4]],t),pista([[0,0],[VEN,.3],[PISO,-.2]],t),h*pista([[0,0],[VEN,8],[PISO,5]],t),pista([[0,1],[FL,1],[VEN,1.2],[PISO,1.18]],t)],Z,
  monta:S=>{C.kk.style.transformOrigin='50% 97%';C.so=piso(S,C);C.ch0=charco(S,C);C.l=lienzoC(S,C,92);C.sa=sangre(C,C.ox,C.oy-U,{n:14,v:5,an:90,ab:120,t0:FL,du:560});C.pol=polvo(S,C,{n:6,z:90,w:2.8,du:600})},
  extra:t=>{const v=1-entre(t,APAGA,CASA-130),z=entre(t,120,APAGA);C.kk.style.opacity=v;C.kk.style.filter=`brightness(${1-.5*z}) saturate(${1-.6*z})`;C.l.nuevo();const g=entre(t,FL,CASA-420);C.so(C.ox,b-U*.2,C.cw*1.2,U*2,.45*v*entre(t,VEN,PISO));C.ch0(C.ox+h*U*.4,b-U*.5,U*10.5*(.2+.8*sal(g)),1-entre(t,CASA-240,CASA),h*12);gotea(C.l,C,C.sa,t,CASA-320,CASA);C.pol&&C.pol(t-PISO,C.ox+h*U*1.4,b-U*1.2)}}},
// ---------- las ratas se desbandan y la carta se queda vacía ----------
muRatas(C){const {U}=C,FL=50,PISO=620,CASA=1260,b=C.oy+C.ch/2,r=C.azar,RA=['rata-a','rata-b','rata-c','rata-d'].filter(n=>C.m[n]),NA=()=>NADA,Z={};C.f.pz.forEach(p=>Z[p[0]]=t=>t<FL?[0]:NADA);
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:[[FL,'mam-aire-1',1.5,.35],[PISO-10,'g-cuerpo',1.2,.6]],K:t=>[0,pista([[0,0],[FL,0],[PISO,-.4,ent]],t),pista([[0,0],[FL,0],[PISO,6,ent]],t)],T3:t=>tres(C,pista([[0,0],[180,-4,sal],[PISO,60,ent],[PISO+110,52,sal],[PISO+210,58,ent]],t)),B:()=>[0,0,0,1],Z,
  monta:S=>{C.kk.style.transformOrigin='50% 97%';C.so=piso(S,C);C.l=lienzoC(S,C,92);C.sa=sangre(C,C.ox,C.oy,{n:9,v:14,ab:200,t0:FL,du:40});C.ra=Array.from({length:10},(_,i)=>{const n=RA[i%RA.length],a=(-165+330*((i+.5)/10)+(r()-.5)*24)/GR+PI/2;return {p:clava(S,C,n,90+i%4,.5,.7),c:C.f.cj?C.f.cj[n]:null,a,v:15+r()*13,x:(r()-.5)*4,y:(r()-.2)*3,e:1.05+r()*.5,d:r()*130,l:cos(a)<0,n}});C.pol=polvo(S,C,{n:6,z:90,w:2.8,du:560})},
  extra:t=>{const v=1-entre(t,PISO+260,CASA-120);C.kk.style.opacity=v;C.kk.style.filter=brinco(C,t,FL)||`brightness(${1-.45*entre(t,PISO,PISO+260)})`;C.l.nuevo();C.so(C.ox,b-U*.2,C.cw,U*2,.4*v);gotea(C.l,C,C.sa,t,CASA-320,CASA);
   C.ra.forEach(q=>{const u=t-FL-q.d;if(u<=0)return q.p(0,0,0,0,0);const s=u/1000,k=1-Math.exp(-s*5),x=C.ox+(q.x+cos(q.a)*(q.v*s))*U,y=C.oy+(q.y+sen(q.a)*q.v*s*.62+3.2*k)*U-abs(sen(u*.02))*U*.7,mi=/[ad]$/.test(q.n)?1:/b$/.test(q.n)?-1:1;q.p(x,y,(q.c?q.c[2]*C.k:U*2)*q.e*1.35,sen(u*.02)*9,1-entre(u,470,760),(q.l?1:-1)*mi,1)});C.pol&&C.pol(t-PISO,C.ox,b-U)}}},
// ================= LOS NUESTROS =================
// se dobla, se le cae el casco y hasta entonces se apaga. Acaba en la misma pose que su carta de caído
nuCae(C){const {U,o}=C,em=o.em/U,y1=o.atr?.3:.7,FI=[.1219*y1*em,.9925*y1*em,-7],h=abs(o.h)<.2?(C.azar()<.5?-1:1):o.h<0?-1:1,FL=70,DOB=400,QUI=640,V0=980,CASA=1620,b=C.oy+C.ch/2,pa=o.cosa==='zapador-pala';
 const X=[[0,0],[FL,0],[190,h*.55,sal],[DOB,FI[0]*1.2],[QUI,FI[0]]],Y=[[0,0],[FL,0],[200,-.75,sal],[DOB,FI[1]+1.15,ent],[DOB+130,FI[1]-.1,sal],[QUI,FI[1]]],R=[[0,0],[FL,0],[190,h*7,sal],[DOB,-13,ent],[DOB+120,-5,sal],[QUI,-7]];
 const RX=[[0,0],[FL,0],[200,20,sal],[DOB,-50,ent],[DOB+130,-22,sal],[QUI+60,0,sal]];
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:junta(pa?[[560,'mam-metal-1',1.15,.35]]:[[575,'casco',1,.8],[820,'casco',1.2,.35]]),K:t=>[pista(X,t),pista(Y,t),pista(R,t)],T3:t=>tres(C,pista(RX,t),C.ch*.38),B:()=>[0,0,0,1],Z:{},
  monta:S=>{vida(C,0,0);C.so=piso(S,C);C.pol=polvo(S,C,{n:6,z:32,w:2.6,du:560});C.l=lienzoC(S,C,35);C.sa=sangre(C,C.ox-h*U,C.oy-U,{n:8,v:15,an:-90+h*30,ab:90,t0:FL,du:50});C.ca=clava(S,C,o.cosa,o.atr?31:36,.5,.62);C.cq={x:C.ox/U+(o.cx||0),y:(C.oy-C.ch*.27)/U,vx:-h*6.4,vy:-19,s:b/U+.35,G:92,r:.4}},
  extra:t=>{const cu=C.kk.querySelector('.cu'),g=entre(t,300,900);if(cu)cu.style.filter=t<FL+90?brinco(C,t,FL):`grayscale(${g}) brightness(${1-.58*g})`;C.l.nuevo();gotea(C.l,C,C.sa,t,1000,1300);C.so(C.ox,b+U*.4,C.cw*1.05,U*1.7,.4*(1-entre(t,V0,V0+120)));
   // el casco: brinca, rebota y se queda meciéndose junto a él
   const u=t-FL-50;if(u>0){const [x,y]=cae(C.cq,u),A=pa?-h*(360+76):-h*350,m=sen(u*.012)*13*Math.exp(-Math.max(0,u-760)/230)*entre(u,620,800),gi_=A*(1-Math.exp(-u/300))+m;C.ca(x*U,y*U,U*(pa?1.75:3.1)*(.6+.4*sal(cl(u/120))),gi_,1-entre(t,CASA-260,CASA))}else C.ca(0,0,0,0,0);
   C.pol&&C.pol(t-DOB+10,C.ox,b+U*.2);if(t>=V0&&!C.dz){C.dz=1;C.destapa()}if(C.dz)C.kk.style.opacity=1-entre(t,V0,V0+130)}}},
// le dan la mano: se endereza de un jalón, le vuelve el color y el casco le cae en la cabeza
nuPara(C){const {U,o}=C,em=o.em/U,y1=o.atr?.3:.7,FI=[.1219*y1*em,.9925*y1*em,-7],JA=130,ARR=430,V0=640,CASA=860,b=C.oy+C.ch/2,pa=o.cosa==='zapador-pala';
 return {VE:1,PEGA:1,CASA,sale:1e9,sones:pa?[]:[[470,'casco',1.05,.6]],K:t=>[pista([[0,FI[0]],[JA,FI[0]*1.3,sal],[ARR,0,sal]],t),pista([[0,FI[1]],[JA,FI[1]+.4,sal],[ARR-60,-.75,sal],[ARR+110,.12],[V0-40,0]],t),pista([[0,-7],[JA,-10,sal],[ARR-40,3.4,sal],[ARR+110,-1],[V0-40,0]],t)],B:()=>[0,0,0,1],Z:{},
  monta:S=>{C.so=piso(S,C);C.kk.classList.remove('ko');C.kk.querySelectorAll('.mu,.rv').forEach(e=>e.style.transition='opacity .14s');C.pol=polvo(S,C,{n:5,z:32,w:2.4,du:520});C.ca=clava(S,C,o.cosa,36,.5,.62)},
  extra:t=>{if(t>=ARR-60&&!C.vv){C.vv=1;vida(C,o.vi,o.pg)}const cu=C.kk.querySelector('.cu'),g=1-entre(t,JA,ARR+40),lu=sen(entre(t,ARR-120,V0)*PI);if(cu)cu.style.filter=`grayscale(${g}) brightness(${1-.58*g+.4*lu})`;if(t>60)C.kk.querySelectorAll('.mu').forEach(e=>e.style.opacity=0);if(t>ARR)C.kk.querySelectorAll('.rv').forEach(e=>e.style.opacity=o.rev?1:0);C.so(C.ox,b+U*.3,C.cw,U*1.6,.35*(1-entre(t,V0-120,V0)));
   if(!pa){const u=entre(t,180,470),x=C.ox+L(3.4,(o.cx||0),u)*U,y=L(b-U*.6,C.oy-C.ch*.36,u)-sen(u*PI)*U*3.6+(t>470?-sen(entre(t,470,560)*PI)*U*.4:0);C.ca(x,y,U*3*(1-.12*u),L(-150,-6,sal(u)),entre(t,180,230)*(1-entre(t,540,660)))}
   C.pol&&C.pol(t-JA,C.ox,b+U*.2);if(t>=V0&&!C.dz){C.dz=1;C.destapa()}if(C.dz)C.kk.style.opacity=1-entre(t,V0,V0+110)}}}};
// ---------- el mini jefe se resiste: tiembla tres veces mientras todo se oscurece, y luego muere como los demás, más despacio ----------
const jefe=(q,C)=>{const D=760,{U}=C,k0=t=>{const z=entre(t,0,D),p=[90,330,570].reduce((a,x)=>a+(t>x?Math.exp(-(t-x)/90):0),0);return [z,p]};let pe=null,sa=null,n=0;
 return Object.assign({},q,{CASA:q.CASA+D,sones:junta([[90,'mam-hueso-1',.8,.8],[330,'mam-hueso-2',.75,.9],[570,'mam-hueso-3',.7,1]],(q.sones||[]).map(a=>[a[0]+D,...a.slice(1)])),
  K:t=>{if(t>=D)return q.K(t-D);const [z,p]=k0(t);return [sen(t*.09)*(.12+.5*p),-.25*p,sen(t*.07)*(1+3*p)]},T3:q.T3?t=>t>=D?q.T3(t-D):'':null,
  B:t=>{if(t>=D){const a=q.B(t-D),e=1-entre(t-D,0,160);return [a[0],a[1]-e*.5,a[2],Math.max(a[3],1+.34*e)]}const [z,p]=k0(t);return [sen(t*.05)*.5*p,-.5*sal(z)-.4*p,sen(t*.06)*5*p,1+.34*sal(z)+.1*p]},
  Z:Object.fromEntries(C.f.pz.filter(p=>p[1]&&!(C.f.nada||[]).includes(p[0])).map(([m,p,pa],i)=>[m,t=>{const a=q.Z[m]?q.Z[m](Math.max(0,t-D)):[0];if(t>=D+160)return a;const [z,g]=k0(Math.min(t,D)),l=p[0]<C.f.ci[0]?1:-1,e=1-entre(t,D,D+160),w=(sen(t*.024+i*1.7)*17*z+l*24*g)*e;return Array.isArray(a)?[a[0]+w,...a.slice(1)]:a+w}])),
  monta:S=>{pe=penumbra(S);if(q.monta)q.monta(S);const l=lienzoC(S,C,95);sa=[l,[90,330,570].flatMap(x=>sangre(C,C.ox+(C.azar()-.5)*C.cw*.5,C.oy-U,{n:9,v:19,ab:150,t0:x,du:50}))]},
  extra:t=>{pe(C.ox,C.oy,C.ch*1.25,.62*entre(t,0,260)*(1-entre(t,q.CASA+D-500,q.CASA+D-120)));sa[0].nuevo();gotea(sa[0],C,sa[1],t,D+700,D+1000);while(n<3&&t>=[90,330,570][n]){n++;if(C.o.tiembla)C.o.tiembla(.45,260)}if(q.extra)q.extra(Math.max(0,t-D));if(t<D)C.kk.style.filter=`brightness(${1+.9*k0(t)[1]})`}})};
// ================= QUIÉN MUERE CÓMO =================
const CLA={bala:'muBala',filo:'muFilo',golpe:'muGolpe',trueno:'muGolpe',mordida:'muFilo',expl:'muExpl',fuego:'muFuego',sagrado:'muFuego','ácido':'muDerrite',veneno:'muDerrite',gas:'muDerrite',sangre:'muVence'};
let viv=0,hasta=0;   // hasta = cuándo acaba de verse la última
const dura=g=>{hasta=Math.max(hasta,performance.now()+g.CASA-280);return g};
function mata(o){if(!sabe()||!o.carta||!o.capa||viv>5)return null;const ras=o.ras||[];let co=CLA[o.tp]||'muVence',x={};
 if(/z-ratas/.test(o.img)&&DSALTO.FIG[o.img])co='muRatas';else if(/barricada|obus/.test(o.img)){co='muExpl';x.madera=1}else if(ras.includes('etereo')&&o.tp!=='sagrado'){co='muFuego';x.humo=1;x.tp='humo'}else if(ras.includes('gas')){co='muExpl';x.verde=1}else if(ras.includes('explota'))co='muExpl';
 {const i=o.carta.querySelector('.pg i'),v=o.carta.querySelector('.vi');if(i)i.style.width='0%';if(v)v.textContent='0'}
 const rg=o.rg||0,q=Object.assign({},o,{muere:1,mm:MU,co,clave:'m'+o.id,blanco:o.carta,blancos:[o.carta],modo:'si',nom:'',h:o.h||0,len:rg>1?1.3:rg?1.14:1,jefe:rg>1?jefe:null},x),g=DSALTO.golpe(q);if(!g)return null;viv++;dura(g);g.fin.then(()=>viv--);if(o.tiembla&&(rg||co==='muExpl'))setTimeout(()=>{try{o.tiembla(rg>1?.7:.35,rg>1?420:260)}catch(e){}},(rg>1?760*1.3:co==='muExpl'?40:470)/(o.vel||1));return g}
// los nuestros: h de dónde viene el golpe · cosa qué se le cae · atr si está en la fila de atrás · em el tamaño de la letra del campo
const mio=(co,o)=>{if(!sabe()||!o.carta||!o.capa)return null;const g=DSALTO.golpe(Object.assign({},o,{muere:1,sinF:1,mm:MU,co,clave:'k'+o.id,blanco:o.carta,blancos:[o.carta],modo:'si',nom:'',tp:'cae'}));return g?dura(g):null};
DSALTO.apunta({},CO);
return {trae,sabe,mata,tumba:o=>mio('nuCae',o),para:o=>mio('nuPara',o),CO,CLA,MU,cae,falta:()=>Math.max(0,hasta-performance.now()),get vivas(){return viv}}})();
