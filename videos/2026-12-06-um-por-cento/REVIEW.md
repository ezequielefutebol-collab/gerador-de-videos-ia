# REVIEW: 1% melhor por dia (vídeo de 06/12)

Render: `renders/um-por-cento.mp4`, 1080x1920, 30 fps, 30,7 s, 5,1 MB. Primeiro vídeo da rotina diária, feito à mão.

- Voz grátis local (Kokoro `pm_alex`, `tools/narrar_local.py`): créditos do ElevenLabs esgotados até 27/12.
  Tempos por frase exatos; palavras dentro da frase estimadas pelo tamanho.
- Trilha da biblioteca: `tensao-piano-ascendente.mp3` (`tools/trilha.py`).
- Contas: 1,01^365 = 37,8 (narrado "quase trinta e oito vezes"); 0,99^365 = 0,026 (contador mostra 0,03x).
- `check`: 0 erros. Avisos mantidos: contraste das palavras ainda não faladas; legenda inteira num arquivo.
- Som medido, não ouvido: −14,6 LUFS, true peak −1 dBTP, sem clipping.
- Corrigido na revisão: etiqueta "365 DIAS" no topo da tela (chaves extras no Python → `top:{576}px`), "+1% HOJE" fora da
  zona segura, cartão "R$ 1" curto demais para ler.
