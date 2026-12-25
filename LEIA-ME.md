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
- As outras letras de título têm a licença ao lado, em `fontes/OFL-<nome>.txt`. A Luckiest Guy usa a licença Apache 2.0 (`fontes/APACHE-luckiest-guy.txt`).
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

Cenários de massa de modelar desenhados por código, com o **elenco próprio do canal** atuando dentro deles. Um plano novo a cada 3 a 4 segundos, sempre fazendo o que a frase diz. Exemplos: `receitas/virada-ultimo-minuto.json`, `receitas/ze-comanda.json`, `receitas/vela-apagou.json` e `receitas/kao-kabecile.json`. Outros longos: `receitas/branco-virada.json` e `receitas/vela-dois-lados.json`. Curtos: `natal-umbanda`, `oke-aro`, `laroie`, `seu-ze-pernambuco`, `rege-2027`, `saudacoes`, `ere-exu-mirim`, `espada-de-sao-jorge`, `macumba`, `iansa-chifres`, `sete-ondas` e `pomba-gira-amor`.

- `"pacote"`: qual conjunto de cenas usar (`virada`, `comanda`, `vela`, `kao`, `natal`, `oke`, `laroie`, `zepe`, `branco`, `rege`, `saudacoes`, `ere`, `espada`, `macumba`, `iansa`, `ondas`, `rosa` ou `doislados`). Cada pacote é um arquivo `engine/barro-<nome>.js` com cores, luz e planos próprios, para um vídeo não ficar igual ao outro.
- `"fontes"`: a letra dos títulos, da pasta `fontes/` (`lilita-one`, `bowlby-one`, `titan-one`, `chango`, `caprasimo`, `rammetto-one`, `ranchers`, `rye`, `shrikhand`, `anton`, `bungee`, `alfa-slab-one`, `londrina-solid-black`, `cinzel-black`, `luckiest-guy`, `abril-fatface` ou `calistoga`).
- `"ate"` numa cena: segundo exato em que ela termina. A Virada usa `60` para o portão abrir na meia-noite.
- `./fazer.sh receitas/<nome>.json --previa` monta a **folha de cenas**: uma imagem parada por plano, com o segundo e a frase falada. É ela que se aprova antes de gerar o vídeo.
- Para ver só alguns planos: `node tools/folha.js trabalho/<nome>/index.html teste.jpg --so 3,7`.
- A massa fica em `engine/barro.js`; os objetos (portão, cadeado, vela, terreiro, casa...) em `engine/barro-coisas.js`; os personagens, na pasta `elenco/`.

### Elenco do canal (`elenco/`)

Personagens 3D nossos, sempre os mesmos de um vídeo para o outro: Exu, Seu Zé, o preto velho, a mãe de santo, o dirigente, a moça da Virada, a dona da vela, o rapaz da comanda, a avó, a moça da casa (`mora`), Tata Tancredo e o povo de branco de 1950 (`tata`, `pas1` a `pas3`), o Erê (`ere`), o Exu Mirim (`mirim`, e `mirimS` sem cartola), a menina de amarelo (`menina`), os cinco das saudações (`sIem`, `sIan`, `sOgu`, `sOxu`, `sOxa`), o macumbeiro (`mac`) e o tocador (`toc`), o casal das ondas (`ond1`, `ond2`), a Pomba Gira (`pgira`, composta e digna, nunca vilã), a que pediu o amor (`nina`), Iansã em contraluz (`oya`) e o menino do chifre (`mino`), o da lupa (`quim`), o dono da vela que chora (`leo`), o que vê foto e mete medo (`foto`) e os coadjuvantes. Eles respiram, piscam, dobram joelho e cotovelo, andam de verdade e o pano balança com o corpo. O movimento é contínuo, a 30 quadros por segundo.

- Ver todo mundo numa imagem: `node tools/elenco.js folha.jpg`.
- Dentro de um plano, cada personagem recebe uma lista de ações com o segundo em que começam e quanto duram:

  ```js
  ato(p,'e4',{n:'dona',x:540,y:1424,e:.80,faz:[
    [0,  ['recua',{cara:'medo'}]],          // começa assustada
    [.8, ['peito1',{cara:'fechado'}],.55],  // aos 0,8 s leva a mão ao peito
    [2.0,['aponta',{cara:'sorri'}],.4]]});
  ```

  `n` é o personagem, `x` e `y` são o ponto dos pés, `e` é o tamanho. Os nomes ficam em `elenco/src/elenco.js`; os gestos e as caras, em `elenco/src/vida.js`; os objetos de mão (chave, vela, comanda, bengala, bandeja, pirulito, flor, reco-reco, lupa, chifre...), em `elenco/src/coisas3d.js`.
