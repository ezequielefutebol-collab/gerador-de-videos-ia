# Rotina diária: 2 vídeos
Dois motivacionais com bonecos palito, em português do Brasil. Os dois do dia devem ter ganchos e metáforas diferentes.

## 1. Analisar
Com o conector de Instagram do Windsor (`get_data`, `last_28dT`), leia por post: timestamp, media_id, media_caption, media_views,
media_reach, media_reel_avg_watch_time (ms), media_reel_skip_rate, media_shares, media_saved, media_like_count, media_comments_count.
- **Abertura:** `skip_rate` é a % que pulou nos 3 primeiros segundos. Alto em relação aos outros posts = trocar o tipo de gancho.
- **Onde largam:** a API não dá a curva segundo a segundo. Compare o tempo médio com o roteiro e diga em que cena a média cai. É estimativa; apresente assim.
- **Horário:** a API não informa seguidores online. Compare o alcance de posts com 48 h ou mais, por horário de Brasília (use a mediana).
  Começa em 12h e 17h. Com 8 posts ou mais em cada horário, se um render pelo menos 25% menos que o outro, troque o pior pelo próximo
  candidato: 19h, 21h, 7h, 9h. Mantenha o melhor. Repita a comparação a cada 8 posts do horário novo. Para trocar, mude o horário da
  tarefa "Publicar vídeo 1" ou "Publicar vídeo 2" com `update_trigger` e avise o usuário (a bio pode citar horários).
  Se o usuário mandar print dos horários ativos do app, isso vale mais que a estimativa.
- Mude uma coisa por vez (gancho, duração, com ou sem voz, ou horário), para saber o que causou a diferença.
- Registre a conclusão em `APRENDIZADOS.md`, sem nome da conta nem números. Se o conector falhar, diga isso e siga para os vídeos.

### Decisão pelos números (autonomia dada pelo usuário em 2026-12-26)
Escolha sozinho música, tema, gancho e horário; não peça para o usuário escolher. Todo dia, nesta ordem:
1. **3 primeiros segundos:** ordene os posts por `skip_rate` (vem em fração: 0.40 = 40%). Compare o que muda entre os melhores e os piores
   usando `gancho`, `musica` e `voz` da `FILA.json`. O gancho de hoje parte do melhor; o do pior não se repete.
2. **Onde largam:** tempo médio ÷ duração, e a cena do roteiro nesse segundo (estimativa). Antes desse ponto, ponha uma virada visual ou corte a cena.
   Se o usuário mandar print da curva de retenção do app, use a queda real no lugar da estimativa.
3. **Engajamento:** (curtidas + comentários + salvamentos + compartilhamentos) ÷ alcance. Só compare posts com 24 h ou mais.
4. Os 2 vídeos do dia diferem em uma variável de propósito (tipo de gancho ou estilo de música). Menos de 6 posts por opção = "ainda testando".

## 2. Criar
- **Leia primeiro `vision/GUIA.md`** (padrão criativo permanente pedido pelo usuário em 2026-12-27): vale para história, gancho, imagem, texto, som em camadas,
  linha do tempo antes de produzir e conferência final. Onde medida, duração ou publicação forem diferentes, nos diários vale esta rotina.
- Leia `README.md`, `APRENDIZADOS.md`, `PAUTA.md`, `engine.py` e use `palavra.py` (narrado) e `chama.py` (sem voz) como modelo.
- Roteiro original, 25 a 45 s. Não copie roteiro, personagem ou marca de outro criador. Fatos conferidos em fonte confiável.
- Gancho nos 2 primeiros segundos, uma virada no meio e uma pergunta no final. Texto entre y=330 e y=760; nada importante abaixo de y=1600.
- Voz: ElevenLabs `creative_generate_speech`, `eleven_v4`, voice_id `ZXKUhnlfUSVLfD9wLfyd`, `generations_count` 1, uma única chamada por vídeo.
  Só com 2.000 créditos livres ou mais; senão, faça sem voz. A resposta final traz a URL do áudio e o tempo de cada palavra. Baixe para `audio/`.
