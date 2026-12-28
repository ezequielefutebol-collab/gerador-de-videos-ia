# Rotina "Suspense": 2 histórias por dia no TikTok
Suspense animado em 2D, português do Brasil. O usuário pediu em 2026-12-28: 2 por dia, **no mínimo 1 minuto cada**, mesma entonação e o melhor do suspense no fim.
A conta de destino está só na tarefa agendada, nunca aqui (repositório público). Cada execução cria UM vídeo e publica UM vídeo.

## 0. Antes
- `git pull` da branch `videos/suspense`. Leia `suspense/FILA.json`: temas já feitos e item preso em `publicando`.
- Saldo do ElevenLabs (`account_get_usage`: limite menos usado). Com menos de 5.000, não gere nada: avise e pare.

## 1. Roteiro
- 190 a 210 palavras (dá 62 a 72 s nesta voz). História original, sem copiar roteiro, personagem ou marca de ninguém. Não repita ideia, lugar ou virada da fila.
- Começa com pergunta e gancho. Frases médias e ligadas. Uma falsa solução perto do fim ("era só...") e a virada mais forte na última frase.
- Terror leve: sem sangue, sem morte mostrada, sem suicídio ou automutilação, sem criança em perigo, sem pessoa ou caso real.

## 2. Voz
- `creative_generate_speech`, `eleven_v4`, voice_id `Ulz1cYdFt4qKj0f93xm9`, `generations_count` 1, UMA chamada (cerca de 600 créditos). Nunca repita para "tentar de novo".
- Comece com `[mysterious, engaging storytelling]` e use poucas marcas: [curious] [nervous] [short pause] [surprised] [relieved] [scared].
- `creative_transcribe_audio` (`eleven_scribe_v1`, `connect_from` = nó da voz) e `creative_get_flow_run_status`: traz início e fim de cada palavra. Ignore as marcas entre colchetes.
- Duração abaixo de 60 s: segure o final da animação até passar de 62 s.

## 3. Animação (modelo: `suspense/bilhete/`)
- Copie a pasta para `suspense/<nome>/`. `motor.js` traz personagens (`LEO`, `PP`, `man`, `back`, `face`), desenho, câmera e legenda: não mude. `h.js` é a história: palavras em `W`, cenas em `SC`, amarelas em `HOT`.
- Cenas novas para cada história, uma a cada 2 a 4 s, trocando junto com a fala. Nada importante abaixo de y=1700; a legenda fica em y=1440 a 1530.
- Não mostre a virada antes da fala. Texto de bilhete usa `esc()`, que cabe na folha.
- Quadros: `python3 r.py s folha.png 1 2 3 </dev/null` (6 por linha). Olhe TODAS as cenas e corrija texto cortado, rosto coberto e revelação antecipada.
- Trilha: adapte `m.py` (D = duração; efeitos no segundo exato de cada ação) e rode `python3 m.py`: gera `bed.wav`.
- Vídeo: `python3 r.py v p1.mp4 0 N </dev/null` em duas metades ao mesmo tempo (30 quadros por segundo), junte com `-f concat`, ponha `bed.wav` e exporte `suspense/semvoz/<nome>.mp4` (crf 21). Leva cerca de 5 min.

## 4. Juntar a voz (o ambiente não baixa áudio do ElevenLabs)
1. Commit e push do mp4 sem voz. `creative_attach_reference_file` no mesmo flow, com a URL raw.githubusercontent.com do commit.
2. `creative_execute_sandbox` com os dois nós (voz.mp3 e v.mp4), saída em `$OUT`; DUR = duração e FIM = fim da fala:
   `[1:a]aresample=44100,pan=stereo|c0=c0|c1=c0,loudnorm=I=-14.5:TP=-2,aresample=44100,apad=whole_dur=DUR,asplit[v][s];[0:a]volume='if(lt(t,FIM),0.21,0.42)':eval=frame[b];[b][s]sidechaincompress=threshold=0.05:ratio=2:attack=20:release=300[d];[d][v]amix=2:normalize=0:duration=first,alimiter=limit=0.84:level=0[a]`
   Confira: 1080x1920, com áudio, 60 s ou mais, volume perto de -15 LUFS. O 0.21 vale para `bed.wav` em cerca de -12 LUFS.
3. `creative_generate_in_flow`, `node_type` composition, `eleven_composition`, `connect_from` = nó do resultado (0 créditos). O link do mp4 sai em `creative_get_flow_run_status`.

## 5. Publicar
1. Ponha o item em `FILA.json` com status `publicando`, commit e push antes de publicar.
2. `tiktok_organic_create_video_post` uma vez, `is_ai_generated` true, link novo da composição. Legenda: gancho em 1 linha sem contar o final, uma pergunta para comentar e exatamente 5 hashtags do tema (sem #fyp ou #viral).
3. Deu certo: `publicado` com data e hora, commit e push. Erro ou resposta incerta: veja `get_action_history` e não repita sem certeza de que não saiu.

## 6. Avisar
Título, link do vídeo, saldo do ElevenLabs. Curto, em português simples.
