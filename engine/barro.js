/* ============ visual "barro": maquete com bonecos de barro pintado, filmada quadro a quadro (12 poses por segundo) ============
   Kit: massa (dá volume e luz a um desenho chapado), boneco com braços e pernas que se mexem, objetos, título, legenda.
   As cenas de cada vídeo ficam em barro-<pacote>.js. Ligado por "visual": "barro" e "pacote": "<nome>" na receita. */
const BARRO=(()=>{
const QPS=12,PI=Math.PI,NT=512;
let q=0,boil=0,ult=-1,grava=null,mudo=false,sem=7,luz=null,camE=1,camR=1;
const PC={},LZ={},PAC={};                                   // peças prontas, peças já iluminadas, pacotes de cenas
const rnd=()=>{sem=sem+0x6D2B79F5|0;let t=Math.imul(sem^sem>>>15,1|sem);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const semente=n=>{sem=(Math.imul(n|0,7919)+13)|0};
const novo=(w,h)=>{const c=mk(w,h),k=c.getContext('2d',{willReadFrequently:true});k.imageSmoothingQuality='high';return [c,k]};
const mist=(a,b,t)=>{const A=hexRgb(a),B=hexRgb(b);return '#'+A.map((v,i)=>Math.round(lerp(v,B[i],t)).toString(16).padStart(2,'0')).join('')};
const seco=()=>LITE||!!grava;

/* ---------- massa: transforma um desenho chapado em barro com volume ---------- */
function desfoca(a,w,h,r){r=Math.max(1,Math.round(r));let s=a,d=new Float32Array(w*h);const m=1/(2*r+1),ac=new Float32Array(w);
  for(let n=0;n<3;n++){
    for(let y=0;y<h;y++){const o=y*w;let c=0;for(let x=0;x<=r&&x<w;x++)c+=s[o+x];for(let x=0;x<w;x++){d[o+x]=c*m;if(x+r+1<w)c+=s[o+x+r+1];if(x-r>=0)c-=s[o+x-r]}}
    const e=n===0?new Float32Array(w*h):s===a?new Float32Array(w*h):s;ac.fill(0);
    for(let y=0;y<=r&&y<h;y++){const o=y*w;for(let x=0;x<w;x++)ac[x]+=d[o+x]}
    for(let y=0;y<h;y++){const o=y*w,p=(y+r+1)*w,b=(y-r)*w,A=y+r+1<h,B=y-r>=0;for(let x=0;x<w;x++){e[o+x]=ac[x]*m;if(A)ac[x]+=d[p+x];if(B)ac[x]-=d[b+x]}}
    s=e}
  return s}
let GX=null,GY=null,GV=null;                                // relevo miúdo do barro (marca de dedo e grão), repetido em ladrilho
function grao(){const V=new Float32Array(NT*NT);[[64,2.4],[22,.7],[8,.2],[3,.07]].forEach(([c,a],o)=>{const n=Math.round(NT/c),R=[];for(let i=0;i<n*n;i++)R.push(hash(i*1.37+o*91.3)*2-1);
    for(let y=0;y<NT;y++)for(let x=0;x<NT;x++){const u=x*n/NT,v=y*n/NT,i=Math.floor(u),j=Math.floor(v),f=u-i,gg=v-j,a1=f*f*(3-2*f),b1=gg*gg*(3-2*gg),i2=(i+1)%n,j2=(j+1)%n;V[y*NT+x]+=a*lerp(lerp(R[j*n+i],R[j*n+i2],a1),lerp(R[j2*n+i],R[j2*n+i2],a1),b1)}});
  GV=V;GX=new Float32Array(NT*NT);GY=new Float32Array(NT*NT);for(let y=0;y<NT;y++)for(let x=0;x<NT;x++){const i=y*NT+x;GX[i]=(V[y*NT+(x+1)%NT]-V[y*NT+(x+NT-1)%NT])/2;GY[i]=(V[((y+1)%NT)*NT+x]-V[((y+NT-1)%NT)*NT+x])/2}}
/* cx=[x0,y0,x1,y1] em unidades, com (0,0) na articulação. cor(k) pinta chapado; relevo(k) em cinza (128 liso, claro alto, escuro fundo). */
function peca(id,cx,cor,{res=1,r=[4,14,44],alt=[4,13,30],relevo=null,altR=9,gr=1,brilho=.14,dureza=22,mancha=.07}={}){
  const key=id+'@'+res;if(PC[key])return PC[key];const [x0,y0,x1,y1]=cx,w=Math.ceil((x1-x0)*res),h=Math.ceil((y1-y0)*res);
  if(LITE)return PC[key]={key,w,h,x0,y0,res,vazia:true};
  const prep=k=>{k.scale(res,res);k.translate(-x0,-y0);k.lineJoin=k.lineCap='round'};const [c,k]=novo(w,h);prep(k);cor(k);
  const p=k.getImageData(0,0,w,h).data,n=w*h,M=new Float32Array(n),A=new Float32Array(n);for(let i=0;i<n;i++)M[i]=p[i*4+3]/255;
  r.forEach((ri,j)=>{const b=desfoca(M,w,h,ri*res),a=alt[j]*res;for(let i=0;i<n;i++)A[i]+=b[i]*a;if(j===0)for(let i=0;i<n;i++){const o=.66+.34*clamp((b[i]-.5)*2.4);p[i*4]*=o;p[i*4+1]*=o;p[i*4+2]*=o}});
  if(relevo){const [,k2]=novo(w,h);k2.fillStyle='#808080';k2.fillRect(0,0,w,h);prep(k2);relevo(k2);const d=k2.getImageData(0,0,w,h).data;let R=new Float32Array(n);for(let i=0;i<n;i++)R[i]=(d[i*4]-128)/127*altR*res;R=desfoca(R,w,h,1.3*res);for(let i=0;i<n;i++)A[i]+=R[i]}
  const NX=new Float32Array(n),NY=new Float32Array(n),ox=Math.abs(hash(id.length*3.1+w))*NT|0,oy=Math.abs(hash(id.length*7.7+h))*NT|0;
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*w+x,t=((y+oy)%NT)*NT+(x+ox)%NT;NX[i]=-((x<w-1?A[i+1]:A[i])-(x?A[i-1]:A[i]))/2-GX[t]*gr;NY[i]=-((y<h-1?A[i+w]:A[i])-(y?A[i-w]:A[i]))/2-GY[t]*gr;
    const m=1+GV[t]*mancha*.4;p[i*4]*=m;p[i*4+1]*=m;p[i*4+2]*=m}
  return PC[key]={key,w,h,x0,y0,res,p,NX,NY,brilho,dureza}}
/* luz: {id, amb:[r,g,b], sol:[dir[x,y,z], cor[r,g,b]], contra:[dir[x,y], cor, força]} */
function acesa(p,ang=0,L=luz,fx=1){const ps=Math.round(ang/(PI/12)),key=p.key+'|'+L.id+'|'+((ps%24+24)%24)+'|'+fx;if(LZ[key])return LZ[key];
  const a=-ps*PI/12,ca=Math.cos(a),sa=Math.sin(a),gira=(x,y)=>[(x*ca-y*sa)*fx,x*sa+y*ca],D=L.sol[0],m=Math.hypot(...D),[lx,ly]=gira(D[0]/m,D[1]/m),lz=D[2]/m,C=L.sol[1],hm=Math.hypot(lx,ly,lz+1),hx=lx/hm,hy=ly/hm,hz=(lz+1)/hm;
  const [rx,ry]=L.contra?gira(...L.contra[0]):[0,0],rc=L.contra?L.contra[1]:[0,0,0],rk=L.contra?L.contra[2]:0,{w,h,p:P,NX,NY,brilho,dureza}=p,[c,k]=novo(w,h),im=k.createImageData(w,h),o=im.data,B=L.amb,wr=.28;
  for(let i=0,j=0;i<w*h;i++,j+=4){const al=P[j+3];if(!al)continue;let nx=NX[i],ny=NY[i];const v=1/Math.sqrt(1+nx*nx+ny*ny);nx*=v;ny*=v;
    const df=Math.max(0,(nx*lx+ny*ly+v*lz+wr)/(1+wr)),s=Math.pow(Math.max(0,nx*hx+ny*hy+v*hz),dureza)*brilho*255,e=1-v,rr=rk?Math.max(0,nx*rx+ny*ry)*Math.pow(e,.8)*rk:0;
    o[j]=P[j]*(B[0]+df*C[0]+rr*rc[0]*1.6)+s*C[0]+rr*rc[0]*60;o[j+1]=P[j+1]*(B[1]+df*C[1]+rr*rc[1]*1.6)+s*C[1]+rr*rc[1]*60;o[j+2]=P[j+2]*(B[2]+df*C[2]+rr*rc[2]*1.6)+s*C[2]+rr*rc[2]*60;o[j+3]=al}
  k.putImageData(im,0,0);return LZ[key]=c}
function poe(p,x,y,{a=0,ag=0,e=1,ey=1,ex=1,al=1,s=1,L=luz}={}){if(seco()||!p||p.vazia||al<=0)return;const c=acesa(p,a+ag,L,ex<0?-1:1);g.save();g.translate(x,y);g.rotate(a);g.scale(e*ex,e*ey);g.globalAlpha*=al;
  if(s){g.shadowColor=`rgba(8,4,4,${.42*Math.min(1,s)})`;g.shadowBlur=20*s*camE;g.shadowOffsetX=5*s*camE;g.shadowOffsetY=12*s*camE}g.drawImage(c,p.x0,p.y0,p.w/p.res,p.h/p.res);g.restore()}
const RES=[.35,.5,.75,1,1.5,2.2,3.2],pres=e=>{const v=e*camR;return RES.find(r=>r>=v*.92)||3.2};

/* ---------- traços ---------- */
const trilho=(k,ps)=>{k.beginPath();ps.forEach(([x,y],i)=>i?k.lineTo(x,y):k.moveTo(x,y));k.closePath()};
const rrk=(k,x,y,w,h,r)=>{k.beginPath();k.roundRect(x,y,w,h,r)};
const eli=(k,x,y,a,b,r=0)=>{k.beginPath();k.ellipse(x,y,a,b,r,0,TAU)};
const pint=(k,c)=>{k.fillStyle=c;k.fill()},risca=(k,c,l)=>{k.strokeStyle=c;k.lineWidth=l;k.stroke()};
const caps=(k,a,ra,rb,c)=>{k.beginPath();k.arc(0,0,ra,PI/2,PI*1.5);k.lineTo(a,-rb);k.arc(a,0,rb,-PI/2,PI/2);k.closePath();pint(k,c)}; // cápsula de (0,0) a (a,0)
const curvaL=(k,ps)=>{k.beginPath();k.moveTo(...ps[0]);for(let i=1;i<ps.length;i++)ps[i].length===2?k.lineTo(...ps[i]):ps[i].length===4?k.quadraticCurveTo(...ps[i]):k.bezierCurveTo(...ps[i])};

/* ---------- cabeça ---------- */
const FACE=k=>curvaL(k,[[0,-140],[86,-140,127,-80,124,-6],[121,60,80,136,0,139],[-80,136,-121,60,-124,-6],[-127,-80,-86,-140,0,-140]]);
function cabeca(d,o,res){const {pele,cabelo='curto',corC='#1d1512',barba=null,oculos=0,mulher=0,velho=0,palp=4}=d,{vira=0,olhar=[0,0],olhos='aberto',boca='neutra',sobr=0}=o,v=Math.round(vira*4)/4*26,gx=Math.round(olhar[0]*2)/2,gy=Math.round(olhar[1]*2)/2;
  const esc=mist(pele,'#1a0a06',.55),lab=mist(pele,'#8f2f28',mulher?.55:.34),id=['cab',pele,cabelo,corC,barba,oculos,mulher,velho,palp,v,gx,gy,olhos,boca,sobr].join('_');
  const olho=(k,s)=>{const x=s*51+v,y=-10;if(olhos==='feliz'){k.beginPath();k.arc(x,y+14,24,1.17*PI,1.83*PI);risca(k,'#24120c',8);return}const ab=olhos==='fechado'||olhos==='pisca'?0:olhos==='meio'?.55:olhos==='grande'?1.22:1,rx=24,ry=17*ab;
    if(!ab){k.beginPath();k.arc(x,y-7,24,.18*PI,.82*PI);risca(k,'#24120c',7);if(mulher){k.beginPath();k.moveTo(x+s*20,y+7);k.lineTo(x+s*31,y+13);risca(k,'#24120c',4)}return}
    k.save();eli(k,x,y,rx,ry);k.fillStyle='#fbf4e6';k.fill();k.clip();const ix=x+gx*9,iy=y+gy*6+(olhos==='meio'?3:0);eli(k,ix,iy,15,15);pint(k,'#3a1f12');eli(k,ix,iy,9,9);pint(k,'#0b0605');eli(k,ix-5,iy-4,4.2,4.2);pint(k,'#ffffff');if(olhos!=='grande'){k.fillStyle=mist(pele,'#1a0a06',.12);k.fillRect(x-30,y-24,60,14-palp)}k.restore();
    if(olhos==='grande'){k.beginPath();k.ellipse(x,y,rx+1,ry+1,0,1.04*PI,1.96*PI);risca(k,'#24120c',mulher?7.5:6)}else if(olhos==='aberto'){k.beginPath();k.moveTo(x-rx-1,y-5-palp*.6);k.quadraticCurveTo(x,y-15-palp*1.5,x+rx+1,y-5-palp*.6);risca(k,'#24120c',mulher?7:5.5)}if(mulher){k.beginPath();k.moveTo(x+s*23,y-7);k.lineTo(x+s*35,y-15);risca(k,'#24120c',5)}
    if(olhos==='meio'){k.beginPath();k.ellipse(x,y-3,rx+2,14,0,PI,TAU);pint(k,mist(pele,'#1a0a06',.18))}};
  const labio=(k,c,sob=0)=>{const x=v*1.15,y=80;if(boca==='sorri')curvaL(k,[[x-41,y-9],[x-18,y+3,x,y+4],[x+18,y+3,x+41,y-9],[x+27,y+25,x,y+26],[x-27,y+25,x-41,y-9]]);
    else if(boca==='triste')curvaL(k,[[x-32,y+16],[x-14,y-6,x,y-6],[x+14,y-6,x+32,y+16],[x+16,y+12,x,y+13],[x-16,y+12,x-32,y+16]]);
    else if(boca==='riso')curvaL(k,[[x-42,y-7],[x,y+5,x+42,y-7],[x+32,y+27,x,y+29],[x-32,y+27,x-42,y-7]]);
    else if(boca==='rindo'){curvaL(k,[[x-46,y-14],[x,y-4,x+46,y-14],[x+36,y+38,x,y+40],[x-36,y+38,x-46,y-14]])}
    else if(boca==='o')eli(k,x,y+4,18,20);
    else if(boca==='fala')curvaL(k,[[x-32,y-3],[x-10,y-13,x,y-8],[x+10,y-13,x+32,y-3],[x+20,y+26,x,y+26],[x-20,y+26,x-32,y-3]]);
    else curvaL(k,[[x-33,y+1],[x-12,y-10,x,y-5],[x+12,y-10,x+33,y+1],[x+14,y+16,x,y+17],[x-14,y+16,x-33,y+1]]);pint(k,c)};
  const cor=k=>{[-1,1].forEach(s=>{if(s*v>10)return;eli(k,s*122+v*.3,6,24,36);pint(k,pele)});FACE(k);pint(k,pele);k.save();FACE(k);k.clip();
      [-1,1].forEach(s=>{const G=k.createRadialGradient(s*66+v,44,4,s*66+v,44,46);G.addColorStop(0,rgba('#c8452c',mulher?.26:.16));G.addColorStop(1,rgba('#c8452c',0));k.fillStyle=G;k.fillRect(-140,-20,280,130)});
      if(velho){k.strokeStyle=rgba(esc,.5);k.lineWidth=3.5;[[-46,-86,0,-94,46,-86],[-38,-72,0,-79,38,-72],[-88,8,-82,16,-84,26],[88,8,82,16,84,26]].forEach(z=>{k.beginPath();k.moveTo(z[0]+v,z[1]);k.quadraticCurveTo(z[2]+v,z[3],z[4]+v,z[5]);k.stroke()})}
      if(barba==='cavanhaque'){curvaL(k,[[v-36,96],[v-30,150,v,152],[v+30,150,v+36,96],[v+16,112,v,112],[v-16,112,v-36,96]]);pint(k,corC)}
      if(barba==='cheia'&&!velho){curvaL(k,[[-126,-4],[-104,44,-60+v,58],[-20+v,60,v,60],[20+v,60,60+v,58],[104,44,126,-4],[128,160,0,170],[-128,160,-126,-4]]);pint(k,corC)}k.restore();
      labio(k,lab);const mx=v*1.15;if(boca==='rindo'){k.save();labio(k,'#3a0f0d');k.clip();rrk(k,mx-40,62,80,24,8);pint(k,'#fdf6e8');k.restore()}else if(boca==='riso'){k.save();labio(k,'#3a0f0d');k.clip();k.beginPath();k.moveTo(mx-36,70);k.quadraticCurveTo(mx,82,mx+36,70);k.lineTo(mx+30,92);k.quadraticCurveTo(mx,102,mx-30,92);k.closePath();pint(k,'#fdf6e8');k.restore()}else if(boca==='o'){eli(k,mx,84,11,13);pint(k,'#3a0f0d')}else if(boca==='fala'){eli(k,mx,86,18,9);pint(k,'#3a0f0d')}
      else{k.beginPath();if(boca==='sorri'){k.moveTo(mx-40,72);k.quadraticCurveTo(mx,94,mx+40,72)}else if(boca==='triste'){k.moveTo(mx-29,92);k.quadraticCurveTo(mx,76,mx+29,92)}else{k.moveTo(mx-31,81);k.quadraticCurveTo(mx,85,mx+31,81)}risca(k,rgba('#2a0c09',.8),3.6)}
      if(barba==='bigode'){k.beginPath();k.moveTo(mx-43,54);k.quadraticCurveTo(mx-24,69,mx,59);k.quadraticCurveTo(mx+24,69,mx+43,54);risca(k,corC,7.5)}if(barba==='cavanhaque'){k.beginPath();k.moveTo(mx-37,66);k.quadraticCurveTo(mx-15,55,mx,60);k.quadraticCurveTo(mx+15,55,mx+37,66);risca(k,corC,8)}
      if(barba==='bigodao'){curvaL(k,[[mx-50,78],[mx-30,48,mx,56],[mx+30,48,mx+50,78],[mx+20,72,mx,70],[mx-20,72,mx-50,78]]);pint(k,corC)}
      [-1,1].forEach(s=>{eli(k,v*1.4+s*10,47,5,3.5);pint(k,rgba('#1a0705',.5))});[-1,1].forEach(s=>olho(k,s));
      [-1,1].forEach(s=>{const x=s*52+v,y=-48;k.beginPath();k.moveTo(x-s*27,y+(sobr>0?-9*sobr:-9*sobr)+3);k.quadraticCurveTo(x,y-11,x+s*28,y+(sobr>0?7*sobr:5*sobr)+2);risca(k,velho?'#e4ddd0':mist(corC,'#2a1710',.3),mulher?8:11)});
      if(oculos){k.lineWidth=6;k.strokeStyle='#2b1c16';[-1,1].forEach(s=>{eli(k,s*51+v,-8,36,31);k.stroke()});k.beginPath();k.moveTo(v-15,-10);k.quadraticCurveTo(v,-18,v+15,-10);k.stroke()}};
  const relevo=k=>{const bl=(x,y,a,b,c,al)=>{const G=k.createRadialGradient(0,0,0,0,0,1);G.addColorStop(0,rgba(c,al));G.addColorStop(1,rgba(c,0));k.save();k.translate(x,y);k.scale(a,b);k.fillStyle=G;k.fillRect(-1,-1,2,2);k.restore()};
      [-1,1].forEach(s=>{bl(s*51+v,-6,46,36,'#000000',.55);bl(s*51+v,-46,50,18,'#ffffff',.6);bl(s*70+v,46,44,34,'#ffffff',.45);bl(s*122+v*.3,8,15,24,'#000000',.7)});bl(v*1.25,8,20,48,'#ffffff',.65);bl(v*1.4,35,32,25,'#ffffff',1);bl(v*1.4,35,25,20,'#ffffff',.9);labio(k,'#e2e2e2');bl(v*1.1,120,40,24,'#ffffff',.4);bl(v*1.15,64,20,8,'#000000',.4);
      [-1,1].forEach(s=>{if(olhos!=='fechado'&&olhos!=='pisca'&&olhos!=='feliz'){eli(k,s*51+v,-10,23,17);pint(k,'#b4b4b4')}});if(barba){k.fillStyle='rgba(255,255,255,.6)'}};
  return peca(id,[-154,-150,154,176],cor,{res,relevo,altR:15,r:[4,18,60],alt:[3,15,46],brilho:.13})}
/* barba branca de velho: peça própria, em tufos, passando do queixo (nunca uma faixa clara em volta da boca) */
function barbaV(d,o,res){const v=Math.round((o.vira||0)*4)/4*26,mx=v*1.15,ab=['riso','rindo','fala','o'].includes(o.boca)?1:0,c=mist(d.corC||'#e4ddd0','#857c72',.34),c2=mist(c,'#ffffff',.22);
  return peca(['barbaV',c,v,ab].join('_'),[-160,-70,160,236],k=>{semente(17);curvaL(k,[[-121,-30],[-116,34,-62+v,60],[-24+v,46,v,54],[24+v,46,62+v,60],[116,34,121,-30],[134,66,96,136],[54,184,v*.7,190],[-54,184,-96,136],[-136,70,-121,-30]]);pint(k,c);
    for(let i=0;i<=30;i++){const a=(-.05+1.1*i/30)*PI,x=Math.cos(a)*(120-14*Math.sin(a))+v*.6*Math.max(0,Math.sin(a)),y=-8+Math.sin(a)*188;eli(k,x,y,13+rnd()*9,12+rnd()*8);pint(k,i%3?c:c2)}
    [-1,1].forEach(s=>{k.save();k.translate(mx+s*29,63);k.rotate(s*.34);eli(k,0,0,36,14);pint(k,c2);k.restore()});
    k.globalCompositeOperation='destination-out';eli(k,mx,ab?91:88,ab?37:35,ab?20:12);k.fillStyle='#000';k.fill();k.globalCompositeOperation='source-over'},
    {res,r:[4,12,34],alt:[4,12,24],altR:8.5,brilho:.03,gr:1.2,relevo:k=>{semente(23);for(let i=0;i<190;i++){const x=-140+rnd()*280,y=-40+rnd()*262,r=8+rnd()*10,a=rnd()*TAU,z=rnd()<.5?255:20;k.beginPath();k.arc(x,y,r,a,a+3.4);risca(k,`rgba(${z},${z},${z},.6)`,5.5)}}})}
/* cabelo e chapéus: ficam em duas camadas (atrás e na frente do rosto) */
function cabeloT(d,res){const {cabelo='curto',corC='#1d1512'}=d,cx=k=>{semente(41);for(let i=0;i<340;i++){const a=rnd()*TAU,r=Math.sqrt(rnd())*186;eli(k,Math.cos(a)*r,-58+Math.sin(a)*r,9+rnd()*9,9+rnd()*9);pint(k,`rgba(255,255,255,${.25+rnd()*.5})`)}};
  if(cabelo==='black')return peca('ct_black'+corC,[-210,-262,210,140],k=>{k.beginPath();for(let i=0;i<=120;i++){const a=i/120*TAU,r=182+5*Math.sin(a*23)+4*Math.sin(a*11+1);k.lineTo(Math.cos(a)*r,-62+Math.sin(a)*r*.97)}k.closePath();pint(k,corC)},{res,relevo:cx,altR:13,r:[5,20,70],alt:[4,16,46],brilho:.1,dureza:12});
  if(cabelo==='longo')return peca('ct_longo'+corC,[-190,-180,190,300],k=>{curvaL(k,[[0,-160],[150,-160,158,-40,160,60],[164,180,150,240,128,284],[-128,284],[-150,240,-164,180,-160,60],[-158,-40,-150,-160,0,-160]]);pint(k,corC)},{res,relevo:k=>{for(let i=-7;i<=7;i++){k.beginPath();k.moveTo(i*22,-150);k.quadraticCurveTo(i*26,80,i*20,290);risca(k,i%2?'#d8d8d8':'#4a4a4a',7)}},altR:8,brilho:.2});
  if(cabelo==='trancas')return peca('ct_tr'+corC,[-200,-180,200,300],k=>{[-1,1].forEach(s=>[0,1,2].forEach(j=>{k.beginPath();k.moveTo(s*(60+j*30),-90);k.bezierCurveTo(s*(130+j*18),0,s*(120+j*22),140,s*(96+j*30),280-j*26);risca(k,corC,30)}))},{res,relevo:k=>{[-1,1].forEach(s=>[0,1,2].forEach(j=>{for(let u=0;u<16;u++){const t=u/16,x=s*lerp(100+j*24,106+j*28,t),y=-60+t*320;eli(k,x,y,13,8,s*.6);pint(k,'#e8e8e8')}}))},altR:9});
  return null}
function cabeloF(d,o,res){const {cabelo='curto',corC='#1d1512'}=d,v=Math.round((o.vira||0)*4)/4*10,on=k=>{semente(17);for(let i=0;i<220;i++){eli(k,-130+rnd()*260,-160+rnd()*130,6+rnd()*5,6+rnd()*5);pint(k,`rgba(255,255,255,${.2+rnd()*.5})`)}};
  if(cabelo==='careca')return null;
  if(cabelo==='pano'){const c=d.corP||'#f7f2e8';return peca('cf_pano'+c,[-170,-236,170,20],k=>{curvaL(k,[[-130,-22],[-168,-120,-120,-206,0,-210],[120,-206,168,-120,130,-22],[96,-70,0,-80],[-96,-70,-130,-22]]);pint(k,c);curvaL(k,[[-38,-120],[-46,-186,0,-196],[46,-186,38,-120],[20,-92,0,-92],[-20,-92,-38,-120]]);pint(k,mist(c,'#cdbb98',.22))},{res,altR:12,relevo:k=>{for(let j=0;j<3;j++)[[-128,-40,-90,-150,30,-196],[-120,-34,-60,-120,40,-170],[-96,-44,-30,-96,36,-128],[128,-40,90,-150,-30,-196],[120,-34,60,-120,-40,-170],[96,-44,30,-96,-36,-128]].forEach((z,i)=>{k.beginPath();k.moveTo(z[0],z[1]);k.quadraticCurveTo(z[2],z[3],z[4],z[5]);risca(k,i%2?'rgba(235,235,235,.5)':'rgba(40,40,40,.5)',18-j*5)});curvaL(k,[[-34,-118],[-42,-182,0,-192],[42,-182,34,-118],[18,-94,0,-94],[-18,-94,-34,-118]]);pint(k,'#e6e6e6')}})}
  const topo=k=>{curvaL(k,[[-126,-2],[-142,-96,-92,-160,0,-161],[92,-160,142,-96,126,-2],[116,-30,112,-58],[74+v,-92,v,-93],[-74+v,-92,-112,-58],[-116,-30,-126,-2]]);pint(k,corC)};
  if(cabelo==='coque')return peca('cf_coq'+corC+v,[-160,-280,160,20],k=>{eli(k,0,-196,66,58);pint(k,corC);topo(k)},{res,relevo:k=>{for(let i=-6;i<=6;i++){k.beginPath();k.moveTo(i*4,-170);k.quadraticCurveTo(i*18,-140,i*21,-60);risca(k,i%2?'#dcdcdc':'#444',7)}for(let i=0;i<4;i++){eli(k,0,-196,54-i*14,46-i*12);risca(k,i%2?'#dcdcdc':'#555',7)}},altR:8,brilho:.18});
  if(cabelo==='longo')return peca('cf_lon'+corC+v,[-160,-180,160,40],k=>{curvaL(k,[[-128,30],[-146,-96,-96,-166,0,-166],[96,-166,146,-96,128,30],[112,-20,96,-62],[30+v,-74,-34+v,-116],[-60,-60,-108,-34],[-118,0,-128,30]]);pint(k,corC)},{res,relevo:k=>{for(let i=-6;i<=6;i++){k.beginPath();k.moveTo(-34,-150);k.quadraticCurveTo(i*22,-130,i*22,10);risca(k,i%2?'#dcdcdc':'#444',7)}},altR:8,brilho:.2});
  return peca('cf_'+cabelo+corC+v,[-160,-180,160,20],topo,{res,relevo:on,altR:cabelo==='black'?9:5,brilho:.08,dureza:12})}
function chapeu(t,res){
  if(t==='panama')return peca('ch_pan',[-236,-262,236,-20],k=>{eli(k,0,-84,222,46);pint(k,'#f5ecd8');curvaL(k,[[-122,-92],[-128,-180,-104,-232,-50,-236],[-22,-238,-14,-222,0,-222],[14,-222,22,-238,50,-236],[104,-232,128,-180,122,-92],[60,-66,0,-66],[-60,-66,-122,-92]]);pint(k,'#fbf4e4');curvaL(k,[[-123,-100],[-124,-128,-124,-142],[-60,-114,0,-114],[60,-114,124,-142],[124,-128,123,-100],[60,-72,0,-72],[-60,-72,-123,-100]]);pint(k,'#b3201c')},{res,relevo:k=>{curvaL(k,[[-40,-226],[-10,-190,-6,-150],[6,-150],[10,-190,40,-226]]);pint(k,'#3c3c3c');curvaL(k,[[-122,-96],[-60,-70,0,-70],[60,-70,122,-96]]);risca(k,'#202020',7);curvaL(k,[[-124,-142],[-60,-114,0,-114],[60,-114,124,-142]]);risca(k,'#d0d0d0',5)},altR:12,r:[4,16,50],alt:[4,16,36],brilho:.12});
  if(t==='cartola')return peca('ch_car',[-210,-372,210,-20],k=>{eli(k,0,-84,196,40);pint(k,'#17120f');curvaL(k,[[-112,-92],[-116,-220,-132,-346],[-60,-366,0,-366],[60,-366,132,-346],[116,-220,112,-92],[60,-66,0,-66],[-60,-66,-112,-92]]);pint(k,'#1d1714');curvaL(k,[[-113,-100],[-113,-134,-116,-154],[-60,-128,0,-128],[60,-128,116,-154],[113,-134,113,-100],[60,-72,0,-72],[-60,-72,-113,-100]]);pint(k,'#a5151a')},{res,relevo:k=>{curvaL(k,[[-112,-96],[-60,-70,0,-70],[60,-70,112,-96]]);risca(k,'#181818',8)},altR:10,r:[4,16,50],alt:[4,16,38],brilho:.34,dureza:18});
  if(t==='palha')return peca('ch_pal',[-226,-226,226,-20],k=>{eli(k,0,-84,212,44);pint(k,'#d9b26a');curvaL(k,[[-116,-92],[-116,-170,-78,-204,0,-206],[78,-204,116,-170,116,-92],[60,-66,0,-66],[-60,-66,-116,-92]]);pint(k,'#e2bd76')},{res,relevo:k=>{for(let y=-200;y<-40;y+=11){k.beginPath();k.moveTo(-220,y);k.quadraticCurveTo(0,y+34,220,y);risca(k,'#c8c8c8',4)}for(let x=-210;x<220;x+=15){k.beginPath();k.moveTo(x,-210);k.lineTo(x*1.1,-40);risca(k,'rgba(40,40,40,.6)',3)}},altR:6,brilho:.08});
  return null}

/* ---------- corpo ---------- */
const TRONCO=k=>curvaL(k,[[-44,-306],[-96,-300,-124,-280,-128,-236],[-120,-150,-104,-90,-108,8],[-60,26,0,26],[60,26,108,8],[104,-90,120,-150,128,-236],[124,-280,96,-300,44,-306],[0,-290,-44,-306]]);
function tronco(d,res){const {roupa='camiseta',cor='#d9d2c4',cor2='#ffffff',pele}=d,id=['tr',roupa,cor,cor2,pele,d.gravata,d.listra].join('_');
  const V=(k,a,b,c)=>{trilho(k,[[-a,-304],[0,b],[a,-304]]);pint(k,c)};
  const cl=k=>{rrk(k,-34,-338,68,64,26);pint(k,pele);TRONCO(k);pint(k,cor);k.save();TRONCO(k);k.clip();
    if(d.listra){k.fillStyle=d.listra;for(let x=-130;x<130;x+=30)k.fillRect(x,-320,9,360)}
    if(d.bolas){k.fillStyle=d.bolas;for(let y=-300,l=0;y<30;y+=38,l++)for(let x=-130+(l%2)*21;x<140;x+=42){eli(k,x,y,7,7);k.fill()}}
    if(roupa==='camiseta'||roupa==='vestido'||roupa==='bata'){eli(k,0,-306,46,roupa==='bata'?22:34);pint(k,pele);k.beginPath();k.ellipse(0,-306,47,roupa==='bata'?23:35,0,0,PI);risca(k,mist(cor,'#000000',.14),7)}
    if(roupa==='vestido'){k.fillStyle=cor2;k.fillRect(-130,-14,260,20)}
    if(roupa==='bata'){for(let i=-7;i<8;i++){eli(k,i*17,-262+Math.abs(i)*-2.4,9,9);pint(k,mist(cor,'#d9cdb4',.6))}}
    if(roupa==='camisa'){V(k,34,-240,pele);[-1,1].forEach(s=>{trilho(k,[[s*4,-236],[s*46,-310],[s*74,-292],[s*42,-222]]);pint(k,mist(cor,'#ffffff',.3))});k.fillStyle=mist(cor,'#000000',.12);k.fillRect(-9,-232,18,260);for(let y=-200;y<10;y+=50){eli(k,0,y,6,6);pint(k,'#fff8e8')}rrk(k,42,-206,48,54,8);risca(k,mist(cor,'#000000',.2),4)}
    if(roupa==='terno'||roupa==='jaleco'||roupa==='colete'){const cm=roupa==='terno'?cor2:roupa==='colete'?'#fbf6ea':(d.camisaC||'#bcd3e6');V(k,60,-92,cm);const gv=d.gravata;if(gv==='borboleta'){trilho(k,[[0,-284],[-36,-302],[-36,-262]]);pint(k,'#9e1b1b');trilho(k,[[0,-284],[36,-302],[36,-262]]);pint(k,'#9e1b1b')}else if(gv){trilho(k,[[-13,-300],[13,-300],[8,-272],[21,-140],[0,-112],[-21,-140],[-8,-272]]);pint(k,gv)}
      [-1,1].forEach(s=>{trilho(k,[[s*4,-96],[s*50,-308],[s*82,-290],[s*92,-222],[s*64,-206],[s*72,-190]]);pint(k,mist(cor,roupa==='jaleco'?'#b9c2c8':'#000000',roupa==='jaleco'?.35:.1))});[-52,-6].forEach(y=>{eli(k,0,y,7,7);pint(k,mist(cor,'#3a2a20',.5))});
      if(d.lenco){trilho(k,[[56,-204],[66,-234],[78,-212],[92,-230],[94,-200]]);pint(k,d.lenco)}if(roupa==='jaleco'){k.beginPath();k.moveTo(-40,-300);k.quadraticCurveTo(-58,-190,-26,-160);k.moveTo(40,-300);k.quadraticCurveTo(58,-200,40,-150);risca(k,'#2c3338',8);eli(k,38,-140,16,16);pint(k,'#9fb0ba')}}
    k.restore()};
  return peca(id,[-150,-344,150,40],cl,{res,altR:9,r:[4,16,56],alt:[4,15,40],brilho:d.verniz||.1,relevo:k=>{[-1,1].forEach(s=>{k.beginPath();k.moveTo(s*112,-200);k.quadraticCurveTo(s*78,-150,s*88,-40);risca(k,'rgba(40,40,40,.5)',10);k.beginPath();k.moveTo(s*60,-30);k.quadraticCurveTo(s*30,0,s*70,18);risca(k,'rgba(230,230,230,.5)',9)});if(roupa==='terno'||roupa==='jaleco'||roupa==='colete')[-1,1].forEach(s=>{trilho(k,[[s*4,-96],[s*50,-308],[s*82,-290],[s*92,-222],[s*64,-206],[s*72,-190]]);pint(k,'#d8d8d8')});if(roupa==='terno'||roupa==='jaleco'||roupa==='colete'){k.beginPath();k.moveTo(0,-90);k.lineTo(0,24);risca(k,'rgba(30,30,30,.45)',5)}}})}
function saia(d,res){const c=d.corS||d.cor,L=d.saiaL||250,ab=d.roda||168;return peca('sa'+c+L+ab+(d.barra||''),[-ab-24,-16,ab+24,L+22],k=>{curvaL(k,[[-104,-12],[104,-12],[ab*.86,L*.5,ab,L-10],[ab*.5,L+18,0,L+14],[-ab*.5,L+18,-ab,L-10],[-ab*.86,L*.5,-104,-12]]);pint(k,c);if(d.barra){k.save();k.clip();k.beginPath();k.moveTo(-ab-10,L-40);k.quadraticCurveTo(0,L-14,ab+10,L-40);risca(k,d.barra,16);k.restore()}},{res,altR:11,r:[4,16,60],alt:[4,14,40],brilho:.05,relevo:k=>{for(let j=0;j<4;j++)for(let i=-5;i<=5;i++){k.beginPath();k.moveTo(i*17,0);k.quadraticCurveTo(i*23,L*.5,i*31*ab/168,L+10);risca(k,i%2?'rgba(240,240,240,.3)':'rgba(48,48,48,.3)',26-j*6)}}})}
const seg=(id,c,c2,L,ra,rb,res,o={})=>peca(['sg',id,c,c2,L,ra,rb].join('_'),[-ra-8,-Math.max(ra,rb)-8,L+rb+8,Math.max(ra,rb)+8],k=>{caps(k,L,ra,rb,c);if(c2){k.save();k.clip();k.fillStyle=c2;k.fillRect(L*(o.corte||.52),-90,L+90,180);k.restore()}if(o.punho){k.save();k.clip();k.fillStyle=o.punho;k.fillRect(L-22,-90,20,180);k.restore()}},{res,r:[3,12,30],alt:[4,13,24],brilho:o.brilho||.1,altR:7,relevo:k=>{if(!o.liso){k.beginPath();k.moveTo(14,-ra*.5);k.quadraticCurveTo(30,0,12,ra*.6);risca(k,'rgba(40,40,40,.45)',7)}if(c2){k.beginPath();k.moveTo(L*(o.corte||.52),-60);k.lineTo(L*(o.corte||.52),60);risca(k,'rgba(20,20,20,.8)',6)}}});
const MAOS={
  solta:k=>{curvaL(k,[[-16,-25],[10,-34,44,-32],[78,-28,80,2],[78,28,44,32],[10,34,-16,25]]);k.closePath()},
  aberta:k=>{curvaL(k,[[-16,-24],[14,-36,40,-36],[96,-38,102,-26],[104,-14,84,-12],[112,-8,112,2],[110,12,88,12],[104,18,98,28],[90,34,72,28],[50,38,14,34],[-4,30,-16,24]]);k.closePath()},
  punho:k=>{curvaL(k,[[-16,-24],[6,-38,36,-38],[66,-36,68,0],[66,36,36,38],[6,38,-16,24]]);k.closePath()},
  aponta:k=>{curvaL(k,[[-16,-24],[6,-36,34,-34],[60,-34,110,-26],[122,-16,110,-6],[80,-4,62,0],[66,34,34,38],[6,38,-16,24]]);k.closePath()}};
function mao(t,pele,res){return peca('mao'+t+pele,[-26,-62,128,50],k=>{MAOS[t](k);pint(k,pele);if(t!=='aponta'||1){k.beginPath();k.moveTo(8,-26);k.quadraticCurveTo(24,-52,t==='punho'?44:52,-46);risca(k,pele,22)}},{res,r:[3,10,24],alt:[4,11,16],brilho:.1,altR:6,relevo:k=>{if(t==='solta'||t==='punho')[-12,2,16].forEach(y=>{k.beginPath();k.moveTo(t==='punho'?40:46,y);k.lineTo(t==='punho'?66:78,y);risca(k,'rgba(20,20,20,.75)',4)})}})}
const sapato=(c,c2,res)=>peca('sap'+c+c2,[-52,-52,108,34],k=>{curvaL(k,[[-40,-26],[-10,-46,18,-42],[60,-30,94,-6],[104,22,80,26],[-34,26],[-50,10,-40,-26]]);pint(k,c);if(c2){curvaL(k,[[44,-34],[96,-18,100,8],[98,26,78,26],[52,26],[36,0,44,-34]]);pint(k,c2)}k.fillStyle=mist(c,'#000000',.5);k.fillRect(-46,18,140,9)},{res,r:[3,12,26],alt:[4,12,20],brilho:.3,dureza:18});
function ik(sx,sy,hx,hy,a,b,dir){const dx=hx-sx,dy=hy-sy,d=clamp(Math.hypot(dx,dy),Math.abs(a-b)+2,a+b-1),t=Math.atan2(dy,dx)+dir*Math.acos(clamp((a*a+d*d-b*b)/(2*a*d),-1,1)),ex=sx+Math.cos(t)*a,ey=sy+Math.sin(t)*a,u=Math.atan2(hy-ey,hx-ex);return [ex,ey,t,u,ex+Math.cos(u)*b,ey+Math.sin(u)*b]}
/* boneco(x, y dos pés, escala, quem é, pose). Medidas da pose em unidades do corpo (pés em 0; quadril -282; ombro -545; cabeça -735). */
const OMB=[104,-546],QUA=[54,-286];
function boneco(x,y,e,d,p={}){if(seco())return;const res=pres(e),L=p.L||luz,{maoE=[-148,-286],maoD=[148,-286],cab={},inc=0,esp=1,balanco=0,frente='',atras='',pes=[[-60,-22],[60,-22]],sem_pernas=0,al=1}=p;
  const resp=Math.sin(q*2.1+x*.01)*2.2,sm={L,s:.55};g.save();g.translate(x,y);g.scale(e*esp,e);g.globalAlpha*=al;const luzE=(o={})=>({...sm,...o});
  const quad=p.quadril||0;
  // capa e cabelo de trás
  g.save();g.translate(0,-286+quad);g.rotate(inc);g.translate(0,286);
  if(d.capa)poe(capa(d,res),0,-560,luzE({s:1,ag:inc}));
  const [ca,cx,cy]=[(cab.a||0)+Math.sin(q*1.7+x)*.012,cab.x||0,(cab.y||0)+resp];
  const naCab=f=>{g.save();g.translate(cx,-596+cy);g.rotate(ca);g.translate(0,-134);f();g.restore()};
  if(!d.capuz)naCab(()=>{const c=cabeloT(d,res);if(c)poe(c,0,0,luzE())});g.restore();
  // pernas
  if(!sem_pernas){const cp=d.calca||'#4a3a32';pes.forEach((f,i)=>{const s=i?1:-1,[ex,ey,t,u,hx,hy]=ik(s*QUA[0],QUA[1]+quad,f[0],f[1]-24,122,119,f[2]!=null?f[2]:-s);if(d.perna){poe(seg('pn',d.perna,null,119,32,27,res,{liso:1}),ex,ey,luzE({a:u}))}else{poe(seg('px',cp,null,119,45,40,res),ex,ey,luzE({a:u}));poe(seg('cx',cp,null,122,54,47,res),s*QUA[0],QUA[1]+quad,luzE({a:t}))}
      poe(sapato(d.sapato||'#2a1a14',d.sapato2,res),f[0],f[1]-4,luzE({ex:(f[3]||s),e:.92}))})}
  g.save();g.translate(0,-286+quad);g.rotate(inc);g.translate(0,286);
  const mg=d.manga||d.cor,curta=d.curta,ante=curta?d.pele:mg,braco=(s,m,tipo,dir,antes)=>{const [ex,ey,t,u]=ik(s*OMB[0],OMB[1]+resp*.4,m[0],m[1],142,132,dir);
    poe(seg('br',mg,curta?d.pele:null,142,39,33,res,{corte:.62}),s*OMB[0],OMB[1]+resp*.4,luzE({a:t}));poe(seg('ab',ante,null,132,34,26,res,{punho:d.punho}),ex,ey,luzE({a:u}));const hx=ex+Math.cos(u)*132,hy=ey+Math.sin(u)*132;poe(mao(tipo||'solta',d.pele,res),hx,hy,luzE({a:u+(m[2]||0),ey:(Math.cos(u)<0?-1:1)*(m[3]||1)}));if(d['naMao'+(s<0?'E':'D')])d['naMao'+(s<0?'E':'D')](hx,hy,u,res);if(p['naMao'+(s<0?'E':'D')])p['naMao'+(s<0?'E':'D')](hx,hy,u,res)};
  const bE=()=>braco(-1,maoE,p.tE,p.dE||1),bD=()=>braco(1,maoD,p.tD,p.dD||-1);
  if(atras.includes('E'))bE();if(atras.includes('D'))bD();
  if(d.saia)poe(saia(d,res),0,-286,luzE({ag:inc}));
  poe(tronco(d,res),0,-286,luzE({ag:inc}));if(d.gola)poe(gola(d,res),0,-560,luzE());if(d.guia)guia(d.guia,res);if(d.avental)poe(avental(d.avental,res),0,-286,luzE());
  if(!frente.includes('E')&&!atras.includes('E'))bE();if(!frente.includes('D')&&!atras.includes('D'))bD();
  naCab(()=>{const pis=((q*.31+x*.0037)%1)<.028&&(cab.olhos||'aberto')==='aberto'?'pisca':cab.olhos;poe(cabeca(d,{...cab,olhos:pis},res),0,0,luzE({ag:ca}));if(d.velho&&d.barba==='cheia'&&!p.costas)poe(barbaV(d,cab,res),0,0,luzE({s:.4,ag:ca}));if(p.costas){const c=cabeloT(d,res);if(c)poe(c,0,0,luzE({s:.3}));else poe(peca('nuca'+d.corC+d.cabelo,[-150,-170,150,130],k=>{eli(k,0,-18,130,140);pint(k,d.corC||'#1d1512')},{res,brilho:.08,dureza:12}),0,0,luzE({s:.3}))}const f=p.costas?null:cabeloF(d,cab,res);if(f&&!(d.chapeu&&d.cabelo!=='curto'))poe(f,0,0,luzE({s:.25,ag:ca}));if(d.chapeu&&!p.sem_chapeu)poe(chapeu(d.chapeu,res),(cab.vira||0)*8,p.chapeuY||0,luzE({s:.8,a:p.chapeuA||0,ag:ca}));if(d.brinco)[-1,1].forEach(s=>poe(peca('brinco'+d.brinco,[-16,-16,16,16],k=>{eli(k,0,0,11,11);pint(k,d.brinco)},{res,brilho:.6}),s*124,46,luzE({s:.4})))});
  if(frente.includes('E'))bE();if(frente.includes('D'))bD();g.restore();g.restore()}
const capa=(d,res)=>peca('capa'+d.capa+(d.forro||''),[-250,-30,250,560],k=>{curvaL(k,[[-96,-6],[-150,20,-176,120,-196,300],[-214,430,-228,520],[-120,548,0,540],[120,548,228,520],[214,430,196,300],[176,120,150,20,96,-6]]);k.closePath();pint(k,d.capa);if(d.forro){curvaL(k,[[-70,0],[-110,200,-150,524],[0,540,150,524],[110,200,70,0]]);k.closePath();pint(k,d.forro)}},{res,altR:16,brilho:.12,relevo:k=>{for(let i=-6;i<=6;i++){k.beginPath();k.moveTo(i*14,0);k.quadraticCurveTo(i*24,260,i*34,540);risca(k,i%2?'#eeeeee':'#2c2c2c',16)}}});
const gola=(d,res)=>peca('gola'+d.gola,[-150,-70,150,70],k=>{[-1,1].forEach(s=>{curvaL(k,[[s*16,40],[s*70,-10,s*96,-60],[s*136,-20,s*140,40],[s*90,20,s*16,40]]);k.closePath();pint(k,d.gola)})},{res,brilho:.16});
const avental=(c,res)=>peca('avental'+c,[-110,-40,110,170],k=>{curvaL(k,[[-92,-26],[92,-26],[104,60,96,150],[0,166,-96,150],[-104,60,-92,-26]]);pint(k,c);k.fillStyle=mist(c,'#000000',.16);k.fillRect(-92,-30,184,12)},{res,altR:9,relevo:k=>{for(let i=-3;i<=3;i++){k.beginPath();k.moveTo(i*20,-20);k.lineTo(i*26,160);risca(k,i%2?'#e0e0e0':'#404040',12)}}});
// colar de contas (guia) no peito
function guia(cs,res){const n=21;for(let i=0;i<n;i++){const u=i/(n-1),a=PI*(1-u),X=Math.cos(a)*64,Y=-566+Math.sin(a)*118;const c=cs[i%cs.length];poe(peca('conta'+c,[-14,-14,14,14],k=>{eli(k,0,0,9.5,9.5);pint(k,c)},{res,r:[2,6,10],alt:[3,7,8],brilho:.55,dureza:14,gr:.3}),X,Y,{s:.35})}}

/* ---------- luz solta: chama, brilho, fumaça, poeira ---------- */
const brilho=(x,y,r,cor,a=1)=>{if(seco()||a<=0)return;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=Math.min(1,a);const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,rgba(cor,.9));G.addColorStop(.35,rgba(cor,.34));G.addColorStop(1,rgba(cor,0));g.fillStyle=G;g.fillRect(x-r,y-r,r*2,r*2);g.restore()};
const sombra=(x,y,a,b,f=.5)=>{if(seco())return;g.save();g.translate(x,y);g.scale(1,b/a);const G=g.createRadialGradient(0,0,0,0,0,a);G.addColorStop(0,`rgba(6,3,3,${f})`);G.addColorStop(.6,`rgba(6,3,3,${f*.55})`);G.addColorStop(1,'rgba(6,3,3,0)');g.fillStyle=G;g.fillRect(-a,-a,a*2,a*2);g.restore()};
// escurece tudo em volta de um ponto (r0 claro, r1 escuro)
const penumbra=(x,y,r0,r1,f=.8,cor='10,5,6')=>{if(seco())return;const G=g.createRadialGradient(x,y,r0,x,y,r1);G.addColorStop(0,`rgba(${cor},0)`);G.addColorStop(1,`rgba(${cor},${f})`);g.fillStyle=G;g.fillRect(-80,-80,W+160,H+160)};
function chama(x,y,e,{f=1,vento=0}={}){if(seco()||f<=0)return;const n=noise1(q*5.3+x)*.5+noise1(q*11+y)*.3,al=e*f*(1+.05*n),tx=(n*10+vento*70)*e;g.save();g.globalCompositeOperation='lighter';
  brilho(x,y-90*al,430*al,'#ff8a2a',.55*f);brilho(x,y-80*al,190*al,'#ffc061',.7*f);g.restore();g.save();g.translate(x,y);
  const gota=(w,h,c0,c1,dx)=>{const G=g.createLinearGradient(0,0,0,-h);G.addColorStop(0,c1);G.addColorStop(.45,c0);G.addColorStop(1,c1);g.fillStyle=G;g.beginPath();g.moveTo(0,6*e);g.bezierCurveTo(-w*1.15,-h*.05,-w*.95+dx*.3,-h*.5,dx,-h);g.bezierCurveTo(w*.95+dx*.3,-h*.5,w*1.15,-h*.05,0,6*e);g.fill()};
  g.shadowColor='#ff9a3a';g.shadowBlur=50*al*camE;gota(46*al,215*al,'#ffb23e','#ff6a12',tx);g.shadowBlur=0;gota(30*al,150*al,'#fff0b4','#ffc13f',tx*.7);gota(15*al,58*al,'#8fc4ff','#3c6fe0',0);g.restore()}
const fumaca=(x,y,e,t,{al=.5,cor='200,205,220',alt=520}={})=>{if(seco()||t<=0)return;g.save();for(let i=0;i<26;i++){const id=(i/26+t*.22)%1;if(id>t*.9)continue;const X=x+(noise1(id*3.1+i*.3+t*.4)*90*id+Math.sin(id*7+t*1.4)*26*id)*e,Y=y-id*alt*e,r=(12+id*80)*e,G=g.createRadialGradient(X,Y,0,X,Y,r);G.addColorStop(0,`rgba(${cor},${al*.34*(1-id)})`);G.addColorStop(1,`rgba(${cor},0)`);g.fillStyle=G;g.fillRect(X-r,Y-r,r*2,r*2)}g.restore()};
const poeira=(n,cor='#ffd79a',al=.5,x0=0,y0=0,x1=W,y1=H,id=3)=>{if(seco())return;g.save();g.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const h1=hash(i*7.3+id),h2=hash(i*3.9+id*2),v=.012+.02*hash(i+id*5),X=x0+(h1+noise1(q*.2+i)*.04)*(x1-x0),Y=y1-((h2+q*v)%1)*(y1-y0),r=2+5*hash(i*1.7+id);g.globalAlpha=al*(.35+.65*Math.abs(Math.sin(q*.8+i)));const G=g.createRadialGradient(X,Y,0,X,Y,r*2.2);G.addColorStop(0,rgba(cor,.9));G.addColorStop(1,rgba(cor,0));g.fillStyle=G;g.fillRect(X-r*3,Y-r*3,r*6,r*6)}g.restore()};

