import json,re
d=json.load(open('vo/words.json'))
VO_AT=[0.3,5.4,14.2,22.3,28.0,38.8,43.7,55.3]
HL={0:{'vagabundo':'strike','advogado':'lime'},
1:{'jurema':'gold','umbanda':'lime','terno':'gold','branco':'gold','chapéu':'gold','ginga':'gold'},
2:{'pesado':'red','gingando':'lime','leve':'gold'},
3:{'círculo':'gold','proteção':'lime'},
4:{'direita':'gold','esquerda':'red','casa':'lime'},
5:{'caminhos':'lime','demandas':'lime','injustiça':'lime'},
6:{'enganar':'strike','cintura':'gold','alegria':'lime'}}
SPLIT=["Malandro não é vagabundo. | Ele é o advogado dos pobres.",
"Zé Pilintra vem da Jurema, | no Nordeste. | Na Umbanda, | ganhou o jeito do malandro: | terno branco, | chapéu e ginga.",
"Na gira, | ele não chega pesado. | Chega gingando. | O ombro solta, | o passo fica leve.",
"É como se cada passo | riscasse no chão | um círculo de proteção | em volta de quem pede ajuda.",
"Em algumas casas, | ele trabalha na direita, | leve e brincalhão. | Em outras, na esquerda, | mais firme. | Quem ensina é a sua casa.",
"Ele abre caminhos, | quebra demandas | e defende quem sofre injustiça.",
"A malandragem dele | não é enganar ninguém. | É ter jogo de cintura | pra vencer a vida | sem perder a alegria."]
chunks=[]
for i,s in enumerate(d[:7]):
    toks=s['text'].split(); ws=s['words']; assert len(toks)==len(ws),(i,len(toks),len(ws))
    used=set(); ti=0
    for seg in SPLIT[i].split('|'):
        cur=[]
        for tok in seg.split():
            w=ws[ti]; assert tok==toks[ti],(tok,toks[ti]); ti+=1
            base=re.sub(r'[^\wÀ-ÿ]','',tok).lower()
            hl=HL[i].get(base) if base not in used else None
            if hl: used.add(base)
            cur.append({'w':tok,'t':round(VO_AT[i]+w['s'],3),'e':round(VO_AT[i]+w['s']+w['d'],3),'hl':hl})
        chunks.append({'scene':i,'words':cur})
    assert ti==len(toks)
for c in chunks: print(c['scene'],c['words'][0]['t'],c['words'][-1]['e'],len(' '.join(w['w'] for w in c['words'])),' '.join(w['w']+('*' if w['hl'] else '') for w in c['words']))
json.dump(chunks,open('caps.json','w'),ensure_ascii=False)
s7=[{'w':w['w'],'t':round(VO_AT[7]+w['s'],3),'e':round(VO_AT[7]+w['s']+w['d'],3)} for w in d[7]['words']]
print(s7); json.dump(s7,open('salve.json','w'),ensure_ascii=False)
