#!/usr/bin/env python3
"""Narração grátis e local (Kokoro, voz brasileira) + tempos de cada palavra para a legenda.

Uso:
    python3 tools/narrar_local.py videos/<slug> roteiro.txt [--voice pm_alex] [--speed 1.08]

roteiro.txt: uma frase por linha; linha em branco = pausa maior (troca de bloco).
Gera em videos/<slug>/: assets/audio/narracao.mp3 e transcript.json ({"words": [...]}, mesmo formato do ElevenLabs Scribe).

Como não há transcrição local neste ambiente (huggingface bloqueado), cada frase é sintetizada separadamente:
o início e o fim de cada frase são exatos; dentro da frase, as palavras são distribuídas pelo tamanho
(com peso extra para vírgula e reticências). Requer: pip install kokoro-onnx soundfile.
"""
import argparse, json, os, subprocess, sys, tempfile, wave
import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LAUNCHER = os.path.join(REPO, ".claude/skills/hyperframes/scripts/plugin-cli.mjs")
SR_GAP, BLOCK_GAP = 0.16, 0.34


def read_wav(path):
    with wave.open(path, "rb") as w:
        sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(n)
    a = np.frombuffer(raw, dtype={2: np.int16, 4: np.int32}[sw]).astype(np.float32)
    a /= float(np.iinfo({2: np.int16, 4: np.int32}[sw]).max)
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr


def trim(a, sr, thr=0.012):
    win = max(1, int(sr * 0.01))
    env = np.convolve(np.abs(a), np.ones(win) / win, mode="same")
    idx = np.where(env > thr)[0]
    if len(idx) == 0:
        return a
    s, e = max(0, idx[0] - int(sr * 0.02)), min(len(a), idx[-1] + int(sr * 0.06))
    return a[s:e]


def tts(text, voice, speed, out):
    r = subprocess.run(["node", LAUNCHER, "tts", text, "-v", voice, "-l", "pt-br", "-s", str(speed), "-o", out, "--json"],
                       capture_output=True, text=True, cwd=REPO)
    line = (r.stdout.strip().splitlines() or ["{}"])[-1]
    res = json.loads(line) if line.startswith("{") else {}
    if not res.get("ok"):
        sys.exit(f"tts falhou: {r.stdout[-400:]} {r.stderr[-400:]}\n(Instale: pip install kokoro-onnx soundfile)")


def weight(w):
    k = len(w.strip(".,!?…;:")) + 2
    if w.endswith("...") or w.endswith("…"):
        k += 7
    elif w.endswith((",", ";", ":")):
        k += 3
    elif w.endswith((".", "!", "?")):
        k += 2
    return k


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project"); ap.add_argument("roteiro")
    ap.add_argument("--voice", default="pm_alex"); ap.add_argument("--speed", type=float, default=1.08)
    a = ap.parse_args()
    lines = open(a.roteiro, encoding="utf-8").read().splitlines()
    chunks, words, t, sr_all = [], [], 0.0, None
    with tempfile.TemporaryDirectory() as td:
        for k, line in enumerate(lines):
            line = line.strip()
            if not line:
                if chunks:
                    gap = BLOCK_GAP - SR_GAP
                    chunks.append(np.zeros(int(sr_all * gap), np.float32)); t += gap
                continue
            p = os.path.join(td, f"f{k}.wav")
            tts(line, a.voice, a.speed, p)
            x, sr = read_wav(p)
            sr_all = sr_all or sr
            x = trim(x, sr)
            dur = len(x) / sr
            ws = line.split()
            tot = sum(weight(w) for w in ws)
            c = t
            for w in ws:
                d = dur * weight(w) / tot
                words.append({"text": w, "type": "word", "start": round(c, 3), "end": round(c + d * 0.9, 3)})
                c += d
            chunks.append(x); t += dur
            chunks.append(np.zeros(int(sr * SR_GAP), np.float32)); t += SR_GAP
        audio = np.concatenate(chunks)
        wav_path = os.path.join(td, "narracao.wav")
        with wave.open(wav_path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr_all)
            w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
        out_dir = os.path.join(a.project, "assets/audio"); os.makedirs(out_dir, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav_path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ar", "44100", "-codec:a", "libmp3lame", "-q:a", "2", os.path.join(out_dir, "narracao.mp3")], check=True)
    json.dump({"words": words, "source": f"kokoro:{a.voice}"}, open(os.path.join(a.project, "transcript.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"ok": True, "words": len(words), "duration": round(t, 2)}))


if __name__ == "__main__":
    main()
