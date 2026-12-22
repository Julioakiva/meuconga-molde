/* ============ cardápio de cenas ============ */
// cada cena recebe s = {tipo,t0,t1,voAt,voFim,pers,clipe,...} já com os tempos resolvidos pelo montar.py
const PERS=AS.personagem;
const tOr=(x,d)=>x==null?d:x;
function clipTime(s,t){ // tempo dentro do clipe: toca uma vez e para no último quadro (ou vai e volta)
  const C=CH[s.pers||PERS];if(!s.clipe||!C||!C.clips[s.clipe]||!C.clips[s.clipe].fr.length)return 0;const n=C.clips[s.clipe].fr.length/24-.05;
  const u=Math.max(0,(t-s.t0)*(s.clipe_vel||1)+(s.clipe_inicio||0));if(s.clipe_modo==='vai-e-volta'){const p=u%(2*n);return p<n?p:2*n-p}return Math.min(u,n)}
function personagemCena(t,s){ // personagem pequeno da cena (ex.: o rapaz animado) na posição de s.pers_pos; entra com fade de .6 s
  if(!s.pers_pos||s.sem_personagem)return;
  figura(t,s,Object.assign({a:E.out(prog(t,s.t0,s.t0+.6))},s.pers_pos));
}
function figura(t,s,st){ // personagem da cena com a luz padrão do palco
  if(s.sem_personagem)return null;
  const id=st.id||s.pers||PERS;if(!id||!CH[id])return null;const bt=pulse(t,6);
  // o rosto fica livre: o teste de textos acusa qualquer texto em cima dele
  if(st.rosto!==false&&(st.a==null||st.a>.5)){const [hx]=charPt(id,st,.5,0);claim('rosto','keep',st.x+(CH[id].fig.cx-CH[id].fig.fx)*st.h/CH[id].fig.h*.35-st.h*.1,st.y-st.h*1.0,st.h*.2,st.h*.2)}
  return drawChar(id,Object.assign({t,breathe:1,clipe:s.clipe,clipT:clipTime(s,t),dark:.35,rim:.85,rimCol:COL.luz2,lightX:-1,aura:.32+.18*bt,auraCol:COL.luz1,shadow:.55,warm:.18,warmCol:COL.luz2},st));
}
function fundoPersonagem(t,s,a=.24){ // o personagem grande e escuro ao fundo (dá profundidade às cenas de texto)
  if(s.fundo_personagem===false)return;figura(t,s,{x:540,y:2050,h:1900,a:a*E.out(prog(t,s.t0,s.t0+.6)),dark:.75,rim:.5,aura:.35,shadow:0,warm:0,clipe:null,rosto:false});
}
function raios(t,x,y,n,len,a,col=COL.ouro){g.save();g.translate(x,y);g.rotate(t*.12);g.globalCompositeOperation='lighter';
  for(let i=0;i<n;i++){g.rotate(TAU/n);const l=len*(i%2?1:.7)*(1+.06*pulse(t,6));const gr=g.createLinearGradient(0,0,0,-l);gr.addColorStop(0,rgba(col,a));gr.addColorStop(1,rgba(col,0));
    g.fillStyle=gr;g.beginPath();g.moveTo(-14,0);g.lineTo(14,0);g.lineTo(0,-l);g.closePath();g.fill()}g.restore()}
function onda(t,t0,x,y,r0,r1,col,dur=.7,lw=8){const p=prog(t,t0,t0+dur);if(p<=0||p>=1)return;g.save();g.strokeStyle=rgba(col,(1-p)*.8);g.lineWidth=lw*(1-p)+1;g.beginPath();g.arc(x,y,lerp(r0,r1,E.out(p)),0,TAU);g.stroke();g.restore()}
function risco(t,t0,x,w,y,lw=14){const p=E.out(prog(t,t0,t0+.28));if(p<=0)return;g.save();g.strokeStyle=COL.vermelho;g.lineWidth=lw;g.lineCap='round';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=12;
  g.beginPath();g.moveTo(x-w/2-16,y+6);g.lineTo(x-w/2-16+(w+32)*p,y-6*p+6);g.stroke();g.restore()}