- Mão feita à medida: a mão `d` fica do lado **direito da imagem** (x positivo) e a `e`, do lado esquerdo (x negativo). Com o sinal trocado, os braços se cruzam.
- Gesto espelhado só funciona escrito como lista: `['-aceno',{cara:'sorri'}]`. Escrito como `{g:'-aceno'}` dá erro.
- Enfeites novos do personagem: `ade` (franja de contas na frente do rosto, só para figura de Orixá), `rosa` (flor no cabelo) e, no `op` do `ato`, `vento` (saia e pano voando).
- Mais de um personagem na mesma lista: um pode tocar o outro (mão no ombro, aperto de mão).
- Mexeu em `elenco/src/`? Rode `./elenco/construir.sh` e monte de novo a página do vídeo.

### Vídeo curto (até 30 segundos)

Serve para testar um tema. Se ele passar de 500 visualizações sem tráfego, vira um vídeo de 1 minuto com novidade (uma parte 2, não o curto esticado).

- Tamanho: de 6 a 7 falas, uns 8 a 11 planos, 22 a 30 segundos. A última pergunta segura uns 5 segundos na tela, com as respostas prontas para copiar (`1 TOCA`, `2 DOA`...).
- Cada curto tem uma ideia de cenário só dele, para não ficar tudo igual: `natal` = janelas da mesma casa; `oke` = mata e uma lenda contada em aldeia; `laroie` = encruzilhada e cartas; `zepe` = gravura de cordel em papel colorido com o personagem 3D na frente; `rege` = praia clara com o ano gigante atrás; `saudacoes` = programa de perguntas, com placar e contagem 3, 2, 1; `ere` = tela partida, parque de doce de um lado e noite do outro; `espada` = frente de casa com placa de rua; `macumba` = cartazes rasgados num muro; `iansa` = silhuetas contra o céu da tempestade; `ondas` = teatro de brinquedo com engrenagens; `rosa` = rosa gigante com moldura dourada; `doislados` (longo) = palco que gira, com o laboratório de um lado e o congá do outro.
- Como o título já escreve a fala, tire essa parte da legenda com `"legenda_fora"`: `"tudo"` ou a lista dos pedaços (`[1,3]`).
- Altura da legenda (`legY` no pacote): até uns 1600, porque o texto do post cobre o pé da tela no TikTok. É medida aproximada: as fontes sobre essa área não batem, então confirme com um print do app. Pergunta final, respostas e placas também ficam acima dessa linha.
- Dá para fazer quatro juntos: monte e confira todos parados, depois grave um atrás do outro.
- Vídeo que diz o dia ("Hoje é quinta") só pode ser postado naquele dia.
- Passou de 30 segundos? Encurte o `respiro` das cenas e o `segurar_final` na receita, sem mexer na fala.
- Jogo de adivinhar: deixe 1,4 segundo de silêncio com a contagem antes de cada resposta, e a última pergunta sem resposta (exemplo: `saudacoes`).

### Peças prontas para qualquer pacote (`engine/barro-pecas.js`)

`const {onda,jan,balao}=PECAS;` traz: `titulo` (letra que se ajusta à largura), `balao` de fala, `aneis` de som, `chuva` (folhas, penas, papel picado), `poeirao`, `clarao`, `treme` (câmera treme), `mola` (vai e balança até parar), `onda` e `jan` (sobe e desce no tempo certo), `W` (segundo em que uma palavra é dita), `estrela`, `pomba`, `espada` (espada-de-são-jorge, com a cor da beirada), `mar`, `calcadao` (Copacabana), `atab` (atabaque), `SG` (mão que segura vela ou flor), `comVelas` (gente com as velas acesas), `ventania` e `folhasV` (folhas no vento).