/* ---------- letras ---------- */
let FONTE='Lilita One',fila=null;
const larg=(t,tam,f=FONTE)=>{g.font=`400 ${tam}px "${f}"`;return g.measureText(t).width};
const cabe=(t,l,max,f=FONTE)=>Math.min(max,100*l/larg(t,100,f));
const reg=(id,x,y,w,h)=>{if(!mudo&&!grava)claim(id,'text',x,y,w,h)};
const pop=(t0,d=.3)=>{const p=prog(q,t0,t0+d);return p<=0?0:E.pop(p)};
// letreiro de barro: a linha vira peça com volume e luz
function letreiro(t,x,y,tam,cor,o={}){if(fila&&o.conta!==false){fila.push(()=>letreiro(t,x,y,tam,cor,o));return}const {e=1,a=0,f=FONTE,borda='#1b0d08',s=1,al=1,id=null,conta=true,L=luz}=o;if(e<=0)return;const w=larg(t,tam,f);if(conta&&e>.95)reg(id||'letreiro:'+t,x-w/2,y-tam*.46,w,tam*.86);if(seco())return;const m=tam*.16,bw=tam*.13;g.save();g.textBaseline='middle';const M=g.measureText(t),cima=Math.max(tam*.72,M.actualBoundingBoxAscent+2),baixo=Math.max(tam*.66,M.actualBoundingBoxDescent+2);g.restore(); // acento alto (Ê, Ô) não pode sair cortado
  const p=peca(['lt',t,Math.round(tam),cor,f,borda].join('_'),[-w/2-m-6,-cima-m,w/2+m+6,baixo+m],k=>{k.font=`400 ${tam}px "${f}"`;k.textAlign='center';k.textBaseline='middle';if(borda){k.strokeStyle=borda;k.lineWidth=bw;k.lineJoin='round';k.strokeText(t,0,0)}k.fillStyle=cor;k.fillText(t,0,0)},{r:[3,8,20],alt:[4,8,9],brilho:.2,dureza:16,gr:.7,relevo:k=>{k.font=`400 ${tam}px "${f}"`;k.textAlign='center';k.textBaseline='middle';k.fillStyle='#ffffff';k.fillText(t,0,0)},altR:tam*.055});
  poe(p,x,y,{a,e,s:s*1.1,al,L})}
