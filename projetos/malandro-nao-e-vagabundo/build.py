import base64,json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
t=open('template.html').read()
F='../../fontes'
fonts=''.join(f"@font-face{{font-family:Sora;font-weight:{w};src:url(data:font/woff2;base64,{B(f'{F}/sora-latin-{w}-normal.woff2')}) format('woff2')}}\n" for w in (400,600,700,800))
br=json.load(open('assets/brazil.json'))
assets={'ze':'data:image/webp;base64,'+B('assets/ze.webp'),'hat':'data:image/png;base64,'+B('assets/ze_hat.png'),'medium':'data:image/webp;base64,'+B('assets/medium.webp'),
 'vo':['data:audio/mpeg;base64,'+B(f'vo/s{i}.mp3') for i in range(8)],'clipA':'data:video/webm;base64,'+B('clipA.webm'),
 'brazil':br,'voAt':[0.3,5.4,14.2,22.3,28.0,38.8,43.7,55.3],'caps':json.load(open('caps.json')),'salve':json.load(open('salve.json'))}
# clipes novos do Gemini (preparar_clipe.py): entram só se existirem
for L in 'BCD':
    if os.path.exists(f'clip{L}.webm'):
        assets[f'clip{L}']='data:video/webm;base64,'+B(f'clip{L}.webm')
        assets.setdefault('clipRects',{})[f'clip{L}']=json.load(open(f'clip{L}.json'))['rect']
        print(f'clipe {L} incluído')
code='\n'.join(open(f'src/{f}.js').read() for f in ['lib','world','scenes1','scenes2','scenes3','sound','ui'])
t=t.replace('/*__FONTS__*/',fonts).replace('/*__ASSETS__*/','window.ASSETS='+json.dumps(assets,ensure_ascii=False)+';').replace('/*__CODE__*/',code)
open('index.html','w').write(t); print(len(t)//1024,'KB')