- `letreiro` e `placa` entram numa fila e são desenhados por último: ignoram o giro e o tamanho de `C.em`. Use a posição na tela. Para escrever dentro de um objeto que gira (carta, cartaz), use `chapado(...,{conta:false})`.
- Esses textos também **não seguem a aproximação da câmera**. Moldura ou placa desenhada com `poe` atrás deles sobe, e o texto encosta na borda. Desfaça a aproximação só nela com `PECAS.fixo(p,()=>poe(...))` (exemplos: `barro-espada.js` e o placar de `barro-saudacoes.js`). Risco por cima da palavra só aparece se ela tiver `{conta:false}`.
- Peça lisa, com cara de papel impresso: `{r:[3],alt:[0]}`. Com vários raios e `alt:[0]` ela sai preta.
- Metade de um personagem e metade de outro: `g.save();g.beginPath();g.rect(...);g.clip();ato(...);g.restore()`, uma vez para cada lado (exemplo: `meio` em `barro-zepe.js`).
- Personagem andando com o cenário passando: `cam=Wk.raiz(v)[0]*e*.86`, o personagem em `x:250-cam` e o chão deslocado em `-cam` (cena 6 de `barro-zepe.js`).
- Objeto na mão: `mao:{e:['mala',{esc:.72}]}`.

### Chamada do site (`PECAS.site`)

O celular com o site entra na frente da cena, rola até o tema do vídeo e mostra a placa `meuconga.com.br`. Exemplos: cena 4 de `barro-rosa.js` e cena 7 de `barro-doislados.js`.

- Na receita: `"imagens": ["site-meuconga"]`. No pacote: `init:PECAS.carregaSite` e, por último na cena, `PECAS.site({entra,acesse,sobe,sai,alvo})`. Os quatro primeiros são segundos do vídeo (o celular entra, a placa aparece com a voz, a tela rola, tudo sai); `alvo` é o ponto do site que recebe o anel: `[82.5,1298]` = Pombagiras, `[82,1118]` = Velas.
- A voz diz só "Acesse o site Meu Congá". O endereço aparece escrito, nunca falado.
- Vai no **meio** do vídeo: no fim, quase ninguém chega para ouvir.
- Só nos 2 vídeos com mais chance do dia. Em todos, cansa.
- O que vem antes da chamada puxa para ela ("Quer conhecer elas pelo nome?"). Nunca "compre" nem "link na bio".
- A imagem é `recortes/site-meuconga.webp`, sem a contagem de dias, que ficaria velha. Mudou o site ou chegou o dia 16/01? Troque a imagem e a frase da placa.

### Sons, capa e conserto rápido

