import asyncio, json, os, edge_tts
P=os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"vo")
os.makedirs(OUT,exist_ok=True)
lines=[
 "Malandro não é vagabundo. Ele é o advogado dos pobres.",
 "Zé Pilintra vem da Jurema, no Nordeste. Na Umbanda, ganhou o jeito do malandro: terno branco, chapéu e ginga.",
 "Na gira, ele não chega pesado. Chega gingando. O ombro solta, o passo fica leve.",
 "É como se cada passo riscasse no chão um círculo de proteção em volta de quem pede ajuda.",
 "Em algumas casas, ele trabalha na direita, leve e brincalhão. Em outras, na esquerda, mais firme. Quem ensina é a sua casa.",
 "Ele abre caminhos, quebra demandas e defende quem sofre injustiça.",
 "A malandragem dele não é enganar ninguém. É ter jogo de cintura pra vencer a vida sem perder a alegria.",
 "Salve a malandragem!",
]
async def one(i,t):
    c=edge_tts.Communicate(t,"pt-BR-AntonioNeural",rate="-6%",pitch="-8Hz",boundary="WordBoundary",proxy=P)
    words=[];
    with open(f"{OUT}/s{i}.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary":
                words.append({"w":ch["text"],"s":ch["offset"]/1e7,"d":ch["duration"]/1e7})
    return words
async def main():
    res=[]
    for i,t in enumerate(lines): res.append({"text":t,"words":await one(i,t)})
    json.dump(res,open(f"{OUT}/words.json","w"),ensure_ascii=False,indent=1)
asyncio.run(main())
