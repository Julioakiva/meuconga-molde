// Estilos de capa além do padrão. Cada estilo devolve o HTML de uma página 1080x1920 (usado por tools/capa.js).
//   sombra  -> cena de cinema: a pessoa parada no cenário, e a sombra dela no chão é a da entidade
//   colagem -> retrato em retícula de jornal, com a boca da entidade colada por cima da boca da pessoa
//   cordel  -> folheto de cordel: a entidade em xilogravura, papel ocre e tinta preta
// "pessoa" é um personagem humano (padrão: rapaz); a entidade é o "personagem" da receita.
const fs=require('fs'),path=require('path');
const RAIZ=path.resolve(__dirname,'..');
const b64=f=>fs.readFileSync(f).toString('base64');
const webp=f=>`data:image/webp;base64,${b64(f)}`;
const fonte=(nome,arq,peso)=>`@font-face{font-family:${nome};font-weight:${peso};src:url(data:font/woff2;base64,${b64(path.join(RAIZ,'fontes',arq))})}`;
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const limpa=s=>esc(String(s).replace(/[_~#*]/g,'')); // as marcações do estilo padrão não valem aqui
const personagem=id=>{const d=path.join(RAIZ,'personagens',id),f=path.join(d,'imagem.webp');
  if(!fs.existsSync(f))throw new Error(`personagem "${id}" não encontrado em personagens/`);
  return {src:webp(f),info:JSON.parse(fs.readFileSync(path.join(d,'info.json'),'utf8'))}};
const folga=l=>/[ÁÉÍÓÚÂÊÔÃÕÀ]/.test(l)?' style="margin-top:.13em"':''; // o acento não encosta na linha de cima
function em2(linhas){ // junta tudo e quebra em 2 linhas de tamanho parecido
  const w=linhas.map(limpa).join(' ').split(' ');let m=null;
  for(let k=1;k<w.length;k++){const a=w.slice(0,k).join(' '),b=w.slice(k).join(' '),d=Math.abs(a.length-b.length);if(!m||d<m.d)m={a,b,d}}
  return m?[m.a,m.b]:w}

/* ---------- roda dentro da página ---------- */
function util(){
  const W=1080,H=1920;let sem=1908;
  const rnd=()=>{sem=sem+0x6D2B79F5|0;let t=Math.imul(sem^sem>>>15,1|sem);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
  const carrega=src=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(new Error('imagem não abriu'));i.src=src});
  const novo=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';return [c,g]};
  const lim=(x,a=0,b=1)=>x<a?a:x>b?b:x;
  const lum=(p,i)=>.299*p[i]+.587*p[i+1]+.114*p[i+2];
  const caixa=im=>{const [c,g]=novo(im.width,im.height);g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height).data;let x0=1e9,y0=1e9,x1=0,y1=0;
    for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++)if(d[(y*c.width+x)*4+3]>90){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
    let a=1e9,b=0;for(let y=Math.floor(y1-(y1-y0)*.03);y<=y1;y++)for(let x=x0;x<=x1;x++)if(d[(y*c.width+x)*4+3]>90){a=Math.min(a,x);b=Math.max(b,x)}
    return {x0,y0,x1,y1,w:x1-x0,h:y1-y0,pe:(a+b)/2}};
  const mapa=(g,w,h,cores,f)=>{const im=g.getImageData(0,0,w,h),p=im.data; // troca as cores pela luminosidade
    for(let i=0;i<p.length;i+=4){const l=lim(f(lum(p,i)));let k=0;while(k<cores.length-2&&l>cores[k+1][0])k++;const A=cores[k],B=cores[k+1],u=lim((l-A[0])/(B[0]-A[0]));
      p[i]=A[1]+(B[1]-A[1])*u;p[i+1]=A[2]+(B[2]-A[2])*u;p[i+2]=A[3]+(B[3]-A[3])*u}g.putImageData(im,0,0)};
  const grao=(g,f)=>{const im=g.getImageData(0,0,W,H),p=im.data;for(let i=0;i<p.length;i+=4){const n=(rnd()-.5)*f;p[i]+=n;p[i+1]+=n;p[i+2]+=n}g.putImageData(im,0,0)};
  // retícula de impressão: pontos que crescem conforme o tom. claro=true imprime a luz em vez da sombra
  const reticula=(g,{cel,ang,tinta,curva,claro})=>{const im=g.getImageData(0,0,W,H),p=im.data,ca=Math.cos(ang)/cel,sa=Math.sin(ang)/cel,T=Math.PI*2;
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4,al=lim((p[i+3]/255-.42)/.16);if(!al&&!claro){p[i+3]=0;continue}
      const L=al?lim(curva(lum(p,i))):0,D=claro?L*al:1-L,s=(Math.cos(T*(x*ca+y*sa))+Math.cos(T*(-x*sa+y*ca)))/4+.5;
      p[i]=tinta[0];p[i+1]=tinta[1];p[i+2]=tinta[2];p[i+3]=255*lim((s-(1-D))*cel*.8+.5)*(claro?1:al)}g.putImageData(im,0,0)};
  // silhueta de borda nítida, de uma cor só
  const solido=(im,cor)=>{const [c,k]=novo(im.width,im.height);k.drawImage(im,0,0);const d=k.getImageData(0,0,c.width,c.height),p=d.data;for(let i=0;i<p.length;i+=4){p[i]=cor[0];p[i+1]=cor[1];p[i+2]=cor[2];p[i+3]=255*lim((p[i+3]/255-.42)/.16)}k.putImageData(d,0,0);return c};
  // borda de papel rasgado entre (x0,y0) e (x1,y1)
  const rasgo=(x0,y0,x1,y1,amp)=>{const n=Math.ceil(Math.hypot(x1-x0,y1-y0)/7),o=[];let a=0,b=0;for(let i=0;i<=n;i++){a+=(rnd()-.5)*amp*.5;a*=.94;b=(rnd()-.5)*amp*.35;const u=i/n,h=x1!==x0;o.push([x0+(x1-x0)*u+(h?0:a+b),y0+(y1-y0)*u+(h?a+b:0)])}return o};
  const trilho=(g,ps)=>{g.beginPath();ps.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath()};
  const ajusta=async()=>{await document.fonts.ready;document.querySelectorAll('.cabe').forEach(el=>{const l=+el.dataset.l,m=+(el.dataset.m||400);el.style.fontSize='100px';el.style.fontSize=Math.min(m,Math.floor(100*l/el.getBoundingClientRect().width))+'px'})};
  return {W,H,rnd,carrega,novo,lim,lum,caixa,mapa,grao,reticula,solido,rasgo,trilho,ajusta};
}

