// Ferramentas de escultura: formas por distância (SDF), malha lisa a partir delas, tubos macios e panos.
import * as T from 'three';
export const PI=Math.PI,TAU=PI*2,clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,u)=>a+(b-a)*u,ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)};
export const sorte=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const LN=v=>v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4);
export const cor=h=>[1,3,5].map(i=>LN(parseInt(h.slice(i,i+2),16)/255)),mist=(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)];
/* ---------- formas ---------- */
export const esf=(x,y,z,a,b,c,r)=>Math.sqrt((x-a)*(x-a)+(y-b)*(y-b)+(z-c)*(z-c))-r;
export const elip=(x,y,z,cx,cy,cz,a,b,c)=>{x-=cx;y-=cy;z-=cz;const X=x/a,Y=y/b,Z=z/c,k=Math.sqrt(X*X+Y*Y+Z*Z),X2=X/a,Y2=Y/b,Z2=Z/c,q=Math.sqrt(X2*X2+Y2*Y2+Z2*Z2);return q<1e-9?-Math.min(a,b,c):k*(k-1)/q};
export const caps=(x,y,z,ax,ay,az,bx,by,bz,ra,rb=ra)=>{const dx=bx-ax,dy=by-ay,dz=bz-az,px=x-ax,py=y-ay,pz=z-az,h=clamp((px*dx+py*dy+pz*dz)/(dx*dx+dy*dy+dz*dz)),X=px-dx*h,Y=py-dy*h,Z=pz-dz*h;return Math.sqrt(X*X+Y*Y+Z*Z)-(ra+(rb-ra)*h)};
export const toro=(x,y,z,R,r)=>{const q=Math.sqrt(x*x+z*z)-R;return Math.sqrt(q*q+y*y)-r};
export const uni=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},sub=(a,b,k)=>-uni(-a,b,k),inter=(a,b,k)=>-uni(-a,-b,k);
const H3=(i,j,k)=>{let h=Math.imul(i,374761393)+Math.imul(j,668265263)+Math.imul(k,2147483647)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
export const ruido=(x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z);let u=x-i,v=y-j,w=z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);const L=lerp;return L(L(L(H3(i,j,k),H3(i+1,j,k),u),L(H3(i,j+1,k),H3(i+1,j+1,k),u),v),L(L(H3(i,j,k+1),H3(i+1,j,k+1),u),L(H3(i,j+1,k+1),H3(i+1,j+1,k+1),u),v),w)*2-1};
// bolinhas (cabelo crespo, barba): distância até o caroço mais próximo de uma grade torta
export const bolas=(x,y,z)=>{const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z);let m=9;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(let c=-1;c<2;c++){const I=i+a,J=j+b,Q=k+c,dx=I+.15+.7*H3(I,J,Q)-x,dy=J+.15+.7*H3(I+51,J,Q)-y,dz=Q+.15+.7*H3(I,J+77,Q)-z,d=dx*dx+dy*dy+dz*dz;if(d<m)m=d}return Math.sqrt(m)};
/* ---------- malha lisa (surface nets) ---------- */
export function malha(f,[x0,y0,z0,x1,y1,z1],h,{pinta,ao=18,uvR=120}={}){
  const nx=Math.ceil((x1-x0)/h)+2,ny=Math.ceil((y1-y0)/h)+2,nz=Math.ceil((z1-z0)/h)+2,S=nx*ny,V=new Float32Array(S*nz),B=4;
  for(let k=0;k<nz;k+=B)for(let j=0;j<ny;j+=B)for(let i=0;i<nx;i+=B){const c=f(x0+(i+1.5)*h,y0+(j+1.5)*h,z0+(k+1.5)*h),longe=Math.abs(c)>h*B*1.3,K=Math.min(k+B,nz),J=Math.min(j+B,ny),I=Math.min(i+B,nx);
    for(let q=k;q<K;q++)for(let r=j;r<J;r++)for(let s=i;s<I;s++)V[s+nx*r+S*q]=longe?c:f(x0+s*h,y0+r*h,z0+q*h)}
  const id=new Int32Array(S*nz).fill(-1),P=[],I=[],v=new Float32Array(8),A=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
  for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const o=i+nx*j+S*k;let n=0;for(let c=0;c<8;c++){v[c]=V[o+(c&1)+(c>>1&1)*nx+(c>>2)*S];if(v[c]<0)n++}if(!n||n===8)continue;
    let sx=0,sy=0,sz=0,m=0;for(const [a,b] of A)if(v[a]<0!==v[b]<0){const t=v[a]/(v[a]-v[b]);sx+=(a&1)+((b&1)-(a&1))*t;sy+=(a>>1&1)+((b>>1&1)-(a>>1&1))*t;sz+=(a>>2)+((b>>2)-(a>>2))*t;m++}id[o]=P.length/3;P.push(x0+(i+sx/m)*h,y0+(j+sy/m)*h,z0+(k+sz/m)*h)}
  const Q=(p,q,r,s,d)=>{p=id[p];q=id[q];r=id[r];s=id[s];if(p<0||q<0||r<0||s<0)return;d?I.push(p,q,r,p,r,s):I.push(p,r,q,p,s,r)};
  for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const o=i+nx*j+S*k,a=V[o]<0;if(a!==V[o+1]<0)Q(o,o-nx,o-nx-S,o-S,a);if(a!==V[o+nx]<0)Q(o,o-S,o-S-1,o-1,a);if(a!==V[o+S]<0)Q(o,o-1,o-1-nx,o-nx,a)}
  const n=P.length/3,N=new Float32Array(n*3),C=new Float32Array(n*3),U=new Float32Array(n*2),e=h*.4;
  for(let i=0;i<n;i++){let x=P[i*3],y=P[i*3+1],z=P[i*3+2],a,b,c,l;for(let q=0;q<3;q++){a=f(x+e,y,z)-f(x-e,y,z);b=f(x,y+e,z)-f(x,y-e,z);c=f(x,y,z+e)-f(x,y,z-e);l=Math.sqrt(a*a+b*b+c*c)||1;if(q<2){const d=clamp(f(x,y,z)/(l/(2*e)),-h*.6,h*.6);x-=a/l*d;y-=b/l*d;z-=c/l*d}}
    P[i*3]=x;P[i*3+1]=y;P[i*3+2]=z;a/=l;b/=l;c/=l;N[i*3]=a;N[i*3+1]=b;N[i*3+2]=c;const oc=.62+.38*clamp(f(x+a*ao,y+b*ao,z+c*ao)/ao),k=pinta?pinta(x,y,z,a,b,c):[1,1,1];C[i*3]=k[0]*oc;C[i*3+1]=k[1]*oc;C[i*3+2]=k[2]*oc;U[i*2]=Math.atan2(x,z)*uvR/150;U[i*2+1]=y/150}
  return geo(P,N,C,U,I)}