- Música (estilo aprovado pelo usuário em 2026-12-26): uma faixa original por vídeo no ElevenLabs, `creative_generate_in_flow`, `node_type` music,
  `eleven_music_v2_5`, `model_parameters` {"duration_seconds": 30, "instrumental": true}, ~225 créditos, uma chamada por vídeo. Não cite nem imite artista ou música.
  Estilos: (a) trap escuro gótico, sinos/órgão, 808 distorcido, 140 BPM; (b) treino/motivação, arpejo de sintetizador escuro, grave pulsante, 120 BPM,
  virada heroica; (c) hip hop cinematográfico que fica triunfante. Não usar lenta, triste, com eco (reprovada). Pedir melodia forte já no primeiro
  segundo e virada no segundo exato da virada do vídeo. Sem voz: música em -14 LUFS. Com voz: voz em -15 LUFS, música em -20 LUFS com sidechain leve.
  Substitui a trilha sintetizada do `engine.py`. Se a geração falhar, use a do `engine.py`. Vídeo narrado: `python3 engine.py nome saida.mp4` e depois
  `mixar.sh` põe a música sob a voz (modelos: `balde.py`, `porta.py`). Não suba a faixa de música avulsa. Com música de IA, `ia` = true na fila.
- Confira quadros com `engine.py folha` (cada cena: sobreposição, texto cortado, rosto coberto), corrija, renderize os dois em paralelo.
- Verifique o MP4: 1080x1920, áudio presente, volume, arquivo abaixo de 40 MB.

## 3. Hashtags
Exatamente 5, em português, ligadas ao tema do vídeo: 1 ampla, 3 do nicho, 1 específica do assunto. Varie entre os posts; nada de #fyp ou #viral.
A API não mede hashtag isolada, então não afirme que uma "funcionou".

## 4. Entregar
Marque a pauta, acrescente a legenda em `legendas.md`, commit e push na branch. Envie os 2 MP4 com legenda e hashtags em bloco de código
e um resumo curto da análise. Ponha os dois em `FILA.json` (ordem de publicação) e faça push:
`{"data": "AAAA-MM-DD", "slot": 1 ou 2, "arquivo": "palito/videos/x.mp4", "commit": "<hash completo que contém o vídeo>", "legenda": "...", "capa_ms": 3000, "ia": true, "status": "pronto", "link": null, "story": null, "gancho": "pergunta|afirmação|situação", "musica": "a|b|c|engine", "voz": true, "duracao": 26}`

## 5. Publicar (automático, autorizado pelo usuário em 2026-12-25)
Só os 2 vídeos do dia, só na conta definida na tarefa, um por horário.
1. Atualize a branch e pegue em `FILA.json` o item de hoje com o slot da tarefa e status "pronto". Se não houver, não publique outro no lugar: avise.
2. Veja em `get_data` se essa legenda já saiu nos últimos 3 dias. Se saiu, só corrija o status.
3. Confirme que `https://raw.githubusercontent.com/<dono>/<repo>/<commit>/<arquivo>` responde 200 e publique com `instagram_create_video_post`
   (legenda, `thumb_offset` = capa_ms, `is_ai_generated` = ia).
4. Timeout não é falha: confira `get_action_history` e `get_data` antes de qualquer nova tentativa. No máximo 1 nova tentativa, e só se confirmado que não saiu.
5. Com o Reels confirmado no ar, publique o mesmo vídeo nos Stories com `instagram_create_story` (mesma URL; máximo 60 s e 100 MB).
   Autorizado pelo usuário em 2026-12-25. Uma vez por vídeo: se `story` já tiver um id, não repita. Em timeout, confira antes
   `get_action_history` e `get_data` (story_id, story_timestamp). Se o Reels não saiu, não poste o story. Se só o story falhar, avise e não mexa no Reels.
6. Grave status "publicado", o link e o id do story, faça push e avise o usuário em uma linha com o link.
Se o usuário pedir para segurar ou trocar um vídeo, mude o status para "segurar" e não publique.
