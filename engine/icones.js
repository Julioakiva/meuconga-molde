/* ============ ícones em neon (desenhados em código; caixa de -100 a 100) ============ */
function drawIcon(name,size,t,col=COL.creme,glow=COL.luz2){
  g.save();const k=size/200;g.scale(k,k);g.strokeStyle=col;g.fillStyle=col;g.lineWidth=9;g.lineCap='round';g.lineJoin='round';g.shadowColor=glow;g.shadowBlur=24;
  const bt=pulse(t,6),L=(pts,close)=>{g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));if(close)g.closePath();g.stroke()};
  const fill=a=>{g.save();g.globalAlpha*=a;g.fill();g.restore()};
  switch(name){
    case 'caminho':L([[-85,85],[-14,-55]]);L([[85,85],[14,-55]]);g.lineWidth=7;g.setLineDash([16,18]);g.lineDashOffset=-t*60;L([[0,85],[0,-48]]);g.setLineDash([]);
      g.beginPath();g.arc(0,-74,12+4*bt,0,TAU);g.fill();break;
    case 'escudo':g.beginPath();g.moveTo(0,-80);g.lineTo(66,-54);g.lineTo(62,16);g.quadraticCurveTo(48,62,0,86);g.quadraticCurveTo(-48,62,-62,16);g.lineTo(-66,-54);g.closePath();g.stroke();
      g.fillStyle=rgba(glow,.18+.15*bt);g.fill();L([[-24,4],[-4,24],[30,-16]]);break;
    case 'fogo':for(let i=0;i<3;i++){const s=1-i*.3,ph=t*7+i*2;g.beginPath();g.moveTo(-46*s,70);g.bezierCurveTo(-70*s,10,-20*s+Math.sin(ph)*8,-20,0+Math.sin(ph*.8)*10,-86*s+Math.sin(ph)*6);
      g.bezierCurveTo(30*s,-30,70*s,10,46*s,70);g.closePath();g.globalAlpha=1-i*.25;g.stroke()}g.globalAlpha=1;L([[-70,84],[70,84]]);break;
    case 'balanca':{const a=Math.sin(t*1.6)*.12;L([[0,-70],[0,84]]);L([[-46,84],[46,84]]);g.save();g.translate(0,-62);g.rotate(a);L([[-80,0],[80,0]]);
      [-80,80].forEach(x=>{const y=Math.sin(a)*x;g.save();g.translate(x,0);g.rotate(-a);L([[0,0],[-26,52]]);L([[0,0],[26,52]]);g.beginPath();g.arc(0,52,30,0,Math.PI);g.stroke();g.restore()});g.restore();
      g.beginPath();g.arc(0,-62,8,0,TAU);g.fill();break}
    case 'corrente':{const gap=10+18*clamp((Math.sin(t*2)+1)/2);[[-60,0],[0,0],[60,0]].forEach(([x,y],i)=>{g.save();g.translate(x+(i===0?-gap:i===2?gap:0),y);if(i===1)g.rotate(Math.PI/2);
      g.beginPath();g.ellipse(0,0,i===1?26:44,i===1?44:26,0,0,TAU);g.stroke();g.restore()});break}
    case 'vela':{rr(-30,-10,60,96,8);g.stroke();const fl=1+.12*Math.sin(t*13)+.06*Math.sin(t*29);g.save();g.translate(0,-18);g.scale(1,fl);
      g.beginPath();g.moveTo(0,-74);g.bezierCurveTo(26,-40,22,-6,0,0);g.bezierCurveTo(-22,-6,-26,-40,0,-74);g.closePath();g.fillStyle=rgba(COL.ouro,.85);g.fill();g.restore();L([[0,-12],[0,-24]]);break}
    case 'coracao':{const s=1+.08*bt;g.scale(s,s);g.beginPath();g.moveTo(0,78);g.bezierCurveTo(-110,10,-70,-90,0,-38);g.bezierCurveTo(70,-90,110,10,0,78);g.closePath();g.stroke();g.fillStyle=rgba(glow,.2+.2*bt);g.fill();break}
    case 'chave':g.beginPath();g.arc(-46,0,32,0,TAU);g.stroke();L([[-14,0],[84,0]]);L([[52,0],[52,26]]);L([[72,0],[72,20]]);break;
    case 'porta':{const o=.55+.35*Math.sin(t*1.3);L([[-60,86],[-60,-86],[60,-86],[60,86]]);g.fillStyle=rgba(COL.ouro,.25+.2*o);g.fillRect(-56,-82,112,168);
      g.beginPath();g.moveTo(-60,-86);g.lineTo(-60+120*(1-o),-70);g.lineTo(-60+120*(1-o),70);g.lineTo(-60,86);g.closePath();g.fillStyle=rgba('#000000',.55);g.fill();g.stroke();L([[-70,86],[70,86]]);break}
    case 'folha':g.save();g.rotate(-.5+Math.sin(t*1.5)*.08);g.beginPath();g.moveTo(0,84);g.bezierCurveTo(-80,20,-50,-70,0,-88);g.bezierCurveTo(50,-70,80,20,0,84);g.closePath();g.stroke();
      L([[0,84],[0,-70]]);[[-1,10],[1,-15],[-1,-38],[1,30]].forEach(([d,y])=>L([[0,y],[d*30,y-24]]));g.restore();break;
    case 'olho':{const bl=1-.9*bump((t*.6)%3,2.6,2.7,2.8);g.save();g.scale(1,bl);g.beginPath();g.moveTo(-90,0);g.quadraticCurveTo(0,-80,90,0);g.quadraticCurveTo(0,80,-90,0);g.closePath();g.stroke();g.restore();
      g.beginPath();g.arc(0,0,26*bl,0,TAU);g.fill();break}
    case 'estrela':{g.save();g.rotate(Math.sin(t*.8)*.1);g.beginPath();for(let i=0;i<10;i++){const r=i%2?38:88,a=-Math.PI/2+i*Math.PI/5;g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.closePath();g.stroke();g.fillStyle=rgba(glow,.15+.2*bt);g.fill();g.restore();break}
    case 'casa':L([[-80,-6],[0,-80],[80,-6]]);L([[-60,-20],[-60,84],[60,84],[60,-20]]);rr(-18,30,36,54,4);g.stroke();break;
    case 'atabaque':{g.beginPath();g.ellipse(0,-66,52,16,0,0,TAU);g.stroke();L([[-52,-66],[-36,86],[36,86],[52,-66]]);g.lineWidth=5;
      g.beginPath();for(let i=0;i<=8;i++){const y=-50+i*16,w=lerp(50,36,(y+66)/152);g.lineTo(i%2?w:-w,y)}g.stroke();
      const hit=bump((t%1),0,.04,.3);g.globalAlpha=hit;g.beginPath();g.arc(0,-66,70+hit*20,Math.PI*1.1,Math.PI*1.9);g.stroke();g.globalAlpha=1;break}
    case 'raio':g.beginPath();g.moveTo(18,-88);g.lineTo(-40,8);g.lineTo(2,8);g.lineTo(-18,88);g.lineTo(44,-14);g.lineTo(2,-14);g.closePath();g.stroke();g.fillStyle=rgba(COL.ouro,.25+.3*bt);g.fill();break;
    case 'gira':for(let i=0;i<8;i++){const a=t*.8+i*TAU/8;g.beginPath();g.arc(Math.cos(a)*70,Math.sin(a)*70,10+4*(i%2),0,TAU);g.fill()}g.beginPath();g.arc(0,0,20+6*bt,0,TAU);g.stroke();break;
    case 'x':L([[-60,-60],[60,60]]);L([[60,-60],[-60,60]]);break;
    case 'check':L([[-62,4],[-16,52],[66,-46]]);break;
    case 'maos':g.beginPath();g.moveTo(-10,80);g.bezierCurveTo(-70,40,-80,-30,-40,-80);g.lineTo(-10,-20);g.closePath();g.stroke();g.beginPath();g.moveTo(10,80);g.bezierCurveTo(70,40,80,-30,40,-80);g.lineTo(10,-20);g.closePath();g.stroke();break;
    default:g.beginPath();g.arc(0,0,70,0,TAU);g.stroke();
  }
  g.restore();
}
const ICON_NAMES=['caminho','escudo','fogo','balanca','corrente','vela','coracao','chave','porta','folha','olho','estrela','casa','atabaque','raio','gira','x','check','maos'];