async function pagSombra(D){
  const {W,H,rnd,carrega,novo,caixa,mapa,grao,ajusta}=util();const cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';
  const [cen,pes,ent]=await Promise.all([carrega(D.cenario),carrega(D.pessoa),carrega(D.entidade)]);const cx=540,pe=1206,fim=1700,alt=452;
  // cenário um pouco mais perto e recolorido em brasa
  g.save();g.translate(540,1130);g.scale(1.14,1.14);g.translate(-540,-1130);g.drawImage(cen,0,0,W,H);g.restore();
  mapa(g,W,H,[[0,6,6,12],[.16,18,13,18],[.4,84,42,20],[.68,206,124,42],[1,255,232,178]],l=>.84*Math.pow(Math.min(1,l/185),.92));
  const luz=(x,y,r,cores,op='screen')=>{g.save();g.globalCompositeOperation=op;const G=g.createRadialGradient(x,y,0,x,y,r);cores.forEach(([p,c])=>G.addColorStop(p,c));g.fillStyle=G;g.fillRect(0,0,W,H);g.restore()};
  luz(cx,930,560,[[0,'rgba(255,226,158,.95)'],[.28,'rgba(255,178,84,.62)'],[1,'rgba(120,50,10,0)']]);
  g.save();g.translate(cx,1330);g.scale(1,.86);g.translate(-cx,-1330);luz(cx,1330,620,[[0,'rgba(255,170,78,.78)'],[.45,'rgba(214,112,38,.5)'],[1,'rgba(90,34,8,0)']]);g.restore();
  // a sombra: silhueta da entidade deitada no chão, abrindo na direção de quem olha
  const eb=caixa(ent),[sil,s]=novo(ent.width,ent.height);s.drawImage(ent,0,0);(D.apaga||[]).forEach(([a,b,c,d])=>s.clearRect(a,b,c-a,d-b));s.globalCompositeOperation='source-in';s.fillStyle='#090306';s.fillRect(0,0,sil.width,sil.height);
  const [so,q]=novo();const ini=pe-20;for(let y=ini;y<fim;y++){const v=(y-ini)/(fim-ini),sy=eb.y1-eb.h*Math.pow(v,.70),k=.50+1.34*v;q.drawImage(sil,eb.x0,Math.max(eb.y0,sy-1),eb.w,2,cx-(eb.pe-eb.x0)*k,y,eb.w*k,1.7)}
  const camada=(borra,a,b)=>{const [c,k]=novo();k.filter=`blur(${borra}px)`;k.drawImage(so,0,0);k.filter='none';k.globalCompositeOperation='destination-in';const G=k.createLinearGradient(0,pe,0,fim);G.addColorStop(0,`rgba(0,0,0,${a})`);G.addColorStop(1,`rgba(0,0,0,${b})`);k.fillStyle=G;k.fillRect(0,0,W,H);g.save();g.globalAlpha=.96;g.drawImage(c,0,0);g.restore()};
  camada(1.6,1,.55);camada(6,0,.8);
  // a pessoa, contra a luz, com um fio de luz no contorno
  const pb=caixa(pes),k=alt/pb.h,px=cx-pb.pe*k,py=pe-pb.y1*k,[b,m]=novo();m.drawImage(pes,px,py,pes.width*k,pes.height*k);
  m.globalCompositeOperation='source-atop';const G=m.createLinearGradient(0,pe-alt,0,pe);G.addColorStop(0,'rgba(20,8,8,.42)');G.addColorStop(.3,'rgba(14,6,8,.62)');G.addColorStop(1,'rgba(8,3,5,.86)');m.fillStyle=G;m.fillRect(0,0,W,H);
  const [r,n]=novo();n.drawImage(pes,px,py,pes.width*k,pes.height*k);n.globalCompositeOperation='source-in';n.fillStyle='#ffd48a';n.fillRect(0,0,W,H);n.globalCompositeOperation='destination-out';n.filter='blur(2.2px)';n.drawImage(pes,px+3.2,py+3,pes.width*k*.985,pes.height*k);n.drawImage(pes,px+pes.width*k*.015-3.2,py+3,pes.width*k*.985,pes.height*k);n.filter='none';
  g.drawImage(b,0,0);g.save();g.globalCompositeOperation='screen';g.drawImage(r,0,0);g.restore();
  // poeira na luz
  g.save();g.globalCompositeOperation='screen';for(let i=0;i<70;i++){const x=cx+(rnd()-.5)*760,y=620+rnd()*620,z=.8+rnd()*2;g.globalAlpha=.12+rnd()*.35;g.fillStyle='#ffdf9e';g.beginPath();g.arc(x,y,z,0,7);g.fill()}g.restore();
  // alto e bordas no escuro
  let V=g.createLinearGradient(0,0,0,860);V.addColorStop(0,'rgba(9,5,7,.97)');V.addColorStop(.6,'rgba(22,8,5,.80)');V.addColorStop(1,'rgba(34,12,4,0)');g.fillStyle=V;g.fillRect(0,0,W,860);
  V=g.createLinearGradient(0,1690,0,H);V.addColorStop(0,'rgba(5,4,9,0)');V.addColorStop(1,'rgba(5,4,9,.95)');g.fillStyle=V;g.fillRect(0,1690,W,230);
  V=g.createRadialGradient(cx,1080,420,cx,1080,1120);V.addColorStop(0,'rgba(5,3,7,0)');V.addColorStop(1,'rgba(5,3,7,.82)');g.fillStyle=V;g.fillRect(0,0,W,H);
  grao(g,15);await ajusta();window.PRONTO=true;
}

