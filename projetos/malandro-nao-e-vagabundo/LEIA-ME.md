# Malandro não é vagabundo (60 s): em correção

Vídeo feito antes do molde, com código próprio. **Aprovado pelo dono do canal em 21/12/2026** (clipe C do médium, braço do Zé inteiro e música "Fundo Zé Pilintra" repetindo).

## O que falta corrigir

| Cena | Tempo | Problema | Correção |
|---|---|---|---|
| Gira | 13,8–22,2 s | O médium fica parado e duro enquanto a voz diz "chega gingando, o ombro solta". O chapéu parece colado. | Clipe C do Gemini: o médium, já de chapéu, solta o corpo. |
| Direita e esquerda | 27,6–38,4 s | O Zé fica parado por 10,8 s. A palavra "esquerda" sai em vermelho em cima do fundo vermelho e quase não se lê. | Clipe D (ou o clipe A do gingado) e legenda em cor clara. |
| Salve a malandragem | 51–57 s | Close do clipe do gingado ampliado demais: o rosto borra e o sorriso fica estranho. | Clipe B (Zé tirando o chapéu), com menos zoom. |
| Círculo (em dúvida) | 22,2–27,6 s | Os bonecos vistos de cima são desenhados e destoam das outras cenas. | Esperando a opinião do dono do canal. |

Os comandos e as imagens para o Gemini estão em `para_gemini/`.

## Como gerar de novo

```
python3 build.py                # monta index.html (código de src/ + assets/ + vo/)
node r_shots.js 4,18,34.5       # quadros soltos em shots/, para conferir
node r_render.js                # o vídeo em 3 pedaços (seg0..seg2.mp4), alguns minutos
node r_audio.js '' audio.wav    # o som
./finalize.sh audio.wav         # junta tudo em entregas/malandro-nao-e-vagabundo.mp4
```

Os tempos das cenas estão em `src/` (lista `SHOTS` e momentos `EV`). O roteiro e o plano de cada cena estão em `storyboard.md`.

## Encaixar os clipes novos do Gemini (cenas 5, 7 e 10)

1. Coloque o vídeo do Gemini nesta pasta e rode um destes comandos:
   - `python3 preparar_clipe.py video.mp4 C`: médium com chapéu (cena da gira)
   - `python3 preparar_clipe.py video.mp4 B`: Zé tirando o chapéu (cena do Salve)
   - `python3 preparar_clipe.py video.mp4 D`: Zé gingando e depois firme (cena direita/esquerda, opcional)

   Para usar só um trecho do vídeo, acrescente `--inicio 1.5 --fim 6`.
2. Rode `python3 build.py`. Ele inclui os clipes que existirem; uma cena sem clipe novo usa o clipe A.
3. Ajuste o tempo nos ajustes `C5` (src/scenes2.js), `D7` (src/scenes2.js) e `B10` (src/scenes3.js):
   - `ini`: o segundo do clipe em que a cena começa;
   - `vel`: a velocidade.
4. Gere o vídeo: `node r_render.js && node r_audio.js '' audio.wav && ./finalize.sh audio.wav`

Atenção: no fundo verde escuro (clipes B e D), o recorte ainda deixa meio transparentes as partes escuras do rosto. Corrija isso antes de usar esses clipes.
