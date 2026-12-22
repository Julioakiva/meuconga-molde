/* ============ carregamento, prévia e gravação no navegador ============ */
function loadImg(src){return new Promise((res,rej)=>{const i=new Image();i.onload=()=>res(i);i.onerror=rej;i.src=src})}
async function init(){
  if(AS.visual==='papel'){await PAPEL.init();render(0);return}
  if(AS.visual==='barro'){await BARRO.init();render(0);return}
  await Promise.all([document.fonts.load('600 70px Sora'),document.fonts.load('800 70px Sora'),document.fonts.load('700 40px Sora')]);
  SP.fb=mk(W,H);SP.rimF=mk(W,H);SP.au1=mk(W/4+48,H/4+48);SP.au2=mk(W/4+48,H/4+48);SP.lightC=mk(W,H);
  SP.grain=makeGrain();SP.dot1=dotSprite(COL.luz1);SP.dot2=dotSprite(COL.luz2);SP.dotOuro=dotSprite(COL.ouro);SP.dotWarm=dotSprite('#ffe2a0',256,.15);
  SP.ring1=ringSprite(COL.luz1);SP.ring2=ringSprite(COL.luz2);
  if(AS.palco==='lapa'){SP.pave=mips(makePave(TILE,14,'wave',1));SP.bk=makeBackdrop()}
  await loadChars();await loadFiguras();await loadCenarios();
  render(0);
}
window.renderFrame=t=>render(t);
window.FPS=FPS;window.FRAMES=Math.round(DUR*FPS);window.draw=f=>render(f/FPS);
Object.defineProperty(window,'LAYOUT',{get:()=>LAYOUT});
window.exportAudio=async(mode)=>{const oac=new OfflineAudioContext(2,Math.ceil(48000*DUR),48000);const vo=await decodeVO(oac);buildAudio(oac,oac.destination,0,vo,mode);const ab=await oac.startRendering();return wavB64(ab)};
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
    const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=(AS.slug||'video')+'.'+(isMp4?'mp4':'webm');document.body.appendChild(a);a.click();
    $('status').textContent=isMp4?'Pronto! O MP4 foi baixado.':'Pronto! Seu navegador só gravou em WEBM (atualize o Chrome para gerar MP4).';
  } else $('status').textContent='Prévia terminada.';
  ac.close();busy=false;$('play').disabled=$('rec').disabled=false;
}
$('play').onclick=()=>run(false);$('rec').onclick=()=>run(true);
if(location.search.includes('render'))document.body.classList.add('render');
init().then(()=>{window.READY=true;$('status').textContent='Pronto. Clique em “Baixar MP4”.'}).catch(e=>{$('status').textContent='Erro: '+e;console.error(e)});
