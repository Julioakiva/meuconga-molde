# Molde de vídeos do @meuconga

Gera um vídeo vertical (1080×1920) com narração, legenda palavra por palavra, trilha e efeitos a partir de uma **receita** curta. Um comando faz tudo.

## Fazer um vídeo

1. Copie uma receita de `receitas/` e troque o texto (veja "A receita" abaixo).
2. Rode a prévia (cerca de 1 minuto) e olhe `entregas/<nome>/quadros.jpg`:
   ```
   ./fazer.sh receitas/<nome>.json --previa
   ```
3. Se estiver bom, gere o vídeo:
   ```
   ./fazer.sh receitas/<nome>.json
   ```
4. Tudo fica em `entregas/<nome>/`:
   - `<nome>.mp4`: o vídeo para postar
   - `<nome>.html`: a página com o botão "Baixar MP4"
   - `capa.jpg`: a capa com título (se a receita tiver o campo `capa`; senão, um quadro do vídeo)
   - `quadros.jpg`: a folha de conferência

A narração fica guardada: se você só mudar o visual, ela não é gerada de novo.

## Capa

Com o campo `capa` na receita, a capa com título chamativo sai junto com o vídeo:
```json
"capa": {"linhas": ["EXU É O", "~DIABO?~", "_TE ENGANARAM_"], "rodape": "Entenda em *30 segundos*"}
```
Use de 2 a 4 linhas curtas. Marcações: `#vermelho#`, `~riscado~`, `_faixa verde_`, `*dourado*`. Opcionais: `selo` (padrão `UMBANDA`), `personagem`, `altura` e `x` da figura.

A capa tem quatro estilos. Escolha com `"estilo"` dentro de `capa` e varie de um vídeo para o outro, para o perfil não ficar todo igual:

- `padrao`: título no alto, faixa verde e personagem no meio
- `sombra`: cena de cinema; a pessoa está parada no cenário e a sombra dela é a da entidade
- `colagem`: retrato de jornal, com a boca da entidade colada por cima (precisa do campo `rosto` no `info.json` dos personagens)
- `cordel`: folheto de cordel, com a entidade em xilogravura

Em `sombra` e `colagem`, `"pessoa"` escolhe o personagem humano (padrão: `rapaz`); em `sombra`, `"cenario"` escolhe o fundo (padrão: `salao`). Personagens muito escuros, como o Exu, ainda não ficam bons em `sombra` e `cordel`.

Para testar um estilo sem mexer na receita: `node tools/capa.js receitas/<nome>.json teste.jpg cordel`

Para gerar só a capa (2 segundos, sem narração):
```
./fazer.sh receitas/<nome>.json --capa
```
O título fica no meio da imagem, dentro do recorte 3:4 que o TikTok e o Instagram mostram no perfil.

## A receita

```json
{
  "titulo": "Exu não é o diabo",
  "personagem": "exu",
  "palco": "terreiro",
  "musica": "atabaque",
  "voz": {"velocidade": "-6%", "tom": "-8Hz"},
  "cenas": [ ... de 4 a 7 cenas ... ]
}
```

- **personagem**: `exu`, `ze`, `medium` ou `parceria` (médium e Exu juntos). Para cadastrar outro, veja "Personagens novos".
- **palco**: `terreiro` (fundo escuro com luzes na cor do personagem) ou `lapa` (calçada e Arcos da Lapa à noite).
- **musica**: `atabaque` (toque de gira), `samba` (cavaquinho e percussão) ou `nenhuma`.
- **voz**: a velocidade e o tom da narração. Pode deixar como está.

### Como escrever a fala de cada cena

- Cada cena tem **uma frase de narração** em `"fala"`.
- `|` separa os pedaços da legenda: `"Na Umbanda, | Exu é *guardião*."`
- Destaques na legenda:
  - `*palavra*` fica dourada
  - `_palavra_` ganha o marcador verde
  - `~palavra~` aparece riscada
  - `#palavra#` fica vermelha
