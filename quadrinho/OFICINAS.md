# Oficinas dos vídeos em quadrinho (dezembro de 2026)

Cada vídeo tem a sua pasta com quatro arquivos principais:

1. `tempo_<nome>.py`: as falas e o segundo em que cada cena começa. Imagem e som usam os mesmos números.
2. `<nome>.py` (motor) e `cenas_*.py`: o desenho de cada cena, um quadro por vez.
3. `som_<nome>.py`: voz, música, atabaque e efeitos, já no volume certo.
4. `capa_<nome>.py`: a capa.

Ordem de trabalho: `tempo` → `prova.py` (alguns quadros) → `grava.py` (vídeo sem som, cena por cena) → `som` → `comum-novo/junta_risadas.py` → `capa` → `vozes/confere_video.sh` (ouve cada fala no vídeo pronto, com som cheio e com som de celular).

Modelos mais novos: `mar/` (salto na bacia, sala alagada, copo com a onda dentro, mapa com alfinetes, caras feitas por código em cima de um desenho só), `cor/` (roupa que troca de cor, placa que vira pergunta, campo de comentário), `primeira/` (portão, noite com fogos, balão de pensamento, campo de comentário), `erros/` (lista numerada, selos, cartão de seguir) e `banho/` (passo a passo sério, água e vapor).

Versões sérias (30/12): `cor-serio/` (tecidos feitos por conta, pano que sobe e pano que abre para mostrar o Orixá, espada, arco, machado, estrada, mata e pedreira desenhados por código, tabela final para salvar) e `mar-serio/` (noite nos morros, copo com flor, onda que sobe no copo, Iemanjá no céu). Usam as mesmas peças de `cor/` e `mar/`; só estes arquivos mudam.

Também em versão séria (30/12): `jogo-serio/` (balão de pensamento, sertão com sol e mandacaru, laço que gira, luz que sobe e revela a figura, capa com quatro vultos) e `erros-serio/` (cortina ao vento perto da vela, janela com fogos, promessa velha e nova, três lembranças que acendem, folhas do calendário, congá que acende, doze luzes dos meses, lista final).

Fora do repositório, de propósito: desenhos, vozes, músicas, letra de ponto, vídeos prontos e números das redes.

Regras que valem para todos:
- Nenhum vídeo de brincadeira: sempre conhecimento, ensinamento e respeito.
- Nada que passe má impressão da Umbanda; sem piada.
- Ensino com risco para a saúde é sério, sem piada.
- Efeito forte não toca em cima de palavra curta: vem antes, no silêncio, ou depois dela.
- `@` em y = 128; placa grande no alto em y ≈ 364; legenda em y ≈ 1530; capa entre 375 e 1570.
- Pergunta final de uma palavra só, na tela por 3 segundos ou mais.

Curto, um mistério só (2/1): `chamaram/` (27,7 s) traz `no_ar` (palavra em letra de mão que segue uma curva), `fio` (o som vira onda de luz e entra na orelha), `fecha` em `olhos_c.py` (fecha os olhos de um desenho), a tela que pisca como pálpebra, `doura` (cena fria que fica dourada), balão que sai do quarto sem mostrar quem fala e o telefone que chama e vira o cartão "SEGUINDO". Regra que nasceu aqui: até uns 28 s, resposta antes dos 15 s, aviso de saúde só no texto do post.
Data com busca em alta (2/1): `reis/` (28,0 s, Dia de Reis) traz `porta_` em `cenas_r.py` (porta de um desenho que abre em perspectiva, com outra cena do lado de fora), `_vao` (gente chegando em contraluz, com os olhos na linha do horizonte), `turib` (defumador que balança na corrente e solta fumaça por onde passou), `fumo_r.py` (fumaça em névoa: `sobe`, `rio`, `fumaca`), `santo` (verso escrito num cartão no ritmo da voz), `estrela8`, `pomba_` (asas que batem) e, em `som_r.py`, `bate_` (nó do dedo na porta), `corrente_`, `viola` e `caixa_` (viola e caixa de folia, melodia própria), `asas_` e `lapis_`. Regras que ela confirmou: fumaça nunca passa no rosto nem nos olhos; placa não encosta no cabelo nem no arroba; quem entra pela porta olha para dentro.

Guardadas em 2/1, uma pasta por vídeo: `canela/`, `cigarro-video/`, `turvo/`, `cheiro2/`, `olhavela/`, `guia/`, `vpv/` (Você é um Preto-Velho), `pipoca/` (jogo), `historia/` (As feridas viraram pipoca) e `som-e-voz/` (corte limpo das falas, montagem, conferência das emendas e das pontas, som final suave). Os desenhos, as vozes e as músicas ficam fora daqui.
