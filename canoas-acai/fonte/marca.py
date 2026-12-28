"""Monta símbolos e assinaturas. Cada peça é uma lista de (papel, forma)."""
from letras import *

ROXO, NOITE, VERDE, FOLHA, CREME = '#501050', '#2C0A2E', '#2F7A34', '#8CC04B', '#F7EBD3'
MODOS = {                        # papel: (roxo, verde)
 'clara': (ROXO, VERDE, CREME), 'escura': (CREME, FOLHA, NOITE),
 'mono-preta': ('#111111', '#111111', '#FFFFFF'), 'mono-branca': ('#FFFFFF', '#FFFFFF', '#111111')}

def baga(x, y, r, giro=0):
    """Fruto: círculo cortado à mão + goivada curva vazada, como corte de xilogravura."""
    b = af.scale(Point(0, 0).buffer(r, 48), 1, .96)
    luz = Point(0, 0).buffer(r*.70, 48).difference(Point(r*.13, r*.12).buffer(r*.72, 48)).buffer(-r*.02).buffer(r*.02)
    return af.translate(af.rotate(b.difference(luz), giro, origin=(0, 0)), x, y)

def solta(fs, vao=4.5):
    """Abre um filete entre frutos vizinhos p/ não empastar em tamanho pequeno."""
    out = []
    for f in fs:
        for o in out: f = f.difference(P(o.exterior).buffer(vao))
        out.append(f)
    return out

def folha(x, y, L, W, ang):
    """Folha = canoa vista de cima; a nervura é o banco."""
    f = canoa(0, 0, L, W, 0, .46)
    n = P([(-.9, -L*.30), (.9, -L*.30), (W*.055, L*.6), (-W*.055, L*.6)])
    return af.translate(af.rotate(f.difference(n), ang, origin=(0, 0)), x, y)

def centro(gs, cx=0):
    u = unary_union(gs).bounds
    return [af.translate(g, cx-(u[0]+u[2])/2, 0) for g in gs]

# ---------------- 1 CASCO
def casco_marca():
    L = caps()
    can = centro(linha([L[k] for k in ('C', 'A', 'N', 'O', 'A2', 'S')], [6, 6, 8, 4, 4]))
    M = unary_union(can).bounds[2]
    def f(x, y):
        u = x/M; q = max(0, 1-abs(u)**2.1)
        t = 46*(1-abs(u)**2); h = 116+52*q
        return (x+ (1-y/120)*u*abs(u)*16, t+(y/120)*h)
    limpa = lambda g: tinta(g, 2, 3)
    can = [limpa(warp(g, f)) for g in can]
    ac = centro(linha([L[k] for k in ('A', 'C', 'A2', 'I')], [5, 5, 8]))
    e = .92
    def g2(x, y): x *= e; return (x, 236+y*e-(x/M)**2*96)
    ac = [limpa(warp(g, g2)) for g in ac]
    c, i = ac[1].bounds, ac[3].bounds
    ced = af.translate(af.rotate(canoa(0, 0, 46, 22, 0), 32, origin=(0, 0)), (c[0]+c[2])/2, c[3]+13)
    # acento: remo-folha, entra no vão entre o casco e o I
    ac[3] = af.scale(ac[3], 1, .74, origin=((i[0]+i[2])/2, i[3]))
    ti = af.translate(af.rotate(canoa(0, 0, 50, 23, 0), 56, origin=(0, 0)), (i[0]+i[2])/2+7, i[1]+9)
    frutas = [baga(-46, -2, 33, -12), baga(24, -5, 35, -62), baga(-10, -57, 33, 0)]
    fo = [folha(63, -58, 88, 36, 50)]
    frutas = solta(frutas, 3.5)
    frutas[1] = frutas[1].difference(fo[0].convex_hull.buffer(3.5)).buffer(-1.2).buffer(1.2)
    return [('roxo', U(*can)), ('roxo', U(*frutas)), ('verde', U(*fo, *ac, ced, ti))]

def casco_simbolo():
    N = 90
    xs = np.linspace(-1, 1, N)
    topo = [(x*150, 66*(1-x*x)-6*x) for x in xs]
    base = [(x*150, 66*(1-x*x)-6*x+92*(1-abs(x)**2.6)+3) for x in xs]
    h = tinta(P(topo+base[::-1]), 2, 0)
    risco = pena([(x*150, 66*(1-x*x)-6*x+23*(1-abs(x)**3)) for x in np.linspace(-.8, .84, 9)], [1.5, 7, 8, 7.5, 1.5], None)
    h = h.difference(risco)
    fr = [baga(-52, 24, 33, -14), baga(14, 30, 34, -62), baga(-19, -30, 33, 0)]
    fo = [folha(58, -30, 100, 40, 44)]
    fr = solta(fr)
    fr[1] = fr[1].difference(fo[0].convex_hull.buffer(5)).buffer(-1.5).buffer(1.5)
    agua = pena([(-104, 164), (-62, 176), (-22, 168), (18, 180), (62, 168), (104, 172)], [2, 13, 11, 14, 11, 2], [2, 11, 10, 12, 10, 2])
    return [('roxo', U(h, *[b.difference(h.convex_hull.difference(P(topo+[(150, -300), (-150, -300)])).buffer(5)) for b in fr])),
            ('verde', U(*fo, agua))]

