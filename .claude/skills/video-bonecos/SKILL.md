---
name: video-bonecos
description: Formato padrão dos próximos vídeos deste projeto - parábola narrada com bonecos-pictograma brancos e brilhantes num palco escuro (skyline cinza ao fundo, acentos dourados, legenda palavra por palavra no topo), vertical 9:16, feita e renderizada com HyperFrames. Use sempre que o usuário pedir um novo vídeo, "no mesmo estilo", "igual aos de referência", sobre disciplina, dinheiro, obsessão, rejeição, evolução pessoal ou temas parecidos.
---

# Vídeo "Bonecos no palco escuro"

O usuário quer que os próximos vídeos sigam a **mesma ideia** de dois vídeos de referência que ele salvou
(`referencias/estilo-bonecos/`, só locais: são de outro criador, com marca d'água, e o repositório é público).
Copie o **formato e a linguagem visual**, nunca o conteúdo: roteiro, frases, @handle, marca d'água e personagens são
sempre novos e do usuário. Nunca coloque o @ do criador de referência nem o ícone do Instagram dele.

Primeiro carregue `/hyperframes` (contrato, loop de trabalho, check, snapshot, render) e `/media-use` (mídia).
Esta skill diz **o que** construir; aquelas dizem **como**.

## A ideia em uma frase

Uma micro-parábola motivacional: um narrador fala direto com "você", e cada frase vira uma cena simples com um
boneco branco (o protagonista) contra bonecos cinza (os outros), objetos em traço branco e uma etiqueta dourada que
nomeia o conceito. O texto da fala aparece no topo, palavra por palavra, sincronizado com a voz.

## Formato

| Item | Valor |
| --- | --- |
| Tela | 1080 x 1920 (9:16), 30 fps |
| Duração | 40-75 s (padrão 45-60 s) |
| Relógio | a narração (voz em pt-BR, masculina, falada, intensa, ritmo ~2,7 palavras/s) |
| Cenas | uma por frase, 2-4 s cada; corte na fronteira da frase |
| Som | voz 1.0; música de fundo ~0.12-0.15 (tensa, minimalista, piano/pulso grave); efeitos curtos |

## Palco (fundo)

- Chão quase preto `#0A0A0B`; um **holofote** de cima: cone suave de luz branca (gradiente radial/linear, 6-10% de opacidade) no centro.
- **Skyline** ao fundo: retângulos cinza translúcidos (prédios) de alturas variadas, opacidade 8-18%, com grade fina de janelas, alinhados num horizonte a ~55-60% da altura; duas camadas com paralaxe lenta (profundidade).
- **Piso refletivo**: tudo que está no chão tem reflexo espelhado embaixo (opacidade 25-35%, sumindo em gradiente) e uma **poça de luz âmbar** nos pés do protagonista (radial `rgba(242,181,60,0.25)`).
- Poeira/partículas: no máximo algumas, fixas por seed, quase invisíveis. Nada de neon, lens flare ou gradiente roxo/azul.

## Personagens (desenhados em SVG/HTML, nunca gerados por IA)

- **Pictograma**: cabeça redonda + corpo e membros como cápsulas arredondadas (`stroke-linecap: round`), sem rosto.
- **Protagonista** = branco `#F4F4F2` com brilho suave (`drop-shadow` 0 0 12px branco a 35%). **Os outros** = cinza `#7C7C80` (mais escuros = mais distantes).
- Construa um boneco reutilizável (um `<g>` com articulações: ombro, cotovelo, quadril, joelho) e anime as poses com GSAP em rotações das articulações: em pé, andando (ciclo de 4 poses), sentado à mesa, dormindo (zZ), braços para cima (vitória), mão no queixo, braços cruzados, cabisbaixo, apontando.
- Objetos em **traço branco** 3-4 px, cantos arredondados: mesa, notebook, luminária (cone âmbar), relógio, celular com gráfico, pote/jarro, carro, porta, mesa com cloche, calendário, envelope, moedas, coroa, troféu, barras de "fome".

## Cores de destaque (com significado, nunca decoração)

- **Âmbar/dourado `#F2B53C`**: o conceito que vale (etiquetas, moedas, luz, palavra-chave positiva).
- **Vermelho `#E5484D`**: o que custa ou machuca (rejeição, X, curtidas, "duro", barra de fome do concorrente).
- Branco e cinzas para todo o resto.

## Etiquetas (o elemento-assinatura)

- **Pílula cheia âmbar** com texto preto, Montserrat 800-900, MAIÚSCULAS, 28-40 px (`MAIS UMA HORA.`, `OBSESSÃO`); com rabinho de balão quando aponta para um boneco.
- **Pílula contorno** escura com borda branca 2 px e texto branco pequeno (`TALENTO`, `FAMINTO`, `CONCORRENTE`).
- **Pílula vermelha** para o negativo (`CURTIDA ×`, `REJEIÇÃO`, `HÁ ANOS`).
- **Contadores** dentro de pílula que sobem número a número (`LIGAÇÕES: 18` → `47`, `R$ 1.240`).
- Entram com mola (`back.out(1.6)` em escala 0.6 → 1, 0.35 s) e um "pop".

## Legenda no topo (sincronizada com a voz)

- Fica na faixa segura do topo: centro horizontal, y ≈ 300-480 (dentro de 288-1248 do 9:16).
- Dois níveis por frase:
  1. linha de apoio: Inter/Montserrat 600, 44-48 px, branco;
  2. linha de impacto: Montserrat 900 (ou Archivo Black), 84-96 px, MAIÚSCULAS, branco com brilho leve, ou
     **Playfair Display itálico** 64-72 px para a virada irônica ("e largou na frente?", "não gasta um centavo.").
- **Revelação palavra por palavra**: a frase inteira já está escrita em cinza escuro `#3A3A3C` e cada palavra acende para branco (ou âmbar/vermelho, se for a palavra-chave) no instante em que é falada, com blur 4 → 0 px em 0,1 s. Tempos vêm da transcrição da narração (nunca chutados).
- Palavrões: censurados com asterisco (`C*RALHO`, `M*RDA`), se o usuário quiser esse tom.

## Movimento

- Câmera quase parada: um push lento (escala 1.00 → 1.04 numa cena) ou um pan curto de paralaxe; nada de zoom constante.
- Objetos e etiquetas entram com mola (amortecimento ~0.7); números contam; bonecos andam com ciclo simples.
- Transições: corte seco na frase (a maioria), troca com blur no mesmo palco, e no máximo **um** flash branco (cena invertida, fundo branco, bonecos pretos) no momento de choque do roteiro.
- Efeitos sonoros só com causa visível: pop (etiqueta), tick (contador), whoosh (troca de cena rápida), clink (moedas), riser → impacto (o clímax, uma vez).

## Estrutura do roteiro (escreva sempre um roteiro novo)

Regra do usuário: **todo vídeo abre com uma pergunta-gancho, prende a atenção até o fim e fecha com uma pergunta
para gerar comentários.** Esqueleto (35-45 s, 85-105 palavras):

1. **Gancho-pergunta** (0-2,5 s, primeira frase): uma pergunta direta, específica e que incomoda, sobre a vida de quem
   assiste ("Por que quem ganha menos que você junta mais dinheiro?", "Quantas horas o seu celular te roubou hoje?").
   Nada genérico ("Você quer ter sucesso?"). O vídeo **precisa responder** a pergunta: nada de isca falsa.
   Na tela: a pergunta **já acesa no frame 0** (é a capa no feed; `captions` com `prelit=(0,)`, o padrão), uma
   interrogação dourada grande atrás do herói (`qmark`) e o herói reagindo (mão no queixo/braços cruzados).
2. **Promessa / laço aberto** (logo depois, 1 frase): diga o que vem e segure a resposta para o fim
   ("A resposta está num número que quase ninguém faz a conta.", "No final eu te mostro o que muda tudo.").
3. **Desenvolvimento com ritmo**: cena nova a cada 2-3 s; cada frase muda algo na tela (objeto, etiqueta, número, pose).
   Use contraste (cinza x branco, vermelho x dourado) e um número concreto que cresce.
4. **Quebra de padrão no meio** (~40-55% do vídeo): uma frase curta que reacende a atenção
   ("Mas aqui vem a parte que ninguém te conta."), com uma mudança visual forte (flash branco único do vídeo, zoom, cena invertida).
5. **Resposta/virada** (~70-80%): entrega o que o gancho prometeu, com o número ou a imagem mais forte (impacto sonoro aqui).
6. **Pergunta para comentários** (últimos 4-5 s): pergunta fácil de responder em uma palavra ou número, ligada ao tema
   ("Qual hábito de 1% você começa hoje? Comenta aqui.", "Quantas horas de tela você teve hoje? Responde aqui embaixo.").
   Na tela: o balão de comentário (`comment`) com a pergunta curta, entrando com pop, e o herói apontando para ele.
   Fica no ar até o fim (≥ 2,5 s), sem fade antes; sem fade-out longo (o último frame é o balão).

Regras de retenção: frases curtas (≤ 12 palavras); nada de introdução ("Olá", "Neste vídeo"); o primeiro segundo já tem
movimento; nenhum trecho de 3 s sem mudança visual; nada de prometer o que o vídeo não entrega.

Mostre o roteiro (frases + o que aparece em cada cena) ao usuário antes de gerar voz e mídia, a menos que ele peça para ir direto.

## Pipeline neste projeto

1. `npx hyperframes init videos/<slug> --skip-skills --skill=hyperframes` (launcher em `.claude/skills/hyperframes/scripts/plugin-cli.mjs`).
2. Vendorizar GSAP (`npm pack gsap@3.15.0` → `assets/vendor/gsap.min.js`): o CDN jsdelivr é bloqueado neste ambiente.
3. **Narração**: ElevenLabs (`creative_generate_speech`, voz pt-BR escolhida em `creative_list_voices`), modelo multilingual. O plano Free tem cota mensal de caracteres: confira com `account_get_usage` antes.
4. **Tempos das palavras**: `creative_transcribe_audio` (ElevenLabs Scribe) ou `npx hyperframes transcribe`; gere `transcript.json` e derive os `data-start` de cada palavra.
5. **Música**: ElevenLabs Music (`eleven_music_v2_5`, instrumental, duração = vídeo). Efeitos: bundled em `.claude/skills/media-use/audio/assets/sfx/` ou ElevenLabs SFX.
6. Desenhar palco, bonecos e objetos dentro das cenas (`compositions/<cena>.html`, uma por frase ou bloco). Use a biblioteca
   `tools/bonecos.py` (`Video`, `fig`, `pill`, `pool`, `clock`, poses, legenda, mixagem): o `build.py` de cada vídeo só define
   roteiro, cenas e efeitos. Modelo completo (com gancho e pergunta final): `videos/2026-12-06-um-por-cento/build.py`. Zona segura de texto: x ≤ 780 abaixo de y 840.
7. `check --json` → `snapshot` → revisão (`REVIEW.md`) → `render --quality delivery -o renders/<slug>.mp4`.
   Na entrega, sempre envie junto as **5 melhores hashtags** do vídeo e salve-as em `HASHTAGS.md` (regras em `CLAUDE.md` da raiz).
8. Baixar arquivos do ElevenLabs exige o host `elevenlabsusercontent.com` liberado no ambiente (já está).

Imagens e vídeos gerados por IA **não** são necessários neste formato (e o plano Free do ElevenLabs limita imagens por dia e não gera vídeo): tudo é vetor.

## Banido neste formato

- Copiar falas, cenas ou o @ do vídeo de referência; marca d'água de terceiros.
- Fotos realistas, 3D, gradientes coloridos, glassmorphism, emojis no lugar de objetos desenhados.
- Mais de duas cores de destaque; vermelho usado como enfeite.
- Legenda fora da faixa segura ou texto que se move depois de pousar.

## Rotina diária automática (tarefa agendada, sem ninguém olhando)

Uma tarefa agendada abre uma sessão nova todo dia e pede um vídeo. Siga estes passos sem parar para perguntar:

1. **Repositório**: trabalhe na branch `claude/heygen-hyperframes-skill-7v2rt1` de `ezequielefutebol-collab/gerador-de-videos-ia`
   (é onde estão esta skill, `tools/` e `biblioteca/`). Se o repositório não estiver na sessão, anexe com `add_repo` (push) e clone.
2. **Tema**: o primeiro item sem `[x]` em `videos/PAUTA.md`. Pasta: `videos/AAAA-MM-DD-<slug-do-tema>`.
3. **Roteiro original** (pt-BR, falando com "você"), seguindo "Estrutura do roteiro": pergunta-gancho na 1ª frase,
   laço aberto, quebra de padrão no meio e **pergunta para comentários no fim**; 7-9 cenas, 85-105 palavras, 35-45 s;
   todo número conferido com conta.
   Salve em `roteiro.txt`: **uma frase curta por linha**, linha em branco entre cenas (o corte de cena cai ali).
4. **Narração e trilha** (nunca gerar cobrança):
   - Se as ferramentas do ElevenLabs estiverem disponíveis e `account_get_usage` mostrar **≥ 1.200** créditos livres
     (`character_limit − character_count`): voz `ZXKUhnlfUSVLfD9wLfyd` (eleven_v4, 1 take), Scribe para os tempos, trilha
     `eleven_music_v2_5` instrumental com a duração do vídeo (fluxo igual a `videos/foco-rotina`).
   - Senão (padrão hoje): `pip install -q kokoro-onnx soundfile`, depois
     `python3 tools/narrar_local.py videos/<pasta> videos/<pasta>/roteiro.txt` (voz `pm_alex`, gera `narracao.mp3` +
     `transcript.json`) e `python3 tools/trilha.py videos/<pasta> <duração do vídeo>` (biblioteca, sem créditos).
5. **Cenas**: `init` do HyperFrames na pasta, copie `gsap.min.js` de `videos/foco-rotina/assets/vendor/`, copie os SFX que
   usar de `.claude/skills/media-use/audio/assets/sfx/`, escreva `build.py` com `tools/bonecos.py`
   (modelo: `videos/2026-12-06-um-por-cento/build.py`, com `qmark` e `comment`; ajuste `narr_dur`, `music_dur` e os índices de palavra ao novo transcript).
6. **Qualidade**: `check --json` sem erros; `snapshot` de todas as cenas; corrija P0/P1 (texto cortado, etiqueta sobre boneco,
   fora da zona segura); `render --quality delivery`; confira com `ffprobe` e `audio --json` (sem clipping, −16 a −12 LUFS).
7. **Entrega**: `HASHTAGS.md` (5 hashtags, regras do `CLAUDE.md` da raiz), `REVIEW.md` curto, marque o tema em `PAUTA.md`,
   commit e push na mesma branch (antes: `git fetch origin <branch> && git merge --no-edit FETCH_HEAD`).
   Envie o MP4 com `SendUserFile` e termine com uma mensagem curta: título, a pergunta-gancho, o roteiro em tópicos,
   a pergunta para comentários (sugira fixá-la como 1º comentário) e as 5 hashtags prontas para copiar.
8. Se algo falhar sem conserto (render, rede), entregue o que deu e diga em uma linha o que faltou; nunca invente resultado.