- Cada movimento tem o seu som, feito por código (sem arquivo e sem direito autoral). Os tipos ficam em `engine/barro-som.js`: cadeado, corrente, chave, passo, arrasto, respiração, portão, fogos, palmas, vento, ventilador, fósforo, chama que acende e apaga, cera, trovão, batida do coração...
- No pacote, `sons(P)` lista o que toca: `[segundo,'tipo',volume]`. Use os mesmos tempos do movimento (`fala(...)`, começo da cena), para som e imagem não se separarem.
- `trilha` diz como o atabaque toca em cada trecho. Ex.: `[[0,'pulso'],[6,'toque'],[52,'conta',1.1],[58,'rufo',1.35],[60,'festa']]` = coração, toque, contagem que cresce, rufo e festa.
- No samba os trechos são outros: `leve` (só surdo e tamborim), `cheio`, `doce` (cavaquinho, baixo e chocalho, para parte de sentimento), `nada` (silêncio, para destacar um som) e `festa` (com palmas). `trilha` também pode ser uma função, `P=>[[P[7].t0,'doce'],…]`, para seguir os cortes das cenas.
- Dois ritmos novos em `"musica"`: `sinos` (atabaque com caixinha de música; o modo `caixinha` deixa só ela) e `baiao` (zabumba, triângulo e viola; modos `leve`, `toque`, `festa` e `nada`). No atabaque, o modo `congo` é a levada de encruzilhada.
- `"musica_audio": "ogum"` toca o **Congo de Ouro** no atabaque, com agogô de ferro (modos `leve`, `toque`, `festa` e `nada`). `musica_audio` troca só o som: as cenas continuam no tempo de `"musica"`, então não precisa gravar a imagem de novo. Para cair no tempo, deixe `"musica": "baiao"` (100 batidas por minuto).
- **A música tem que ter a ver com o assunto do vídeo.** Baião num vídeo de Ogum foi reprovado. Na dúvida, atabaque. Fontes de curimba ligam o Congo de Ouro a Ogum e o ijexá a Oxum, mas cada casa toca de um jeito.
- **Volume da música:** `"musica_volume": [0.30, 0.15]` = [nas pausas da fala, embaixo da voz]. Sem essa linha vale o volume antigo, `[0.80, 0.25]`, que foi reprovado por alto: nas pausas a música subia até quase a altura da voz. Meça também as pausas, não só embaixo da fala. Viola e cavaquinho tocam na mesma altura da voz e incomodam mais que o tambor no mesmo volume.
- `"musica": "natal"` toca **"Noite Feliz"** (melodia de 1818, domínio público) em caixinha de música, violão, guizos e atabaque. Os trechos são `caixinha` (sem tambor), `leve`, `toque`, `festa` e `nada`. As partes da melodia vão em `trilha.canto`: `[[0,'valsa'],[4,'feliz'],[8,'senhor'],[16,'paz'],[24,'fim']]`, sempre em segundo par. Exemplo em `barro-natal.js`.
- Melodia conhecida pede efeito afinado: `brilho`, `certo` e `estalo` aceitam `{f:…}`, e `aviso` aceita `{b:…}`. Em ré, use `brilho` com `f:1.4983` e `certo` com `f:1.3348`.
- Trocar só a música não exige gravar a imagem de novo: gere o som e junte com o `video.mp4` que já existe.
- Efeitos novos: `arco`, `solta`, `zunido`, `crava`, `asa`, `grito` (flecha e pássaro), `carimbo`, `selo`, `caixa` (carta e correio), `veneziana`, `prensa` (carimbo de gravura) e `maraca`.
- Na `trilha`, não comece o modo `toque` no segundo 0 (o tambor cairia antes do começo e o som não sai): use `[0,'nada'],[.15,'toque']`.
- Ao prender um título numa palavra com `fala(cena,'palavra')`, evite palavras curtas como "é": o acento é ignorado e ele acha o primeiro "e" da frase, então o título entra cedo demais. Prenda numa palavra maior.
- O pacote `kao` tem peças que servem em outros vídeos: `pedreira`, `oxe` (machado de dois lados), `balanca` com gente em cima dos pratos, `coroa`, `fogueira`, `mapa` da África, `balao` de fala, `folhinha` da semana e `espelho`.
- Barra do topo (1, 2, 3...): prenda a troca ao número da cena (como `PASSO` em `barro-vela.js`), não à fala. A fala vira um pouco antes do corte e a barra piscaria na cena errada.
- Antes de gravar o vídeo inteiro, desenhe quadros soltos de todas as cenas e conserte tudo de uma vez: gravar leva minutos, um quadro leva um segundo.
- Câmera por cena: `zoom:[1,1.05]` aproxima devagar. Para abrir ou fechar numa palavra, use `cam:(v,p)=>tamanho`, com `v` em segundos dentro da cena (exemplo na cena 4 de `barro-vela.js`) e o maior valor em `zoom`.
- **Área da capa que não corta (vale para todas as capas, inclusive as do quadrinho):** título, `@meuconga` e plaquinha entre as alturas **375 e 1570**, de 1920. O resto pode ter desenho, mas nada para ler. Cada tela corta de um jeito: a de publicar do TikTok mostra de 305 a 1612; a de escolher a capa, de 349 a 1821 (medido num print de 25/12/2026); a grade 3:4 do Instagram, de 240 a 1680. Antes de entregar, recorte a capa nessas três faixas e olhe.
- `capa` no pacote é uma cena só para a capa. Para ver: `node tools/folha.js trabalho/<nome>/index.html --capa capa.jpg`. Com `sombra:{ft,fb,fv}` dentro dela dá para clarear o topo, o pé e as bordas só na capa.
- Mudou uma cena só? Refaça apenas ela: `node tools/render.js trabalho/<nome>/index.html trabalho/<nome>/video.mp4 4 --cenas 5` e depois `./fazer.sh receitas/<nome>.json --som`.
- Versão sem o atabaque (só voz e efeitos), para pôr um toque do TikTok por cima: `node tools/audio.js trabalho/<nome>/index.html saida.wav semtrilha`. Sem a última palavra sai tudo junto; com `music` no lugar dela sai só o fundo, **sem a voz** (serve para medir, não para postar).
- Acento alto (Ê, Ô) já saiu cortado na fonte `rammetto-one`. O molde agora mede a letra e reserva o espaço. Com essa fonte, deixe mais folga entre as duas linhas do título.
- Efeito em cima do primeiro título (tremor, folhas, anéis) entra depois de 0,2 s: o primeiro quadro tem de estar limpo.
- Pétala, folha ou papel caindo se desenha **antes** do personagem, senão passa na frente do rosto.
- Vela clara em fundo claro some: ponha um painel escuro atrás ou escureça a parede (exemplo: `painel` em `barro-doislados.js`).
- Título com acento alto (VOCÊ, NÃO) perto do `@meuconga`: confira o último segundo da cena, porque a aproximação da câmera empurra o título para cima.
- Mais sons: `reco` (reco-reco), `rasga` (papel), `chifres`, `raio`, `galope`, `petala`, `engrena` (engrenagem) e `onda` (mar).

