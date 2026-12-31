// COMBATE CON DADOS · la piel de los dados (v0.99.119, 23-dic, Raúl: «mejores diseños también»). Cada dado es de un material y cada cara es una textura pintada aquí mismo, sin imágenes.
// d4 latón de casquillo · d6 hueso · d8 lámina verde despintada · d10 acero pavonado · d12 resina con vetas · d20 esmalte rojo con números de oro · oro = 20 natural · negro = 1 natural (carbón con brasas) · gris = el que no cuenta (plomo)
// DPIEL.cara(dado, indice, solido, prendida) → lienzo de esa cara · DPIEL.mat(dado) → su material
const DPIEL=(()=>{
const TINTA='#15110b',T=150,cache={},base={};
const azar=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const MAT={
 4:{os:1,n:'laton',met:1,a:'#e0ab45',b:'#8a5a14',c:'#ffe49a',num:'#2a1a08',luz:'#fff1c4',filo:'#ffeab0',br:.9},
 6:{os:1,n:'hueso',a:'#e9dcbd',b:'#b79f72',c:'#fbf4e0',num:'#3a1a10',luz:'#ffffff',filo:'#fffaf0',br:.35},
 8:{n:'lamina',met:1,a:'#738f45',b:'#3c5122',c:'#b0cc7c',num:'#f1e6c4',luz:'#ffffff',filo:'#cfd3cb',br:.4},
 10:{n:'acero',met:1,a:'#4d6780',b:'#263a4d',c:'#8fabc2',num:'#f3efe0',luz:'#dff0ff',filo:'#d9e8f3',br:.95},
 12:{n:'resina',a:'#6d3570',b:'#35143c',c:'#b06cb0',num:'#f7dfa0',luz:'#ffd9ff',filo:'#e7b8ea',br:.85},
 20:{n:'esmalte',a:'#b81d16',b:'#560807',c:'#ea4a38',num:'#ffd777',luz:'#ffe3d4',filo:'#ffb48c',br:.85,marco:'#e0a63a'},
 oro:{os:1,n:'oro',met:1,a:'#f0b62f',b:'#9a6410',c:'#fff0a6',num:'#6b120c',luz:'#fffbe0',filo:'#fff6c8',br:1,marco:'#a3271b'},
 gris:{os:1,n:'plomo',met:1,a:'#8d897e',b:'#55524a',c:'#b9b5a8',num:'#26241f',luz:'#ffffff',filo:'#d8d4c8',br:.3},
 negro:{n:'carbon',a:'#2e2a27',b:'#0f0d0c',c:'#55504b',num:'#ffe9c9',luz:'#ffb27a',filo:'#7a6f66',br:.25}};
const mat=o=>MAT[o.col||o.d];
// ---------- la materia: un cuadro de 512 por material, del que cada cara toma su pedazo ----------
function materia(m){if(base[m.n])return base[m.n];const c=document.createElement('canvas');c.width=c.height=512;const q=c.getContext('2d'),r=azar(m.n.length*7919+m.n.charCodeAt(0)*131);q.fillStyle=m.a;q.fillRect(0,0,512,512);
 const mancha=(n,t0,t1,col,al)=>{for(let i=0;i<n;i++){const x=r()*512,y=r()*512,z=t0+r()*(t1-t0),g=q.createRadialGradient(x,y,0,x,y,z);g.addColorStop(0,col);g.addColorStop(1,col.slice(0,7)+'00');q.globalAlpha=al*(.4+r()*.6);q.fillStyle=g;q.fillRect(x-z,y-z,z*2,z*2)}q.globalAlpha=1};
 const raya=(n,l0,l1,an,col,al,gr)=>{q.strokeStyle=col;for(let i=0;i<n;i++){const x=r()*512,y=r()*512,l=l0+r()*(l1-l0),a=an==null?r()*6.28:an+(r()-.5)*.12;q.globalAlpha=al*(.3+r()*.7);q.lineWidth=gr*(.4+r()*.8);q.beginPath();q.moveTo(x,y);q.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);q.stroke()}q.globalAlpha=1};
 const punto=(n,z,col,al)=>{q.fillStyle=col;for(let i=0;i<n;i++){q.globalAlpha=al*(.3+r()*.7);const w=z*(.4+r());q.fillRect(r()*512,r()*512,w,w)}q.globalAlpha=1};
 const vena=(n,col,al,w0,l)=>{q.strokeStyle=col;q.lineCap='round';for(let i=0;i<n;i++){let x=r()*512,y=r()*512,a=r()*6.28;for(let k=0;k<l;k++){const x2=x+Math.cos(a)*11,y2=y+Math.sin(a)*11;q.globalAlpha=al*(1-k/l*.6);q.lineWidth=Math.max(.6,w0*(1-k/l));q.beginPath();q.moveTo(x,y);q.lineTo(x2,y2);q.stroke();x=x2;y=y2;a+=(r()-.5)*1.1}}q.globalAlpha=1};
 const astilla=(n,z,col,borde)=>{for(let i=0;i<n;i++){const x=r()*512,y=r()*512,k=5+(r()*4|0),w=z*(.3+r()*r()*1.6);q.beginPath();for(let j=0;j<k;j++){const a=j/k*6.28,d=w*(.5+r()*.7);q[j?'lineTo':'moveTo'](x+Math.cos(a)*d,y+Math.sin(a)*d*.75)}q.closePath();q.fillStyle=col;q.globalAlpha=.9;q.fill();q.lineWidth=1.4;q.strokeStyle=borde;q.globalAlpha=.6;q.stroke()}q.globalAlpha=1};
 mancha(26,60,170,m.b,.5);mancha(22,40,130,m.c,.38);
 if(m.n==='laton'){raya(900,30,160,.5,'#fff0b8',.22,1);raya(700,30,140,.5,'#5b3a0c',.22,1);mancha(16,14,46,'#4a2c0a',.5);punto(500,2,'#3a2208',.35)}
 if(m.n==='hueso'){raya(420,20,90,1.35,'#8a7044',.2,1);punto(900,2.4,'#7a5a30',.35);mancha(9,20,70,'#8a5a2a',.4);vena(9,'#5a3a1c',.6,1.8,16);mancha(4,14,38,'#7d160d',.55)}
 if(m.n==='lamina'){punto(1500,1.8,'#1d2614',.25);astilla(30,15,'#9aa09a','#20281a');astilla(14,8,'#6b4326','#20180e');raya(60,20,80,null,'#c9cec2',.45,1.1)}
 if(m.n==='acero'){raya(1100,40,180,.2,'#d3e6f5',.13,1);raya(900,40,180,.2,'#0f1c28',.2,1);mancha(10,10,32,'#8a4a22',.5);punto(260,2.4,'#a3582a',.5);raya(26,30,110,null,'#eef6fb',.5,1)}
 if(m.n==='resina'){for(let i=0;i<34;i++){q.save();q.globalAlpha=.18+r()*.2;q.strokeStyle=r()<.5?m.c:'#1d0822';q.lineWidth=6+r()*16;q.beginPath();let x=-40,y=r()*560;q.moveTo(x,y);for(let k=0;k<6;k++)q.quadraticCurveTo(x+=50,y+(r()-.5)*170,x+=50,y+=(r()-.5)*90);q.stroke();q.restore()}vena(12,'#f3c8f0',.5,1.6,20);punto(200,2.4,'#ffe6b0',.7)}
 if(m.n==='esmalte'){mancha(18,30,90,'#3d0606',.5);raya(60,20,90,null,'#ffb9a0',.32,1);punto(260,2.2,'#ffcf70',.55);astilla(9,8,'#2b0605','#ff9a7a')}
 if(m.n==='oro'){raya(500,40,160,.7,'#fff9d0',.26,1);raya(320,40,160,.7,'#7a4a08',.2,1);mancha(16,20,70,'#fff6c0',.5)}
 if(m.n==='plomo'){punto(1600,2,'#2c2a26',.3);mancha(20,14,50,'#3b3934',.45);raya(90,20,90,null,'#dcd8cc',.35,1)}
 if(m.n==='carbon'){punto(1500,2.4,'#000000',.4);mancha(16,16,60,'#6b625a',.3);q.save();q.shadowColor='#ff5a14';q.shadowBlur=12;vena(26,'#ff6a18',1,6,18);vena(26,'#ff7a22',.9,4,14);q.restore();vena(20,'#ffd27a',1,2,14)}
 return base[m.n]=c}
// ---------- una cara: materia + desgaste en los filos + marco + número grabado ----------
function cara(o,i,s,on){const m=mat(o),v=i===o.cara?o.v:o.nums[i],k=[m.n,o.d,v,on?1:0,s.C.length].join();if(cache[k])return cache[k];
 const C=s.C[i],c=document.createElement('canvas'),w3=cruz(C.up,C.n),Q=C.F.map(f=>{const p=s.P[f].map((x,j)=>x-C.c[j]);return [p[0]*w3[0]+p[1]*w3[1]+p[2]*w3[2],-(p[0]*C.up[0]+p[1]*C.up[1]+p[2]*C.up[2])].map(x=>x*T)}),
  S=Math.ceil(Math.max(...Q.map(p=>Math.hypot(...p)))+4)*2;c.width=c.height=S;const q=c.getContext('2d'),r=azar(97+i*331+o.d*17+(v||0)*53),pol=e=>{q.beginPath();Q.forEach((p,j)=>q[j?'lineTo':'moveTo'](p[0]*e,p[1]*e));q.closePath()};
 q.translate(S/2,S/2);q.lineJoin='round';pol(1);q.lineWidth=2.4;q.strokeStyle=m.b;q.stroke();q.save();q.clip();
 q.save();q.rotate((i%5)*.9);q.drawImage(materia(m),-330+r()*120,-330+r()*120,560,560);q.restore();
 // la cara es apenas panzona: el centro más claro y la orilla cae
 const R=C.r*T;let g=q.createRadialGradient(0,-R*.15,R*.1,0,0,R*1.9);g.addColorStop(0,m.c+(on?'cc':'55'));g.addColorStop(.55,m.a+'00');g.addColorStop(1,m.b+'99');q.fillStyle=g;q.fillRect(-S/2,-S/2,S,S);
 // filo gastado: la orilla pierde el color a pedazos
 pol(1);q.lineWidth=11;q.strokeStyle=m.b+'77';q.stroke();pol(1);q.lineWidth=5;q.strokeStyle=m.filo+'88';q.stroke();
 Q.forEach((a,j)=>{const b=Q[(j+1)%Q.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let t=0;t<1;){const n=(3+r()*17)/L,al=r();if(al<.62){q.beginPath();q.moveTo(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);q.lineTo(a[0]+(b[0]-a[0])*Math.min(1,t+n),a[1]+(b[1]-a[1])*Math.min(1,t+n));q.lineWidth=4+r()*r()*13;q.lineCap='butt';q.strokeStyle=m.filo;q.globalAlpha=.35+r()*.5;q.stroke()}t+=n+r()*.05}q.globalAlpha=1});
 if(m.marco){pol(.8);q.lineWidth=5.4;q.strokeStyle='#0008';q.stroke();pol(.8);q.lineWidth=3;q.strokeStyle=m.marco;q.stroke();Q.forEach(p=>{q.beginPath();q.arc(p[0]*.8,p[1]*.8,4.6,0,7);q.fillStyle=m.marco;q.fill();q.lineWidth=1.2;q.strokeStyle='#0009';q.stroke()})}
 else if(o.d!==4&&o.d!==20){pol(.84);q.lineWidth=2.2;q.strokeStyle='#0005';q.stroke();pol(.825);q.lineWidth=1.2;q.strokeStyle=m.luz+'55';q.stroke()}
 q.restore();
 if(v!=null){const z=R*(on?o.d===20?1.42:1.28:1)*(o.d===20?1.2:o.d===12?1.18:o.d===6?1.22:o.d===4?1.2:1.14),y=z*.06,cl=lum(m.num)>.5;q.font=`${z}px cBang,Impact,sans-serif`;q.textAlign='center';q.textBaseline='middle';q.lineJoin='round';
  // grabado: hueco oscuro arriba, labio con luz abajo
  q.fillStyle=m.luz;q.globalAlpha=.55;q.fillText(v,z*.022,y+z*.035);q.globalAlpha=1;q.lineWidth=z*(cl?.13:.05);q.strokeStyle=cl?'#120b08':'#0009';q.strokeText(v,0,y);q.fillStyle=m.num;q.fillText(v,0,y);
  q.save();q.globalCompositeOperation='source-atop';q.globalAlpha=cl?.16:.22;q.fillStyle=cl?'#000':m.a;for(let k=0;k<26;k++)q.fillRect((r()-.5)*z*1.5,(r()-.5)*z*1.1,1+r()*z*.07,1+r()*z*.03);q.restore();
  if((v===6||v===9)&&o.d>6){q.beginPath();q.roundRect(-z*.2,y+z*.4,z*.4,z*.075,z*.03);q.fillStyle=m.num;q.lineWidth=z*(cl?.09:.03);q.strokeStyle='#120b08';q.stroke();q.fill()}}
 if(letra())cache[k]=c;return c}
const cruz=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],lum=h=>{const c=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);return c[0]*.3+c[1]*.59+c[2]*.11};
// la letra tarda en bajar: mientras no esté, las caras no se guardan
let letraOk=0,pide=0;const letra=()=>{if(letraOk)return 1;try{if(document.fonts.check('40px cBang')&&[...document.fonts].some(f=>/cBang/.test(f.family)&&f.status==='loaded'))return letraOk=1;if(!pide){pide=1;document.fonts.load('40px cBang','20').then(L=>{if(!L.length)pide=0},()=>{pide=0})}}catch(e){return letraOk=1}return 0};
return {cara,mat,MAT,T,cache}})();