- Para destacar duas palavras juntas: `_abre caminhos._`

### Cardápio de cenas

| tipo | o que mostra | campos extras |
|---|---|---|
| `gancho` | o personagem surge do escuro e uma palavra grande bate na tela (pode ser riscada) | `palavra`, `riscar` |
| `entidade` | o personagem grande, iluminado, com até 3 rótulos | `clipe`, `rotulos` |
| `palavra` | até 4 palavras gigantes em sequência (pode riscar uma e trocar por outra) | `palavras` |
| `icones` | até 3 ícones em neon que acendem quando são falados | `itens` |
| `lista` | título e até 4 itens numerados | `titulo`, `itens` |
| `lados` | dois lados (ex.: "o que dizem" x "na Umbanda") | `esq`, `dir` |
| `final` | personagem no halo, saudação, chamada e "siga @meuconga" (fica 2,5 s parado) | `saudacao`, `chamada` |

O campo `"quando"` diz em qual palavra falada a coisa aparece (ex.: `"quando": "guardião"`).

Ícones disponíveis: `caminho`, `escudo`, `fogo`, `balanca`, `corrente`, `vela`, `coracao`, `chave`, `porta`, `folha`, `olho`, `estrela`, `casa`, `atabaque`, `raio`, `gira`, `x`, `check`, `maos`.

Exemplo completo: `receitas/exu-nao-e-o-diabo.json`.

## Personagens novos

Imagem do personagem com fundo transparente, verde ou magenta:
```
python3 tools/personagem.py novo pombagira pombagira.png --nome "Pombagira" --cores roxo
```
Clipe com movimento (vídeo do Gemini com fundo verde ou magenta):
```
python3 tools/personagem.py clipe pombagira chegando video_do_gemini.mp4
```
Depois, na receita: `"personagem": "pombagira"` e, na cena, `"clipe": "chegando"`.

Cores prontas: `vermelho`, `noite`, `verde`, `azul`, `dourado`, `roxo`, `branco`. Elas ficam em `personagens/<id>/info.json` e podem ser trocadas lá.

## O que precisa estar instalado

Python 3 com `edge-tts`, `numpy` e `pillow`, Node 18+ com Playwright e Chromium, e ffmpeg. A narração usa a internet (voz pt-BR-AntonioNeural da Microsoft).

## Projetos antigos

`projetos/` guarda vídeos feitos antes do molde, com o código próprio de cada um (veja o LEIA-ME de cada pasta).

## Créditos e licenças