### Conferir antes de postar

`./conferir.sh <nome>` confere um vídeo de massinha já gravado em cerca de meio minuto: voz contra o fundo em cada cena, sons encobertos, quadros parados, saltos na imagem e texto em cima de texto. As folhas com 2 quadros por segundo ficam em `trabalho/<nome>/conferir/`.

- Som: `sobra` é quanto a voz passa do fundo. Abaixo de 5, abaixe o efeito daquela cena. Cena curta com um efeito forte de propósito (como a chama apagando) pode ficar perto de zero, se a palavra já tiver terminado.
- Saltos: a troca da palavra na legenda aparece na lista e é normal. Só preocupa se o desenho pular.
- Ordem de gravação: `node tools/conferir/ordem.cjs trabalho/<nome>/index.html` desenha as cenas de trás para a frente e compara. Tem que dizer IGUAL. Se acusar uma cena, há duas peças com o mesmo nome e cores diferentes: `peca('nome',...)` guarda o desenho pelo nome, então a cor ou o estado que muda precisa entrar no nome (`'medalha'+cor`).
- Quadros soltos, antes de gravar: `node tools/conferir/quadros.cjs trabalho/<nome>/index.html quadros.jpg "2:.1,.6;3:.4"` (cena 2 aos 0,1 e 0,6 s; cena 3 aos 0,4 s).

## Visual de quadrinho (`quadrinho/`)

Dois personagens conversando, em desenho de gibi, sem narrador. Os desenhos são feitos fora (no Gemini, por exemplo) e o código dá vida a eles: a boca acompanha a voz, os olhos piscam, a cabeça e os braços mexem, e os objetos (crachá, celular, semente, olho gordo...) são desenhados por código. Foi feito para o vídeo "Consulta com Seu Zé".

**Os desenhos e as vozes não ficam aqui**, só o código. Guarde os originais: sem eles o vídeo não é refeito.

### O que vai na pasta de trabalho

Use uma pasta dentro de `trabalho/` (ela não vai para o GitHub). Todo script recebe essa pasta como primeiro argumento.

- **Desenhos** (PNG de 756×1344, fundo transparente): Seu Zé de perto, boca fechada e aberta (`ze-original`, `ze-aberta-original`); Seu Zé de corpo inteiro (`ze-inteiro`, `ze-inteiro-olha-lado`, `ze-inteiro-olha-serio`); moça de perto, boca fechada e aberta (`moca-original`, `moca-aberta-alinhada`); moça sem graça e animada, fechada e aberta (`moca-graca-f`, `moca-graca-a`, `moca-anima-f`, `moca-anima-a`); moça chegando descalça (`moca-anda-descalca`, `moca-ofega-original`); médium concentrado, agachado em três poses e incorporando (`medium-original`, `medium-agacha1` a `3`, `medium-gira-original`); Ogã no atabaque (`ogan-canta-original`, boca aberta; `ogan-fecha-original`, o mesmo desenho de boca fechada; `ogan-troca-original`, a outra mão no couro); terreiro com a mesa, sem a mesa e com os Orixás (`terreiro-original`, `terreiro-chao`, `terreiro-orixas`).
- **Letras** em `fontes/`: `Bangers.ttf` e `Kalam-Bold.ttf`, grátis no Google Fonts.
- **Vozes**: `audios/consulta-1/conversa.wav` e o tempo de cada palavra em `tempo/palavras-final.json`. Para a abertura: `audios/consulta-1/gemido-chamado-original.mp3` (o gemido do médium e o Seu Zé chamando).
- **Ponto cantado**: `audios/ponto-ze-inteiro.mp3` e `audios/ponto-ze-inteiro.json` (palavras, batidas e força da voz). O áudio e a letra ficam só no seu computador: a gravação tem dono.
- **Tambor**: batidas de tambor de mão do banco de sons FluidR3, de Frank Wen (licença MIT). No Ubuntu: `apt-get download fluid-soundfont-gm`, abra o pacote e aponte para o `FluidR3_GM.sf2`.
- `amp/`, `som/` e `seg/`: criadas vazias, os scripts preenchem.

### Ordem dos comandos