// palavra gigante que "bate" na tela
function sombraLeitura(x,y,w,h,a){if(a<=0)return;g.save();g.translate(x,y);g.scale(1,h/w);const gr=g.createRadialGradient(0,0,0,0,0,w);gr.addColorStop(0,`rgba(0,0,0,${.6*a})`);gr.addColorStop(.55,`rgba(0,0,0,${.4*a})`);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.beginPath();g.arc(0,0,w,0,TAU);g.fill();g.restore()}
function bate(t,t0,txt,x,y,maxW,maxSize,{col=COL.creme,glow=null,id='palavra',alpha=1,rot=0,extraY=0,sombra=true}={}){
  const p=prog(t,t0,t0+.28);if(p<=0||alpha<=0)return null;const size=fitSize(txt,800,maxW,maxSize);if(sombra)sombraLeitura(x,y+extraY,maxW*.62,size*1.1,clamp(p*3)*alpha);
  font(800,size);spacing(-size*.03);const tw=g.measureText(txt).width;const sc=lerp(1.7,1,E.out(p));
  g.save();g.translate(x,y+extraY);g.rotate(rot);g.scale(sc,sc);g.globalAlpha=clamp(p*4)*alpha;g.textAlign='center';g.textBaseline='middle';
  g.shadowColor=glow||'rgba(0,0,0,.6)';g.shadowBlur=glow?size*.35:24;g.shadowOffsetY=glow?0:6;g.fillStyle=col;g.fillText(txt,0,0);g.restore();spacing(0);
  if(alpha>.5)claim(id,'text',x-tw/2,y+extraY-size*.55,tw,size*1.1);return {size,tw};
}
// letras entrando uma a uma
function letras(t,t0,txt,x,y,maxW,maxSize,{col=COL.ouro,glow=COL.luz2,id='palavra',alpha=1}={}){
  if(t<t0||alpha<=0)return null;const size=fitSize(txt,800,maxW,maxSize);sombraLeitura(x,y,maxW*.62,size*1.1,clamp((t-t0)*4)*alpha);font(800,size);spacing(-size*.03);const tw=g.measureText(txt).width;
  const chars=[...txt];let cx=x-tw/2;g.save();g.textBaseline='middle';g.textAlign='left';
  chars.forEach((ch,i)=>{const cw=g.measureText(ch).width;const p=prog(t,t0+i*.035,t0+i*.035+.32);if(p>0){g.save();g.translate(cx+cw/2,y+(1-E.out(p))*size*.4);const s=lerp(1.6,1,E.pop(p));g.scale(s,s);
    g.globalAlpha=clamp(p*3)*alpha;g.shadowColor=glow;g.shadowBlur=size*.3;g.fillStyle=col;g.fillText(ch,-cw/2,0);g.restore()}cx+=cw});
  g.restore();spacing(0);if(alpha>.05)claim(id,'text',x-tw/2,y-size*.55,tw,size*1.1);return {size,tw};
}
function pilula(txt,x,y,size,{bg='rgba(8,6,5,.62)',borda=COL.luz2,col=COL.creme,align='center'}={}){
  font(700,size);const tw=g.measureText(txt).width;const pw=tw+size*1.1,ph=size*1.7;const px=align==='left'?x:align==='right'?x-pw:x-pw/2;
  rr(px,y-ph/2,pw,ph,ph/2);g.fillStyle=bg;g.fill();g.strokeStyle=rgba(borda,.75);g.lineWidth=3;g.stroke();
  g.fillStyle=col;g.textAlign='center';g.textBaseline='middle';g.fillText(txt,px+pw/2,y+2);return {x:px,w:pw,h:ph};
}
const CENAS={};
/* ---- GANCHO: o personagem surge do escuro e uma palavra grande bate (e pode ser riscada) ---- */
/* ---- ABERTURA: toca o áudio do dono; o personagem surge do escuro e a pergunta fica grande na tela ---- */
CENAS.abertura={
  chao:(t,s)=>({fy:1700,h:1180}),
  draw(t,s){
    const dur=s.t1-s.t0,out=prog(t,s.t1-.8,s.t1-.1);
    figura(t,s,{x:540,y:1700,h:1180,dark:lerp(.95,.55,E.sine(prog(t,s.t0,s.t0+Math.min(6,dur*.5)))),aura:(.3+.35*pulse(t,6))*E.out(prog(t,s.t0+.3,s.t0+2))});
    const L=s.titulo||[];if(!L.length)return;
    raios(t,540,330,14,620,.12*E.out(prog(t,s.t0,s.t0+1.2))*(1-out));
    L.forEach((ln,i)=>{const ta=s.t0+.35+i*.6,big=i===L.length-1,y=448-130*(L.length-1-i); // entre o @meuconga (até 234) e o chapéu (520)
      bate(t,ta,ln,540,y,big?840:760,big?130:100,{col:big?COL.creme:COL.ouro,alpha:1-out,id:'abre'+i});
      if(big)onda(t,ta,540,y,60,560,COL.luz2)});
    for(let k=1;k*2<dur-1;k++)onda(t,s.t0+k*2,540,400,40,420,COL.luz1,.45,8); // pulso de luz a cada 2 s
  }
};
CENAS.gancho={
  chao:(t,s)=>({fy:1700,h:1180}),
  draw(t,s){
    const dur=s.t1-s.t0;
    figura(t,s,{x:540,y:1700,h:1180,dark:lerp(.92,.4,E.sine(prog(t,s.t0,s.t0+dur*.85))),aura:(.35+.35*pulse(t,6))*E.out(prog(t,s.t0+.1,s.t0+1.2))});
    if(!s.palavra)return;const tp=tOr(s.t_palavra,s.t0+.15),tr=s.riscar?tOr(s.t_risco,tp+.55):null;
    const out=s.riscar?prog(t,tr+.5,tr+1.1):0;const r=bate(t,tp,s.palavra,540,400,840,200,{col:s.riscar&&t>tr+.2?'#d9b7ae':COL.creme,rot:s.riscar?-.05*E.out(prog(t,tr,tr+.3)):0,alpha:1-out*.55});
    onda(t,tp,540,400,60,560,COL.luz2);
    if(r&&s.riscar)risco(t,tr,540,r.tw,400,Math.max(10,r.size*.09));
  }
};
/* ---- ENTIDADE: o personagem grande, iluminado, com rótulos que aparecem quando são falados ---- */
CENAS.entidade={
  chao:(t,s)=>({fy:1790,h:1420}),
  draw(t,s){
    figura(t,s,{x:540,y:1790,h:1420,dark:.3,aura:(.38+.2*pulse(t,6))*E.out(prog(t,s.t0,s.t0+.8))});
    const slots=[[-1,780],[1,950],[-1,1120]];
    (s.rotulos||[]).slice(0,3).forEach((r,i)=>{const [side,y]=slots[i];const t0=tOr(r.t,s.t0+.4+i*.8);const p=prog(t,t0,t0+.4);if(p<=0)return;const q=1-prog(t,s.t1-.25,s.t1);
      const size=fitSize(r.texto,700,400,46,28);g.save();g.globalAlpha=clamp(p*3)*q;const x=side<0?90:990;g.translate(-side*(1-E.out(p))*-80,0);
      const sc=lerp(.7,1,E.pop(p));g.translate(x,y);g.scale(sc,sc);g.translate(-x,-y);
      const box=pilula(r.texto,x,y,size,{align:side<0?'left':'right',borda:COL.luz2});
      const lx=side<0?box.x+box.w:box.x,tx=540+side*-150;g.strokeStyle=rgba(COL.luz2,.7);g.lineWidth=3;g.beginPath();g.moveTo(lx,y);g.lineTo(lerp(lx,tx,E.out(prog(t,t0+.15,t0+.5))),y);g.stroke();
      g.fillStyle=COL.luz2;g.beginPath();g.arc(lerp(lx,tx,E.out(prog(t,t0+.15,t0+.5))),y,7,0,TAU);g.fill();
      if(q*p>.1)claim('rotulo'+i,'text',box.x,y-box.h/2,box.w,box.h);g.restore();
      onda(t,t0,side<0?90+box.w/2:990-box.w/2,y,20,260,COL.luz2,.6,5);
    });
  }
};
/* ---- PALAVRA: sequência de até 4 palavras gigantes; cada uma entra quando é falada (pode ser riscada) ---- */
CENAS.palavra={
  draw(t,s){
    fundoPersonagem(t,s);personagemCena(t,s);
    const y=760,P=s.palavras||[];raios(t,540,y,16,700,.16*E.out(prog(t,s.t0,s.t0+.8)));
    P.forEach((p,i)=>{const ta=i===0?Math.min(tOr(p.t,s.t0+.3),s.t0+.5):tOr(p.t,s.t0+.5+i*1.2);const nx=P[i+1];const tx=nx?tOr(nx.t,ta+1.2)-.18:1e9;
      const fall=prog(t,tx,tx+.4);if(t<ta||fall>=1)return;const last=!nx;
      if(last&&!p.riscar){letras(t,ta,p.texto,540,y,820,220,{col:p.cor||COL.ouro,glow:COL.luz2,id:'palavra'+i});
        const up=E.out(prog(t,ta+.35,ta+.75));if(up>0){g.save();g.fillStyle=COL.lime;g.globalAlpha=.9;rr(540-240*up,y+150,480*up,12,6);g.fill();g.restore()}}
      else{const tr=p.riscar?tOr(p.t_risco,ta+.5):1e9;
        const r=bate(t,ta,p.texto,540,y,820,210,{col:t>tr+.2?'#d9b7ae':(p.cor||COL.creme),id:'palavra'+i,alpha:1-fall,extraY:E.in(fall)*380,rot:-.06*E.out(prog(t,tr,tr+.3))+fall*.3});
        if(r&&p.riscar&&fall<1){g.save();g.translate(0,E.in(fall)*380);g.globalAlpha=1-fall;risco(t,tr,540,r.tw,y,Math.max(12,r.size*.09));g.restore()}}
      onda(t,ta,540,y,80,700,last?COL.ouro:COL.luz2,.8,10);
    });
    if(s.sub){const ts=tOr(s.sub.t,s.t0+.8);popWord(s.sub.texto,540,y+250,fitSize(s.sub.texto,600,820,60,34),ts,t,{w:600,col:COL.creme,id:'sub',shadow:14})}
  }
};
/* ---- ÍCONES: até 3 molduras que aparecem no início; cada ícone acende quando a palavra é falada ---- */
CENAS.icones={
  draw(t,s){
    fundoPersonagem(t,s,.18);
    const it=(s.itens||[]).slice(0,3),n=it.length,xs=n===3?[215,540,865]:n===2?[330,750]:[540],y=700;
    it.forEach((ic,i)=>{const t0=tOr(ic.t,s.t0+.4+i*.7);const pf=prog(t,s.t0+.05+i*.1,s.t0+.5+i*.1);if(pf<=0)return;const p=prog(t,t0-.05,t0+.45);
      g.save();g.translate(xs[i],y);const sf=lerp(.85,1,E.enter(pf))*(1+.06*bump(t,t0-.05,t0+.1,t0+.4));g.scale(sf,sf);g.globalAlpha=clamp(pf*2);
      rr(-130,-130,260,260,44);g.fillStyle='rgba(10,8,6,.55)';g.fill();g.strokeStyle=rgba(COL.luz2,.25+.35*clamp(p*2));g.lineWidth=3;g.stroke();
      if(p>0){g.globalCompositeOperation='lighter';g.globalAlpha=clamp(p*2)*(.35+.25*pulse(t,6));g.drawImage(SP.dot2,-150,-150,300,300);g.globalCompositeOperation='source-over';g.globalAlpha=clamp(p*2);
        const si=E.pop(p);g.scale(si,si);if(ic.imagem&&FIG[ic.imagem])desenhaFigura(ic.imagem,236,t);else drawIcon(ic.icone,190,t,COL.creme,COL.luz2)}
      g.restore();
      if(p>0){const size=fitSize(ic.texto,700,n===3?290:420,42,24);g.save();g.globalAlpha=clamp(p*2);font(700,size);spacing(2);g.fillStyle=COL.lime;g.textAlign='center';g.textBaseline='middle';
        g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=14;g.fillText(ic.texto,xs[i],y+192);const tw=g.measureText(ic.texto).width;g.restore();spacing(0);claim('icone'+i,'text',xs[i]-tw/2,y+192-size*.6,tw,size*1.2);
        const sp=prog(t,t0,t0+.5);if(sp>0&&sp<1)glowAt(SP.dot2,xs[i],y,120+sp*260,1-sp)}
    });
  }
};
/* ---- LISTA: título + até 4 itens que entram um por um ---- */
CENAS.lista={
  draw(t,s){
    fundoPersonagem(t,s,.16);
    if(s.titulo){const tt=tOr(s.titulo.t,s.t0+.1);popWord(s.titulo.texto,540,470,fitSize(s.titulo.texto,800,880,92,40),tt,t,{col:COL.ouro,id:'titulo',glow:'rgba(120,60,0,.9)'})}
    (s.itens||[]).slice(0,4).forEach((it,i)=>{const t0=tOr(it.t,s.t0+.5+i*.8);const p=prog(t,t0,t0+.45);if(p<=0)return;const y=640+i*165;
      g.save();g.translate((1-E.enter(p))*700,0);g.globalAlpha=clamp(p*2);rr(100,y-66,880,132,30);g.fillStyle='rgba(10,8,6,.6)';g.fill();g.strokeStyle=rgba(COL.luz2,.45);g.lineWidth=3;g.stroke();
      g.beginPath();g.arc(176,y,40,0,TAU);g.fillStyle=COL.lime;g.fill();font(800,44);g.fillStyle=COL.ink;g.textAlign='center';g.textBaseline='middle';g.fillText(it.num!=null?it.num:String(i+1),176,y+2);
      const size=fitSize(it.texto,700,700,52,28);font(700,size);g.fillStyle=COL.creme;g.textAlign='left';g.fillText(it.texto,240,y+2);const tw=g.measureText(it.texto).width;g.restore();
      claim('item'+i,'text',240,y-size*.6,tw,size*1.2);
    });
  }
};
/* ---- LADOS: dois lados (ex.: o que dizem x a verdade); molduras no início, conteúdo quando é falado ---- */
CENAS.lados={
  draw(t,s){
    const L=s.esq||{},R=s.dir||{};
    [[L,-1,COL.vermelho],[R,1,COL.lime]].forEach(([d,side,cor],i)=>{
      const pf=prog(t,s.t0+.05+i*.18,s.t0+.5+i*.18);if(pf<=0)return;const t0=tOr(d.t,s.t0+.4+i*1.2);const p=prog(t,t0,t0+.45);const x0=side<0?70:560,w=450,cx=x0+w/2;
      g.save();g.translate(side*(1-E.enter(pf))*520,0);g.globalAlpha=clamp(pf*2);
      rr(x0,420,w,820,40);g.fillStyle='rgba(8,6,5,.6)';g.fill();g.strokeStyle=rgba(cor,.3+.35*clamp(p*2));g.lineWidth=4;g.stroke();
      if(d.titulo){const sz=fitSize(d.titulo,700,380,42,24);font(700,sz);spacing(3);g.fillStyle=cor;g.textAlign='center';g.textBaseline='middle';g.fillText(d.titulo,cx,510);const tw=g.measureText(d.titulo).width;spacing(0);claim('lado'+i+'t','text',cx-tw/2,510-sz*.6,tw,sz*1.2)}
      if(p>0){g.save();g.globalAlpha=clamp(p*2);g.translate(cx,790);const si=E.pop(p);g.scale(si,si);if(d.imagem)desenhaLado(d.imagem,t);else drawIcon(d.icone||(side<0?'x':'escudo'),230,t,side<0?'#f3d9d2':COL.creme,cor);g.restore();
        if(d.texto){const sz=fitSize(d.texto,800,390,84,34);g.save();g.globalAlpha=clamp(p*2);font(800,sz);spacing(-sz*.03);g.fillStyle=side<0?COL.creme:COL.ouro;g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=16;g.textAlign='center';g.textBaseline='middle';
          const yy=1090+(1-E.out(p))*40;g.fillText(d.texto,cx,yy);const tw=g.measureText(d.texto).width;g.restore();spacing(0);claim('lado'+i,'text',cx-tw/2,1090-sz*.55,tw,sz*1.1);
          if(d.riscar){const tr=tOr(d.t_risco,t0+.8);risco(t,tr,cx,tw,1090,Math.max(8,sz*.1))}}}
      g.restore();if(p>0)onda(t,t0,cx,790,40,300,cor,.6,6);
    });
  }
};
/* ---- FINAL: personagem no halo, saudação, chamada e "siga @meuconga" ---- */
CENAS.final={
  chao:(t,s)=>({fy:1250,h:1060}),
  draw(t,s){
    const e=E.out(prog(t,s.t0,s.t0+.7));raios(t,540,640,18,820,.2*e);
    figura(t,s,{x:540,y:1250,h:1060,dark:.15,aura:(.7+.4*pulse(t,6))*e,rim:1});
    const band=g.createLinearGradient(0,930,0,1330);band.addColorStop(0,'rgba(0,0,0,0)');band.addColorStop(.35,'rgba(0,0,0,.62)');band.addColorStop(1,'rgba(0,0,0,.75)');g.fillStyle=band;g.fillRect(0,930,W,H-930);
    const sau=(s.saudacao||[]).slice(0,2),ys=sau.length===2?[1058,1236]:[1160];
    sau.forEach((w,i)=>{const tw0=tOr(w.t,s.t0+.2+i*.6);const big=i===sau.length-1;const sz=fitSize(w.texto,800,880,big?170:118);
      bate(t,tw0,w.texto,540,ys[i],900,sz,{col:big?(COL.saudacao||COL.ouro):COL.creme,id:'saudacao'+i,glow:big?rgba(COL.luz1,.9):null});onda(t,tw0,540,640,60,700,COL.ouro,.9,10)});
    const tc=tOr(s.t_chamada,s.voFim+.2);const cp=prog(t,tc,tc+.5);
    if(cp>0&&s.chamada){g.save();g.translate(540,1440);g.scale(E.pop(cp),E.pop(cp));g.globalAlpha=clamp(cp*2);
      let linhas=[s.chamada],sz=fitSize(s.chamada,700,760,44,28);
      if(sz<38){const ws=s.chamada.split(' ');let best=null;for(let k=1;k<ws.length;k++){const a=ws.slice(0,k).join(' '),b=ws.slice(k).join(' ');const d=Math.abs(a.length-b.length);if(!best||d<best.d)best={a,b,d}}
        if(best){linhas=[best.a,best.b];sz=Math.min(fitSize(best.a,700,760,42,28),fitSize(best.b,700,760,42,28))}}
      font(700,sz);const tw=Math.max(...linhas.map(l=>g.measureText(l).width));const pw=Math.max(tw+90,520),ph=linhas.length>1?sz*2.9:130;
      rr(-pw/2,-ph/2,pw,ph,Math.min(ph/2,60));g.fillStyle=COL.ink;g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=36;g.shadowOffsetY=12;g.fill();g.shadowBlur=0;g.shadowOffsetY=0;
      g.save();g.clip();const shx=lerp(-pw,pw,prog(t,tc+.5,tc+1.3));const sg=g.createLinearGradient(shx-120,0,shx+120,0);sg.addColorStop(0,'rgba(255,255,255,0)');sg.addColorStop(.5,'rgba(255,255,255,.25)');sg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=sg;g.fillRect(-pw/2,-ph/2,pw,ph);g.restore();
      g.fillStyle=COL.lime;g.textAlign='center';g.textBaseline='middle';linhas.forEach((l,k)=>g.fillText(l,0,3+(k-(linhas.length-1)/2)*sz*1.25));claim('chamada','text',-pw/2,-ph/2,pw,ph);g.restore()}
    if(s.verso){const tv=s.t1-2.6,vp=prog(t,tv,tv+.6);if(vp>0){const vl=s.verso.split(' '),h2=Math.ceil(vl.length/2),l1=vl.slice(0,h2).join(' '),l2=vl.slice(h2).join(' ');
      g.save();g.globalAlpha=vp;font(800,58);g.fillStyle=COL.ouro;g.textAlign='center';g.textBaseline='middle';g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=24;
      const y1=1700,y2=1772;g.fillText(l1,540,y1);g.fillText(l2,540,y2);
      const tw=Math.max(g.measureText(l1).width,g.measureText(l2).width);claim('verso','text',540-tw/2,y1-40,tw,y2-y1+80);g.restore()}}
    const ap=prog(t,tc+.35,tc+.8);if(ap>0){g.save();g.globalAlpha=ap;font(800,56);g.fillStyle=COL.creme;g.textAlign='center';g.textBaseline='middle';const y=1590+Math.sin(t*3)*4;g.fillText('siga @meuconga',540,y);const tw=g.measureText('siga @meuconga').width;claim('siga','text',540-tw/2,y-34,tw,68);g.restore()}
  }
};
/* ============ RENDER(t) ============ */
const PUSH={abertura:.03,gancho:.08,entidade:.11,palavra:.05,icones:.04,lista:.03,lados:.03,final:.03};
function sceneAt(t){let i=0;while(i<SC.length-1&&t>=SC[i+1].t0)i++;return i}
function shake(t,s){let dx=0,dy=0;(s.batidas||[]).forEach(b=>{const p=t-b;if(p>=0&&p<.4){const k=Math.exp(-p*12)*16;dx+=noise1(t*40+b)*k;dy+=noise1(t*37+b*3)*k}});return [dx,dy]}
function render(t){
  if(AS.visual==='papel'){PAPEL.render(t);return}
  if(AS.visual==='barro'){BARRO.render(t);return}
  LAYOUT=[];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';
  const i=sceneAt(t),s=SC[i],C=CENAS[s.tipo]||CENAS.palavra;
  const pin=1-E.out(prog(t,s.t0,s.t0+.45)),pout=i<SC.length-1?E.in(prog(t,s.t1-.22,s.t1)):0;
  const k=(1+(s.empurrao!=null?s.empurrao:(PUSH[s.tipo]||.05))*E.sine(prog(t,s.t0,s.t1)))*(1+.07*pin)*(1+.05*pout);
  const [fx,fy]=s.foco||[540,820],[sx,sy]=shake(t,s);
  const chao=C.chao?C.chao(t,s):{fy:1760,h:1300};
  g.save();g.translate(fx+sx,fy+sy);g.scale(k,k);g.translate(-fx,-fy);
  if(s.cenario&&CENIMG[s.cenario])desenhaCenarioFundo(t,s);else palco(t,s,chao);drawFundoFigura(t,s);C.draw(t,s,chao);drawFiguras(t,s);
  g.restore();
  // brilho na troca de cena
  for(let j=1;j<SC.length;j++){const b=SC[j].t0;const f=bump(t,b-.1,b,b+.32);if(f>0){g.save();g.globalCompositeOperation='lighter';const rg=g.createRadialGradient(540,860,0,540,860,1200);
    rg.addColorStop(0,rgba(COL.ouro,.55*f));rg.addColorStop(1,rgba(COL.luz1,0));g.fillStyle=rg;g.fillRect(0,0,W,H);g.restore()}}
  CAP_Y=s.legenda_y||1415;
  if(s.tipo!=='final')drawCaptions(t);
  const tf=SC[SC.length-1].tipo==='final'?SC[SC.length-1].t0:1e9;drawHandle(t,1-sstep(tf-.35,tf,t));
  acabamento(t);
}