const chapado=(t,x,y,tam,cor,o={})=>{if(fila&&o.conta!==false){fila.push(()=>chapado(t,x,y,tam,cor,o));return}const {f=FONTE,al='center',borda=null,bw=.16,a=0,e=1,id=null,conta=true,s=1,alpha=1}=o;if(e<=0||alpha<=0)return;const w=larg(t,tam,f);if(conta&&e>.95&&alpha>.5)reg(id||'texto:'+t,al==='center'?x-w/2:al==='right'?x-w:x,y-tam*.46,w,tam*.86);if(seco())return;g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);g.globalAlpha*=alpha;g.font=`400 ${tam}px "${f}"`;g.textAlign=al;g.textBaseline='middle';if(s){g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=tam*.16*s;g.shadowOffsetY=tam*.05*s}
  if(borda){g.strokeStyle=borda;g.lineWidth=tam*bw;g.lineJoin='round';g.strokeText(t,0,0);g.shadowBlur=0;g.shadowOffsetY=0}g.fillStyle=cor;g.fillText(t,0,0);g.restore()};
// plaquinha de barro com texto pintado
function placa(t,x,y,tam,cp,ct,o={}){if(fila&&o.conta!==false){fila.push(()=>placa(t,x,y,tam,cp,ct,o));return}const {a=0,e=1,s=1,f=FONTE,id=null,conta=true,r=.32,px=.55,py=.36}=o;if(e<=0)return;const w=larg(t,tam,f)+tam*px*2,h=tam*(1+py*2);if(conta&&e>.95)reg(id||'placa:'+t,x-w/2,y-h/2,w,h);if(seco())return;
  poe(peca(['pl',t,Math.round(tam),cp,ct,f].join('_'),[-w/2-8,-h/2-8,w/2+8,h/2+8],k=>{rrk(k,-w/2,-h/2,w,h,h*r);pint(k,cp);k.font=`400 ${tam}px "${f}"`;k.textAlign='center';k.textBaseline='middle';k.fillStyle=ct;k.fillText(t,0,tam*.03)},{r:[3,9,20],alt:[4,8,6],brilho:.14,gr:.7,altR:3,relevo:k=>{k.font=`400 ${tam}px "${f}"`;k.textAlign='center';k.textBaseline='middle';k.fillStyle='#e8e8e8';k.fillText(t,0,tam*.03)}}),x,y,{a,e,s})}

