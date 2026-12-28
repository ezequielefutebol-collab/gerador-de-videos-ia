"""Encaixa cenas desenhadas num tempo base em uma narração mais longa.
mapa: [(segundo na narração original, segundo na cena)]; r: velocidade da voz (0.92 = 8% mais lenta)."""
import json, os
import numpy as np
from engine import Mix
D = os.path.dirname(os.path.abspath(__file__))
def palavras(nome, r): return [dict(text=w['text'], start=w['start']/r, end=w['end']/r) for w in json.load(open(f'{D}/audio/{nome}.json'))]
def mapa(m, r):
    n, o = zip(*m); return (lambda T: float(np.interp(T * r, n, o))), (lambda t: float(np.interp(t, o, n)) / r)
class M(Mix):
    def __init__(s, dur, inv): super().__init__(dur); s.inv, s.raw = inv, False
    def add(s, x, t, g=1.): super().add(x, t if s.raw else s.inv(t), g)
def _w(n):
    def f(s, t, *a, **k):
        t = t if s.raw else s.inv(t); old, s.raw = s.raw, True; getattr(Mix, n)(s, t, *a, **k); s.raw = old
    return f
for _n in ('boom', 'kick', 'tick', 'whoosh', 'riser', 'bell'): setattr(M, _n, _w(_n))