async function pagColagem(D){
  const {W,H,rnd,carrega,novo,lim,grao,reticula,solido,rasgo,trilho,ajusta}=util();const cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true});
  const [pes,ent]=await Promise.all([carrega(D.pessoa),carrega(D.entidade)]);const yB=866,k=6.1,P=D.rostoPessoa,E=D.rostoEntidade,ke=k*(P.boca[1]-P.olhos[1])/(E.boca[1]-E.olhos[1]);
  g.fillStyle='#ecdfc5';g.fillRect(0,0,W,H);g.fillStyle='#d63a1e';g.beginPath();g.arc(540,610,486,0,7);g.fill();
  // retrato recortado em papel, impresso em retícula preta
  const [r,rc]=novo();rc.drawImage(pes,540-P.boca[0]*k,yB-P.boca[1]*k,pes.width*k,pes.height*k);
  const sl=solido(r,[248,241,224]);
  const [bo,bc]=novo();for(let a=0;a<28;a++)bc.drawImage(sl,15*Math.cos(a/28*6.283),15*Math.sin(a/28*6.283));bc.drawImage(sl,0,0);
  g.save();g.shadowColor='rgba(40,10,0,.45)';g.shadowBlur=26;g.shadowOffsetX=10;g.shadowOffsetY=14;g.drawImage(bo,0,0);g.restore();
  reticula(rc,{cel:12.5,ang:.785,tinta:[20,15,15],curva:l=>Math.pow(lim((l-22)/196),.86)});g.drawImage(r,0,0);
  // tira rasgada com a boca da entidade (luz sobre verde fundo)
  const [t,tc]=novo();tc.drawImage(ent,540-E.boca[0]*ke,yB-E.boca[1]*ke,ent.width*ke,ent.height*ke);reticula(tc,{cel:9.5,ang:.785,tinta:[240,240,214],curva:l=>lim((l-108)/104),claro:true});
  const tira=(f)=>[...rasgo(70-f,yB-92-f+22,1012+f,yB-112-f-14,16),...rasgo(1012+f,yB-112-f-14,1004+f,yB+104+f-20,14),...rasgo(1004+f,yB+104+f-20,78-f,yB+116+f+18,16),...rasgo(78-f,yB+116+f+18,70-f,yB-92-f+22,14)];
  g.save();g.shadowColor='rgba(20,8,0,.6)';g.shadowBlur=22;g.shadowOffsetY=12;g.fillStyle='#fcf8ee';trilho(g,tira(11));g.fill();g.restore();
  g.save();trilho(g,tira(0));g.clip();g.fillStyle='#0c3a2c';g.fillRect(0,0,W,H);g.drawImage(t,0,0);g.restore();
  // papel preto rasgado para o título
  const papel=(f)=>[...rasgo(-20,1196-f,1100,1150-f,20),[1100,1960],[-20,1960]];
  g.save();g.shadowColor='rgba(20,8,0,.55)';g.shadowBlur=26;g.shadowOffsetY=-8;g.fillStyle='#fcf8ee';trilho(g,papel(12));g.fill();g.restore();g.fillStyle='#14100f';trilho(g,papel(0));g.fill();
  grao(g,18);await ajusta();window.PRONTO=true;
}

