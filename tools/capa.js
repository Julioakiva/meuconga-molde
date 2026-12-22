// Capa com título chamativo (1080x1920), a partir do campo "capa" da receita.
// Uso: node tools/capa.js receitas/<nome>.json saida.jpg [estilo]
// Sem o campo "capa" na receita, não faz nada (fica a capa tirada de um quadro do vídeo).
//
// Na receita:
//   "capa": {
//     "linhas": ["EXU É O", "~DIABO?~", "_TE ENGANARAM_"],   // 2 a 4 linhas curtas
//     "rodape": "Entenda em *30 segundos*",                 // opcional
//     "selo": "UMBANDA",                                    // opcional (padrão UMBANDA)
//     "personagem": "exu", "altura": 1180, "x": 540         // opcionais
//     "estilo": "sombra"                                    // opcional: padrao, sombra, colagem ou cordel (tools/capa-estilos.js)
//   }
// Marcações: #vermelho#  ~riscado~  _faixa verde_  *dourado*
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const RAIZ=path.resolve(__dirname,'..');
const [,,arqReceita,saida,estiloArg]=process.argv;
if(!arqReceita||!saida){console.log('Uso: node tools/capa.js receitas/<nome>.json saida.jpg');process.exit(1)}
const R=JSON.parse(fs.readFileSync(arqReceita,'utf8'));const C=R.capa;
if(!C){process.exit(0)}
if(!Array.isArray(C.linhas)||!C.linhas.length){console.log('ERRO: "capa" precisa de "linhas" (lista de frases curtas).');process.exit(1)}
const estilo=estiloArg||C.estilo||'padrao',ESTILOS=require('./capa-estilos');
if(estilo!=='padrao'&&!ESTILOS[estilo]){console.log(`ERRO: estilo de capa "${estilo}" não existe (use: padrao, ${Object.keys(ESTILOS).join(', ')}).`);process.exit(1)}
const pid=C.personagem||R.personagem;const pdir=path.join(RAIZ,'personagens',pid||'');
if(!pid||!fs.existsSync(path.join(pdir,'imagem.webp'))){console.log(`ERRO: personagem "${pid}" não encontrado em personagens/.`);process.exit(1)}
const info=JSON.parse(fs.readFileSync(path.join(pdir,'info.json'),'utf8'));
const P=Object.assign({fundo0:'#0c0303',fundo1:'#2c0806',fundo2:'#120303',luz1:'#ff3b1f',luz2:'#ffb347',ouro:'#ffc24d',vermelho:'#ff5a4a'},info.cores||{},R.cores||{});
const LIME='#c6f24e',INK='#0a3a26',CREME='#fff8ec';
const b64=f=>fs.readFileSync(f).toString('base64');
const fontes=[600,800].map(w=>`@font-face{font-family:Sora;font-weight:${w};src:url(data:font/woff2;base64,${b64(path.join(RAIZ,'fontes',`sora-latin-${w}-normal.woff2`))})}`).join('');
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const marca=s=>esc(s).replace(/_([^_]+)_/g,'<span class="faixa">$1</span>').replace(/~([^~]+)~/g,'<span class="risco">$1</span>')
  .replace(/#([^#]+)#/g,'<span class="verm">$1</span>').replace(/\*([^*]+)\*/g,'<span class="ouro">$1</span>');
const hex=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`};
const alt=C.altura||1180,cx=C.x||540;
const html=`<!DOCTYPE html><html><head><meta charset="utf-8"><style>${fontes}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:${P.fundo0};font-family:Sora}
.bg{position:absolute;inset:0;background:
 radial-gradient(720px 900px at ${cx/10.8}% 66%,${hex(P.luz1,.55)},transparent 70%),
 radial-gradient(900px 600px at 50% 8%,${hex(P.fundo1,.9)},transparent 70%),
 radial-gradient(600px 500px at 80% 40%,${hex(P.luz2,.12)},transparent 70%),
 linear-gradient(180deg,${P.fundo2} 0%,${P.fundo1} 55%,${P.fundo0} 100%)}