/* ---------- fala: tempo das palavras ---------- */
const limpo=s=>s.normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g,'');
const PAL=SC.map((s,i)=>CAPS.filter(c=>c.scene===i).flatMap(c=>c.words));
const fala=(c,p,n=1)=>{const a=limpo(p);let k=0;for(const w of PAL[c]||[])if((a.length<3?limpo(w.w)===a:limpo(w.w).startsWith(a))&&++k===n)return w.t;console.warn('barro: palavra não encontrada',c,p);return SC[c]?SC[c].t0+.4:0};
const som=(t,k,v=1)=>{if(grava)grava.push([t,k,v])};

/* ---------- legenda: a palavra falada acende ---------- */
let JAN=null;
function legendas(P){if(!JAN)JAN=capWindows();const y0=P.legY||1500;for(const {c,s,e} of JAN){if(c.fora||q<s||q>=e)continue;const [cor,tinta,jaDito=cor]=P.legQuem&&P.legQuem[SC[c.scene].quem]||[P.legCor||'#ffd34d',P.legTinta||'#2a1206']; /* conversa: cada um com a sua cor */const tam0=74,mx=930,F='Sora';let tam=tam0;g.font=`800 ${tam}px ${F}`;const sp=tam*.27,ws=c.words.map(w=>({...w,l:g.measureText(w.w).width})),lin=[[]];let ac=0;ws.forEach(w=>{const L=lin[lin.length-1];if(L.length&&ac+sp+w.l>mx){lin.push([w]);ac=w.l}else{ac+=(L.length?sp:0)+w.l;L.push(w)}});
  const p=E.out(prog(q,s,s+.16));g.save();g.globalAlpha=p;g.textBaseline='middle';g.textAlign='left';lin.forEach((L,i)=>{const w=L.reduce((a,b)=>a+b.l,0)+sp*(L.length-1);let X=540-w/2;const Y=y0+(i-(lin.length-1)/2)*98+(1-p)*22;reg('legenda',X-10,Y-48,w+20,96);
    L.forEach(v=>{const ativa=q>=v.t-.06&&q<v.e+.05,dito=q>=v.t-.06;g.save();if(ativa){g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=16;g.shadowOffsetY=5;g.fillStyle=cor;g.beginPath();g.roundRect(X-13,Y-47,v.l+26,92,18);g.fill();g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=tinta;g.fillText(v.w,X,Y+3)}
      else{g.strokeStyle='rgba(12,6,5,.92)';g.lineWidth=15;g.lineJoin='round';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=14;g.strokeText(v.w,X,Y+3);g.shadowBlur=0;g.fillStyle=v.hl&&dito?jaDito:'#fffaf0';g.fillText(v.w,X,Y+3)}g.restore();X+=v.l+sp})});g.restore()}}

