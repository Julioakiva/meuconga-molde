// Cabeça esculpida: crânio, orelha e nariz numa peça só; olhos com pálpebra de verdade; boca, sobrancelha, cabelo, barba e chapéu.
// Centro da cabeça na origem, rosto virado para +z. Altura do queixo: -138; topo: 144.
import * as T from 'three';
import {PI,TAU,clamp,lerp,ss,cor,mist,esf,elip,caps,toro,uni,sub,inter,ruido,bolas,malha,geo,v3,fio,Tubo,Pano} from './malha.js';
const YM=-61;
export function formaCabeca(d){const {mand=97,nar=1,quei=1,boch=1,velho=0}=d;return (x,y,z)=>{const X=Math.abs(x);let q=elip(x,y,z,0,24,-8,117,120,112);q=uni(q,elip(x,y,z,0,-46,5,mand,86,91),50);q=uni(q,esf(X,y,z,57,-34-velho*8,55,40*boch),36);q=uni(q,elip(x,y,z,0,-101,54,38*quei,31*quei,32*quei),36);q=sub(q,esf(X,y,z,48,9,128,31),26);
  q=uni(q,caps(x,y,z,0,16,99,0,-14,116,8,11.5),18);q=uni(q,elip(x,y,z,0,-23,119,17*nar,14.5,16),11);q=uni(q,esf(X,y,z,17.5*nar,-27,108,11.5),9);let o=elip(X,y,z,120,-6,-10,15,33,23);o=sub(o,elip(X,y,z,134,-4,0,12,20,13),8);q=uni(q,o,10);
  if(velho){q+=2.2*Math.exp(-Math.pow((y-84-3*Math.cos(x/22))/4.5,2))*ss(70,40,X)*(z>0)+2*Math.exp(-Math.pow((y-68-3*Math.cos(x/20))/4,2))*ss(62,34,X)*(z>0);const s=Math.abs((X-30)*.86+(y+38)*.5);q+=3*Math.exp(-s*s/18)*ss(-74,-58,y)*ss(-14,-30,y)*(z>0)}
  return q+1.1*ruido(x/31+7,y/31,z/31)}}
