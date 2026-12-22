// Materiais: massinha com marca de dedo. Todos usam a cor pintada em cada ponto da malha.
import * as T from 'three';
import {ruido,clamp} from './malha.js';
let relevoT=null,tecT=null;
function ladrilho(n,f){const d=new Uint8Array(n*n*4);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const v=clamp(f(i/n,j/n)*.5+.5)*255|0,o=(j*n+i)*4;d[o]=d[o+1]=d[o+2]=v;d[o+3]=255}const t=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t}
const per=(u,v,k,s)=>{const a=u*Math.PI*2,b=v*Math.PI*2,r=k/6.2832;return ruido(Math.cos(a)*r+s,Math.sin(a)*r+Math.cos(b)*r*.7,Math.sin(b)*r+s*2)};
export function materiais(){
  relevoT=relevoT||ladrilho(256,(u,v)=>per(u,v,5,3)*.75+per(u,v,14,9)*.22+per(u,v,40,21)*.10);
  tecT=tecT||ladrilho(128,(u,v)=>per(u,v,8,5)*.45+.22*Math.sin(u*TAU*32)*Math.sin(v*TAU*32));
  const S=(o)=>{const m=new T.MeshPhysicalMaterial({vertexColors:true,roughness:.6,metalness:0,bumpMap:relevoT,bumpScale:2.2,side:T.FrontSide,...o});return m};
  const liso={bumpMap:null};
  return {pele:S({roughness:.56,sheen:.35,sheenRoughness:.6,sheenColor:new T.Color('#ff9a6a'),bumpScale:1.7}),pele2:S({...liso,roughness:.58,side:T.DoubleSide}),olho:S({...liso,roughness:.16,clearcoat:.6,clearcoatRoughness:.12}),luzinha:new T.MeshBasicMaterial({color:'#ffffff'}),
    dentro:S({...liso,roughness:.5,side:T.DoubleSide}),labio:S({...liso,roughness:.38}),cabelo:S({roughness:.72,bumpScale:2.4}),fosco:S({...liso,roughness:.95,specularIntensity:.25}),pano:S({roughness:.8,bumpMap:relevoT,bumpScale:2.6}),pano2:S({roughness:.8,bumpMap:relevoT,bumpScale:2.6,side:T.DoubleSide,shadowSide:T.BackSide}),feltro:S({roughness:.86,bumpScale:2}),sapato:S({roughness:.34,bumpScale:1.2,clearcoat:.35,clearcoatRoughness:.3}),capaF:S({roughness:.8,bumpScale:2.4,side:T.FrontSide}),capaT:S({roughness:.62,bumpScale:2,side:T.BackSide,sheen:.4,sheenColor:new T.Color('#ff6a5a')}),
    metal:S({...liso,roughness:.3,metalness:.45}),cera:S({roughness:.42,sheen:.5,sheenColor:new T.Color('#ffd9a0')}),luzcel:new T.MeshBasicMaterial({vertexColors:true}),ouro:new T.MeshPhysicalMaterial({color:'#e2a93a',roughness:.32,metalness:.55}),armacao:new T.MeshPhysicalMaterial({color:'#2a1a14',roughness:.35})}}
const TAU=Math.PI*2;