# ---------------- 2 CAROÇO
def caroco_marca(horizontal=False):
    L = baixas()
    a = linha([L[k] for k in ('c', 'a1', 'n', 'o', 'a2', 's')], [4, 6, 6, 4, 5])
    b = linha([L[k] for k in ('a3', 'c', 'a4', 'i')], [4, 4, 6])
    b[3] = af.scale(b[3], 1, .98, origin=(0, 100))
    q, i = b[1].bounds, b[3].bounds
    ced = canoa((q[0]+q[2])/2-3, 124, 60, 25, 32)
    ac = canoa((i[0]+i[2])/2+12, -23, 58, 24, 58)
    la, lb = unary_union(a).bounds[2], unary_union(b).bounds[2]
    if horizontal: dx, dy, e = la+44, 0, 1
    else: dx, dy, e = la-lb*1.24, 143, 1.24
    m = lambda g: af.translate(af.scale(g, e, e, origin=(0, 0)), dx, dy)
    return [('roxo', U(*a, *[m(g) for g in b])), ('verde', U(m(ced), m(ac)))]

def caroco_simbolo():
    c = af.scale(baixas()['c'], 2.2, 2.2, origin=(0, 0))
    return [('roxo', c), ('verde', canoa(104, 270, 132, 55, 32))]

# ---------------- 3 GOIVA
def palmeira(w=236, h=186):
    """Açaizeiro entalhado na placa. Tudo que é 'claro' é corte vazado."""
    placa = P([(6, 2), (w-9, 0), (w, 10), (w-2, h-8), (w-10, h), (8, h-2), (0, h-10), (2, 9)])
    cx, cy = w*.5, h*.43; ex = min(1.3, w/h/1.0)
    cortes, k = [], h/186
    m = .93 if w < h*1.2 else 1
    # frondes: haste vergada + folíolos pendentes, cada um uma goivada
    fr = [(-165, 94, 46, 7), (-137, 102, 22, 6), (-43, 102, 22, 6), (-15, 94, 46, 7)]
    for a, L, cai, n in fr:
        a = math.radians(a); L *= k*m
        c_, s_ = math.cos(a)*ex, math.sin(a)*.95
        pts = [(cx+c_*7*k, cy+s_*7*k), (cx+c_*L*.52, cy+s_*L*.80-7*k), (cx+c_*L*.98, cy+s_*L*.86+cai*.8*k)]
        eixo = catmull(pts)
        partes = [pena(pts, [3*k, 7.5*k, 6.5*k, 1.5*k] if n else [3*k, 9*k, 11*k, 1.5*k])]
        lado = 1 if c_ > 0 else -1
        for q in range(n):
            t = (.26 if n == 7 else .36)+(.68 if n == 7 else .58)*q/(n-1); z = min(int(t*(len(eixo)-1)), len(eixo)-2)
            o = eixo[z]; g = eixo[z+1]-o; g = g/np.hypot(*g)
            v = g*.55+np.array([lado*.12, .95]); v = v/np.hypot(*v)
            c = (15+13*math.sin(math.pi*min(1, t*1.02)))*k*1.12
            lg = 5*k*ex**.5
            partes.append(P([o-g*lg, o+g*lg, o+v*c]).buffer(.35))
        cortes.append(U(*partes))
    cortes += [af.rotate(af.translate(canoa(0, 0, L*k, 15*k, 0, .4), cx+x*k, cy-(L/2+7)*k), g, origin=(cx, cy))
               for x, L, g in ((-1, 66, -9), (2, 58, 15))]
    tronco = P([(cx-5.5*k, cy+4*k), (cx+6*k, cy+4*k), (cx+4.5*k, cy+50*k), (cx+11*k, h-22*k), (cx-11*k, h-21*k), (cx-5.5*k, cy+48*k)])
    rio = [P([(26*k, h-14*k), (cx-26*k, h-18*k), (w-52*k, h-15*k), (cx, h-10*k)]),
           P([(w-46*k, h-26*k), (w-20*k, h-27*k), (w-30*k, h-23*k)]), P([(18*k, h-26*k), (54*k, h-28*k), (44*k, h-23.5*k)])]
    frutos = [Point(cx+s*x*k, cy+y*k).buffer(r*k) for s in (-1, 1) for x, y, r in
              [(17, 27, 7.6), (32.5, 33, 7.8), (17.5, 43, 7.8), (33, 49, 7.4), (20, 58.5, 7), (31, 64.5, 5.4)]]
    return placa, U(*cortes, tronco, *rio), U(*frutos)