export const geo=(P,N,C,U,I)=>{const g=new T.BufferGeometry(),b=(a,n)=>new T.BufferAttribute(a instanceof Float32Array?a:new Float32Array(a),n);g.setAttribute('position',b(P,3));g.setAttribute('normal',b(N,3));g.setAttribute('color',b(C,3));g.setAttribute('uv',b(U,2));g.setIndex(I);return g};
/* ---------- vetores ---------- */
export const v3={s:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],m:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],e:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],p:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],x:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],c:a=>Math.sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]),n:a=>{const l=Math.sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]},l:(a,b,u)=>[lerp(a[0],b[0],u),lerp(a[1],b[1],u),lerp(a[2],b[2],u)]};
/* ---------- fio: linha quebrada que vira curva macia ---------- */
export function fio(ps,w){const L=[0];for(let i=1;i<ps.length;i++)L.push(L[i-1]+v3.c(v3.s(ps[i],ps[i-1])));const T0=L[L.length-1],n=ps.length,pol=s=>{let i=1;while(i<n-1&&s>L[i])i++;const u=(s-L[i-1])/((L[i]-L[i-1])||1);return v3.l(ps[i-1],ps[i],u)};
  const O=[-1,-.5,0,.5,1],Z=[1,2,3,2,1];return {L:T0,em:s=>{let x=0,y=0,z=0;for(let i=0;i<5;i++){const p=pol(s+O[i]*w);x+=p[0]*Z[i];y+=p[1]*Z[i];z+=p[2]*Z[i]}return[x/9,y/9,z/9]}}}
