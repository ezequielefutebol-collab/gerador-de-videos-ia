# Rotina "Do Zero": 3 vídeos por dia no TikTok
Histórias curtas de dinheiro e mentalidade com bonecos palito, em português do Brasil. O usuário autorizou publicar 3 por dia em 2026-12-28.
A conta de destino está só na tarefa agendada, nunca neste repositório (é público).

## Criar (uma vez por dia, 3 vídeos)
1. Leia `README.md`, `PAUTA_DOZERO.md`, `FILA_DOZERO.json` e use `aumento.py`, `naos.py` e `so.py` como modelo.
2. **Duração: cerca de 40 s** (38 a 45 s). O usuário não entendeu os de 22 s: explique cada passo, uma ideia por frase, palavras simples,
   números na tela (quanto entra, quanto sai, quanto sobra) e fala calma. Se a narração sair rápida, use `atempo` entre 0.88 e 0.96.
3. História original: não use corte, roteiro, nome ou marca de outra pessoa. Sem promessa de ganho e sem indicar investimento. Números só como exemplo, e a conta tem que fechar.
4. Gancho no primeiro segundo, virada no meio, pergunta no final. Texto entre y=300 e y=560; nada importante abaixo de y=1700.
5. Voz: ElevenLabs `creative_generate_speech`, `eleven_v4`, voice_id `ZXKUhnlfUSVLfD9wLfyd`, `generations_count` 1, uma chamada por vídeo.
6. Música: `creative_generate_in_flow`, `node_type` music, `eleven_music_v2_5`, {"duration_seconds": 45, "instrumental": true}, no máximo **uma nova por dia**.
   Nos outros dois vídeos, reaproveite uma de `musicas/` (já com volume corrigido), sem repetir a mesma em menos de 4 dias.
   Estilos aprovados: trap escuro gótico, treino 120 BPM, hip hop cinematográfico. Nada lento, triste ou com eco. Diga em que segundo vem a virada.
7. Custo desde 2027-01-01 (acabou o desconto de 50%): voz ~480 créditos, música 675. Com uma música nova por dia: ~2.100 por dia. O saldo renova por volta do dia 25. Confira o saldo antes; com menos de 5.000, pare e avise o usuário.
8. Confira quadros de todas as cenas (texto cortado, rosto coberto, sobreposição), renderize, passe no `mixar.sh` e confira o MP4: 1080x1920, com áudio, 38 a 45 s.
9. Legenda + 5 hashtags em português em `legendas.md`; item na fila; commit e push. Envie os MP4 ao usuário.

## Publicar (3 horários por dia, um vídeo por vez)
1. Atualize a branch e pegue o primeiro item com status `pronto` em `FILA_DOZERO.json`. Se não houver, não publique nada e avise.
2. Mude para `publicando`, commit e push **antes** de chamar a publicação. Assim uma repetição nunca posta duas vezes.
3. Confirme que o link `https://raw.githubusercontent.com/<repo>/<commit>/<arquivo>` responde 200 e publique uma vez, com `is_ai_generated` true.
4. Deu certo: `publicado`, com data e hora. Deu erro ou resposta incerta: olhe o histórico de ações; não repita sem ter certeza de que não saiu.

## Conferir (todo dia, antes de criar)
1. Compare a fila com o histórico de ações do Windsor: os 3 de ontem saíram? Anote o que faltou e avise o usuário.
2. Item preso em `publicando`: se o histórico mostra que saiu, marque `publicado`; se mostra que não saiu, volte para `pronto`. Na dúvida, não mexa e avise.
3. Reserva: a fila deve ter sempre 3 vídeos prontos além dos do dia, para um problema na criação não deixar um dia sem post.

## Ajustar horários (pedido pelo usuário em 2026-12-28)
Horários iniciais, em Brasília: 8:41 (manhã), 11:41 (meio-dia) e 16:41 (tarde). Um vídeo em cada período, sempre.
1. Leia as visualizações por vídeo no Windsor (`tiktok_organic`) e use só vídeos com 48 h ou mais. Compare pela mediana de cada horário.
2. Com 5 vídeos ou mais em cada horário, troque o pior se ele render pelo menos 25% menos que o melhor. Fique no mesmo período:
   manhã 6:41, 7:41, 9:41; meio-dia 12:41, 13:41; tarde 15:41, 17:41, 18:41. Se um período inteiro for fraco, sugira a noite ao usuário.
3. Troque um horário por vez e espere mais 5 vídeos no novo antes de comparar de novo. Se o novo for pior, volte ao anterior.
4. Vídeo com visualizações impulsionadas não entra na comparação de horário, tema nem hashtag. O usuário avisou em 2026-12-28 que impulsionou um
   (provavelmente "A moeda", o único no ar naquele dia). Se outro vídeo destoar muito dos demais, pergunte antes de usar.
5. Poucos dados ou diferença pequena: não mexa e diga "ainda testando". O tema do vídeo também muda o resultado.

## Hashtags (sempre exatamente 5, pedido pelo usuário em 2026-12-28)
- 2 amplas do nicho: #dinheiro, #empreendedorismo, #motivação, #sucesso ou #vendas.
- 2 do público: #educaçãofinanceira, #finançaspessoais, #mentalidade, #empreender ou #vendedor.
- 1 do assunto exato do vídeo (#salário, #dívidas, #cartãodecrédito...). Só use a que combina com a história; nada de #fyp ou #viral.
- Toda semana compare os conjuntos dos vídeos mais e menos vistos e repita os melhores. A API não mede hashtag isolada: trate como pista, não como prova.