async function pagCordel(D){
  const {W,H,rnd,carrega,novo,lim,lum,caixa,grao,solido,ajusta}=util();const cv=document.getElementById('c'),g=cv.getContext('2d',{willReadFrequently:true});
  const ent=await carrega(D.entidade),TINTA=[24,16,14];g.fillStyle='#e9b44c';g.fillRect(0,0,W,H);
  const Q={x:84,y:742,w:912,h:822},cx=540,cy=Q.y+300,eb=caixa(ent),k=1440/eb.h; // o quadro da xilogravura
  const [c,m]=novo();m.save();m.beginPath();m.rect(Q.x,Q.y,Q.w,Q.h);m.clip();
  // raios talhados a goiva saindo de trás do cocar
  m.fillStyle='#18100e';m.fillRect(Q.x,Q.y,Q.w,Q.h);m.fillStyle='#e9b44c';
  for(let i=0;i<44;i++){const a=i/44*Math.PI*2+.03,l=.030+rnd()*.018;let r=330+rnd()*26;while(r<1150){const seg=60+rnd()*190,r2=r+seg,w1=l*r*(.35+rnd()*.2),w2=l*r2*(.45+rnd()*.25),ux=Math.cos(a),uy=Math.sin(a);
      m.beginPath();m.moveTo(cx+ux*r,cy+uy*r);m.quadraticCurveTo(cx+ux*(r+seg*.4)-uy*w2,cy+uy*(r+seg*.4)+ux*w2,cx+ux*r2-uy*w1*.5,cy+uy*r2+ux*w1*.5);m.lineTo(cx+ux*r2+uy*w1*.5,cy+uy*r2-ux*w1*.5);m.quadraticCurveTo(cx+ux*(r+seg*.4)+uy*w2,cy+uy*(r+seg*.4)-ux*w2,cx+ux*r,cy+uy*r);m.fill();r=r2+10+rnd()*22}}
  // a entidade: contorno claro grosso, contorno preto e talhos por dentro
  const ex=cx-(eb.x0+eb.w*.485)*k,ey=Q.y+36-eb.y0*k,[f,q]=novo();q.drawImage(ent,ex,ey,ent.width*k,ent.height*k);
  const cresce=(cor,r)=>{const a=solido(f,cor);for(let i=0;i<24;i++)m.drawImage(a,r*Math.cos(i/24*6.283),r*Math.sin(i/24*6.283))};
  cresce([233,180,76],15);cresce([24,16,14],7);
  const im=q.getImageData(0,0,W,H),p=im.data,[bl,bq]=novo();bq.filter='blur(7px)';bq.drawImage(f,0,0);const B=bq.getImageData(0,0,W,H).data;
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4;if(p[i+3]<120){p[i+3]=0;continue}const L=lum(p,i),lo=lum(B,i)/(Math.max(40,B[i+3])/255),sat=Math.max(p[i],p[i+1],p[i+2])-Math.min(p[i],p[i+1],p[i+2]);
      const D1=1-lim((L-46)/150),borda=lim(Math.abs(L-lo)/30-.25),D=lim(sat>58?D1*1.02+.10+borda*.5:D1*.9+borda*.95);
      const o=Math.sin((x*.34+y*.94)*.62+Math.sin(x*.021+y*.013)*2.2)*.5+.5,tin=lim((D-(.18+.64*o))*7+.5),verm=p[i]>120&&p[i]-p[i+1]>58&&p[i]-p[i+2]>42;
      const cor=verm?[196,48,26]:[246,226,176];p[i]=cor[0]+(TINTA[0]-cor[0])*tin;p[i+1]=cor[1]+(TINTA[1]-cor[1])*tin;p[i+2]=cor[2]+(TINTA[2]-cor[2])*tin;p[i+3]=255}
  q.putImageData(im,0,0);m.drawImage(f,0,0);m.restore();g.drawImage(c,0,0);
  g.strokeStyle='#18100e';g.lineWidth=12;g.strokeRect(Q.x,Q.y,Q.w,Q.h);g.lineWidth=7;g.strokeRect(46,262,988,1396);
  // barrado de triângulos em cima e embaixo, como nos folhetos
  g.fillStyle='#18100e';[[214,-1],[1706,1]].forEach(([y,d])=>{g.fillRect(46,d<0?y:y-6,988,6);for(let i=0;i<19;i++){const x=46+i*52;g.beginPath();g.moveTo(x+2+rnd()*2,y+d*4);g.lineTo(x+50-rnd()*2,y+d*4);g.lineTo(x+26+(rnd()-.5)*4,y+d*(44+rnd()*5));g.fill()}});
  // falhas de tinta e manchas do papel
  g.fillStyle='rgba(233,180,76,.9)';for(let i=0;i<1500;i++){const x=rnd()*W,y=160+rnd()*1600,r=rnd()*rnd()*3.4;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
  g.fillStyle='rgba(120,66,10,.10)';for(let i=0;i<900;i++){g.beginPath();g.arc(rnd()*W,rnd()*H,rnd()*rnd()*5,0,7);g.fill()}
  grao(g,20);await ajusta();window.PRONTO=true;
}