```
P=trabalho/consulta-quadrinho
export NODE_PATH=$(npm root -g)
python3 quadrinho/prepara.py $P a      # amplia os desenhos (repita com b, c e d); precisa do Real-ESRGAN em ncnn
python3 quadrinho/pecas.py $P          # peças do rosto do Seu Zé
python3 quadrinho/moca.py $P           # peças do rosto da moça
python3 quadrinho/prepara_som.py $P    # página que toca os efeitos
python3 quadrinho/geme.py $P           # boca do médium no gemido
python3 quadrinho/monta_ogan.py $P     # Ogã: mesma cabeça e corpo nos três desenhos, antebraço em camada solta
python3 -I quadrinho/tira_tambores.py FluidR3_GM.sf2 $P/som/tambores   # batidas de tambor
python3 quadrinho/prepara_vozes_abre.py $P   # corta e encaixa o gemido e o chamado
python3 quadrinho/cheio2.py $P parte2 5,14.6 teste.jpg .5   # quadros parados, para aprovar antes de gravar
python3 quadrinho/som1.py $P           # som da cena 1
python3 quadrinho/sons2.py $P          # som da conversa
python3 quadrinho/grava1.py $P ogan     # o Ogã cantando; sem essa cena, o vídeo começa direto no médium
python3 quadrinho/grava1.py $P abertura
python3 quadrinho/previa2.py $P previa.mp4   # só o começo, com som, para aprovar antes de juntar tudo
python3 quadrinho/grava1.py $P cena1
python3 quadrinho/grava2.py $P         # a conversa; com o nome de um plano, regrava só ele
python3 quadrinho/final.py $P $P/grande.mp4
python3 quadrinho/entrega.py $P $P/grande.mp4 $P/video.mp4   # põe o @meuconga no alto e deixa o arquivo leve
python3 quadrinho/capa.py $P capa.jpg
```

### Onde mexer

- Falas, planos e momentos de cada coisa: `parte2.py` (conversa), `cena1.py` (primeiras falas) e `abertura.py` (incorporação e chegada).
- Abertura: `ogan.py` (Ogã e zoom), `som_abre.py` (volumes do canto, do tambor, do gemido e do chamado) e `toque.py` (a batida do atabaque). Para copiar a levada de outra gravação, `mede_toque.py` mostra onde caem as pancadas e quais são graves.
- O chamado do Seu Zé e o tempo de cada palavra ficam em `som/chamado.json`, na pasta de trabalho: `{"ini": 4.90, "palavras": [["Pode", 1.03, 1.28], ["chegar!", 1.28, 1.74]], "gemido": {"ini": 1.28, "ganho": 0.8}}`.
- Objetos: `objetos.py`. Cenários extras (rua, semente, olho): `cenarios.py`.
- Personagem de corpo inteiro que se move: `figura.py`. Os pontos do corpo (cabeça, mão, joelho, pé) são marcados uma vez por desenho. Movimento pequeno fica bom; mudança grande de pose pede outro desenho.
- Caminhada: `passo.py`. Com um desenho só, as pernas abrem e fecham. Para o passo ficar perfeito, faça um segundo desenho com a outra perna na frente e salve como `moca-passo2.png`.

### Vídeo curto com os mesmos desenhos (exemplo: Natal)

Conversa nova sem pedir desenho novo: o fundo, o Seu Zé, a moça e o congá já existem, e o resto (pisca-pisca, grupo da família, rabanada no cadeado, casa da tia, calendário) é feito por código em `pecas_natal.py`. Precisa da pasta de trabalho da consulta já preparada, de `audios/natal-ceia/conversa.wav` e do tempo de cada palavra em `tempo/natal-palavras.json`.

```
N=trabalho/natal-quadrinho
python3 quadrinho/pecas_natal.py $N          # desenha as peças de Natal
python3 quadrinho/oficina.py $N &            # deixa tudo carregado e tira quadros de prova em 4 segundos
echo "@grito:.5,@mora:.8,12.4|prova.jpg|.3|6" > $N/pedido.txt   # cena:fração ou segundo | arquivo | tamanho | colunas
python3 quadrinho/som_natal.py $N            # voz, efeitos e as duas canções antigas (domínio público) tocadas por código
python3 quadrinho/grava_natal.py $N          # grava as cenas; com o nome de uma cena, regrava só ela
python3 quadrinho/junta_natal.py $N video.mp4
python3 quadrinho/capa_natal.py $N capa.jpg
```

Para fazer outro curto: copie esses arquivos, troque as falas e os respiros em `tempo_natal.py` (a imagem e o som leem os mesmos números) e as cenas em `natal.py`. O `@meuconga` já entra na gravação.