/* ---------- figuras: objetos reais recortados (figuras/<nome>.webp) ---------- */
const FIG={};
async function loadFiguras(){for(const [n,f] of Object.entries(AS.figuras||{})){const o=typeof f==='string'?{src:f}:f;const im=await loadImg(o.src);im.luz=!!o.luz;FIG[n]=im}}
function fumaca(t,x,y,k=1){ // fumaça subindo, calculada só pelo tempo
  if(!SP.fum)SP.fum=dotSprite('#eef2ef',256,0);const base=g.globalAlpha;g.save();
  for(let j=0;j<9;j++){const ph=((t*.32+j/9)%1+1)%1;const px=x+Math.sin(ph*5.5+j*1.7)*34*ph*k+Math.sin(t*1.3+j)*6*k,py=y-ph*360*k,r=(26+ph*110)*k;
    g.globalAlpha=base*.3*Math.sin(Math.PI*Math.min(1,ph*1.25));g.drawImage(SP.fum,px-r,py-r,r*2,r*2)}
  g.restore();
}
const ANIM_FIG=/^(rapaz|homem|mulher|moca|pv_)/; // pessoas ganham respiração e balanço da cabeça, por código
function desenhaFiguraViva(im,w,h,t,seed){ // desenha em faixas horizontais: as de cima se movem mais (cabeça)
  const N=48,hs=h/N,sh=im.height/N;
  const br=1+.006*Math.sin(t*2.1+seed);
  for(let k=0;k<N;k++){
    const top=1-(k+.5)/N;
    const dx=(Math.sin(t*1.1+seed)*top*top*.012+Math.sin(t*.6+seed*2)*top*.006)*w;
    const y0=Math.floor(k*sh), hh=Math.min(Math.ceil(sh)+1, im.height-y0);
    g.drawImage(im,0,y0,im.width,hh,-w/2+dx,(-h/2+k*hs)*br,w,hs*br+1);
  }
}
function desenhaFigura(nome,size,t){ // centrada na origem, cabendo num quadrado de "size"
  const im=FIG[nome];if(!im)return null;const sc=size/Math.max(im.width,im.height),w=im.width*sc,h=im.height*sc;
  if(/brasa|carvao/.test(nome)){const f=.55+.25*Math.sin(t*9)+.15*Math.sin(t*23+1);glowAt(SP.dotWarm,0,0,size*.8,f*g.globalAlpha)}
  g.save();if(im.luz){g.globalCompositeOperation='screen';glowAt(SP.dot2,0,0,size*.6,.35*g.globalAlpha)}else{glowAt(SP.dot2,0,0,size*.55,.2*g.globalAlpha)}
  if(ANIM_FIG.test(nome))desenhaFiguraViva(im,w,h,t,nome.length*1.7);else g.drawImage(im,-w/2,-h/2,w,h);g.restore();
  if(/defumador/.test(nome))fumaca(t,0,-h*.36,size/300);
  return {w,h};
}
function desenhaLado(im,t){ // 1 ou 2 objetos no lugar do ícone da cena "lados"
  const L=Array.isArray(im)?im.slice(0,2):[im];if(L.length===1){desenhaFigura(L[0],330,t);return}
  g.save();g.translate(-92,-24);desenhaFigura(L[0],235,t);g.restore();g.save();g.translate(92,44);desenhaFigura(L[1],235,t);g.restore();
}
function drawFundoFigura(t,s){ // imagem grande atrás do personagem (ex.: o círculo dourado), girando devagar
  const f=s.fundo_figura;if(!f)return;const im=FIG[f.imagem];if(!im)return;const p=E.out(prog(t,s.t0,s.t0+.9)),out=prog(t,s.t1-.25,s.t1);
  const size=(f.tam||980)*(.92+.08*p),sc=size/Math.max(im.width,im.height);g.save();g.translate(f.x||540,f.y||900);g.rotate((t-s.t0)*(f.giro==null?.06:f.giro));
  g.globalAlpha=p*(1-out)*(f.alpha||.9);g.globalCompositeOperation=im.luz?'screen':'source-over';g.drawImage(im,-im.width*sc/2,-im.height*sc/2,im.width*sc,im.height*sc);g.restore();
}
function drawFiguras(t,s){ // "figuras" da cena: objetos que aparecem na palavra falada
  const F=s.figuras;if(!F||!F.length)return;const n=F.length;
  const lay={palavra:[1080,440],lista:[1080,380],icones:[1080,380],entidade:[1080,380],gancho:[1080,380]}[s.tipo]||[1080,440];
  const xs=n===1?[540]:n===2?[330,750]:[215,540,865];
  F.forEach((f,i)=>{const t0=tOr(f.t,s.t0+.3+i*.6);const p=prog(t,t0,t0+.45);if(p<=0)return;
    const out=prog(t,s.t1-.25,s.t1),x=f.x!=null?f.x:xs[i],y=(f.y!=null?f.y:lay[0])+Math.sin(t*1.6+i*2)*10,size=f.tam||(n===1?lay[1]:n===2?380:340);
    g.save();g.translate(x,y);g.rotate(Math.sin(t*.9+i*1.3)*.02);g.globalAlpha=clamp(p*2)*(1-out);const si=E.pop(p),br=1+.012*Math.sin(t*2.2+i*1.7);g.scale(si*br,si*br);const r=desenhaFigura(f.imagem,size,t);g.restore();
    if(r&&p>.5&&out<.5)claim('fig'+i,'keep',x-r.w/2,y-r.h/2,r.w,r.h);
    onda(t,t0,x,y,40,220,COL.luz2,.6,6);
  });
}
