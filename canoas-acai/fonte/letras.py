"""Alfabetos próprios das três propostas: cada letra é desenhada aqui, sem fonte instalada."""
from traco import *
import random

def larg(g): b = g.bounds; return b[2]-b[0]
def linha(gs, gap):
    """Compõe com kerning por par (distância óptica entre contornos)."""
    out, x = [], 0
    for i, g in enumerate(gs):
        g = af.translate(g, -g.bounds[0], 0)
        if i:
            k = gap[i-1] if hasattr(gap, '__len__') else gap
            ant = out[-1]
            lo, hi = ant.bounds[0], ant.bounds[2]+300
            for _ in range(22):
                m = (lo+hi)/2
                if af.translate(g, m, 0).distance(ant) < k or m < ant.bounds[0]+5: lo = m
                else: hi = m
            x = hi
        out.append(af.translate(g, x, 0))
    return out

# ------------------------------------------------ 1. CASCO (pena larga, caixa-alta)
def arco(cx, cy, rx, ry, a0, a1, n=40):
    return [(cx+rx*math.cos(math.radians(a)), cy+ry*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]

def caps():
    T = lambda g: tinta(g, 4, 3)
    G = -12
    C = T(pena(arco(62, 60, 43, 46, -38, -318), [33, 36, 38, 39, 38, 36, 32], 28, G, True))
    O = T(pena(arco(62, 60, 45, 46, -100, 262), [36, 40, 37, 40, 36], 28, G, True))
    def A(dx):
        corpo = P([(38+dx, 2), (78+dx, -1), (86, 22), (124, 116), (118, 121), (84, 121), (76, 101), (44, 102), (38, 120), (4, 121), (-1, 116), (32, 24)])
        olho = P([(59+dx/2, 36), (69, 76), (51, 77)]).buffer(2.4)
        return tinta(corpo, 5, 2).difference(olho)
    N = tinta(P([(1, 1), (42, 0), (74, 54), (73, 1), (112, -1), (111, 121), (73, 120), (38, 66), (39, 121), (0, 120)]), 5, 3)
    S = tinta(pena(arco(56, 34.5, 33, 24, -34, -266)+arco(56, 84.5, 36, 25, -86, 146), [22, 28, 34, 37, 39, 40, 39, 37, 34, 28, 22], [22, 23, 22, 23, 26, 27, 26, 23, 22, 23, 22], -4, True), 4, 2)
    I = tinta(P([(1, 0), (41, 1), (39, 60), (41, 120), (0, 121), (2, 60)]), 5, 2)
    return dict(C=C, A=A(0), N=N, O=O, A2=A(3), S=S, I=I)

# ------------------------------------------------ 2. CAROÇO (bagas + canoas recortadas)
def baixas():
    B = lambda x, y, r: af.rotate(af.scale(Point(x, y).buffer(r, 64), 1.0, .985), 12)
    corte = lambda x, y, L, W, a: canoa(x, y, L, W, a, .53).buffer(1, 24)
    haste = lambda x0, x1: tinta(P([(x0, 1), (x1, 0), (x1-1, 50), (x1+1, 100), (x0, 100)]), 9, 0)
    boca = P([(56, 43), (120, 20), (124, 68), (57, 57)])
    c = tinta(B(50, 50, 51).difference(U(corte(55, 50, 62, 25, 20), boca)), 4, 1)
    def a(t, y=50):
        cheio = tinta(U(B(50, 50, 51), haste(66, 105), P([(50, 80), (90, 80), (90, 100), (50, 100.2)]), P([(50, -.2), (90, 0), (90, 30), (50, 30)])), .5, 4)
        cheio = tinta(cheio.difference(P([(65, -6), (80, -6), (74, 17)])), 2.5, 1)
        return cheio.difference(corte(46, y, 62, 24, t))
    arcada = tinta(U(B(54, 51, 51), haste(0, 40), P([(20, 50), (105, 50), (105, 100), (20, 100)]), P([(20, .5), (55, 0), (55, 40), (20, 40)])), 6, 4)
    arcada = arcada.difference(P([(26, -6), (41, -6), (33, 17)]))
    n = tinta(arcada.difference(corte(52, 99, 124, 29, 6)), 2.5, 1)
    o = B(51, 50, 52).difference(corte(51, 50, 64, 25, 28))
    corpo = tinta(U(af.scale(Point(46, 32).buffer(1, 64), 43, 32.5), af.scale(Point(47, 67).buffer(1, 64), 46, 33.5)), 3, 26)
    s = tinta(corpo.difference(U(corte(75, 35, 72, 11.5, 80), corte(17, 66, 72, 11.5, 80))), 3, 1)
    i = haste(0, 40)
    return dict(c=c, a1=a(20), n=n, o=o, a2=a(14), s=s, a3=a(24), a4=a(17), i=i)

# ------------------------------------------------ 3. GOIVA (blocos entalhados)
def blocos(alt=150):
    k = alt/150
    J = lambda p: P([(x, y*k) for x, y in p]).buffer(0)
    C = J([(9, 3), (92, 0), (101, 9), (100, 57), (61, 61), (57, 42), (43, 57), (42, 96), (56, 111), (62, 92), (101, 96), (102, 143), (92, 151), (8, 149), (0, 139), (2, 12)])
    A = J([(28, 1), (80, 0), (108, 150), (68, 149), (63, 120), (43, 121), (39, 151), (0, 150)]).difference(J([(53, 42), (62, 90), (45, 91)]))
    N = J([(1, 0), (40, 2), (66, 72), (65, 1), (103, 0), (102, 150), (65, 149), (37, 80), (38, 151), (0, 149)])
    O = J([(20, 1), (83, 0), (104, 20), (103, 131), (85, 150), (19, 151), (0, 132), (1, 19)]).difference(J([(53, 38), (64, 60), (62, 96), (50, 113), (40, 92), (42, 57)]))
    A2 = J([(26, 0), (79, 2), (107, 151), (67, 150), (64, 122), (42, 120), (38, 150), (0, 149)]).difference(J([(52, 44), (61, 92), (46, 90)]))
    S = J([(9, 0), (90, 2), (99, 11), (98, 51), (61, 55), (56, 39), (41, 50), (92, 74), (100, 86), (99, 140), (89, 151), (10, 149), (0, 140), (1, 97), (38, 93), (44, 112), (59, 99), (8, 77), (1, 65), (2, 9)])
    I = J([(2, 1), (41, 0), (40, 150), (0, 151)])
    return dict(C=C, A=A, N=N, O=O, A2=A2, S=S, I=I)