/* ---------- elenco 3D: personagens que atuam em tempo contínuo (30 quadros por segundo). faz = lista de ações no tempo da cena ---------- */
let agora=0,VIVO=false;
const ato=(p,id,L,op={})=>{if(seco())return null;const v=agora-p.t0,dur=p.t1-p.t0,it=(Array.isArray(L)?L:[L]).map(a=>({...a,t:v,f:ELENCO3D.filme(id+'/'+(a.id||a.n),dur,a.faz,a.op)}));
  if(op.sombra!==0)it.forEach(a=>{const r=a.f.canal(v),e=a.e||1,h=Math.max(0,a.f.bruto(v).raiz[1]),k=1/(1+h/150);if(a.sf!==0)sombra(a.x+r(0)*e+6*e,a.y-5*e,(a.sw||165)*e*k,27*e*k,(a.sf||.55)*k)});return ELENCO3D.desenha(g,it,luz,op)};

/* ---------- quadro ---------- */
let PL=null,P=null,TEX=[];
function planos(){PL=P.planos.map((p,i)=>({...p,t0:i===0?0:Math.round((p.t!=null?p.t:p.fim!=null?SC[p.c].t1-p.fim:fala(p.c,p.w,p.n||1)-.1)*QPS)/QPS}));PL.forEach((p,i)=>{p.t1=i<PL.length-1?PL[i+1].t0:DUR});
  window.FOLHA=PL.map((p,i)=>{const t=p.foto!=null?p.t0+p.foto:lerp(p.t0,p.t1,.62),ws=PAL.flat().filter(w=>w.t>=p.t0-.05&&w.t<p.t1-.05).map(w=>w.w).join(' ');return {n:i+1,t:Math.min(t,DUR-.05),t0:p.t0,t1:p.t1,fala:ws,nota:p.nota||''}})}
