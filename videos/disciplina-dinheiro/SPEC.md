# SPEC: Disciplina e dinheiro (formato video-bonecos)

GOAL:    o espectador sai com uma regra simples: disciplina diária + aporte constante = liberdade.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, 34,3 s (narração 32 s + 2,2 s de fecho)
CLOCK:   a narração (ElevenLabs, voz "Michael Bill", eleven_v4), com início em 0,2 s; tempos de cada palavra via Scribe (transcript.json).

ROTEIRO (original)
1. Você não precisa de mais motivação. Precisa de disciplina.
2. A motivação acorda quando quer. A disciplina acorda às cinco.
3. Enquanto os outros gastam tudo no fim de semana... você guarda quinhentos reais.
4. Parece pouco.
5. Mas quinhentos por mês, rendendo um por cento, durante dez anos... viram cento e quinze mil reais.
   (conta: 500 x ((1,01^120 - 1) / 0,01) = R$ 115.019, aporte no fim de cada mês)
6. Os outros vão chamar de sorte. Você vai saber que foi rotina.
7. Dinheiro não gosta de pressa. Gosta de constância.
8. Disciplina hoje. Liberdade amanhã.

CENAS (uma por frase, cortes na fronteira da frase)
- palco: boneco cinza "MOTIVAÇÃO" apaga; herói põe as mãos na cintura, etiqueta dourada "DISCIPLINA".
- quarto: duas camas; o cinza dorme (zZ); relógio gira até 05:00; o herói levanta num salto.
- gasto: três cinzas com sacolas, notas voando, etiqueta vermelha "FIM DE SEMANA"; herói põe uma moeda no pote, "R$ 500".
- pouco: o pote quase vazio de perto, "Parece pouco." em itálico.
- juros: 10 pilhas de moedas (uma por ano, altura = saldo real), "1% AO MÊS", "10 ANOS", contador até R$ 115.019.
- sorte: os cinzas apontam "SORTE?"; um calendário se enche de checks, etiqueta "ROTINA".
- pressa: o cinza corre e cai na escada ("PRESSA"); o herói sobe degrau por degrau ("CONSTÂNCIA").
- liberdade: braços para cima, anel dourado, brilhos, "LIBERDADE"; fade de 0,45 s no fim.

LOOK:    palco #0A0A0B, holofote 9%, skyline cinza em duas camadas com paralaxe (30 e 70 px no vídeo todo),
         reflexo no chão (-webkit-box-reflect, 30%), poça dourada nos pés do herói.
         Dourado #F2B53C = o que vale; vermelho #E5484D = o que custa. Legenda: Inter 700 40 px + Archivo Black 68 px.
SOM:     narração 1.0; trilha ElevenLabs Music 0.22 (cerca de 13 dB abaixo da voz); pop nas etiquetas, tick nas pilhas,
         moeda no pote, alarme às 05:00, whoosh na corrida, impacto grave no R$ 115.019, brilho na liberdade.
BANNED:  conteúdo, falas ou @ dos vídeos de referência; fotos/3D; glassmorphism; mais de duas cores de destaque.
