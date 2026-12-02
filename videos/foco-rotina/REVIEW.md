# REVIEW: Foco e rotina

Render: `renders/foco-rotina.mp4`, 1080x1920, 30 fps, 33,4 s, H.264 + AAC, 5,3 MB.

## Roteiro (original) e cenas
1. "Seu problema não é falta de tempo. É falta de foco." → relógio "TEMPO" apaga, um feixe de luz fecha no herói, "FOCO".
2. "Você pega o celular pra ver uma coisa... e perde uma hora." → herói no celular, notificações vermelhas, relógio gira 1 h, "1 HORA".
3. "Cada interrupção custa mais de vinte minutos pra sua mente voltar." → mesa e notebook, o celular vibra, a barra de foco
   cai a quase zero e volta devagar, "+20 MIN". (Base: estudos de Gloria Mark, ~23 min para retomar a tarefa.)
4. "Enquanto isso, alguém com menos talento faz uma coisa só. Todo dia." → "MENOS TALENTO" levanta um muro, um tijolo por vez, "TODO DIA".
5. "Duas horas de foco por dia... viram setecentas e trinta horas por ano." → medidor enche, contador até 730 HORAS (2 x 365).
6. "Os outros chamam de rotina chata. Você chama de vantagem." → cinzas de braços cruzados, "CHATA"; o herói sobe num pódio, "VANTAGEM".
7. "Desliga o celular. Escolhe uma tarefa. Repete amanhã." → a tela apaga e o celular cai, cartão "UMA TAREFA" com check,
   anel dourado de repetição, braços para cima.

## Medido x só olhado
- `check`: 0 erros. Avisos mantidos: `contrast_aa_failure` (palavras ainda não faladas em cinza, efeito de "acender"),
  `timeline_track_too_dense` (todas as frases da legenda num só arquivo, como pede o formato).
- Olhado: snapshots de todas as cenas e frames decodificados do MP4.
- Som medido, não ouvido: −13 LUFS integrado, true peak −2 dBTP, sem clipping (voz 0.75, trilha 0.18).

## Corrigido na revisão
- P1: muro com fileiras desencontradas e etiqueta "TODO DIA" encostando na mão → muro alinhado, etiqueta à direita.
- P1: etiqueta "2 H / DIA" sob as mãos na comemoração → ela sai antes.

## Novidade técnica
- A parte genérica do formato foi para `tools/bonecos.py` (palco, bonecos, poses, etiquetas, legenda, mixagem).
  Este `build.py` só define roteiro, cenas e efeitos.
