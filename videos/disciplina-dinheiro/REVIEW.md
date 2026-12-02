# REVIEW: Disciplina e dinheiro

Render: `renders/disciplina-dinheiro.mp4`, 1080x1920, 30 fps, 34,3 s, H.264 + AAC, 6,4 MB.

## Decisões
- Formato `video-bonecos` (skill do projeto). Roteiro original de 8 frases; nenhum conteúdo dos vídeos de referência.
- Número real na cena dos juros: R$ 500/mês a 1% a.m. por 120 meses = R$ 115.019 (aporte no fim do mês). As 10 pilhas
  têm a altura do saldo de cada ano (1 moeda ≈ R$ 5 mil).
- Sem roteiro aprovado antes: o usuário pediu o vídeo direto, já narrado.

## Medido x só olhado
- `check`: 0 erros. Avisos mantidos de propósito: `contrast_aa_failure` (palavras ainda não faladas ficam cinza, é o
  efeito de "acender"), `timeline_track_too_dense` (as 8 frases da legenda num só arquivo, como pede o formato).
- Olhado: snapshots de todas as cenas e frames decodificados do MP4.
- Som medido, não ouvido: sem clipping, true peak −1 dBTP, −10,6 LUFS integrado (mais alto que o alvo −14 a −16;
  as plataformas abaixam sozinhas). Se soar comprimido, baixar `narracao` para 0.7 e a trilha para 0.16 e renderizar de novo.

## Corrigido na revisão
- P0: cena "gasto" vazia (erro de script) → corrigido.
- P0: índices das palavras deslocados em 1 a partir de "viram" → cortes e legendas re-sincronizados.
- P1: quem corre caía em cima do protagonista → protagonista recuado e pulos no centro de cada degrau.
- P1: moedas com gradiente radial (~100 camadas pesadas) → cor sólida.
- P2: etiquetas fora da zona segura do TikTok, texto de etiqueta < 28 px, "ROTINA" encostando na cabeça.

## Mais fraco / próximo passo
- A cena "pouco" dura só 1,1 s (é a fala). Funciona como respiro, mas é curta.
- Para editar: mude o roteiro/tempos em `build.py` e rode `python3 build.py`; os HTML são regenerados.
