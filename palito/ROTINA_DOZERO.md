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
6. Música: `creative_generate_in_flow`, `node_type` music, `eleven_music_v2_5`, {"duration_seconds": 45, "instrumental": true}, uma por vídeo.
   Estilos aprovados: trap escuro gótico, treino 120 BPM, hip hop cinematográfico. Nada lento, triste ou com eco. Diga em que segundo vem a virada.
7. Custo: ~600 créditos por vídeo. Confira o saldo antes; com menos de 5.000, pare e avise o usuário.
8. Confira quadros de todas as cenas (texto cortado, rosto coberto, sobreposição), renderize, passe no `mixar.sh` e confira o MP4: 1080x1920, com áudio, 38 a 45 s.
9. Legenda + 5 hashtags em português em `legendas.md`; item na fila; commit e push. Envie os MP4 ao usuário.

## Publicar (3 horários por dia, um vídeo por vez)
1. Atualize a branch e pegue o primeiro item com status `pronto` em `FILA_DOZERO.json`. Se não houver, não publique nada e avise.
2. Mude para `publicando`, commit e push **antes** de chamar a publicação. Assim uma repetição nunca posta duas vezes.
3. Confirme que o link `https://raw.githubusercontent.com/<repo>/<commit>/<arquivo>` responde 200 e publique uma vez, com `is_ai_generated` true.
4. Deu certo: `publicado`, com data e hora. Deu erro ou resposta incerta: olhe o histórico de ações; não repita sem ter certeza de que não saiu.