const HL=[[0,76],[35,72],[56,58],[70,24],[82,2],[92,30],[118,26],[140,-40],[180,-66]],BL=[[0,-40],[24,-41],[42,-60],[62,-46],[80,-6],[96,4],[110,-60],[180,-150]];
const linha=(L,x,z)=>{const a=Math.atan2(Math.abs(x),z)*180/PI;let i=1;while(i<L.length-1&&a>L[i][0])i++;const u=ss(0,1,(a-L[i-1][0])/(L[i][0]-L[i-1][0]));return lerp(L[i-1][1],L[i][1],u)};
const CX=[-190,-160,-214,190,260,180];
/* ---------- cabelos ---------- */
const CAB={
  curto:(f,c)=>[(x,y,z)=>inter(f(x,y,z)-9-3.4*(1.1-1.8*bolas(x/15,y/15,z/15)),(linha(HL,x,z)-y)*.8,8),4.6,c],
  careca:(f,c)=>[(x,y,z)=>inter(inter(f(x,y,z)-7-3*(1.1-1.8*bolas(x/14,y/14,z/14)),(linha(HL,x,z)-y)*.8,8),y-46+20*ss(0,-90,z),14),4.6,c],
  black:(f,c)=>[(x,y,z)=>elip(x,y,z,0,64,-50,168,146,136)-9*(1.15-1.9*bolas(x/27,y/27,z/27)),6,c],
  coque:(f,c)=>[(x,y,z)=>{const a=Math.atan2(x,z+48+(y-60)*.2),r=inter(f(x,y,z)-9-2.2*Math.sin(a*26)*ss(150,60,y),(linha(HL,x,z)-y)*.8,8),X=x,Y=y-164,Z=z+40,b=Math.atan2(X,Z),q=Math.sqrt(X*X+Z*Z);return uni(r,elip(x,y,z,0,164,-40,54,40,52)-2.6*Math.sin(b+q*.36),10)},4.6,c],
  longo:(f,c)=>[(x,y,z)=>{const a=Math.atan2(x,z+30),g=2.2*Math.sin(a*30);let r=inter(f(x,y,z)-12-g,(linha(HL,x,z)-y)*.8,8);const t=elip(x,y,z,0,-40,-52,136,150,78)-g;return uni(r,inter(inter(t,z-16-26*ss(60,-60,y),10),-y-176,16),16)},5.5,c],
  trancas:(f,c)=>[(x,y,z)=>{const a=Math.atan2(x,z+20),r=inter(f(x,y,z)-9-3*Math.cos(a*22),(linha(HL,x,z)-y)*.8,7);let q=r;for(let i=0;i<7;i++){const b=(105+i*25)*PI/180,cx=Math.sin(b)*112,cz=Math.cos(b)*100-14,k=((y+400)%26)-13;q=uni(q,caps(x,y,z,cx,40,cz,cx*1.05,-190,cz*1.02,13+1.5*Math.cos(k/26*TAU)),5)}return q},5.5,c],
  pano:(f,c)=>[(x,y,z)=>{let q=inter(f(x,y,z)-12,(linha([[0,64],[60,52],[95,24],[180,-40]],x,z)-y)*.9,8);const D=[[52,0,.10,127,121,25],[78,4,-.13,122,117,26],[106,6,.12,106,104,26],[131,4,-.10,80,80,26]];for(const [h,o,i,a,b,r] of D){const Y=y-h-i*x-.16*(z+10),X=x/a,Z=(z+10-o)/b,l=Math.sqrt(X*X+Z*Z)||1e-6,e=(l-1)*Math.min(a,b);q=uni(q,Math.sqrt(e*e*.9+Y*Y)-r,7)}q=uni(q,elip(x,y,z,0,150,-4,58,30,56),12);const kx=x-26,ky=y-116,kz=z-104;return uni(q,Math.sqrt(kx*kx*.8+ky*ky*1.3+kz*kz)-27-2*Math.sin(Math.atan2(ky,kx)*3+Math.hypot(kx,ky)*.3),8)},5.5,c]};
/* ---------- chapéus ---------- */
const disco=(x,y,z,a,b,e,ond)=>{const r=Math.sqrt(x*x/(a*a)+z*z/(b*b)),q=(r-1)*Math.min(a,b),Y=Math.abs(y-ond)-e;return Math.min(Math.max(q,Y),0)+Math.sqrt(Math.max(q,0)**2+Math.max(Y,0)**2)-3.5};
const copa=(x,y,z,a,b,y0,y1,r,af)=>{const u=(y-y0)/(y1-y0),k=af(clamp(u)),q=(Math.sqrt(x*x/(a*a*k*k)+z*z/(b*b*k*k))-1)*Math.min(a,b)*k+r,Y=Math.max(y-y1+r,y0-y+r);return Math.min(Math.max(q,Y),0)+Math.sqrt(Math.max(q,0)**2+Math.max(Y,0)**2)-r};
export const CHAPEU={
  panama:{b:[-215,30,-205,215,225,205],h:5.2,tira:[92,119],a:124,c:122,y0:66,y1:184,af:u=>1.03-.13*u,f:(x,y,z)=>{const o=80+11*((x/190)**2)-13*((z/176)**2);let q=copa(x,y,z,124,122,66,184,20,u=>1.03-.13*u);q=sub(q,caps(x,y,z,0,204,-70,0,196,66,20),34);q=sub(q,esf(Math.abs(x),y,z,74,174,96,26),40);return uni(q,disco(x,y,z,190,176,2.5,o),9)+.8*ruido(x/24,y/24,z/24)}},
  cartola:{b:[-205,30,-195,205,300,195],h:5.2,tira:[94,136],a:118,c:116,y0:64,y1:266,af:u=>1.0-.10*Math.sin(u*PI)+.05*u,f:(x,y,z)=>{const o=82+20*((x/176)**2)*ss(60,176,Math.abs(x))-9*((z/166)**2);let q=copa(x,y,z,118,116,64,266,9,u=>1.0-.10*Math.sin(u*PI)+.05*u);return uni(q,disco(x,y,z,176,166,3,o),8)+1.1*ruido(x/26,y/26,z/26)}},
  palha:{b:[-240,24,-230,240,205,230],h:5.2,tira:[88,106],a:122,c:120,y0:64,y1:170,af:u=>1.02-.10*u,f:(x,y,z)=>{const r=Math.sqrt(x*x+z*z),o=78-14*ss(130,215,r)+6*Math.sin(Math.atan2(z,x)*3);let q=copa(x,y,z,122,120,64,170,46,u=>1.02-.10*u);return uni(q,disco(x,y,z,214,204,2.5,o),9)-1.5*Math.sin(r/3.6)*Math.sin(Math.atan2(z,x)*46)}}};
