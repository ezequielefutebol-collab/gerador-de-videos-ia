#!/usr/bin/env python3
"""Prepara a trilha de um vídeo a partir da biblioteca (biblioteca/trilhas/), sem gastar créditos.

Uso: python3 tools/trilha.py videos/<slug> <duração_s> [--nome <arquivo da biblioteca>]
Sem --nome, escolhe a trilha da biblioteca menos usada (registro em biblioteca/trilhas/uso.json).
Se a trilha for mais curta que o vídeo, repete com crossfade de 1,5 s. Sai em assets/audio/trilha.mp3 com fade-out.
"""
import argparse, json, os, subprocess

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIB = os.path.join(REPO, "biblioteca/trilhas")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode().strip())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("duracao", type=float); ap.add_argument("--nome")
    a = ap.parse_args()
    uso_p = os.path.join(LIB, "uso.json")
    uso = json.load(open(uso_p)) if os.path.exists(uso_p) else {}
    faixas = sorted(f for f in os.listdir(LIB) if f.endswith(".mp3"))
    nome = a.nome or min(faixas, key=lambda f: (uso.get(f, 0), f))
    src = os.path.join(LIB, nome)
    out = os.path.join(a.project, "assets/audio/trilha.mp3"); os.makedirs(os.path.dirname(out), exist_ok=True)
    d = dur(src)
    if d >= a.duracao:
        flt = f"atrim=0:{a.duracao},afade=t=out:st={max(0, a.duracao - 1.5)}:d=1.5"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", flt, "-q:a", "2", out], check=True)
    else:
        n = int(a.duracao // (d - 1.5)) + 1
        inputs = sum([["-i", src] for _ in range(n)], [])
        chain, last = [], "[0:a]"
        for i in range(1, n):
            chain.append(f"{last}[{i}:a]acrossfade=d=1.5[x{i}]"); last = f"[x{i}]"
        chain.append(f"{last}atrim=0:{a.duracao},afade=t=out:st={max(0, a.duracao - 1.5)}:d=1.5[o]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(chain), "-map", "[o]", "-q:a", "2", out], check=True)
    uso[nome] = uso.get(nome, 0) + 1
    json.dump(uso, open(uso_p, "w"), indent=1)
    print(json.dumps({"ok": True, "trilha": nome, "duracao": a.duracao}))


if __name__ == "__main__":
    main()
