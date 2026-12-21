# Malandro não é vagabundo (60 s): em correção

Vídeo feito antes do molde, com código próprio. **Ainda não foi aprovado pelo dono do canal.**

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