/* ---------- monta o HTML de cada estilo ---------- */
const pagina=(css,corpo,fn,dados)=>`<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative}canvas{position:absolute;inset:0}.cabe{display:inline-block;white-space:nowrap}${css}</style></head><body><canvas id="c" width="1080" height="1920"></canvas>${corpo}
<script>window.PRONTO=false;${util.toString()}
(${fn.toString()})(${JSON.stringify(dados)}).catch(e=>{window.ERRO=String(e&&e.message||e);window.PRONTO=true})</script></body></html>`;
const rosto=(p,id)=>{if(!p.info.rosto)throw new Error(`falta "rosto" (olhos e boca) em personagens/${id}/info.json`);return p.info.rosto};
module.exports={
  sombra({C,R}){const pid=C.pessoa||'rapaz',P=personagem(pid),E=personagem(C.personagem||R.personagem),L=C.linhas.map(limpa),T=[[560,104],[900,205],[760,122]];
    return pagina(`${fonte('Cinzel','cinzel-latin-700-normal.woff2',700)}${fonte('Cinzel','cinzel-latin-900-normal.woff2',900)}
.t{position:absolute;top:330px;left:0;right:0;text-align:center;font-family:Cinzel;color:#f6e2b6;text-shadow:0 0 44px rgba(255,170,70,.35),0 4px 14px rgba(0,0,0,.8)}.t div{line-height:1.02}.t .cabe{font-weight:900;letter-spacing:.01em}
.s{position:absolute;top:262px;left:0;right:0;text-align:center;font:700 30px Cinzel;letter-spacing:.34em;color:#e0a558;text-indent:.34em}
.r{position:absolute;bottom:128px;left:0;right:0;text-align:center;font:700 36px Cinzel;color:#f0d6a0;text-shadow:0 2px 12px #000}.r small{display:block;font-size:26px;letter-spacing:.12em;color:#d99b4e;margin-top:10px}`,
    `<div class="s">${esc(C.selo||'UMBANDA')}</div><div class="t">${L.map((l,i)=>{const [w,m]=T[Math.min(i,2)];return `<div><span class="cabe" data-l="${w}" data-m="${m}"${i?folga(l):''}>${l}</span></div>`}).join('')}</div><div class="r">${limpa(C.rodape||'')}<small>@meuconga</small></div>`,
    pagSombra,{cenario:webp(path.join(RAIZ,'cenarios',(C.cenario||'salao')+'.webp')),pessoa:P.src,entidade:E.src,apaga:E.info.sombra_apaga})},
  colagem({C,R}){const pid=C.pessoa||'rapaz',eid=C.personagem||R.personagem,P=personagem(pid),E=personagem(eid),L=em2(C.linhas);
    return pagina(`${fonte('Anton','anton-latin-400-normal.woff2',400)}
.t{position:absolute;top:1212px;left:66px;font-family:Anton;color:#f7efdd;line-height:1.1}.t div:last-child{color:#ff5a36}
.r{position:absolute;top:1602px;left:70px;right:70px;font:400 40px Anton;letter-spacing:.02em;color:#d9cdb4;display:flex;justify-content:space-between}
.s{position:absolute;top:64px;left:70px;font:400 40px Anton;letter-spacing:.04em;color:#14100f}`,
    `<div class="s">${esc(C.selo||'UMBANDA')}</div><div class="t">${L.map(l=>`<div><span class="cabe" data-l="944" data-m="230">${l}</span></div>`).join('')}</div><div class="r"><span>${limpa(C.rodape||'')}</span><span>@meuconga</span></div>`,
    pagColagem,{pessoa:P.src,entidade:E.src,rostoPessoa:rosto(P,pid),rostoEntidade:rosto(E,eid)})},
  cordel({C,R}){const E=personagem(C.personagem||R.personagem),L=C.linhas.map(limpa),T=[[430,96],[884,210],[790,120]];
    return pagina(`${fonte('Alfa','alfa-slab-one-latin-400-normal.woff2',400)}
.t{position:absolute;top:290px;left:0;right:0;text-align:center;font-family:Alfa;color:#1b120f}.t div{line-height:1.04}.t div:nth-child(2){color:#c4301a}
.r{position:absolute;top:1588px;left:88px;right:88px;font:400 33px Alfa;color:#1b120f;display:flex;justify-content:space-between}`,
    `<div class="t">${L.map((l,i)=>{const [w,m]=T[Math.min(i,2)];return `<div><span class="cabe" data-l="${w}" data-m="${m}"${i?folga(l):''}>${l}</span></div>`}).join('')}</div><div class="r"><span>${limpa(C.rodape||'')}</span><span>@meuconga</span></div>`,
    pagCordel,{entidade:E.src})},
};
// peças usadas também pela abertura (fora da lista de estilos)
for(const [k,v] of Object.entries({util,fonte,webp,personagem,limpa,folga,esc}))Object.defineProperty(module.exports,'_'+k,{value:v}); // 'util'