def goiva_marca():
    L = blocos()
    a = linha([L[k] for k in ('C', 'A', 'N', 'O', 'A2', 'S')], 7)
    la = unary_union(a).bounds[2]
    b = linha([L[k] for k in ('A', 'C', 'A2', 'I')], 7)
    lb = unary_union(b).bounds[2]
    e = 1.0
    i = b[3].bounds
    # I encurtado e acento em cunha, dentro da altura do bloco
    b[3] = b[3].intersection(P([(i[0]-5, 46), (i[2]+5, 41), (i[2]+5, 200), (i[0]-5, 200)]))
    acc = P([(i[0]+3, 34), (i[0]+11, 4), (i[2]+1, 0), (i[2]-1, 12)])
    q = b[1].bounds; m = (q[0]+q[2])/2
    ced = P([(m-9, 157), (m+17, 156), (m+13, 176), (m-14, 190), (m-5, 173)])
    dy = 160
    mv = lambda g: af.translate(g, la-lb, dy)
    pl, co, fr = palmeira(la-lb-9, 150)
    z = lambda g: af.translate(g, 0, dy)
    return [('roxo', U(*a, *[mv(g) for g in b])), ('verde', U(z(pl.difference(co)), mv(ced), mv(acc))), ('fruto', z(fr))]

def goiva_simbolo():
    pl, co, fr = palmeira(236, 236*.98)
    return [('verde', pl.difference(co)), ('fruto', fr)]

PECAS = {'casco': (casco_marca, casco_simbolo), 'caroco': (caroco_marca, caroco_simbolo), 'goiva': (goiva_marca, goiva_simbolo)}

def caminhos(peca, r, v, f=None, x=0, y=0, w=None, h=None):
    """Desenha a peça nas cores dadas, encaixada e centrada na caixa x,y,w,h. f=None vaza os frutos."""
    fr = unary_union([g for p, g in peca if p == 'fruto'])
    x0, y0, x1, y1 = unary_union([g for _, g in peca]).bounds
    e = min((w or x1-x0)/(x1-x0), (h or y1-y0)/(y1-y0))
    ox, oy = x+((w or x1-x0)-(x1-x0)*e)/2-x0*e, y+((h or y1-y0)-(y1-y0)*e)/2-y0*e
    s = ''
    for p, g in peca:
        if p == 'fruto' and not f: continue
        if p == 'verde' and not f and not fr.is_empty: g = g.difference(fr)
        s += f'<path fill="{dict(roxo=r, verde=v, fruto=f)[p]}" d="{d(g)}"/>'
    return f'<g fill-rule="evenodd" transform="translate({ox:.2f} {oy:.2f}) scale({e:.4f})">{s}</g>'

def svg(peca, modo, fundo=True, folga=.2, quadrado=False):
    r, v, bg = MODOS[modo]
    x0, y0, x1, y1 = unary_union([g for _, g in peca]).bounds
    w, h = x1-x0, y1-y0
    m = max(h*folga, w*.06) if fundo else 0
    W_, H_ = w+2*m, h+2*m
    if quadrado: W_ = H_ = max(W_, H_)
    f = f'<rect width="{W_:.1f}" height="{H_:.1f}" fill="{bg}"/>' if fundo else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_:.1f} {H_:.1f}" width="{W_:.1f}" height="{H_:.1f}"><title>Canoas Açaí</title>{f}'
            + caminhos(peca, r, v, r if modo == 'clara' else None, (W_-w)/2, (H_-h)/2)+'</svg>')

if __name__ == '__main__':
    import pathlib
    raiz = pathlib.Path(__file__).resolve().parent.parent
    for n, (nome, (m, s)) in enumerate(PECAS.items(), 1):
        for tipo, peca, q in (('logo', m(), False), ('simbolo', s(), True)):
            for modo in MODOS:
                for fundo in (True, False):
                    p = raiz/f'{n}-{nome}'/('com-fundo' if fundo else 'transparente')/f'{nome}-{tipo}-{modo}.svg'
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_text(svg(peca, modo, fundo, quadrado=q and fundo))
