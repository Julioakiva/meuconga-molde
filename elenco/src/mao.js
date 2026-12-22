// Mão de cinco dedos, gordinha. Eixos da mão: x = lado do polegar, y = para onde os dedos apontam, z = para onde a palma olha.
import * as T from 'three';
import {PI,clamp,lerp,cor,mist,elip,caps,uni,malha,fio,Tubo} from './malha.js';
// forma: [indicador, médio, anelar, mínimo (0 esticado..1 fechado), leque, polegar para fora, polegar fecha, curva da ponta]
export const FORMA={solta:[.26,.32,.38,.44,.10,.35,.30,.8],aberta:[.02,.03,.05,.08,.55,.95,.02,.6],reta:[.03,.03,.03,.04,.02,.18,.12,.6],punho:[.96,1,1,1,0,.10,.95,1],aponta:[.02,.95,1,1,0,.15,.90,1],segura:[.66,.68,.70,.72,.05,.45,.62,1],pinca:[.58,.62,.80,.90,.04,.45,.60,.9],concha:[.22,.22,.24,.28,.06,.45,.22,1],paz:[.02,.02,.98,1,.6,.1,.9,1],tres:[.02,.02,.04,1,.55,.1,.92,1],
  apoia:[.14,.16,.18,.22,.30,.70,.10,.9],abraca:[.20,.22,.25,.30,.25,.6,.15,.9]};
const DE=[[20,50,42,10.4],[7,54,47,10.6],[-6.5,52,43,10.2],[-19,46,34,9.2]];
export class Mao{constructor(M,pele,s){this.G=new T.Group();this.k=-s;const k=-s,c=cor(pele),p2=mist(c,cor('#e8a884'),.22),un=mist(c,cor('#f3c6ae'),.45); // k: +1 mão direita dele (esquerda da tela)
    const pp=(x,y,z)=>mist(c,p2,clamp(z/9));const f=(X,y,z)=>{const x=X*k;let q=elip(x,y,z,-1,29,0,28.5,31,14.5);q=uni(q,elip(x,y,z,-1,45,-1,26,16,12.5),12);q=uni(q,caps(x,y,z,8,12,3,27,30,5,13,10.5),12);q=uni(q,elip(x,y,z,-15,20,5,12,20,10),9);return uni(q,caps(x,y,z,0,-16,0,0,8,0,17,17),12)};
    const m=new T.Mesh(malha(f,[-44,-36,-24,44,68,26],3.4,{pinta:pp,ao:9,uvR:60}),M.pele);m.castShadow=m.receiveShadow=true;this.G.add(m);
    const D=(r,n)=>{const t=new Tubo(M.pele,{nu:n,nv:9,raio:u=>r*(1.03-.10*u+.05*Math.cos(u*PI*4)*(1-u)),pinta:()=>c});this.G.add(t.malha);return t};this.d=DE.map(([,,,r])=>D(r,11));this.p=D(11.6,9);
    const ug=new T.SphereGeometry(1,10,8);const uc=new Float32Array(ug.attributes.position.count*3);for(let i=0;i<uc.length;i+=3)uc.set(un,i);ug.setAttribute('color',new T.BufferAttribute(uc,3));this.u=[0,1,2,3,4].map(i=>{const o=new T.Mesh(ug,M.pele2);this.G.add(o);return o});this.forma(FORMA.solta)}
  forma(F){const k=this.k,leq=F[4];DE.forEach(([x,y,L,r],i)=>{const c=clamp(F[i],-.12,1.05),e=(x-1)/22*leq*.42,a1=c*1.42,a2=a1+c*1.62*F[7],a3=a2+c*1.0*F[7],L1=L*.42,L2=L*.33,L3=L*.27,p=[[x*.92,y-16,0],[x,y,-1]],pas=(a,l)=>{const q=p[p.length-1],h=Math.cos(a)*l;p.push([q[0]+Math.sin(e)*h-x*.02*Math.sin(a)*l*.5,q[1]+Math.cos(e)*h,q[2]+Math.sin(a)*l])};pas(a1,L1);pas(a2,L2);pas(a3,L3);
      this.d[i].segue(fio(p.map(q=>[q[0]*k,q[1],q[2]]),6),[0,-Math.sin(a2),Math.cos(a2)]);this.unha(i,p[p.length-1],a3,e,r)});
    const ab=F[5],fe=F[6],b=[19,15,5],dx=lerp(.45,1.0,ab)*(1-fe*.75),dz=lerp(.12,.30,ab)+fe*.85,dy=lerp(.95,.42,ab),n=Math.hypot(dx,dy,dz),v=[dx/n,dy/n,dz/n],p1=[b[0]+v[0]*24,b[1]+v[1]*24,b[2]+v[2]*22],w=[v[0]-fe*1.7,v[1]+.05-fe*.12,v[2]+fe*.25],m=Math.hypot(...w),p2=[p1[0]+w[0]/m*25,p1[1]+w[1]/m*25,p1[2]+w[2]/m*25];
    this.p.segue(fio([[10,2,2],b,p1,p2].map(q=>[q[0]*k,q[1],q[2]]),6),[0,.2,1]);const o=this.u[4];o.position.set((p2[0]+w[0]/m*6)*k,p2[1]+w[1]/m*6,p2[2]+w[2]/m*6-7);o.scale.set(6.4,7.6,3.6);o.rotation.set(0,0,-Math.atan2(w[0]*k,w[1]))}
  unha(i,t,a,e,r){const o=this.u[i],k=this.k,ny=Math.sin(a),nz=-Math.cos(a);o.position.set((t[0]+Math.sin(e)*2)*k,t[1]+Math.cos(a)*3+ny*r*.66,t[2]+Math.sin(a)*3+nz*r*.66);o.scale.set(r*.60,r*.74,r*.42);o.rotation.set(a,0,-e*k)}}