.anel{position:absolute;border-radius:50%;filter:blur(6px)}
.ponto{position:absolute;border-radius:50%;filter:blur(3px)}
.fig{position:absolute;bottom:-40px;height:${alt}px;left:${cx}px;transform:translateX(-50%);filter:drop-shadow(0 0 40px ${hex(P.luz1,.85)}) drop-shadow(0 0 90px ${hex(P.luz1,.5)})}
.grao{position:absolute;inset:0;opacity:.09;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.topo{position:absolute;left:0;right:0;top:0;height:940px;background:linear-gradient(180deg,${hex(P.fundo0,.92)} 0%,${hex(P.fundo0,.65)} 62%,${hex(P.fundo0,0)} 100%)}
.base{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,${hex(P.fundo0,.96)} 12%,${hex(P.fundo0,0)})}
.selo{position:absolute;top:300px;left:50%;transform:translateX(-50%);font:600 30px Sora;color:${CREME};background:rgba(0,0,0,.45);border:1.5px solid ${hex(LIME,.4)};padding:12px 30px;border-radius:40px;letter-spacing:2px;white-space:nowrap}
.selo b{color:${LIME}}
.titulo{position:absolute;top:388px;left:0;right:0;text-align:center;color:#fff;font-weight:800;line-height:1;letter-spacing:-2px;text-shadow:0 6px 30px rgba(0,0,0,.85)}
.ln{white-space:nowrap;display:block;margin-top:.06em}
.verm{color:${P.vermelho};text-shadow:0 0 40px ${hex(P.vermelho,.8)},0 6px 30px rgba(0,0,0,.8)}
.ouro{color:${P.ouro}}
.risco{position:relative;display:inline-block}
.risco::after{content:'';position:absolute;left:-5%;right:-5%;top:50%;height:.12em;margin-top:-.06em;background:#ff2f1f;border-radius:.06em;transform:rotate(-5deg);box-shadow:0 0 30px rgba(255,40,20,.85)}
.faixa{display:inline-block;background:${LIME};color:${INK};padding:.02em .18em .08em;border-radius:.14em;text-shadow:none;transform:rotate(-2deg);margin-top:.12em;box-shadow:0 0 50px ${hex(LIME,.45)}}
.rodape{position:absolute;bottom:300px;left:40px;right:40px;text-align:center;font:600 46px Sora;color:#ffe9b0;text-shadow:0 4px 20px #000}
.rodape .ouro{font-weight:800}
</style></head><body>
<div class="bg"></div>
<div class="anel" style="left:${cx-330}px;top:900px;width:660px;height:660px;border:6px solid ${hex(P.luz1,.35)}"></div>
<div class="anel" style="left:${cx-440}px;top:790px;width:880px;height:880px;border:3px solid ${hex(P.luz2,.18)}"></div>
<div class="ponto" style="left:890px;top:930px;width:26px;height:26px;background:${P.ouro};box-shadow:0 0 40px ${P.ouro}"></div>
<div class="ponto" style="left:150px;top:1100px;width:18px;height:18px;background:${P.luz2};box-shadow:0 0 30px ${P.luz2}"></div>
<div class="ponto" style="left:960px;top:1320px;width:14px;height:14px;background:${P.luz1};box-shadow:0 0 30px ${P.luz1}"></div>
<img class="fig" src="data:image/webp;base64,${b64(path.join(pdir,'imagem.webp'))}">
<div class="topo"></div><div class="base"></div><div class="grao"></div>
<div class="selo">${esc(C.selo||'UMBANDA')} · <b>@meuconga</b></div>
<div class="titulo">${C.linhas.map(l=>`<span class="ln">${marca(l)}</span>`).join('')}</div>
${C.rodape?`<div class="rodape">${marca(C.rodape)}</div>`:''}
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
if(estilo!=='padrao'){let pg;try{pg=ESTILOS[estilo]({C,R})}catch(e){console.log('ERRO: '+e.message);process.exit(1)}
  await p.setContent(pg);await p.waitForFunction(()=>window.PRONTO===true,null,{timeout:60000});const er=await p.evaluate(()=>window.ERRO);if(er){console.log('ERRO na capa: '+er);process.exit(1)}
  await p.waitForTimeout(150);await p.screenshot({path:saida,type:'jpeg',quality:93});await b.close();console.log(`   capa (${estilo}): ${saida}`);return}
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
// cada linha no maior tamanho que cabe na largura (no máximo 140 px; a faixa verde até 112 px e 900 px de largura)
const fim=await p.evaluate(()=>{document.querySelectorAll('.ln').forEach(el=>{const fx=!!el.querySelector('.faixa'),max=fx?112:140,lw=fx?900:980;el.style.fontSize=max+'px';
  const w=el.scrollWidth;if(w>lw)el.style.fontSize=Math.floor(max*lw/w)+'px'});
  const t=document.querySelector('.titulo').getBoundingClientRect();return Math.round(t.bottom)});
if(fim>900)console.log(`   atenção: o título desce até y=${fim}; use frases mais curtas para não cobrir o rosto.`);
await p.waitForTimeout(150);await p.screenshot({path:saida,type:'jpeg',quality:92});await b.close();
console.log('   capa: '+saida)})();
