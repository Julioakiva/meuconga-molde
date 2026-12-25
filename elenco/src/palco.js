// Ponte entre os bonecos 3D e o desenho 2D do molde: põe a luz da cena, fotografa o personagem e cola no lugar certo da tela.
import * as T from 'three';
import {Corpo} from './corpo.js';
import {materiais} from './materiais.js';
import {ELENCO} from './elenco.js';
import {COISAS} from './coisas3d.js';
import {Filme,GESTO,ROSTO,FORMA} from './vida.js';
import {clamp,lerp,ss,v3} from './malha.js';
const F=5200,PIi=Math.PI,LIN=v=>Math.pow(Math.max(v,0),2.2);
let R=null,M=null,cena,cam,sol,hemi,contra,frente,CW=1100,CH=1960;const corpos={},filmes={},coisas={};
function liga(){if(R)return;const c=document.createElement('canvas');R=new T.WebGLRenderer({canvas:c,alpha:true,antialias:true,preserveDrawingBuffer:true,premultipliedAlpha:true});R.setPixelRatio(1);R.setSize(CW,CH,false);R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=1.02;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.setScissorTest(true);R.setClearColor(0,0);M=materiais();cena=new T.Scene();cam=new T.PerspectiveCamera(10,1,2500,9000);cam.matrixAutoUpdate=true;
  sol=new T.DirectionalLight('#fff',2.5);sol.castShadow=true;sol.shadow.mapSize.set(1024,1024);sol.shadow.bias=-.0008;sol.shadow.normalBias=2.2;sol.shadow.radius=3;hemi=new T.HemisphereLight('#fff','#888',1);contra=new T.DirectionalLight('#fff',1);frente=new T.DirectionalLight('#fff',1);cena.add(sol,sol.target,hemi,contra,contra.target,frente,frente.target)}
const corpo=n=>corpos[n]||(corpos[n]=new Corpo(ELENCO[n.split('#')[0]],M));
export function filme(id,dur,faz,op){return filmes[id]||(filmes[id]=new Filme(dur,typeof faz==='function'?faz():faz,typeof op==='function'?op():op||{}))}
/* caminhar de x0 a x1 (tela), com arranque e parada macios; giro para onde anda */
export function caminha(x0,x1,t0,t1,{e=1,giro=1.12,L=250,peso=0,bal=1,alt=1}={}){const s=Math.sign(x1-x0)||1,A=.35,B=.45,T0=t1-t0,vm=1/(T0-A/2-B/2),X=t=>{const u=clamp(t-t0,0,T0);let d;if(u<A)d=vm*u*u/(2*A);else if(u<T0-B)d=vm*(A/2+u-A);else{const w=T0-u;d=1-vm*w*w/(2*B)}return d},g=s*giro,un=Math.abs(x1-x0)/e;return {giro:g,raiz:t=>[(x0+(x1-x0)*X(t)-x0)/e,0,0],anda:t=>({D:un*X(t)/Math.sin(giro),k:ss(t0-.02,t0+A,t)*ss(t1+.05,t1-B*.8,t),L,peso,bal,alt})}}
/* subir degraus: listas em medidas da tela [tempo de chegada, x, y, duração, altura do passo]; raiz = corpo, pe/pd = cada pé */
export function sobe({x,y,e=1,giro=1,raiz,pe,pd}){const em=(L,t)=>{let [,X,Y]=L[0],u=0;for(let i=1;i<L.length;i++){const [t1,x1,y1,d=.4,h=0]=L[i],k=clamp((t-t1+d)/d);if(k<=0)break;const w=k*k*(3-2*k),wy=h?ss(0,.62,k):w;X=lerp(X,x1,w);Y=lerp(Y,y1,wy)-h*Math.sin(PIi*k);u=k<1&&h?k:0}return [X,Y,u]};
  return {raiz:t=>{const [X,Y]=em(raiz,t);return [(X-x)/e,(y-Y)/e,0]},extra:(R,t)=>{const [X,Y]=em(raiz,t);[[R.pe,pe,-1],[R.pd,pd,1]].forEach(([f,L,s])=>{const [fx,fy,u]=em(L,t);f.p=[s*38,(Y-fy)/e,(fx-X)/e/Math.sin(giro)];f.r=[u?.75*Math.sin(PIi*Math.min(1,u*1.5))*(u<.66?1:0):0,s*.10,0]})}}}