- Uma ideia por cena, de 1 a 2 segundos. Placa com a frase forte no primeiro quadro, já com a boca aberta.
- O silêncio também é piada: a música para seca no cadeado e só volta no congá.
- Legenda nova apaga a anterior. Luz e pétala nunca passam na frente de Oxalá nem dos Orixás, e a legenda fica na toalha, abaixo deles.
- Personagem que só aparece bravo pode ser só um braço: fica mais engraçado e ninguém vira caricatura.
- Gravar e tirar prova ao mesmo tempo gasta memória. Se faltar, feche a oficina (`echo sai > $N/pedido.txt`).

### Ponto cantado em quadrinho (exemplo: Tranca Rua)

A gravação do ponto é o vídeo inteiro, sem narrador: o Ogã bate no tambor da música, a corrente bate palma no tempo e abre a boca nas sílabas, e a cena troca na batida. Desenhos necessários: o Exu em 4 poses (`exu-pe`, `exu-capa`, `exu-perto`, `exu-ri`), dançando (`orig/exu-danca`: passo para um lado, bengala no chão, passo para o outro), rodando (`orig/exu-roda`: de três quartos, de lado, de três quartos de costas e de costas) e com o presente na mão (`orig/exu-charuto`, no mesmo tamanho e posição do `exu-pe`), o cambono (`orig/cambono`: dois passos e oferecendo), a corrente em 2 (`orig/corrente-canta` e `orig/corrente-abre`, iguais ponto a ponto, só mudando mãos e boca), o médium agachando e o Ogã.

Estes scripts rodam **dentro** da pasta de trabalho: copie para lá os `*_tr.py`, `prepara_danca.py`, `tira_quadros.py`, `tranca.py`, `comum.py`, `cortina.py`, `guia*.py`, `prova.py`, `figura.py`, `nanquim.py`, `terreiro.py`, `amplia.py` e `entrega.py`, além de `fontes/`. A música, a letra (`letra.txt`, um verso por linha) e as batidas (`letra.json`) ficam em `audios/ponto-tranca-rua/`.

```
python3 cortina.py                               # cortina do congá fechada e velas
python3 prepara_danca.py exu-danca               # guia preta e vermelha, corte e ampliação (repita com exu-roda, cambono e exu-charuto)
python3 tempo_tr.py                              # confere duração, batidas e legendas
python3 prova.py prova.jpg 6 330 0 5.2 9.4 13.4  # folha com os segundos pedidos, em poucos segundos
python3 tira_quadros.py tira.jpg 8 236 17.2 18.1 1  # quadros seguidos, para conferir um movimento
python3 grava_tr.py                              # grava tudo; com o nome de uma cena, regrava só ela
python3 som_tr.py                                # a música inteira, com toques leves por baixo
python3 junta_tr.py saida/                       # vídeo com som e versão sem som
python3 capa_tr.py capa.jpg                      # capa e folha com os três cortes das redes
PRESENTE=vela SEG=seg-vela python3 grava_tr.py vem entrega agradece  # as três cenas com vela no lugar do charuto
python3 junta_tr.py saida/ ponto-com-vela seg-vela                   # e a versão para o TikTok
```

- `tempo_tr.py` guarda as sílabas, as cenas e as legendas. Reconhecimento de voz erra muito em canto: marque as sílabas pelo desenho do som e confirme a letra com quem conhece o ponto.
- A incorporação aparece pela sombra: o médium agacha com a mão para trás e a sombra na cortina cresce até virar a do Exu.
- O último quadro é igual ao primeiro, para o vídeo recomeçar sem emenda.
- Dança (`danca_tr.py`): três poses, uma por batida. As juntas marcadas em cada desenho caminham de uma pose para a outra e, no meio do caminho, um desenho vira o outro. A bengala é uma peça separada, para nunca entortar, e bate no chão em cima do tambor.
- Giro devagar: uma vista por batida, com borrão curto na troca. Depois das costas, as mesmas vistas viradas, para a bengala não trocar de mão.
- `encruza_tr.py` desenha a encruzilhada de noite (duas estradas, casinhas, velas e a lua atrás da nuvem). Quando a letra fala de um lugar, mostre o lugar.
- Charuto só **apagado** e só **na mão**: nada de boca, fumaça ou brilho na ponta. No TikTok, prefira a versão com vela: a regra deles (dezembro de 2026) tira conteúdo de tabaco do Para Você.
- Use a música inteira. Só corte se for pedido.
- Pé sempre no chão livre: quem dança ou canta fica abaixo da barra da cortina **e** do pires das velas. Em `SOBE`, no `tranca.py`, cada cena diz quanto o fundo sobe. Confira os pés em quadro grande antes de gravar.
- Exu sem chifre, rabo, pele vermelha ou olho aceso. Guia preta e vermelha, também no médium.