/* ---------- monta ---------- */
export function cabeca(d,M){
  const G=new T.Group(),f=formaCabeca(d),pele=cor(d.pele),ruivo=cor('#b3402c'),esc=mist(pele,cor('#1c0a06'),.5),cc=cor(d.corC||'#1d1512'),mul=d.mulher?1:0,h=d.fino||4.4,poe=(g,m,p=G)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;p.add(o);return o};
  // sombra de barba feita, bochecha e ponta do nariz mais quentes
  const pp=(x,y,z)=>{const X=Math.abs(x),b=Math.exp(-(((X-62)/30)**2+((y+36)/24)**2))*(z>0)*(mul?.30:.17),n=Math.exp(-((x/20)**2+((y+24)/16)**2))*(z>90)*.16,o=X>112?.12:0;let c=mist(pele,ruivo,b+n+o);if(d.barbaFeita)c=mist(c,cor('#2a1a18'),.16*ss(-30,-62,y)*(z>0)*ss(110,80,X));return c};
  const gc=malha(f,[-150,-156,-140,150,160,152],h,{pinta:pp}),mc=poe(gc,M.pele),P0=gc.attributes.position.array.slice(),qx=new Float32Array(P0.length/3);for(let i=0;i<qx.length;i++)qx[i]=ss(YM+2,YM-34,P0[i*3+1])*ss(-30,40,P0[i*3+2]);
  // mapa de profundidade do rosto, para colar boca, sobrancelha e bigode
  const NX=45,NY=54,Z=new Float32Array(NX*NY);for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){let z=150;const x=-110+i*5,y=-140+j*5;for(let q=0;q<40&&z>-20;q++){const s=f(x,y,z);if(s<.4)break;z-=Math.max(s*.8,.5)}Z[j*NX+i]=z}
  const zF=(x,y)=>{const u=clamp((x+110)/5,0,NX-1.001),v=clamp((y+140)/5,0,NY-1.001),i=u|0,j=v|0,a=u-i,b=v-j;return lerp(lerp(Z[j*NX+i],Z[j*NX+i+1],a),lerp(Z[(j+1)*NX+i],Z[(j+1)*NX+i+1],a),b)};
  /* olhos */
  const R=d.olhoR||34,ex=47,ey=8,ez=zF(ex,ey)-R+13.5,olhos=[-1,1].map(s=>{const o=new T.Group();o.position.set(s*ex,ey,ez);G.add(o);const bola=new T.SphereGeometry(R,28,20),pinta=(g,c)=>{const n=g.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set(typeof c==='function'?c(g.attributes.position.getZ(i)):c,i*3);g.setAttribute('color',new T.BufferAttribute(a,3));return g};
    poe(pinta(bola,cor('#fbf5ea')),M.olho,o).castShadow=false;const ir=new T.Group();o.add(ir);const calota=(r,a,c,seg=26)=>{const g=new T.SphereGeometry(r,seg,8,0,TAU,0,a);g.rotateX(PI/2);const m=poe(pinta(g,c),M.olho,ir);m.castShadow=false;return m};
    const ic=cor(d.iris||'#4a2614');calota(R+.5,.50,mist(ic,[0,0,0],.55));calota(R+.8,.43,z=>mist(mist(ic,cor('#8a5226'),.35),ic,ss(R*.9,R*.99,z)));calota(R+1.1,.235,[.03,.015,.012]);
    const br=(x,y,r)=>{const g=pinta(new T.SphereGeometry(r,10,8),[1,1,1]),m=new T.Mesh(g,M.luzinha),k=v3.e(v3.n([x,y,1]),R+.8);m.position.set(...k);m.scale.z=.2;m.lookAt(m.position.clone().multiplyScalar(2));o.add(m)};br(-.24,.30,5.4);br(.20,-.24,2.4);
    const pal=(cima)=>{const p=new T.Group();o.add(p);const g=new T.SphereGeometry(R+2.2,30,12,0,TAU,0,PI/2);poe(pinta(g,mist(pele,cima?cor('#5a2418'):ruivo,cima?.16:.06)),M.pele2,p);const bt=new T.TorusGeometry(R+2,cima?(mul?2.7:2.1):1.3,8,40,PI);bt.rotateX(PI/2);poe(pinta(bt,cima?mist(cor('#1a0c08'),pele,mul?.02:.18):mist(pele,cor('#5a2418'),.35)),M.pele,p);
      if(cima&&mul){const c=new Tubo(M.pele,{nu:6,nv:6,raio:u=>2.9*(1-u*.8),pinta:()=>cor('#140a07')});c.segue(fio([[s*(R*.93),0,8],[s*(R+6),2,5],[s*(R+13),8,0]],3));p.add(c.malha)}return p};
    return {o,ir,cima:pal(1),baixo:pal(0),s}});
  /* sobrancelhas */
  const ce=d.velho?cor(d.corSob||'#e4ddd2'):mist(cc,cor('#1a0e0a'),.35),sobr=[-1,1].map(s=>{const t=new Tubo(M.fosco,{nu:12,nv:8,raio:u=>(mul?5:6.6)*(.55+.45*Math.sin(PI*clamp(.12+u*.88)))*(1-.35*u),pinta:()=>ce});G.add(t.malha);return {t,s}});
  /* boca */
  const lab=mist(pele,cor(d.batom||'#8c2f2b'),d.batom?.72:mul?.46:.30),rl=mul?6.2:4.8,BO=new Pano(M.dentro,22,6,()=>cor('#3b0f10')),DE=new Pano(M.olho,20,2,()=>cor('#fffaf0')),LI=new Pano(M.dentro,14,3,()=>cor('#c2564e')),lc=new Tubo(M.labio,{nu:20,nv:8,raio:u=>rl*(.35+.65*Math.pow(Math.sin(PI*clamp(u,.02,.98)),.6)),pinta:()=>lab}),lb=new Tubo(M.labio,{nu:20,nv:8,raio:u=>rl*1.14*(.3+.7*Math.pow(Math.sin(PI*clamp(u,.02,.98)),.7)),pinta:()=>mist(lab,cor('#d98478'),.10)});[BO,DE,LI].forEach(p=>{p.malha.castShadow=false;G.add(p.malha)});G.add(lc.malha,lb.malha);
  /* bigode */
  let big=null;if(d.barba==='bigode'||d.barba==='cavanhaque'||d.barba==='cheia'){const fi=d.barba==='bigode'?1:d.barba==='cheia'?1.9:.85;big=[-1,1].map(s=>{const t=new Tubo(M.fosco,{nu:12,nv:8,raio:u=>fi*7.4*Math.pow(1-u,.55)*(.72+.5*Math.sin(PI*u))+1.1,pinta:()=>d.barba==='cheia'?mist(cc,[1,1,1],.12):cc});G.add(t.malha);return {t,s}})}
  if(d.barba==='cavanhaque'){const g=malha((x,y,z)=>inter(f(x,y,z)-8-2*(1-1.8*bolas(x/9,y/9,z/9)),elip(x,y,z,0,-114,74,27,33,60),8),[-50,-164,10,50,-70,130],3.6,{pinta:()=>cc});poe(g,M.cabelo)}
  if(d.barba==='cheia'){const g=malha((x,y,z)=>{const b=5*(1.1-1.9*bolas(x/15,y/15,z/15));let q=inter(f(x,y,z)-10-b,(y-linha(BL,x,z))*.8,8);q=uni(q,inter(elip(x,y,z,0,-124,38,74,58,56)-b,y+92,10),18);return sub(q,elip(x,y,z,0,-63,108,33,13,40),7)},[-150,-205,-60,150,20,150],4.8,{pinta:()=>cc});poe(g,M.cabelo)}
  /* cabelo, chapéu, brinco, óculos */
  if(d.cabelo&&CAB[d.cabelo]){const [fh,hh,c]=CAB[d.cabelo](f,d.cabelo==='pano'?cor(d.corP||'#fbf6ea'):cc);let fx=fh;if(d.chapeu)fx=(x,y,z)=>inter(fh(x,y,z),y-96,12);poe(malha(fx,CX,hh,{pinta:()=>c,ao:12}),d.cabelo==='pano'?M.pano:M.cabelo)}
  let ch=null;if(d.chapeu){const q=CHAPEU[d.chapeu],[t0,t1]=q.tira,a=cor({panama:'#fbf5e6',cartola:'#1c1717',palha:'#dcb45c'}[d.chapeu]),t=cor(d.fita||{panama:'#c01d1a',cartola:'#c01d1a',palha:'#8a5a2c'}[d.chapeu]);ch=new T.Group();poe(malha(q.f,q.b,q.h,{pinta:()=>a,ao:14}),d.chapeu==='cartola'?M.feltro:M.pano,ch);{const fx=new Pano(M.pano,72,6,()=>t,true);fx.forma((u,v)=>{const an=-u*TAU,y=lerp(t0,t1,v),k=q.af(clamp((y-q.y0)/(q.y1-q.y0)))*1,e=v<.01||v>.99?.6:4.4;return[Math.sin(an)*(q.a*k+e),y,Math.cos(an)*(q.c*k+e)]});ch.add(fx.malha);const lz=malha((x,y,z)=>elip(x,y,z,q.a*q.af(.25)+4,(t0+t1)/2,0,8,(t1-t0)*.52,19)-1.2*Math.sin(z*.5),[q.a*.8,t0-14,-30,q.a+26,t1+14,30],3.6,{pinta:()=>mist(t,[0,0,0],.12)});poe(lz,M.pano,ch)}ch.rotation.x=-.07;G.add(ch)}
  if(d.brinco)[-1,1].forEach(s=>{const g=new T.SphereGeometry(8.5,14,10);const o=new T.Mesh(g,M.ouro);o.position.set(s*124,-46,-2);o.castShadow=true;G.add(o)});
  if(d.oculos){const m=M.armacao;[-1,1].forEach(s=>{const o=new T.Mesh(new T.TorusGeometry(38,3,8,36),m);o.position.set(s*49,4,ez+R+9);o.rotation.y=s*.16;o.castShadow=true;G.add(o);const t=new Tubo(m,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});t.segue(fio([[s*86,8,ez+R+2],[s*112,8,40],[s*122,10,-10]],6));G.add(t.malha)});const p=new Tubo(m,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});p.segue(fio([[-13,8,ez+R+12],[0,13,ez+R+14],[13,8,ez+R+12]],4));G.add(p.malha)}
  let ab0=-1;
  /* rosto: olho [e,d] 0 fechado..1 aberto..1.4 arregalado; pal 0..1 sorriso no olho; sob [altura,preocupado,arco]; boca [larg,sorriso,abre,redonda,dente] */
  const rosto=({olhar=[0,0],olho=[1,1],pal=0,sob=[0,0,0],boca=[1.08,.34,0,0,0]})=>{
    olhos.forEach(({ir,cima,baixo},i)=>{ir.rotation.set(-olhar[1]*.36,olhar[0]*.50,0);const a=olho[i]*(d.olhoAberto||1),fe=clamp(a),up=lerp(-.50,.40,fe)+Math.max(0,a-1)*.75+olhar[1]*.12*fe-pal*.12*fe,lo=lerp(-.50,-.62,fe)-Math.max(0,a-1)*.35+pal*.46*fe;cima.rotation.x=-up;baixo.rotation.x=PI-lo});
    sobr.forEach(({t,s})=>{const [q,a,c]=sob,p=(x,y)=>[s*x,y,zF(s*x,y)+5.2];t.segue(fio([p(20,50+q*11+a*10),p(47,58.5+q*12+a*2+c*5),p(77,48+q*9-a*7)],10),[0,0,1])});
    const [w,s,o,r,de]=boca,hw=33*w*(1-.5*r),yc=YM+12*s*(1-.3*o),mu=YM-6*s+o*5,ml=mu-o*(36+10*r)*(1-.1*de),p=2+1.2*o,cu=t=>lerp(yc,mu,1-Math.abs(t)**2.2),cl=t=>lerp(yc,ml,1-Math.abs(t)**p),xt=t=>hw*t*(1+.10*r*(1-t*t)),zz=(x,y,k)=>zF(x,y)+k;
    BO.forma((u,v)=>{const t=u*2-1,x=xt(t),y=lerp(cu(t)+1.5,cl(t)-1.5,v);return[x,y,zz(x,y,1.2)]});
    DE.malha.visible=de>.02&&o>.04;if(DE.malha.visible)DE.forma((u,v)=>{const t=(u*2-1)*.9,x=xt(t),g=cu(t)-cl(t),y=cu(t)+1-v*Math.min(15,g*.62+1)*de;return[x,y,zz(x,y,2.6)]});
    LI.malha.visible=o>.22;if(LI.malha.visible)LI.forma((u,v)=>{const t=(u*2-1)*.62,x=xt(t),y=cl(t)+1+v*(1-t*t*1.6)*o*15;return[x,y,zz(x,y,2)]});
    const L=(c,dy,k)=>{const q=[];for(let i=0;i<=12;i++){const t=i/6-1,x=xt(t),y=c(t)+dy*(1-t*t);q.push([x,y,zz(x,y,k)])}return fio(q,3)};lc.segue(L(cu,rl*.62,1.6),[0,0,1]);lb.segue(L(cl,-rl*.72,1.9),[0,0,1]);
    if(big)big.forEach(({t,s:k})=>{const b=(x,y,z=5)=>[k*x,y,zF(k*x,y)+z],e=yc-YM,vv=d.barba==='bigode';t.segue(fio(vv?[b(1,-45+o*2),b(18,-49+o*2+e*.2),b(34+3*s,-50+e*.6),b(43+4*s,-42+e*.7,4)]:[b(1,-43+o*2),b(20,-48+o*2+e*.2),b((d.barba==='cheia'?42:36)+3*s,-60+e*.6),b((d.barba==='cheia'?54:41)+3*s,-80+e*.4,4)],7),[0,0,1])});
    const j=Math.round(o*40)/40;if(j!==ab0){ab0=j;const P=gc.attributes.position.array;for(let i=0;i<qx.length;i++)P[i*3+1]=P0[i*3+1]-qx[i]*j*11;gc.attributes.position.needsUpdate=true}};
  rosto({});return {G,rosto,ch,zF}}
