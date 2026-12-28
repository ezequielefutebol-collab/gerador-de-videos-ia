# Bonecos palito — vídeos verticais motivacionais

- `engine.py` — motor: boneco articulado, letreiros, brilho neon, trilha sintetizada, renderização paralela.
- `palavra.py` — "Sua palavra" (50 s), narrado. Voz ElevenLabs em `audio/`, com o tempo de cada palavra em `palavra.json`.
- `chama.py` — "A chama" (33 s), só trilha e texto.
- `relogio.py` — "O relógio" (26 s), narrado. `ferrugem.py` — "Ferrugem" (25 s), sem voz.
- `moeda.py` — "A moeda" (24 s), narrado: o milionário que recomeça do zero.
- `aumento.py`, `naos.py`, `so.py` — histórias de 40 s, narradas. `tempo.py` encaixa as cenas no ritmo da narração.
- `ROTINA_DOZERO.md`, `PAUTA_DOZERO.md`, `FILA_DOZERO.json` — 3 vídeos por dia.
- `legendas.md` — legendas e hashtags prontas. `videos/` — MP4 finais (1080x1920, 30 fps).

```bash
pip install pycairo opencv-python-headless numpy   # e ffmpeg + fonte Inter
python3 engine.py palavra videos/sua_palavra.mp4         # renderiza
python3 engine.py folha palavra folha.jpg 1,5,12,20,30   # confere quadros
```

Vídeo novo: crie um módulo com `DUR`, `SHAKES`, `FLASHES`, `draw(c, t)` e `audio(path)`.
