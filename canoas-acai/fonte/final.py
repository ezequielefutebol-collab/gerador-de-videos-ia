"""Logomarca final Canoas AÇAÍ (1:1). Letras: base Fraunces Black Italic (licença OFL),
com espaçamento, acento e cedilha redesenhados. Demais formas são autorais."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from traco import *

AQUI = pathlib.Path(__file__).resolve().parent
FUNDO, AMARELO, BRANCO, POLPA, VERDE = '#38062F', '#F2BC1B', '#FFFFFF', '#7B2C78', '#4C8C3B'

fonte = TTFont(AQUI/'fraunces-latin-900-italic.woff2'); gs = fonte.getGlyphSet(); cmap = fonte.getBestCmap()
def glifo(ch):
    pen = DecomposingRecordingPen(gs); g = gs[cmap[ord(ch)]]; g.draw(pen)
    aneis, a = [], []
    for op, p in pen.value:
        if op == 'moveTo': a = [p[0]]
        elif op == 'lineTo': a.append(p[0])
        elif op == 'qCurveTo':
            p = list(p)
            for i, q in enumerate(p[:-1]):
                f = p[-1] if i == len(p)-2 else ((q[0]+p[i+1][0])/2, (q[1]+p[i+1][1])/2)
                o = a[-1]
                a += [((1-t)**2*o[0]+2*t*(1-t)*q[0]+t*t*f[0], (1-t)**2*o[1]+2*t*(1-t)*q[1]+t*t*f[1]) for t in np.linspace(0, 1, 15)[1:]]
        elif op == 'curveTo':
            o = np.array(a[-1]); q = [np.array(z) for z in p]
            a += [tuple((1-t)**3*o+3*t*(1-t)**2*q[0]+3*t*t*(1-t)*q[1]+t**3*q[2]) for t in np.linspace(0, 1, 19)[1:]]
        elif op in ('closePath', 'endPath'): aneis.append(a)
    # preenchimento non-zero: contornos com o sentido do maior somam, os demais furam
    pol = sorted((P(r) for r in aneis), key=lambda z: -z.area)
    s = pol[0].exterior.is_ccw
    cheio = U(*[p.buffer(0) for p in pol if p.exterior.is_ccw == s])
    furos = [p.buffer(0) for p in pol if p.exterior.is_ccw != s]
    return af.scale(cheio.difference(U(*furos)) if furos else cheio, 1, -1, origin=(0, 0))

def compor(texto, vao):
    out = []
    for i, ch in enumerate(texto):
        g = glifo(ch); g = af.translate(g, -g.bounds[0], 0)
        if out:
            ant = U(*out); lo, hi = out[-1].bounds[0], ant.bounds[2]+400
            v = vao[i-1]
            for _ in range(24):
                m = (lo+hi)/2
                if af.translate(g, m, 0).distance(ant) < v: lo = m
                else: hi = m
            g = af.translate(g, hi, 0)
        out.append(g)
    return out
def caber(gs_, cx, base, larg):
    u = U(*gs_).bounds; e = larg/(u[2]-u[0])
    return [af.translate(af.scale(g, e, e, origin=(0, 0)), cx-(u[0]+u[2])/2*e, base) for g in gs_]

camadas = []          # (cor, forma) na ordem de pintura
def por(cor, g): camadas.append((cor, g))

# ---------- nome
canoas = [tinta(g, .6, 1.2) for g in caber(compor('Canoas', [62, 62, 62, 62, 62]), 500, 682, 780)]
acai = [tinta(g, .5, 1) for g in caber(compor('AÇAI', [95, 95, 95]), 494, 858, 404)]
i = acai[3].bounds
acento = pena([(i[2]-30, i[1]-13), (i[2]-14, i[1]-25), (i[2]+4, i[1]-37)], [6, 14, 21], [5, 10, 14], -36)
nome = U(*canoas); acai = U(*acai, tinta(acento, 2, 0))

# ---------- círculo em pinceladas brancas
def pincelada(a0, a1, r0, r1, larg, pico=.45):
    n = 90; t = np.linspace(0, 1, n)
    a = np.radians(a0+(a1-a0)*t); r = r0+(r1-r0)*t
    z = t**(math.log(.5)/math.log(pico)); w = .8+larg*np.sin(np.pi*z)**.75
    p = np.c_[500+r*np.cos(a), 500+r*np.sin(a)]; nn = np.c_[np.cos(a), np.sin(a)]
    return P(np.vstack([p+nn*w[:, None]/2, (p-nn*w[:, None]/2)[::-1]])).buffer(0)
circ = U(pincelada(-170, 40, 436, 459, 25, .5), pincelada(10, 212, 436, 459, 25, .5),
         pincelada(-122, -34, 419, 415, 7), pincelada(58, 116, 419, 416, 7))
por(BRANCO, circ.difference(U(nome, acai).buffer(11)))

# ---------- folhas (lanceoladas, nervura e veios entalhados)
def folha(x, y, L, W, ang, curva):
    f = canoa(0, -L/2, L, W, 0, .56)
    eixo = [(0, 4), (0, -L*.4), (0, -L*.86)]
    cortes = [pena(eixo, [4.2, 3, .8], None)]
    for s in (-1, 1):
        for t in (.26, .42, .58):
            cortes.append(pena([(0, -L*t), (s*W*.17, -L*(t+.075)), (s*W*.27, -L*(t+.14))], [2.6, 2, .7], None))
    g = f.difference(U(*cortes))
    g = warp(g, lambda a, b: (a+curva*(b/L)**2*L, b))
    return af.translate(af.rotate(g, ang, origin=(0, 0)), x, y)
folhas = [folha(404, 262, 122, 46, -66, .08), folha(446, 220, 120, 46, -30, .07),
          folha(545, 214, 128, 48, 20, -.06), folha(590, 256, 138, 48, 58, -.08)]

# ---------- frutos (contorno, polpa e hachura de gravura)
R = 33
pos = [(500, 200), (442, 236), (559, 238), (384, 279), (617, 281), (501, 262), (441, 302), (560, 304), (500, 326), (382, 335), (620, 336)]
frutos = []
for k, (x, y) in enumerate(pos):
    r = R*(1+[.02, -.05, .03, .04, -.08, -.06, .03, -.02, .02, -.04, -.03][k])
    b = af.rotate(af.scale(Point(x, y).buffer(r, 48), 1.03, .98), k*37)
    giro = [-8, 10, -4, 6, 12, -14, 0, 8, -6, 9, -3][k]
    hach = []
    for rr, ab, lw in ((.74, 62, 3.6), (.50, 46, 2.8)):
        a = np.radians(np.linspace(42-ab, 42+ab, 24)+giro)
        hach.append(pena(np.c_[x+r*rr*np.cos(a), y+r*rr*np.sin(a)][::4], [.6, lw, .6], None))
    frutos.append((b, U(*hach)))

# ---------- canoa (tronco escavado, borda grossa, faixa entalhada)
def curva(pts): return [tuple(p) for p in catmull(pts, 30)]
borda_c = curva([(212, 262), (268, 302), (370, 331), (500, 340), (632, 330), (734, 299), (790, 256)])
quilha = curva([(790, 256), (776, 316), (722, 372), (622, 402), (500, 409), (378, 403), (280, 375), (226, 320), (212, 262)])
casco = tinta(P(borda_c+quilha[1:-1]).buffer(0), 2.5, 0)
fundo_borda = P(curva([(212, 262), (268, 302), (370, 331), (500, 340), (632, 330), (734, 299), (790, 256)])
                + curva([(790, 256), (690, 288), (500, 303), (310, 291), (212, 262)])[1:-1]).buffer(0)
def nivel(x, dy):                    # altura da borda em x, deslocada
    b = np.array(borda_c); return float(np.interp(x, b[:, 0], b[:, 1]))+dy
filete = pena([(x, nivel(x, 14+0*x)) for x in np.linspace(246, 756, 13)], [1.2, 4.6, 5, 5, 4.6, 1.2], None)
losangos = []
for k in range(-4, 5):
    x = 500+k*42; s = 1-.07*abs(k); y = nivel(x, 37-1.3*abs(k)); an = math.degrees(math.atan2(nivel(x+5, 0)-nivel(x-5, 0), 10))
    l = P([(-17*s, 0), (0, -11.5*s), (17*s, 0), (0, 11.5*s)]).difference(P([(-7*s, 0), (0, -4.6*s), (7*s, 0), (0, 4.6*s)]))
    losangos.append(af.translate(af.rotate(l, an, origin=(0, 0)), x, y))
canoa_f = casco.difference(U(filete, *losangos))

interior = U(fundo_borda, casco).buffer(5)
acima = P(borda_c+[(1000, 0), (0, 0)]).buffer(0)      # tudo acima da borda da frente
massa = U(*[b for b, _ in frutos])
for f in folhas: por(VERDE, f.difference(massa.buffer(4)).intersection(acima).difference(casco.buffer(5)))
rasgo = pena(borda_c[::15]+[borda_c[-1]], 1, None)
# aro de trás da canoa
tras = pena([(218, 264), (310, 291), (400, 301), (500, 304), (600, 300), (690, 288), (784, 258)], [1.5, 6, 6.5, 6, 1.5], None)
por(AMARELO, tras.difference(massa.buffer(6)).difference(casco.buffer(4)))
for b, h in frutos:                                    # de trás para a frente
    dentro = lambda g: g.intersection(acima).difference(casco.buffer(5))
    por(BRANCO, dentro(b)); por(POLPA, dentro(b.buffer(-3.6))); por(FUNDO, dentro(h))
por(AMARELO, canoa_f)
# ---------- rio
agua = U(pena([(196, 424), (250, 408), (318, 420), (392, 437), (470, 430)], [1, 7, 8.5, 6, 1], None),
         pena([(424, 446), (500, 430), (578, 421), (656, 434), (728, 424), (806, 412)], [1, 7, 9, 8.5, 6, 1], None))
por(AMARELO, agua.difference(casco.buffer(6)))
# ilustração: escala e posição finais no círculo
camadas[1:] = [(c, af.affine_transform(g, [1.05, 0, 0, 1.05, -25.5, 12])) for c, g in camadas[1:]]
por(AMARELO, nome); por(AMARELO, acai)

if __name__ == '__main__':
    corpo = ''.join(f'<path fill="{c}" d="{d(g, .12)}"/>' for c, g in camadas if not g.is_empty)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="4096" height="4096" fill-rule="evenodd">'
           f'<title>Canoas AÇAÍ</title><rect width="1000" height="1000" fill="{FUNDO}"/>{corpo}</svg>')
    (AQUI.parent/'final'/'canoas-acai.svg').write_text(svg)