- Fonte Sora (pasta `fontes/`): © The Sora Project Authors, licença SIL Open Font License 1.1. O texto está em `fontes/OFL.txt`.
- `tools/layout-check.mjs`: adaptado de [motion-skills](https://github.com/iart-ai/motion-skills), © 2026 iart.ai, licença MIT. O aviso da licença está no começo do arquivo.
- Contorno do Brasil (`engine/brasil.json`): Natural Earth, domínio público.

## Abertura com áudio (opcional)

Para abrir o vídeo com um áudio seu (vinheta, ponto, saudação) antes da narração, coloque o arquivo na pasta `audios/` e acrescente isto na receita. A pasta `audios/` não vai para o GitHub.

```json
"abertura": {"audio": "audios/abertura-exu.mp3", "titulo": ["EXU É O", "DIABO?"], "clipe": "chegando", "clipe_vel": 0.5}
```

- A narração começa quando o áudio acaba. A música do molde entra junto com a narração.
- `titulo`: até 2 linhas grandes na tela durante a abertura. A última linha é a maior.
- `max_segundos`: corta o áudio nesse tempo, abaixando o volume no fim.
- `segurar_final` (no começo da receita): quantos segundos a tela final fica parada. Use para fechar em 60 s.
- Atenção: se o áudio for música ou de outro criador, o TikTok pode silenciar o vídeo.

## Visual de papel recortado (`"visual": "papel"`)

Colagem animada quadro a quadro, sem luz verde nem raios, e sem precisar de vídeo do Gemini. Exemplo completo: `receitas/antes-de-dormir.json`.

- Cada cena tem `"tipo": "papel"`, a `"cena"` (o desenho, em `engine/papel-cenas.js`) e a `"fala"`. As letras e os objetos batem na mesa no momento em que a voz diz a palavra.
- `"legenda_fora"`: pedaços da fala (separados por `|`) que já aparecem escritos na cena e não precisam de legenda. Use `"tudo"` ou a lista de posições, como `[1, 4]`.
- `"respiro"`: segundos de pausa depois da fala (padrão 0.35).
- `"imagens"`: figuras usadas, da pasta `recortes/` (fundo transparente).
- Cenas novas entram em `engine/papel-cenas.js`, usando as peças de `engine/papel.js` (papel, foto, letras, tira, mão, atabaque, celular, vela, casa...).

## Visual de massinha (`"visual": "barro"`)

Cenários de massa de modelar desenhados por código, com o **elenco próprio do canal** atuando dentro deles. Um plano novo a cada 3 a 4 segundos, sempre fazendo o que a frase diz. Exemplos: `receitas/virada-ultimo-minuto.json`, `receitas/ze-comanda.json`, `receitas/vela-apagou.json` e `receitas/kao-kabecile.json`.

- `"pacote"`: qual conjunto de cenas usar (`virada`, `comanda`, `vela` ou `kao`). Cada pacote é um arquivo `engine/barro-<nome>.js` com cores, luz e planos próprios, para um vídeo não ficar igual ao outro.
- `"fontes"`: a letra dos títulos, da pasta `fontes/` (`lilita-one`, `bowlby-one`, `titan-one` ou `chango`).
- `"ate"` numa cena: segundo exato em que ela termina. A Virada usa `60` para o portão abrir na meia-noite.
- `./fazer.sh receitas/<nome>.json --previa` monta a **folha de cenas**: uma imagem parada por plano, com o segundo e a frase falada. É ela que se aprova antes de gerar o vídeo.
- Para ver só alguns planos: `node tools/folha.js trabalho/<nome>/index.html teste.jpg --so 3,7`.
- A massa fica em `engine/barro.js`; os objetos (portão, cadeado, vela, terreiro, casa...) em `engine/barro-coisas.js`; os personagens, na pasta `elenco/`.

### Elenco do canal (`elenco/`)

Personagens 3D nossos, sempre os mesmos de um vídeo para o outro: Exu, Seu Zé, o preto velho, a mãe de santo, o dirigente, a moça da Virada, a dona da vela, o rapaz da comanda, a avó e os coadjuvantes. Eles respiram, piscam, dobram joelho e cotovelo, andam de verdade e o pano balança com o corpo. O movimento é contínuo, a 30 quadros por segundo.

- Ver todo mundo numa imagem: `node tools/elenco.js folha.jpg`.
- Dentro de um plano, cada personagem recebe uma lista de ações com o segundo em que começam e quanto duram:

  ```js
  ato(p,'e4',{n:'dona',x:540,y:1424,e:.80,faz:[
    [0,  ['recua',{cara:'medo'}]],          // começa assustada
    [.8, ['peito1',{cara:'fechado'}],.55],  // aos 0,8 s leva a mão ao peito
    [2.0,['aponta',{cara:'sorri'}],.4]]});
  ```

  `n` é o personagem, `x` e `y` são o ponto dos pés, `e` é o tamanho. Os nomes ficam em `elenco/src/elenco.js`; os gestos e as caras, em `elenco/src/vida.js`; os objetos de mão (chave, vela, comanda, bengala, bandeja...), em `elenco/src/coisas3d.js`.
- Mais de um personagem na mesma lista: um pode tocar o outro (mão no ombro, aperto de mão).
- Mexeu em `elenco/src/`? Rode `./elenco/construir.sh` e monte de novo a página do vídeo.

### Sons, capa e conserto rápido

- Cada movimento tem o seu som, feito por código (sem arquivo e sem direito autoral). Os tipos ficam em `engine/barro-som.js`: cadeado, corrente, chave, passo, arrasto, respiração, portão, fogos, palmas, vento, ventilador, fósforo, chama que acende e apaga, cera, trovão, batida do coração...
- No pacote, `sons(P)` lista o que toca: `[segundo,'tipo',volume]`. Use os mesmos tempos do movimento (`fala(...)`, começo da cena), para som e imagem não se separarem.
- `trilha` diz como o atabaque toca em cada trecho. Ex.: `[[0,'pulso'],[6,'toque'],[52,'conta',1.1],[58,'rufo',1.35],[60,'festa']]` = coração, toque, contagem que cresce, rufo e festa.
- No samba os trechos são outros: `leve` (só surdo e tamborim), `cheio`, `doce` (cavaquinho, baixo e chocalho, para parte de sentimento), `nada` (silêncio, para destacar um som) e `festa` (com palmas). `trilha` também pode ser uma função, `P=>[[P[7].t0,'doce'],…]`, para seguir os cortes das cenas.
- Na `trilha`, não comece o modo `toque` no segundo 0 (o tambor cairia antes do começo e o som não sai): use `[0,'nada'],[.15,'toque']`.
- Ao prender um título numa palavra com `fala(cena,'palavra')`, evite palavras curtas como "é": o acento é ignorado e ele acha o primeiro "e" da frase, então o título entra cedo demais. Prenda numa palavra maior.
- O pacote `kao` tem peças que servem em outros vídeos: `pedreira`, `oxe` (machado de dois lados), `balanca` com gente em cima dos pratos, `coroa`, `fogueira`, `mapa` da África, `balao` de fala, `folhinha` da semana e `espelho`.
- Barra do topo (1, 2, 3...): prenda a troca ao número da cena (como `PASSO` em `barro-vela.js`), não à fala. A fala vira um pouco antes do corte e a barra piscaria na cena errada.
- Antes de gravar o vídeo inteiro, desenhe quadros soltos de todas as cenas e conserte tudo de uma vez: gravar leva minutos, um quadro leva um segundo.
- Câmera por cena: `zoom:[1,1.05]` aproxima devagar. Para abrir ou fechar numa palavra, use `cam:(v,p)=>tamanho`, com `v` em segundos dentro da cena (exemplo na cena 4 de `barro-vela.js`) e o maior valor em `zoom`.
- Na tela de publicar, o TikTok mostra só o meio da capa: da altura 305 até a 1612. Deixe o título inteiro, com acento, entre 340 e 1570, senão ele aparece cortado.
- `capa` no pacote é uma cena só para a capa. Para ver: `node tools/folha.js trabalho/<nome>/index.html --capa capa.jpg`. Com `sombra:{ft,fb,fv}` dentro dela dá para clarear o topo, o pé e as bordas só na capa.
- Mudou uma cena só? Refaça apenas ela: `node tools/render.js trabalho/<nome>/index.html trabalho/<nome>/video.mp4 4 --cenas 5` e depois `./fazer.sh receitas/<nome>.json --som`.
- Versão sem o atabaque (só voz e efeitos), para pôr um toque do TikTok por cima: `node tools/audio.js trabalho/<nome>/index.html saida.wav semtrilha`.

### Conferir antes de postar

`./conferir.sh <nome>` confere um vídeo de massinha já gravado em cerca de meio minuto: voz contra o fundo em cada cena, sons encobertos, quadros parados, saltos na imagem e texto em cima de texto. As folhas com 2 quadros por segundo ficam em `trabalho/<nome>/conferir/`.

- Som: `sobra` é quanto a voz passa do fundo. Abaixo de 5, abaixe o efeito daquela cena. Cena curta com um efeito forte de propósito (como a chama apagando) pode ficar perto de zero, se a palavra já tiver terminado.
- Saltos: a troca da palavra na legenda aparece na lista e é normal. Só preocupa se o desenho pular.
- Quadros soltos, antes de gravar: `node tools/conferir/quadros.cjs trabalho/<nome>/index.html quadros.jpg "2:.1,.6;3:.4"` (cena 2 aos 0,1 e 0,6 s; cena 3 aos 0,4 s).

## Música em arquivo

Coloque o mp3 em `audios/` (essa pasta não vai para o GitHub) e aponte na receita: `"trilha_arquivo": "audios/nome.mp3"`, com um destes:

- `"trilha_cena": 9`: a música entra no começo da cena 9 e fica até o fim. O atabaque do molde para quando ela entra.
- `"trilha_fim": 55.2`: o segundo 55.2 da música cai no último quadro.

A música abaixa sozinha quando a voz fala. `"trilha_ganho"` muda o volume (padrão 0.6).

## A regra do primeiro segundo

Nos dois primeiros vídeos medidos, a maior perda de público foi em 0:01. Por isso, todo vídeo abre com:

1. o primeiro quadro claro e com o título escrito (o TikTok pode usar esse quadro como capa);
2. alguma coisa se mexendo antes de 0,5 s;
3. a frase mais forte primeiro, sem "essa é a história de...".

Para colocar uma abertura de uns 4 s na frente de um vídeo pronto, a partir da capa no estilo `sombra`: `node tools/abertura-sombra.js receitas/<nome>.json trabalho/<pasta> "SAIU DA BOCA|DESSE RAPAZ"`. A pasta precisa ter `voz.mp3` e `voz.json` com os tempos das palavras.

## Vídeo de ponto (só música, sem narração)

Visual `baralho`: cada parte da letra é uma carta que vira na batida.

1. Coloque o mp3 e a letra (um verso por linha) em `audios/` (essa pasta não vai para o GitHub).
2. `python3 tools/ouvir.py audios/ponto.mp3 audios/ponto.txt --ate 33.5` acha o segundo de cada palavra e as batidas.
3. `node tools/ponto.js receitas/<nome>.json --folha 0,5,10` mostra as cenas paradas, sem gerar vídeo.
4. `node tools/ponto.js receitas/<nome>.json` gera o vídeo com música, a versão sem som e a capa.

Música inteira, com refrão que se repete:

- `python3 tools/refrao.py audios/ponto.mp3 --modelo 10,11 --repete 12,13 14,15 --grava` corrige as palavras que o passo 2 perdeu nas repetições. Sem `--grava` ele só mostra a diferença. A primeira palavra de cada refrão é a que mais erra: confira.
- Na receita, `cenas` pode ser uma lista de arquivos e `lembrancas` traz de volta, como cartas, momentos do próprio vídeo.
- O `@meuconga` aparece numa etiqueta em toda carta. Para mudar, coloque `"arroba"` na receita; para mover ou destacar numa carta, use `etiqueta` na cena.
- `receitas/ponto-ze-4-conselhos.json` é a versão de 33 segundos e `receitas/ponto-ze-inteiro.json` é a música toda, com o mesmo começo.

`tools/estampa.py` transforma um personagem (imagem ou vídeo) em estampa de baralho.

## Cuidados de fundamento e de imagem

Conferir toda folha de cenas com estas perguntas antes de gerar:

- Capa preta com vermelho é roupa de Exu. Nunca usar em personagem ruim, falso ou ameaçador.
- Capuz e manto lembram roupa religiosa. Para "falso amigo", usar gente comum com máscara.
- Mãe de santo e gente do terreiro: roupa branca composta, com o ombro coberto.
- Pessoa negra com moeda, preço, corrente ou a palavra "vendido" lembra escravidão. Não usar.
- Barba branca em rosto negro: desenhar em tufos, passando do queixo. Uma faixa clara em volta da boca vira caricatura racista.
- X vermelho só no que é mesmo proibido ou perigoso (dormir com vela acesa). Nunca em cima de vela, oferenda ou guia.
- A pergunta final precisa de pelo menos 3 segundos na tela, e o pedido de comentário, 2.
