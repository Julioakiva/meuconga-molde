/* ============ palcos (fundo de cada vídeo) ============ */
// chao = {fy: pés na tela, h: altura da figura} -> define onde fica o chão
const RINGS=[{x:180,y:480,s:1.7,ph:0},{x:930,y:1380,s:2.1,ph:2.1},{x:620,y:230,s:1.2,ph:4},{x:120,y:1640,s:1.5,ph:5.3},{x:1000,y:760,s:1.1,ph:1.2}];
const BOKEH=Array.from({length:26},(_,i)=>({x:hash(i+.5)*W,y:hash(i+9.3)*H,r:16+hash(i+3.1)*70,sp:14+hash(i+5.5)*46,a:.12+hash(i+7.7)*.3,c:hash(i+11)}));
function palcoTerreiro(t,s,chao){
  const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,COL.fundo0);gr.addColorStop(.55,COL.fundo1);gr.addColorStop(1,COL.fundo2);
  g.fillStyle=gr;g.fillRect(0,0,W,H);
  const bt=pulse(t,7);
  // luzes grandes desfocadas (anéis) que respiram na batida
  g.globalCompositeOperation='lighter';
  const ph0=(s.idx||0)*2.3;
  RINGS.forEach((r,i)=>{
    const x=r.x+Math.sin(t*.21+r.ph+ph0)*150,y=r.y+Math.cos(t*.17+r.ph+ph0)*130;const sc=r.s*(1+.035*bt+.05*Math.sin(t*.4+r.ph));
    const sz=700*sc;g.save();g.translate(x,y);g.rotate(t*.05*(i%2?1:-1));g.globalAlpha=.42;g.drawImage(i%3===2?SP.ring2:SP.ring1,-sz/2,-sz/2,sz,sz);g.restore();
  });
  // brasas/fagulhas subindo
  BOKEH.forEach((b,i)=>{
    const y=((b.y-t*b.sp)%(H+300)+H+300)%(H+300)-150;const x=b.x+Math.sin(t*.5+i)*30;
    const spr=b.c<.45?SP.dot1:(b.c<.85?SP.dot2:SP.dotOuro);
    const r=b.r*(1+.25*bt*(i%3===0?1:.3));g.globalAlpha=b.a*(.7+.3*bt);g.drawImage(spr,x-r,y-r,r*2,r*2);
  });
  g.globalCompositeOperation='source-over';g.globalAlpha=1;
  // chão: poça de luz onde o personagem pisa + névoa baixa
  const fy=chao.fy,rx=chao.h*.75;
  g.save();g.translate(540,fy);g.scale(1,.16);const pg=g.createRadialGradient(0,0,0,0,0,rx);pg.addColorStop(0,rgba(COL.luz2,.35+.1*bt));pg.addColorStop(.5,rgba(COL.luz1,.14));pg.addColorStop(1,rgba(COL.luz1,0));
  g.globalCompositeOperation='lighter';g.fillStyle=pg;g.beginPath();g.arc(0,0,rx,0,TAU);g.fill();g.restore();
  const fg=g.createLinearGradient(0,fy-260,0,H);fg.addColorStop(0,'rgba(0,0,0,0)');fg.addColorStop(.45,rgba(COL.fundo2,.55));fg.addColorStop(1,rgba(COL.fundo2,.9));
  g.fillStyle=fg;g.fillRect(0,fy-260,W,H-fy+260);
  if(['lados','palavra','icones','lista'].includes(s.tipo)){g.fillStyle='rgba(0,0,0,.22)';g.fillRect(0,0,W,H)}
}
function camLapa(chao){
  const f=1500,hm=1.8,sM=chao.h/hm,D=f/sM,hy=chao.hy||880;
  return {x:0,h:Math.max(.2,(chao.fy-hy)/sM),z:2.3-D,f,hy,cx:540};
}
function palcoLapa(t,s,chao){
  const cam=camLapa(chao);
  g.fillStyle='#07080d';g.fillRect(0,0,W,H);
  g.save();g.filter='blur(4px)';drawBackdrop(cam,40,1);g.restore();
  const gyS=cam.hy+cam.h*depthS(cam,40);
  drawFloor(cam,SP.pave,gyS);
  const bt=pulse(t,7);
  lightFloor(cam,'#3a2a24',[{x:0,z:2.3,r:2.6,col:'#ffcf8a',a:.95+.05*bt},{x:-3.2,z:7,r:3,col:'#ffb060',a:.8},{x:3.4,z:9,r:3,col:'#ffb060',a:.7}],gyS);
  drawLamp(cam,-3.2,7,1);drawLamp(cam,3.4,9,1);
  // fagulhas quentes no ar
  g.globalCompositeOperation='lighter';
  BOKEH.slice(0,14).forEach((b,i)=>{const y=((b.y-t*b.sp*.6)%(H+300)+H+300)%(H+300)-150;const x=b.x+Math.sin(t*.5+i)*30;const r=b.r*.7;g.globalAlpha=b.a*.6;g.drawImage(SP.dotOuro,x-r,y-r,r*2,r*2)});
  g.globalCompositeOperation='source-over';g.globalAlpha=1;
}
function palco(t,s,chao){if(AS.palco==='lapa')palcoLapa(t,s,chao);else palcoTerreiro(t,s,chao)}
// acabamento por cima de tudo: vinheta + grão
function acabamento(t){
  const vg=g.createRadialGradient(540,900,380,540,960,1250);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');g.fillStyle=vg;g.fillRect(0,0,W,H);
  g.save();g.globalCompositeOperation='overlay';g.globalAlpha=.09;g.drawImage(SP.grain[Math.floor(t*FPS/2)%4],0,0,W,H);g.restore();
}

/* ---- cenário de fundo por cena (imagem cheia, com leve aproximação e sombra embaixo para a legenda) ---- */
const CENIMG={};
async function loadCenarios(){for(const [n,src] of Object.entries(AS.cenarios||{})){CENIMG[n]=await loadImg(src)}}
function desenhaCenarioFundo(t,s){
  const im=CENIMG[s.cenario];if(!im)return;
  const z=1+.05*E.sine(prog(t,s.t0,s.t1));
  const sc=Math.max(W/im.width,H/im.height)*z, w=im.width*sc, h=im.height*sc;
  g.save();g.globalAlpha=E.out(prog(t,s.t0,s.t0+.5));g.drawImage(im,(W-w)/2,(H-h)/2,w,h);g.restore();
  const gr=g.createLinearGradient(0,H*.62,0,H);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,.55)');
  g.fillStyle=gr;g.fillRect(0,H*.62,W,H*.38);
}