const vz=new T.Vector3();
/* lista: [{n,x,y,e,f:Filme,t,mao:{e,d},z,gx}] desenhada numa foto só (um pode tapar ou tocar o outro) */
export function desenha(g,lista,luz,{al=1,res=1,sombraNoFundo=0,incl=.045,so=null}={}){liga();const L=Array.isArray(lista)?lista:[lista],b=L[0],m=g.getTransform(),S=Math.hypot(m.a,m.b),[bx,by,be]=[b.x,b.y,b.e||1];let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;const usados=[],saida=[];
  // de medida 3D para ponto da tela (mesma conta da câmera)
  const ci=Math.cos(incl),si=Math.sin(incl),tela=v=>{const yy=(v.y-430)*ci-v.z*si,zz=(v.y-430)*si+v.z*ci,f=F/(F-zz);return [bx+v.x*f*be,by-(430+yy*f)*be]};
  L.forEach(a=>{const e=a.e||1,q=a.f.corpo(a.t),c=corpo(a.n),rx=q.R.raiz,X=a.x+rx[0]*e,Y=a.y-rx[1]*e,k=e/be*(ELENCO[a.n.split('#')[0]].esc||1),pega=[null,null];
    const monta=()=>{c.pose(q.pose);c.G.scale.setScalar(k);c.G.position.set((X-bx)/be,-(Y-by)/be,(a.z||0)+(rx[2]||0));c.G.rotation.set(0,q.pose.giro,a.rot||0,'ZYX')};monta();
    c.bra.forEach((o,i)=>{const quer=a.mao&&a.mao[i?'d':'e'];Object.values(o.pr||{}).forEach(p=>{p.visible=false});if(!quer)return;const [nm,op]=Array.isArray(quer)?quer:[quer,{}],id=nm+JSON.stringify(op||{});o.pr=o.pr||{};
      if(!o.pr[id]){const p=COISAS[nm](M,op||{});p.traverse(u=>{if(u.isMesh){u.castShadow=u.receiveShadow=true}});if(op&&op.vira)p.scale.x=-1;if(op&&op.gira)p.rotation.set(...op.gira);if(op&&op.poe)p.position.set(...op.poe);if(op&&op.esc)p.scale.multiplyScalar(op.esc);if(i===1){p.position.x*=-1;p.rotation.y*=-1;p.rotation.z*=-1;p.scale.x*=-1}o.mao.G.add(p);o.pr[id]=p}
      const p=o.pr[id];p.visible=true;pega[i]=p;if(p.userData.eixo&&op&&op.ang)p.userData.eixo.rotation.set(...op.ang)});
    // mira: leva a ponta do que está na mão até um ponto exato da tela
    const ponta=i=>{c.G.updateMatrixWorld(true);const p=pega[i];return p&&p.userData.ponta?p.localToWorld(vz.set(...p.userData.ponta)):c.bra[i].mao.G.localToWorld(vz.set(0,44,16))};
    if(a.mira)for(let r=0;r<3;r++){let muda=0;['e','d'].forEach((m,i)=>{const M2=a.mira[m];if(!M2)return;const [mx,my,w=1]=M2;if(w<=0)return;const [px0,py0]=tela(ponta(i)),dx=(mx-px0)/be/k,dy=-(my-py0)/be/k,gi=q.pose.giro,h=q.pose.m[i];q.pose.m[i]={...h,p:[h.p[0]+dx*Math.cos(gi)*w,h.p[1]+dy*w,h.p[2]+dx*Math.sin(gi)*w]};muda=1});if(muda)monta()}
    // chapéu que pula na cabeça com o susto: chY = altura, chR = inclinação
    if(c.cab.ch){c.cab.ch.position.y=a.chY||0;c.cab.ch.rotation.z=a.chR||0}
    // chapéu que sai da cabeça e vai para a mão (boneco sem chapéu): chap:{m:'d',w:0 na cabeça..1 na mão,ang,of,esc}
    if(c.voa)c.voa.visible=false;if(a.chap){const {m:cm='d',w:cw=0,k:ck='panama',ang=[1.1,0,0],of=[0,0,0],esc:ce=.8}=a.chap;let o=c.voa;if(!o){o=c.voa=new T.Group();const u=COISAS[ck](M).userData.eixo.children[0];u.position.set(0,0,0);u.castShadow=u.receiveShadow=true;o.add(u);c.G.add(o)}o.visible=true;c.G.updateMatrixWorld(true);
      const A=c.G.matrixWorld.clone().invert().multiply(c.cab.G.matrixWorld),pA=new T.Vector3(),qA=new T.Quaternion(),sA=new T.Vector3();A.decompose(pA,qA,sA);qA.multiply(new T.Quaternion().setFromEuler(new T.Euler(-.07,0,0)));const qB=new T.Quaternion().setFromEuler(new T.Euler(...ang,'YXZ')),pl=c.bra[cm==='d'?1:0].palma,pB=new T.Vector3(0,-92*ce,0).applyQuaternion(qB).add(new T.Vector3(pl[0]+of[0],pl[1]+of[1],pl[2]+of[2]));o.position.lerpVectors(pA,pB,cw);o.quaternion.slerpQuaternions(qA,qB,cw);o.scale.setScalar(lerp(sA.x,ce,cw))}
    if(a.so){c.G.children.forEach(o=>{o.userData.v=o.visible;o.visible=false});const lado=i=>a.so==='maos'||a.so==='bracos'||a.so.endsWith(i?'d':'e');c.bra.forEach((o,i)=>{if(!lado(i))return;o.mao.G.visible=true;if(a.so.startsWith('braco')){o.pele.malha.visible=true;if(o.manga)o.manga.malha.visible=true;if(o.punho)o.punho.malha.visible=true}});c.escondido=1}
    cena.add(c.G);usados.push(c);const w=(a.larg||360)*e,h=(a.altura||1090)*e;x0=Math.min(x0,X-w);x1=Math.max(x1,X+w);y0=Math.min(y0,Y-h);y1=Math.max(y1,Y+(a.abaixo||70)*e);if(a.caixa)[x0,y0,x1,y1]=a.caixa;
    c.G.updateMatrixWorld(true);const loc=p=>tela(c.G.localToWorld(vz.set(...p)));saida.push({X,Y,R:q.R,mao:{e:loc(c.bra[0].palma),d:loc(c.bra[1].palma)},ponta:{e:pega[0]?tela(ponta(0)):null,d:pega[1]?tela(ponta(1)):null},cab:loc(c.centroCab),loc,corpo:c})});
  // recorte na tela, em pixels de verdade
  const px=(x,y)=>[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f],[a0,b0]=px(x0,y0),[a1,b1]=px(x1,y1),cw=g.canvas.width,ch=g.canvas.height,L0=Math.max(0,Math.floor(Math.min(a0,a1))),T0=Math.max(0,Math.floor(Math.min(b0,b1))),R0=Math.min(cw,Math.ceil(Math.max(a0,a1))),B0=Math.min(ch,Math.ceil(Math.max(b0,b1))),w=R0-L0,h=B0-T0;const fim=()=>usados.forEach(c=>{cena.remove(c.G);if(c.escondido){c.G.children.forEach(o=>{o.visible=o.userData.v});c.escondido=0}});if(w<4||h<4){fim();return saida}
  if(w>CW||h>CH){CW=Math.max(CW,w);CH=Math.max(CH,h);R.setSize(CW,CH,false)}
  // câmera longe, quase sem perspectiva: 1 medida do corpo = be*S pixels no plano do personagem
  const [ox,oy]=px(bx,by),u=be*S,cy=430,nr=2500,k=nr/F,l=(L0-ox)/u*k,r=(R0-ox)/u*k,tp=((oy-T0)/u-cy)*k,bt=((oy-B0)/u-cy)*k;cam.position.set(0,cy+Math.sin(incl)*F,Math.cos(incl)*F);cam.rotation.set(-incl,0,0);cam.updateMatrixWorld();cam.projectionMatrix.makePerspective(l,r,tp,bt,nr,9000);cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  const A=luz.amb,C=luz.sol[1],D=luz.sol[0],al0=A.map(LIN),ful=A.map((v,i)=>LIN(v+C[i]*.96)),gx=L.map(a=>(a.x-bx)/be),gy=L.map(a=>-(a.y-by)/be),mid=(Math.min(...gx)+Math.max(...gx))/2,bai=Math.min(...gy),alt=430+bai/2;hemi.color.setRGB(...al0.map(v=>v*1.12),T.LinearSRGBColorSpace);hemi.groundColor.setRGB(al0[0]*.62,al0[1]*.52,al0[2]*.46,T.LinearSRGBColorSpace);hemi.intensity=PIi;
  sol.color.setRGB(...ful.map((v,i)=>Math.max(0,v-al0[i])),T.LinearSRGBColorSpace);sol.intensity=PIi*1.12;const n=Math.hypot(...D);sol.position.set(mid+D[0]/n*1500,470-D[1]/n*1500,Math.max(D[2]/n,.35)*1500);sol.target.position.set(mid,430,0);const ext=430+(Math.max(...gx)-Math.min(...gx))/2+(L.length>1?80:0);Object.assign(sol.shadow.camera,{left:-ext,right:ext,top:640,bottom:-640+bai,near:200,far:3000});sol.shadow.camera.updateProjectionMatrix();
  {const lu=ful[0]*.3+ful[1]*.5+ful[2]*.2;frente.color.setRGB(...[1.16,.98,.80].map((k,i)=>lerp(ful[i],lu*k,.75)),T.LinearSRGBColorSpace)}frente.intensity=PIi*(luz.frente??.23);frente.position.set(mid+60,520,1600);frente.target.position.set(mid,520,0);if(luz.contra){const [d,c,f]=luz.contra,q=Math.hypot(...d)||1;contra.visible=true;contra.color.setRGB(...c.map(LIN),T.LinearSRGBColorSpace);contra.intensity=1.45*f;contra.position.set(mid+d[0]/q*900,430-d[1]/q*900,-620);contra.target.position.set(mid,430,0)}else contra.visible=false;
  R.setViewport(0,0,w,h);R.setScissor(0,0,w,h);R.clear();R.render(cena,cam);fim();
  g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha*=al;if(sombraNoFundo){g.shadowColor=`rgba(10,4,4,${.4*sombraNoFundo})`;g.shadowBlur=34*S;g.shadowOffsetX=16*S;g.shadowOffsetY=20*S}g.drawImage(R.domElement,0,CH-h,w,h,L0,T0,w,h);g.restore();return saida}
export {ELENCO,Filme,GESTO,ROSTO,FORMA,corpos};