### Cuidados

- Dentro do terreiro, todo mundo **descalço**. Na rua, pode tênis. O Seu Zé pode ficar de sapato.
- Oxalá e os Orixás aparecem inteiros ou não aparecem: nada na frente, nada cortado.
- Desenho visto de perto não pode mostrar a borda onde ele acaba (manga cortada reta, por exemplo). Confira os cantos do quadro parado antes de gravar.
- Celular inventado não leva @, porque pode ser o perfil de alguém. Use um nome, como "Super Reservada".
- O `@meuconga` fica no alto o vídeo inteiro e na capa. Se criar cena nova com Oxalá ou os Orixás, confira se o @ não passa por cima (a altura está em `ALTURA`, no `entrega.py`).
- Aprove o visual em quadros parados antes de animar tudo.

## Música em arquivo

Coloque o mp3 em `audios/` (essa pasta não vai para o GitHub) e aponte na receita: `"trilha_arquivo": "audios/nome.mp3"`, com um destes:

- `"trilha_cena": 9`: a música entra no começo da cena 9 e fica até o fim. O atabaque do molde para quando ela entra.
- `"trilha_fim": 55.2`: o segundo 55.2 da música cai no último quadro.

A música abaixa sozinha quando a voz fala. `"trilha_ganho"` muda o volume (padrão 0.6).

## A regra do primeiro segundo

Nos dois primeiros vídeos medidos, a maior perda de público foi em 0:01. Por isso, todo vídeo abre com:

1. o primeiro quadro claro e com o título escrito (o TikTok pode usar esse quadro como capa);
2. alguma coisa grande se mexendo já no primeiro décimo de segundo, diferente em cada vídeo: os números pulam (`rege`), as folhas brotam do vaso (`espada`), as fichas caem (`saudacoes`), a gangorra balança (`ere`), a câmera abre de perto (`branco`);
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

## Post

- Texto do post com até 5 hashtags e a pergunta no fim.
- O primeiro comentário é escrito pelo próprio canal assim que o vídeo entra no ar, com as respostas prontas para a pessoa copiar. Não dependa de fixar comentário: nem toda conta tem essa opção.
- O TikTok não troca o horário de um vídeo já programado: apague e programe de novo.
- Todo vídeo sai com o que colar em cada rede: um texto só para Instagram e TikTok (os dois aceitam até 5 hashtags), título e descrição para o YouTube Shorts, e o primeiro comentário, igual nas três.
- Entregar esses textos escritos na conversa, vídeo por vídeo, cada um num bloco para copiar. O arquivo `.txt` sozinho passa despercebido.
- YouTube Shorts: título de até 100 letras, com a pergunta ou a palavra que a pessoa procura logo no começo. Descrição com o resumo do vídeo, a pergunta e 3 hashtags. Não escrever "hoje é quinta" ali, porque o vídeo continua aparecendo depois.
- No YouTube, marcar "Não é conteúdo para crianças": a outra opção desliga os comentários. Subir o arquivo original, não o baixado do TikTok, que vem com a marca d'água.

## Cuidados de fundamento e de imagem

Conferir toda folha de cenas com estas perguntas antes de gerar:

- Capa preta com vermelho é roupa de Exu. Nunca usar em personagem ruim, falso ou ameaçador.
- Capuz e manto lembram roupa religiosa. Para "falso amigo", usar gente comum com máscara.
- Mãe de santo e gente do terreiro: roupa branca composta, com o ombro coberto.
- Pessoa negra com moeda, preço, corrente ou a palavra "vendido" lembra escravidão. Não usar. Vale também para doce redondo e dourado: de longe parece moeda.
- Barba branca em rosto negro: desenhar em tufos, passando do queixo. Uma faixa clara em volta da boca vira caricatura racista.
- X vermelho só no que é mesmo proibido ou perigoso (dormir com vela acesa). Nunca em cima de vela, oferenda ou guia.
- Não usar "Bate o Sino" (Jingle Bells): a música estreou em 1857 num teatro de Boston conhecido por shows racistas, com brancos pintados de preto.
- A pergunta final precisa de pelo menos 3 segundos na tela, e o pedido de comentário, 2.