/* ---------- tubo macio que segue um fio; raio(u,ang) e pinta(u) ficam fixos ---------- */
export class Tubo{constructor(mat,{nu=18,nv=14,raio,pinta,capa=[1,1],de=0,ate=1}){const A=[];const r0=raio(de,0),r1=raio(ate,0),nc=4;
    if(capa[0])for(let i=0;i<nc;i++){const a=i/nc*PI/2;A.push([de,-r0*Math.cos(a)*capa[0],Math.sin(a)])}for(let i=0;i<=nu;i++)A.push([lerp(de,ate,i/nu),0,1]);if(capa[1])for(let i=nc-1;i>=0;i--){const a=i/nc*PI/2;A.push([ate,r1*Math.cos(a)*capa[1],Math.sin(a)])}
    this.A=A;this.nv=nv;const n=A.length*(nv+1),C=new Float32Array(n*3),U=new Float32Array(n*2),I=[];this.R=new Float32Array(n);A.forEach(([u,,k],i)=>{const c=pinta(u);for(let j=0;j<=nv;j++){const o=i*(nv+1)+j;this.R[o]=raio(u,j/nv*TAU)*k;C.set(c,o*3);U[o*2]=j/nv*1.2;U[o*2+1]=u*1.6}});
    for(let i=0;i<A.length-1;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j,b=a+nv+1;I.push(a,a+1,b,a+1,b+1,b)}this.g=geo(new Float32Array(n*3),new Float32Array(n*3),C,U,I);this.malha=new T.Mesh(this.g,mat);this.malha.frustumCulled=false;this.malha.castShadow=this.malha.receiveShadow=true}
  // ref: direção de referência para o ângulo zero
  segue(f,ref=[0,0,1],esc=1){const P=this.g.attributes.position.array,N=this.g.attributes.normal.array,nv=this.nv,A=this.A;for(let i=0;i<A.length;i++){const s=A[i][0]*f.L+A[i][1]*esc,c=f.em(s),t=v3.n(v3.s(f.em(s+2),f.em(s-2)));let b=v3.n(v3.x(t,ref)),n=v3.x(b,t);const i0=Math.max(0,i-1),i1=Math.min(A.length-1,i+1),ds=(A[i1][0]-A[i0][0])*f.L+(A[i1][1]-A[i0][1])*esc||1;
      for(let j=0;j<=nv;j++){const o=i*(nv+1)+j,a=j/nv*TAU,ca=Math.cos(a),sa=Math.sin(a),r=this.R[o]*esc,X=n[0]*ca+b[0]*sa,Y=n[1]*ca+b[1]*sa,Z=n[2]*ca+b[2]*sa,k=clamp((this.R[i1*(nv+1)+j]-this.R[i0*(nv+1)+j])*esc/ds,-6,6),l=1/Math.sqrt(1+k*k);P[o*3]=c[0]+X*r;P[o*3+1]=c[1]+Y*r;P[o*3+2]=c[2]+Z*r;N[o*3]=(X-t[0]*k)*l;N[o*3+1]=(Y-t[1]*k)*l;N[o*3+2]=(Z-t[2]*k)*l}}
    this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=true}}
/* ---------- pano: grade nu x nv recalculada a cada quadro ---------- */
export class Pano{constructor(mat,nu,nv,pinta,fecha=false){this.nu=nu;this.nv=nv;this.fecha=fecha;const n=(nu+1)*(nv+1),C=new Float32Array(n*3),U=new Float32Array(n*2),I=[];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const o=j*(nu+1)+i;C.set(pinta(i/nu,j/nv),o*3);U[o*2]=i/nu*4;U[o*2+1]=j/nv*2;if(i<nu&&j<nv)I.push(o,o+nu+1,o+1,o+1,o+nu+1,o+nu+2)}
    this.g=geo(new Float32Array(n*3),new Float32Array(n*3),C,U,I);this.malha=new T.Mesh(this.g,mat);this.malha.frustumCulled=false;this.malha.castShadow=this.malha.receiveShadow=true}
  forma(f){const P=this.g.attributes.position.array,N=this.g.attributes.normal.array,{nu,nv,fecha}=this;for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const p=f(i/nu,j/nv);P.set(p,(j*(nu+1)+i)*3)}
    const g=(i,j)=>{if(fecha)i=(i+nu)%nu;else i=clamp(i,0,nu);j=clamp(j,0,nv);const o=(j*(nu+1)+i)*3;return[P[o],P[o+1],P[o+2]]};for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const n=v3.n(v3.x(v3.s(g(i,j+1),g(i,j-1)),v3.s(g(i+1,j),g(i-1,j))));N.set(n,(j*(nu+1)+i)*3)}this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=true}}
