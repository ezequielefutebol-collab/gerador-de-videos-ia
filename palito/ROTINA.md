# Rotina diária: 2 vídeos
Dois motivacionais com bonecos palito, em português do Brasil. Os dois do dia devem ter ganchos e metáforas diferentes.

## 1. Analisar
Com o conector de Instagram do Windsor (`get_data`, `last_28dT`), leia por post: timestamp, media_id, media_caption, media_views,
media_reach, media_reel_avg_watch_time (ms), media_reel_skip_rate, media_shares, media_saved, media_like_count, media_comments_count.
- **Abertura:** `skip_rate` é a % que pulou nos 3 primeiros segundos. Alto em relação aos outros posts = trocar o tipo de gancho.
- **Onde largam:** a API não dá a curva segundo a segundo. Compare o tempo médio com o roteiro e diga em que cena a média cai. É estimativa; apresente assim.
- **Horário:** a API não informa seguidores online. Compare o alcance de posts com 48 h ou mais, agrupados por horário de Brasília.
  Comece com 12h e 17h. Só declare um horário melhor com pelo menos 8 posts em cada; antes disso, diga que ainda está medindo.
- Mude uma coisa por vez (gancho, duração, com ou sem voz, ou horário), para saber o que causou a diferença.
- Registre a conclusão em `APRENDIZADOS.md`, sem nome da conta nem números. Se o conector falhar, diga isso e siga para os vídeos.

## 2. Criar
- Leia `README.md`, `APRENDIZADOS.md`, `PAUTA.md`, `engine.py` e use `palavra.py` (narrado) e `chama.py` (sem voz) como modelo.
- Roteiro original, 25 a 45 s. Não copie roteiro, personagem ou marca de outro criador. Fatos conferidos em fonte confiável.
- Gancho nos 2 primeiros segundos, uma virada no meio e uma pergunta no final. Texto entre y=330 e y=760; nada importante abaixo de y=1600.
- Voz: ElevenLabs `creative_generate_speech`, `eleven_v4`, voice_id `ZXKUhnlfUSVLfD9wLfyd`, `generations_count` 1, uma única chamada por vídeo.
  Só com 2.000 créditos livres ou mais; senão, faça sem voz. A resposta final traz a URL do áudio e o tempo de cada palavra. Baixe para `audio/`.
- Confira quadros com `engine.py folha` (cada cena: sobreposição, texto cortado, rosto coberto), corrija, renderize os dois em paralelo.
- Verifique o MP4: 1080x1920, áudio presente, volume, arquivo abaixo de 40 MB.

## 3. Hashtags
Exatamente 5, em português, ligadas ao tema do vídeo: 1 ampla, 3 do nicho, 1 específica do assunto. Varie entre os posts; nada de #fyp ou #viral.
A API não mede hashtag isolada, então não afirme que uma "funcionou".

## 4. Entregar
Marque a pauta, acrescente a legenda em `legendas.md`, commit e push na branch. Envie os 2 MP4 com legenda e hashtags em bloco de código
e um resumo curto da análise. **Não publique sem o ok do usuário na conversa.** Com o ok: `instagram_create_video_post`, vídeo pela URL
raw.githubusercontent.com do commit, `is_ai_generated` true se houver voz sintética. Se der timeout, confira `get_action_history` e `get_data` antes de repetir.
