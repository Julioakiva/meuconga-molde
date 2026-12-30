# Oficinas dos vídeos em quadrinho (dezembro de 2026)

Cada vídeo tem a sua pasta com quatro arquivos principais:

1. `tempo_<nome>.py`: as falas e o segundo em que cada cena começa. Imagem e som usam os mesmos números.
2. `<nome>.py` (motor) e `cenas_*.py`: o desenho de cada cena, um quadro por vez.
3. `som_<nome>.py`: voz, música, atabaque e efeitos, já no volume certo.
4. `capa_<nome>.py`: a capa.

Ordem de trabalho: `tempo` → `prova.py` (alguns quadros) → `grava.py` (vídeo sem som, cena por cena) → `som` → `comum-novo/junta_risadas.py` → `capa` → `vozes/confere_video.sh` (ouve cada fala no vídeo pronto, com som cheio e com som de celular).

Modelos mais novos: `mar/` (salto na bacia, sala alagada, copo com a onda dentro, mapa com alfinetes, caras feitas por código em cima de um desenho só), `cor/` (roupa que troca de cor, placa que vira pergunta, campo de comentário), `primeira/` (portão, noite com fogos, balão de pensamento, campo de comentário), `erros/` (lista numerada, selos, cartão de seguir) e `banho/` (passo a passo sério, água e vapor).

Versões sérias (30/12): `cor-serio/` (tecidos feitos por conta, pano que sobe e pano que abre para mostrar o Orixá, espada, arco, machado, estrada, mata e pedreira desenhados por código, tabela final para salvar) e `mar-serio/` (noite nos morros, copo com flor, onda que sobe no copo, Iemanjá no céu). Usam as mesmas peças de `cor/` e `mar/`; só estes arquivos mudam.

Fora do repositório, de propósito: desenhos, vozes, músicas, letra de ponto, vídeos prontos e números das redes.

Regras que valem para todos:
- No máximo um vídeo de brincadeira por dia; os outros são sérios: ensino, entidade, ponto, fé.
- Nada que passe má impressão da Umbanda; a graça é com quem não conhece, nunca com a religião.
- Ensino com risco para a saúde é sério, sem piada.
- Efeito forte não toca em cima de palavra curta: vem antes, no silêncio, ou depois dela.
- `@` em y = 128; placa grande no alto em y ≈ 364; legenda em y ≈ 1530; capa entre 375 e 1570.
- Pergunta final de uma palavra só, na tela por 3 segundos ou mais.