function camera(p){const u=prog(VIVO?agora:q,p.t0,p.t1),k=p.cam?p.cam(agora-p.t0,p):lerp((p.zoom||[1,1.045])[0],(p.zoom||[1,1.045])[1],E.sine(u)),[fx,fy]=p.foco||[540,960];camE=k;camR=Math.max(...(p.zoom||[1,1.045]));g.translate(fx,fy);g.scale(k,k);g.translate(-fx,-fy)}
function render(t,esp){const passo=Math.floor(t*QPS+1e-4),chv=esp?'capa':VIVO?Math.round(t*FPS*2):passo;if(chv===ult)return;ult=chv;agora=t;q=VIVO?t:passo/QPS;boil=Math.floor(passo/2)%3;LAYOUT=[];if(!PL)planos();
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';let i=0;while(i<PL.length-1&&q>=PL[i+1].t0-1e-6)i++;const p=esp?{t0:t,t1:t+1,zoom:[1,1],...esp}:PL[i];luz=P.luz;
  g.save();if(!seco()&&!VIVO)g.translate((hash(passo*1.7)-.5)*1.6,(hash(passo*2.9)-.5)*1.6);camera(p);fila=[];p.f(p,q-p.t0,prog(q,p.t0,p.t1));g.restore();const letras=fila;fila=null;camE=camR=1;luz=P.luzTopo||P.luz;
  if(!seco()){const S=esp&&esp.sombra||P.sombra||{};const G=g.createLinearGradient(0,0,0,520);G.addColorStop(0,`rgba(${S.topo||'8,4,5'},${S.ft??.62})`);G.addColorStop(1,`rgba(${S.topo||'8,4,5'},0)`);g.fillStyle=G;g.fillRect(0,0,W,520);const B=g.createLinearGradient(0,1320,0,H);B.addColorStop(0,`rgba(${S.base||'8,4,5'},0)`);B.addColorStop(1,`rgba(${S.base||'8,4,5'},${S.fb??.72})`);g.fillStyle=B;g.fillRect(0,1320,W,600)}
  letras.forEach(f=>f());if(P.topo&&!esp)P.topo(q,p,i);
  chapado('@meuconga',540,P.arrobaY||150,40,P.arroba||'#ffe7b8',{f:'Sora',id:'marca',s:.8});if(!esp)legendas(P);
  if(!seco()){g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=.16;g.drawImage(TEX[boil]||TEX[0],0,0,W,H);g.restore();const V=g.createRadialGradient(540,900,620,540,960,1280);V.addColorStop(0,'rgba(0,0,0,0)');const vS=esp&&esp.sombra||P.sombra||{};V.addColorStop(1,`rgba(${vS.base||'0,0,0'},${vS.fv??.42})`);g.fillStyle=V;g.fillRect(0,0,W,H)}}
