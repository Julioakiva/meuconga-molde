/* ============ texturas, carregamento, prévia e gravação ============ */
function makeBricks(){
  const c=mk(W,H),x=c.getContext('2d');x.fillStyle='#120b09';x.fillRect(0,0,W,H);
  const bh=58,bw=168;for(let r=0;r*bh<H+bh;r++){const off=(r%2)*bw/2;for(let i=-1;i*bw<W+bw;i++){const k=r*31+i;const v=hash(k*1.9);
    x.fillStyle=`rgb(${58+v*34|0},${26+v*14|0},${20+v*10|0})`;x.fillRect(i*bw+off+4,r*bh+4,bw-8,bh-8);
    x.fillStyle=`rgba(0,0,0,${.15+hash(k*3.3)*.25})`;x.fillRect(i*bw+off+4,r*bh+bh*.55,bw-8,bh*.45-4)}}
  const id=x.getImageData(0,0,W,H),d=id.data;for(let i=0;i<d.length;i+=4){const n=(hash(i*.731)-.5)*22;d[i]+=n;d[i+1]+=n;d[i+2]+=n}x.putImageData(id,0,0);
  const vg=x.createRadialGradient(540,760,150,540,860,1150);vg.addColorStop(0,'rgba(0,0,0,.25)');vg.addColorStop(1,'rgba(0,0,0,.88)');x.fillStyle=vg;x.fillRect(0,0,W,H);
  return c;
}
function makeStraw(){
  const c=mk(W,H),x=c.getContext('2d');x.fillStyle=COL.straw;x.fillRect(0,0,W,H);
  x.lineWidth=3;for(let i=-H;i<W+H;i+=9){x.strokeStyle=`rgba(150,115,60,${.06+hash(i*.7)*.06})`;x.beginPath();x.moveTo(i,0);x.lineTo(i+H*.6,H);x.stroke();
    x.strokeStyle=`rgba(255,250,235,${.05+hash(i*1.3)*.08})`;x.beginPath();x.moveTo(i+4,0);x.lineTo(i+4-H*.6,H);x.stroke()}
  const rg=x.createRadialGradient(540,800,100,540,900,1300);rg.addColorStop(0,'rgba(255,250,235,.35)');rg.addColorStop(1,'rgba(120,90,40,.28)');x.fillStyle=rg;x.fillRect(0,0,W,H);
  return c;
}
async function loadClip(src){
  const v=document.createElement('video');v.muted=true;v.playsInline=true;v.preload='auto';v.src=src;
  await new Promise((r,j)=>{v.onloadeddata=r;v.onerror=j});
  const n=Math.floor(v.duration*24);const fr=[];
  for(let i=0;i<n;i++){v.currentTime=(i+.5)/24;await new Promise(r=>v.onseeked=r);fr.push(await createImageBitmap(v))}
  return fr;
}
const IMG={};
function loadImg(src){return new Promise((res,rej)=>{const i=new Image();i.onload=()=>res(i);i.onerror=rej;i.src=src})}
async function init(){
  await Promise.all([document.fonts.load('600 70px Sora'),document.fonts.load('800 70px Sora'),document.fonts.load('700 40px Sora')]);
  IMG.ze=await loadImg(AS.ze);IMG.hat=await loadImg(AS.hat);IMG.medium=await loadImg(AS.medium);
  SP.pave=mips(makePave(TILE,14,'wave',1));SP.paveCream=mips(makePave(512,14,'cream',2));
  SP.bk=makeBackdrop();SP.lightC=mk(W,H);SP.fb=mk(W,H);SP.rimF=mk(W,H);
  SP.foot=makeFoot();SP.dotAmber=dotSprite('#ff9a3a');SP.dotWarm=dotSprite('#ffe2a0',256,.15);SP.dotGold=dotSprite('#ffc65a');
  SP.grain=makeGrain();SP.brick=makeBricks();SP.straw=makeStraw();SP.medOcc=occupancy(IMG.medium);
  // contorno do Brasil (Natural Earth, domínio público) começando no ponto mais perto do Nordeste
  BR=AS.brazil.pts;let bi=0,bd=1e9;BR.forEach((p,i)=>{const d=Math.hypot(p[0]-MAPC.ne[0],p[1]-MAPC.ne[1]);if(d<bd){bd=d;bi=i}});BR.startIdx=bi;
  for(const k of ['clipA','clipB','clipC','clipD'])if(!LITE&&AS[k])SP[k]=await loadClip(AS[k]);
  render(0);
}
window.renderFrame=t=>render(t);
window.FPS=FPS;window.FRAMES=DUR*FPS;window.draw=f=>render(f/FPS);
window.exportAudio=async(mode)=>{const oac=new OfflineAudioContext(2,48000*DUR,48000);let vo=await decodeVO(oac);if(mode==='music')vo=[];buildAudio(oac,oac.destination,0,vo,mode);const ab=await oac.startRendering();return wavB64(ab)};
const $=id=>document.getElementById(id);
function pickMime(){const c=['video/mp4;codecs=avc1.640028,mp4a.40.2','video/mp4;codecs=avc1.4d002a,mp4a.40.2','video/mp4;codecs=avc1,mp4a','video/mp4','video/webm;codecs=vp9,opus','video/webm'];for(const m of c){if(window.MediaRecorder&&MediaRecorder.isTypeSupported(m))return m}return ''}
let busy=false;
async function run(record){
  if(busy)return;busy=true;$('play').disabled=$('rec').disabled=true;
  const ac=new AudioContext({sampleRate:48000});const out=ac.createGain();out.connect(ac.destination);
  let dest=null,rec=null,chunks=[],mime='';
  if(record){dest=ac.createMediaStreamDestination();out.connect(dest)}
  $('status').textContent='Preparando o som…';
  const vo=await decodeVO(ac);const T0=ac.currentTime+.8;buildAudio(ac,out,T0,vo);
  if(record){
    mime=pickMime();const vs=cv.captureStream(FPS);const ms=new MediaStream([...vs.getVideoTracks(),...dest.stream.getAudioTracks()]);
    rec=new MediaRecorder(ms,{mimeType:mime||undefined,videoBitsPerSecond:16000000,audioBitsPerSecond:256000});
    rec.ondataavailable=e=>{if(e.data.size)chunks.push(e.data)};rec.start(500);
    $('status').textContent='Gravando… deixe esta aba aberta até terminar.';
  } else $('status').textContent='Tocando prévia…';
  await new Promise(res=>{function loop(){const t=ac.currentTime-T0;render(clamp(t,0,DUR-.001));$('bar').firstChild.style.width=(clamp(t/DUR)*100)+'%';if(t<DUR+.15)requestAnimationFrame(loop);else res()}loop()});
  if(record){
    await new Promise(r=>{rec.onstop=r;rec.stop()});
    const isMp4=(mime||'').includes('mp4');const blob=new Blob(chunks,{type:isMp4?'video/mp4':'video/webm'});
    const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='malandro-nao-e-vagabundo.'+(isMp4?'mp4':'webm');document.body.appendChild(a);a.click();
    $('status').textContent=isMp4?'Pronto! O MP4 foi baixado.':'Pronto! Seu navegador só gravou em WEBM (atualize o Chrome para gerar MP4).';
  } else $('status').textContent='Prévia terminada.';
  ac.close();busy=false;$('play').disabled=$('rec').disabled=false;
}
$('play').onclick=()=>run(false);$('rec').onclick=()=>run(true);
if(location.search.includes('render'))document.body.classList.add('render');
init().then(()=>{window.READY=true;$('status').textContent='Pronto. Clique em “Baixar MP4”.'}).catch(e=>{$('status').textContent='Erro: '+e;console.error(e)});
