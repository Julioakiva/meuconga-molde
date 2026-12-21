const {chromium}=require('playwright');const {spawn}=require('child_process');
const N=1800,WK=3;
(async()=>{const b=await chromium.launch();
await Promise.all(Array.from({length:WK},async(_,w)=>{
  const a=Math.floor(N*w/WK),z=Math.floor(N*(w+1)/WK);
  const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+__dirname+'/index.html?render');await p.waitForFunction('window.READY',null,{timeout:900000});
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','19','-pix_fmt','yuv420p','-r','30',`seg${w}.mp4`]);
  for(let f=a;f<z;f++){const d=await p.evaluate(t=>{renderFrame(t);return document.getElementById('c').toDataURL('image/jpeg',.95)},f/30);
    if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
    if(f%150===0)console.log('w',w,'frame',f)}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}));
await b.close()})();