async function init(){P=PAC[AS.pacote];if(!P)throw new Error('pacote de cenas não existe: '+AS.pacote);VIVO=!!P.vivo;for(const f of P.fontes||[FONTE])await document.fonts.load(`100px "${f}"`);await document.fonts.load('800 70px Sora');await document.fonts.load('40px Sora'); /* a do @: sem isto, o primeiro quadro de cada navegador sai com a letra errada */FONTE=(P.fontes||[FONTE])[0];if(!LITE){grao();TEX=makeGrain()}if(P.init)await P.init()}
const eventos=()=>{if(!PL)planos();return P.sons?P.sons(PL):[]},trilha=()=>{if(!PL)planos();return typeof P.trilha==='function'?P.trilha(PL):P.trilha||null},fotoCapa=()=>!!P.capa&&(render(0,P.capa),true); // sons e música: ver barro-som.js. Capa: uma cena só dela, sem relógio nem legenda
return {PAC,init,render,eventos,trilha,fotoCapa,k:{get q(){return q},get agora(){return agora},ato,get boil(){return boil},get luz(){return luz},set luz(v){luz=v},get camE(){return camE},seco,rnd,semente,novo,mist,peca,poe,pres,trilho,rrk,eli,pint,risca,caps,curvaL,boneco,cabeca,mao,ik,brilho,sombra,penumbra,chama,fumaca,poeira,larg,cabe,reg,pop,letreiro,chapado,placa,fala,som,PAL,chapeu,seg}};
})();
